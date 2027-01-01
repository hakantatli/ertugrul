import { mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

const ROOT_DIR = "/Users/hakantatli/Video";
const BOLUM9_DIR = path.join(ROOT_DIR, "bolum9");
const SCRIPT_TXT = path.join(BOLUM9_DIR, "seslendirme-bolum9-TR.txt");
const OUT_DIR = path.join(BOLUM9_DIR, "audio_tr");
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");

const MODEL = process.env.TTS_MODEL || "gemini-3.8-flash-tts";
const VOICE_NAME = "Orus";
const DELAY_MS = 5000;

// Exact Episode 3-8 documentary narrator cue prefix for consistent tone across the series.
const DOC_CUE_PREFIX =
  "Speak in a deep, warm, calm, authoritative Turkish historical documentary narrator tone, with measured gravitas, rich baritone resonance, and deliberate cinematic documentary pacing: ";

const BLOCKS = [
  { name: "block_b9_01_doc", scenes: [0, 1, 4, 7, 9, 10, 14] },
  { name: "block_b9_02_doc", scenes: [17, 21, 24, 26, 27, 32] },
  { name: "block_b9_03_doc", scenes: [34, 36, 38, 39, 40, 44] },
  { name: "block_b9_04_doc", scenes: [46, 50, 51, 55, 57, 59, 62] },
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
    let pk = 0, dmax = 0, prev = getL(s);
    for (let i = s; i < segEnd; i++) {
      const v = getL(i);
      if (Math.abs(v) > pk) pk = Math.abs(v);
      if (Math.abs(v - prev) > dmax) dmax = Math.abs(v - prev);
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
    const off = idx * channels * 2;
    out.writeInt16LE(Math.round(out.readInt16LE(off) * gain), off);
  }
  return { buf: out, stripped: true };
}

function wrapPcmAsWav(pcmBuffer, sampleRate = 24000, channels = 1, bitsPerSample = 16) {
  const header = Buffer.alloc(44);
  header.write("RIFF", 0);
  header.writeUInt32LE(36 + pcmBuffer.length, 4);
  header.write("WAVE", 8);
  header.write("fmt ", 12);
  header.writeUInt32LE(16, 16);
  header.writeUInt16LE(1, 20);
  header.writeUInt16LE(channels, 22);
  header.writeUInt32LE(sampleRate, 24);
  header.writeUInt32LE((sampleRate * channels * bitsPerSample) / 8, 28);
  header.writeUInt16LE((channels * bitsPerSample) / 8, 32);
  header.writeUInt16LE(bitsPerSample, 34);
  header.write("data", 36);
  header.writeUInt32LE(pcmBuffer.length, 40);
  return Buffer.concat([header, pcmBuffer]);
}

async function main() {
  await mkdir(OUT_DIR, { recursive: true });
  const apiKey = await loadApiKey();
  const linesMap = parseNarratorLines(await readFile(SCRIPT_TXT, "utf8"));

  await writeFile(
    path.join(OUT_DIR, "bolum9_narrator_lines.json"),
    JSON.stringify({ model: MODEL, voice: VOICE_NAME, cue_prefix: DOC_CUE_PREFIX, blocks: BLOCKS, lines: linesMap }, null, 2),
    "utf8"
  );

  for (let i = 0; i < BLOCKS.length; i++) {
    const block = BLOCKS[i];
    const outPath = path.join(OUT_DIR, `${block.name}.wav`);
    try {
      const { stat } = await import("node:fs/promises");
      const st = await stat(outPath);
      if (st.size > 10000) {
        console.log(`SKIP ${block.name}.wav (exists, ${st.size} bytes)`);
        continue;
      }
    } catch {}
    const paragraphs = block.scenes.map((sid) => {
      const txt = linesMap[String(sid)];
      if (!txt) throw new Error(`Missing narrator line for S${sid}`);
      return txt;
    });
    const promptText = `${DOC_CUE_PREFIX}"${paragraphs.join("\n\n")}"`;
    const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent`, {
      method: "POST",
      headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
      body: JSON.stringify({
        contents: [{ parts: [{ text: promptText }] }],
        generationConfig: {
          responseModalities: ["AUDIO"],
          speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: VOICE_NAME } } },
        },
      }),
    });
    if (!res.ok) throw new Error(`${block.name} HTTP ${res.status}: ${(await res.text()).slice(0, 300)}`);
    const data = await res.json();
    const b64 = data?.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data;
    if (!b64) throw new Error(`${block.name} returned empty audio`);
    const cleaned = stripTrailingGlitchBurst(Buffer.from(b64, "base64"), 24000, 1);
    await writeFile(outPath, wrapPcmAsWav(cleaned.buf, 24000, 1, 16));
    console.log(`OK ${block.name}.wav scenes=${block.scenes.join(",")} bytes=${cleaned.buf.length} glitch_stripped=${cleaned.stripped}`);
    if (i < BLOCKS.length - 1) await sleep(DELAY_MS);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
