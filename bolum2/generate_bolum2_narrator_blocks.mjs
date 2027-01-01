import { mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

const ROOT_DIR = "/Users/hakantatli/Video";
const BOLUM2_DIR = path.join(ROOT_DIR, "bolum2");
const SCRIPT_TXT = path.join(BOLUM2_DIR, "seslendirme-bolum2-TR.txt");
const OUT_DIR = path.join(BOLUM2_DIR, "audio_tr");
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");

const MODEL = process.env.TTS_MODEL || "gemini-3.8-flash-tts";
const VOICE_NAME = "Orus";
const DELAY_MS = 5000;

const DOC_CUE_PREFIX =
  "Speak in a deep, warm, calm, authoritative Turkish historical documentary narrator tone, with measured gravitas, rich baritone resonance, and deliberate cinematic documentary pacing: ";

const BLOCKS = [
  { name: "block_b2_01_doc", scenes: [0, 3, 5, 6, 8, 10] },
  { name: "block_b2_02_doc", scenes: [12, 13, 14, 16, 18, 20] },
  { name: "block_b2_03_doc", scenes: [22, 23, 27, 28, 31, 32] },
  { name: "block_b2_04_doc", scenes: [33, 34, 35, 37, 41] },
];

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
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
  const map = {};
  for (const line of rawText.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    const m = /^\[S(\d+)\]\s+(.+)$/.exec(trimmed);
    if (m) map[String(Number.parseInt(m[1], 10))] = m[2].trim();
  }
  return map;
}

function stripTrailingGlitchBurst(pcmBuffer, sampleRate = 24000, channels = 1) {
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

async function synthesizeBlock(apiKey, block, linesMap) {
  const paragraphs = block.scenes.map((s) => {
    const t = linesMap[String(s)];
    if (!t) throw new Error(`Missing narrator line for scene ${s}`);
    return t;
  });
  const docText = `${DOC_CUE_PREFIX}"${paragraphs.join("\n\n")}"`;
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent`;

  for (let attempt = 1; attempt <= 4; attempt++) {
    const resp = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-goog-api-key": apiKey,
      },
      body: JSON.stringify({
        contents: [{ parts: [{ text: docText }] }],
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
      if (attempt < 4 && (resp.status === 429 || resp.status >= 500)) {
        console.warn(`Retry ${attempt} for ${block.name}: HTTP ${resp.status}`);
        await sleep(10000 * attempt);
        continue;
      }
      throw new Error(`HTTP ${resp.status} for ${block.name}: ${body.slice(0, 300)}`);
    }
    const data = await resp.json();
    const inline = data?.candidates?.[0]?.content?.parts?.find((p) => p.inlineData)?.inlineData;
    if (!inline?.data) throw new Error(`No audio returned for ${block.name}`);
    const sr = parseSampleRate(inline.mimeType);
    const rawPcm = Buffer.from(inline.data, "base64");
    const { buf: cleanPcm, stripped } = stripTrailingGlitchBurst(rawPcm, sr, 1);
    const outPath = path.join(OUT_DIR, `${block.name}.wav`);
    const wavBuf = wrapPcmAsWav(cleanPcm, sr, 1, 16);
    await writeFile(outPath, wavBuf);
    const durSec = cleanPcm.length / (sr * 2);
    console.log(`OK ${block.name} (${durSec.toFixed(2)}s, glitch_stripped=${stripped}) -> ${outPath}`);
    return outPath;
  }
}

await mkdir(OUT_DIR, { recursive: true });
const apiKey = await loadApiKey();
const linesMap = parseNarratorLines(await readFile(SCRIPT_TXT, "utf8"));
await writeFile(path.join(OUT_DIR, "bolum2_narrator_lines.json"), JSON.stringify(linesMap, null, 2) + "\n", "utf8");

const onlyArgIdx = process.argv.indexOf("--block");
const onlyName = onlyArgIdx !== -1 ? process.argv[onlyArgIdx + 1] : null;
const targetBlocks = onlyName ? BLOCKS.filter((b) => b.name === onlyName) : BLOCKS;
for (let i = 0; i < targetBlocks.length; i++) {
  await synthesizeBlock(apiKey, targetBlocks[i], linesMap);
  if (i < targetBlocks.length - 1) await sleep(DELAY_MS);
}
console.log(`DONE: ${targetBlocks.length} documentary narrator block(s) synthesized.`);
