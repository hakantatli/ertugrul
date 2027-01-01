import { execFile } from "node:child_process";
import { access, mkdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const ROOT_DIR = "/Users/hakantatli/Video";
const BOLUM2_DIR = path.join(ROOT_DIR, "bolum2");
const SCRIPT_TXT = path.join(BOLUM2_DIR, "seslendirme-bolum2-TR.txt");
const OUT_DIR = path.join(BOLUM2_DIR, "audio_tr");
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";

const VOICE_NAME = "Orus";
const DOC_CUE_PREFIX =
  "Speak in a deep, warm, calm, authoritative Turkish historical documentary narrator tone, with measured gravitas, rich baritone resonance, and deliberate cinematic documentary pacing: ";
const MODELS = process.env.TTS_MODEL
  ? [process.env.TTS_MODEL]
  : ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"];
const DELAY_MS = 2500;

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function fileExists(filePath) {
  try {
    await access(filePath);
    return true;
  } catch {
    return false;
  }
}

async function loadApiKey() {
  if (process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY) {
    return process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;
  }
  const raw = await readFile(ENV_LOCAL_PATH, "utf8");
  for (const line of raw.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    const eq = trimmed.indexOf("=");
    if (eq === -1) continue;
    const k = trimmed.slice(0, eq).trim();
    const v = trimmed.slice(eq + 1).trim().replace(/^['"]|['"]$/g, "");
    if ((k === "GEMINI_API_KEY" || k === "GOOGLE_API_KEY") && v) return v;
  }
  throw new Error(`GEMINI_API_KEY not found in ${ENV_LOCAL_PATH}`);
}

function parseNarratorLines(rawText) {
  const items = [];
  for (const line of rawText.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    const m = /^\[S(\d+)\]\s+(.+)$/.exec(trimmed);
    if (!m) continue;
    items.push({ scene: Number.parseInt(m[1], 10), text: m[2].trim() });
  }
  return items;
}

function stripTrailingGlitchBurst(pcmBuffer, sampleRate = 24000, channels = 1) {
  // gemini-3.8-flash-tts appends an ~140ms high-amplitude digital noise burst (pk>12000, dmax>18000)
  // after brief trailing silence. Cut 10ms before burst onset and apply a 25ms cosine fade-out.
  const totalSamples = Math.floor(pcmBuffer.length / (2 * channels));
  if (totalSamples < Math.floor(sampleRate * 0.5)) return { buf: pcmBuffer, stripped: false };

  const getL = (idx) => pcmBuffer.readInt16LE(idx * channels * 2);
  let end = totalSamples - 1;
  while (end > 0 && Math.abs(getL(end)) <= 50) end--;

  const win = Math.max(2, Math.floor(sampleRate * 0.01));
  const scanStart = Math.max(0, end - Math.floor(sampleRate * 0.35));
  let burstStart = -1;
  for (let s = scanStart; s < end; s += win) {
    const segEnd = Math.min(end, s + win);
    let pk = 0;
    let dmax = 0;
    let prev = getL(s);
    for (let i = s; i < segEnd; i++) {
      const v = getL(i);
      const av = Math.abs(v);
      if (av > pk) pk = av;
      const diff = Math.abs(v - prev);
      if (diff > dmax) dmax = diff;
      prev = v;
    }
    if (pk > 12000 && dmax > 18000) {
      burstStart = s;
      break;
    }
  }
  if (burstStart === -1) return { buf: pcmBuffer, stripped: false };

  const cutFrame = Math.max(0, burstStart - Math.floor(sampleRate * 0.01));
  const fadeLen = Math.min(Math.floor(sampleRate * 0.025), cutFrame);
  const out = Buffer.from(pcmBuffer.subarray(0, cutFrame * channels * 2));
  for (let k = 0; k < fadeLen; k++) {
    const idx = cutFrame - fadeLen + k;
    const gain = 0.5 * (1 + Math.cos(Math.PI * (k / fadeLen)));
    for (let c = 0; c < channels; c++) {
      const off = (idx * channels + c) * 2;
      out.writeInt16LE(Math.round(out.readInt16LE(off) * gain), off);
    }
  }
  return { buf: out, stripped: true };
}

function wrapPcmAsWav(pcmBuffer, sampleRate = 24000, channels = 1, bitsPerSample = 16) {
  const byteRate = (sampleRate * channels * bitsPerSample) / 8;
  const blockAlign = (channels * bitsPerSample) / 8;
  const header = Buffer.alloc(44);
  header.write("RIFF", 0);
  header.writeUInt32LE(36 + pcmBuffer.length, 4);
  header.write("WAVE", 8);
  header.write("fmt ", 12);
  header.writeUInt32LE(16, 16);
  header.writeUInt16LE(1, 20);
  header.writeUInt16LE(channels, 22);
  header.writeUInt32LE(sampleRate, 24);
  header.writeUInt32LE(byteRate, 28);
  header.writeUInt16LE(blockAlign, 32);
  header.writeUInt16LE(bitsPerSample, 34);
  header.write("data", 36);
  header.writeUInt32LE(pcmBuffer.length, 40);
  return Buffer.concat([header, pcmBuffer]);
}

function parseSampleRate(mimeType) {
  const match = /rate=(\d+)/i.exec(mimeType || "");
  return match ? Number.parseInt(match[1], 10) : 24000;
}

async function normalizeNarratorWav(rawWavPath, outPath) {
  const filter = [
    "silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.02",
    "areverse",
    "silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.02",
    "afade=t=in:d=0.035:curve=qsin",
    "areverse",
    "afade=t=in:d=0.015:curve=qsin",
    "loudnorm=I=-16:TP=-1.5:LRA=7",
  ].join(",");

  await execFileAsync(FFMPEG_BIN, [
    "-y",
    "-v",
    "error",
    "-i",
    rawWavPath,
    "-af",
    filter,
    "-ac",
    "2",
    "-ar",
    "48000",
    "-c:a",
    "pcm_s16le",
    outPath,
  ]);
  await rm(rawWavPath, { force: true });
}

async function synthesizeLine(apiKey, item, force) {
  const tag = `narrator_s${String(item.scene).padStart(2, "0")}_doc`;
  const outPath = path.join(OUT_DIR, `${tag}.wav`);
  if (!force && (await fileExists(outPath))) {
    console.log(`SKIP ${tag} (exists)`);
    return { skipped: true };
  }

  let lastErr;
  for (const model of MODELS) {
    const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${apiKey}`;
    const promptText = model.includes("lite") ? item.text : `${DOC_CUE_PREFIX}"${item.text}"`;
    for (let attempt = 1; attempt <= 3; attempt++) {
      try {
        const resp = await fetch(url, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            contents: [{ parts: [{ text: promptText }] }],
            generationConfig: {
              responseModalities: ["AUDIO"],
              speechConfig: {
                voiceConfig: {
                  prebuiltVoiceConfig: { voiceName: VOICE_NAME },
                },
              },
            },
          }),
        });
        if (!resp.ok) {
          const body = await resp.text();
          lastErr = new Error(`${model} HTTP ${resp.status}: ${body.slice(0, 260)}`);
          const isDaily = body.includes("PerDay") || body.includes("daily");
          if (resp.status === 429 && isDaily) {
            console.warn(`  ${tag}: ${model} daily quota reached, switching fallback model...`);
            break;
          }
          if (resp.status === 429 || resp.status >= 500) {
            await sleep(8000 * attempt);
            continue;
          }
          break;
        }
        const data = await resp.json();
        const inline = data?.candidates?.[0]?.content?.parts?.find((p) => p.inlineData)?.inlineData;
        if (!inline?.data) {
          lastErr = new Error(`${model} returned no audio for ${tag}`);
          break;
        }
        const rawPcm = Buffer.from(inline.data, "base64");
        const sr = parseSampleRate(inline.mimeType);
        const { buf: cleanPcm, stripped } = stripTrailingGlitchBurst(rawPcm, sr, 1);
        const rawWav = path.join(OUT_DIR, `${tag}.raw.wav`);
        await writeFile(rawWav, wrapPcmAsWav(cleanPcm, sr, 1, 16));
        await normalizeNarratorWav(rawWav, outPath);
        console.log(`OK ${tag} via ${model} (${VOICE_NAME}, glitch_stripped=${stripped}) -> ${outPath}`);
        return { skipped: false, model, stripped };
      } catch (err) {
        lastErr = err;
        if (attempt < 3) await sleep(4000 * attempt);
      }
    }
  }
  throw lastErr || new Error(`All TTS models failed for ${tag}`);
}

const force = process.argv.includes("--force");
await mkdir(OUT_DIR, { recursive: true });
const apiKey = await loadApiKey();
const rawScript = await readFile(SCRIPT_TXT, "utf8");
const items = parseNarratorLines(rawScript);
console.log(`Parsed ${items.length} narrator lines from ${SCRIPT_TXT}`);

for (let i = 0; i < items.length; i++) {
  const res = await synthesizeLine(apiKey, items[i], force);
  if (!res.skipped && i < items.length - 1) {
    await sleep(DELAY_MS);
  }
}
console.log(`DONE: ${items.length}/${items.length} narrator WAVs ready in ${OUT_DIR}`);
