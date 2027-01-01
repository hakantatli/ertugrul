import { execFile } from "node:child_process";
import { mkdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const ROOT_DIR = "/Users/hakantatli/Video";
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");
const OUT_DIR = path.join(ROOT_DIR, "bolum9", "refs", "voices");
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";
const MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"];

const NEW_VOICE_REFS = [
  {
    key: "voice_aykiz_sorrowful",
    speaker: "Aykız",
    voiceName: "Laomedeia",
    text: "Allah'ım sen yiğitlerimizi koru. Sabır ver yüreğimize. Onları sağ salim geri getir.",
  },
  {
    key: "voice_esma_pleading",
    speaker: "Esma",
    voiceName: "Callirrhoe",
    text: "Bana güvenin efendim. Sarayda gördüğüm her şeyi tek tek anlatacağım. Yemin ederim.",
  },
];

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

async function readApiKey() {
  if (process.env.GEMINI_API_KEY) return process.env.GEMINI_API_KEY.trim();
  const raw = await readFile(ENV_LOCAL_PATH, "utf8");
  const m = raw.match(/^GEMINI_API_KEY=(.+)$/m);
  if (!m) throw new Error("GEMINI_API_KEY not found in .env.local");
  return m[1].trim().replace(/^["']|["']$/g, "");
}

async function main() {
  await mkdir(OUT_DIR, { recursive: true });
  const apiKey = await readApiKey();
  for (const ref of NEW_VOICE_REFS) {
    let result = null;
    for (const model of MODELS) {
      const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
        body: JSON.stringify({
          contents: [{ parts: [{ text: ref.text }] }],
          generationConfig: {
            responseModalities: ["AUDIO"],
            speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: ref.voiceName } } },
          },
        }),
      });
      if (res.status === 429) continue;
      if (!res.ok) throw new Error(`${model} HTTP ${res.status}: ${(await res.text()).slice(0, 200)}`);
      const data = await res.json();
      const b64 = data?.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data;
      if (!b64) throw new Error(`${model} returned empty audio`);
      result = { pcm: Buffer.from(b64, "base64"), model };
      break;
    }
    if (!result) throw new Error(`All models exhausted for ${ref.key}`);
    const cleaned = stripTrailingGlitchBurst(result.pcm, 24000, 1);
    const rawTmp = path.join(OUT_DIR, `_${ref.key}_raw.wav`);
    const outPath = path.join(OUT_DIR, `${ref.key}.wav`);
    await writeFile(rawTmp, wrapPcmAsWav(cleaned.buf, 24000, 1, 16));
    await execFileAsync(FFMPEG_BIN, [
      "-y", "-i", rawTmp,
      "-af", "adelay=250|250,apad=pad_dur=0.25,alimiter=limit=-3dB:level=false",
      "-ar", "32000", "-ac", "2", "-c:a", "pcm_s16le", outPath,
    ]);
    await rm(rawTmp, { force: true });
    console.log(`OK ${ref.key}.wav speaker=${ref.speaker} voice=${ref.voiceName} model=${result.model} glitch_stripped=${cleaned.stripped}`);
  }
}

main().catch((e) => { console.error(e); process.exit(1); });
