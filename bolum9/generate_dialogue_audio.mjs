import { execFile } from "node:child_process";
import { mkdir, readFile, rm, stat, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const ROOT_DIR = "/Users/hakantatli/Video";
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");
const SCENES_JSON = path.join(ROOT_DIR, "bolum9", "bolum9_scenes.json");
const OUT_DIR = path.join(ROOT_DIR, "bolum9", "refs", "voices", "dialogue");
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";
const MODELS = process.env.TTS_MODEL
  ? [process.env.TTS_MODEL]
  : ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"];

function slugifyKey(name) {
  return name
    .replace(/ğ/g, "g").replace(/Ğ/g, "g")
    .replace(/ü/g, "u").replace(/Ü/g, "u")
    .replace(/ş/g, "s").replace(/Ş/g, "s")
    .replace(/ı/g, "i").replace(/İ/g, "i")
    .replace(/ö/g, "o").replace(/Ö/g, "o")
    .replace(/ç/g, "c").replace(/Ç/g, "c")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "_")
    .replace(/^_+|_+$/g, "");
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

async function readApiKey() {
  if (process.env.GEMINI_API_KEY) return process.env.GEMINI_API_KEY.trim();
  const raw = await readFile(ENV_LOCAL_PATH, "utf8");
  const match = raw.match(/^GEMINI_API_KEY=(.+)$/m);
  if (!match) throw new Error("GEMINI_API_KEY not found in .env.local");
  return match[1].trim().replace(/^["']|["']$/g, "");
}

async function synthesizePureTurkish(apiKey, text, voiceName) {
  let lastErr;
  for (const model of MODELS) {
    for (let attempt = 1; attempt <= 2; attempt++) {
      const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
      const res = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-goog-api-key": apiKey,
        },
        body: JSON.stringify({
          contents: [{ parts: [{ text }] }],
          generationConfig: {
            responseModalities: ["AUDIO"],
            speechConfig: {
              voiceConfig: {
                prebuiltVoiceConfig: { voiceName },
              },
            },
          },
        }),
      });
      if (res.status === 429) {
        lastErr = new Error(`${model} returned 429`);
        break;
      }
      if (!res.ok) {
        const body = await res.text();
        lastErr = new Error(`${model} HTTP ${res.status}: ${body.slice(0, 200)}`);
        if (res.status >= 500 && attempt === 1) continue;
        break;
      }
      const data = await res.json();
      const b64 = data?.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data;
      if (!b64) {
        lastErr = new Error(`${model} returned empty audio`);
        continue;
      }
      return { pcm: Buffer.from(b64, "base64"), model };
    }
  }
  throw lastErr || new Error("All TTS models failed");
}

async function main() {
  const onlyArg = process.argv.slice(2).find((a) => a.startsWith("--scenes="));
  const onlyScenes = onlyArg
    ? new Set(onlyArg.slice("--scenes=".length).split(",").map((n) => Number(n.trim())))
    : null;
  const force = process.argv.includes("--force");

  await mkdir(OUT_DIR, { recursive: true });
  const manifest = JSON.parse(await readFile(SCENES_JSON, "utf8"));
  const lines = manifest.scenes
    .filter((s) => s.audio_mode === "fully_copy" && s.dialogue)
    .map((s) => ({
      scene: s.id,
      key: `s${String(s.id).padStart(2, "0")}_${slugifyKey(s.speaker)}_line_clean`,
      voiceName: s.voice,
      text: s.dialogue,
    }))
    .filter((l) => !onlyScenes || onlyScenes.has(l.scene));

  const apiKey = await readApiKey();
  console.log(`Generating ${lines.length} pure Turkish dialogue WAVs into ${OUT_DIR}`);

  for (const item of lines) {
    const outPath = path.join(OUT_DIR, `${item.key}.wav`);
    if (!force) {
      try {
        const st = await stat(outPath);
        if (st.size > 10000) {
          console.log(`SKIP S${String(item.scene).padStart(2, "0")} ${item.key}.wav (exists)`);
          continue;
        }
      } catch {}
    }

    const { pcm, model } = await synthesizePureTurkish(apiKey, item.text, item.voiceName);
    const cleaned = stripTrailingGlitchBurst(pcm, 24000, 1);
    const rawTmp = path.join(OUT_DIR, `_${item.key}_raw.wav`);
    await writeFile(rawTmp, wrapPcmAsWav(cleaned.buf, 24000, 1, 16));

    // 32 kHz stereo pcm_s16le, -1.5 dBTP, 0.6s lead / 1.0s tail silence.
    const af = "adelay=600|600,apad=pad_dur=1.0,alimiter=limit=-1.5dB:level=false";
    await execFileAsync(FFMPEG_BIN, [
      "-y",
      "-i", rawTmp,
      "-af", af,
      "-ar", "32000",
      "-ac", "2",
      "-c:a", "pcm_s16le",
      outPath,
    ]);
    await rm(rawTmp, { force: true });
    console.log(
      `OK S${String(item.scene).padStart(2, "0")} ${item.key}.wav model=${model} voice=${item.voiceName} glitch_stripped=${cleaned.stripped}`
    );
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
