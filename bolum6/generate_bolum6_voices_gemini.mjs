import { execFile } from "node:child_process";
import { access, copyFile, mkdir, readdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const B5_VOICES_DIR = "/Users/hakantatli/Video/bolum5/refs/voices";
const OUT_DIR = "/Users/hakantatli/Video/bolum6/refs/voices";
const ENV_LOCAL_PATH = "/Users/hakantatli/Video/.env.local";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";
const MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"];
const DELAY_MS = 3500;
const MAX_RETRIES_PER_MODEL = 2;

const NEW_EMOTION_REFS = [
  {
    key: "izadora_alluring",
    voiceName: "Despina",
    text: "Sabaha kadar Türkmen beyinin kellesi tepside olacak.\nSarayın bütün gizli kapıları artık bizim elimizde Titus.\nBu gece Halep'te kurulan oyundan kimse sağ çıkamayacak.",
  },
  {
    key: "nasir_scheming",
    voiceName: "Algenib",
    text: "O Türkmen saraya girerse oyunumuz biter İzadora; bu gece ölmesi şart!\nEmir El Aziz şüphelenmeden önce bu işi temizlemeliyiz.\nKapıları tutun, o Türkmen beyini içeri canlı sokmayın!",
  },
];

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

async function normalizeToMinimaxWav(rawWavPath, outPath) {
  const filter = [
    "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB",
    "areverse",
    "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB",
    "areverse",
    "loudnorm=I=-16:TP=-1.5:LRA=7",
    "apad=pad_dur=0.25",
    "areverse",
    "apad=pad_dur=0.25",
    "areverse",
  ].join(",");

  await execFileAsync(FFMPEG_BIN, [
    "-y",
    "-i",
    rawWavPath,
    "-af",
    filter,
    "-ac",
    "2",
    "-ar",
    "32000",
    "-sample_fmt",
    "s16",
    outPath,
  ]);
  await rm(rawWavPath, { force: true });
}

async function loadApiKey() {
  let geminiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY || "";
  try {
    const rawEnv = await readFile(ENV_LOCAL_PATH, "utf8");
    for (const line of rawEnv.split(/\r?\n/)) {
      const m = /^\s*(?:export\s+)?(GEMINI_API_KEY|GOOGLE_API_KEY)\s*=\s*(.+?)\s*$/.exec(line);
      if (!m) continue;
      const val = m[2].replace(/^['"]|['"]$/g, "");
      if (!geminiKey) geminiKey = val;
    }
  } catch {
    // Env file optional if env vars are set.
  }
  if (!geminiKey) {
    throw new Error(`Missing GEMINI_API_KEY in ${ENV_LOCAL_PATH}`);
  }
  return geminiKey;
}

async function synthGeminiEmotionRef({ apiKey, item }) {
  const outPath = path.join(OUT_DIR, `voice_${item.key}.wav`);
  if (await fileExists(outPath)) {
    console.log(`Skipped (exists): ${outPath}`);
    return { outPath, synthesized: false };
  }

  for (const model of MODELS) {
    const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
    for (let attempt = 1; attempt <= MAX_RETRIES_PER_MODEL; attempt += 1) {
      const resp = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-goog-api-key": apiKey,
        },
        body: JSON.stringify({
          contents: [{ parts: [{ text: item.text }] }],
          generationConfig: {
            responseModalities: ["AUDIO"],
            speechConfig: {
              voiceConfig: {
                prebuiltVoiceConfig: { voiceName: item.voiceName },
              },
            },
          },
        }),
      });

      if (resp.ok) {
        const data = await resp.json();
        const audioPart = data.candidates?.[0]?.content?.parts?.find((p) => p.inlineData);
        if (!audioPart?.inlineData?.data) {
          break;
        }
        const mimeType = audioPart.inlineData.mimeType || "audio/L16;codec=pcm;rate=24000";
        const rawBuf = Buffer.from(audioPart.inlineData.data, "base64");
        const rawWavBuf = mimeType.toLowerCase().includes("wav")
          ? rawBuf
          : wrapPcmAsWav(rawBuf, parseSampleRate(mimeType));
        const tmpRaw = `${outPath}.raw.wav`;
        await writeFile(tmpRaw, rawWavBuf);
        await normalizeToMinimaxWav(tmpRaw, outPath);
        console.log(`Saved [${item.key} | ${model}/${item.voiceName}]: ${outPath}`);
        return { outPath, synthesized: true };
      }

      const errText = await resp.text();
      console.warn(`Gemini [${model}] HTTP ${resp.status} for ${item.key}: ${errText.slice(0, 180)}`);
      if (resp.status === 429 && /PerDay|daily/i.test(errText)) break;
      await sleep(5000 * attempt);
    }
  }
  throw new Error(`Failed all Gemini TTS models for ${item.key}`);
}

async function copyBolum5Voices() {
  const entries = await readdir(B5_VOICES_DIR);
  let copied = 0;
  for (const name of entries) {
    if (!name.endsWith(".wav")) continue;
    const dst = path.join(OUT_DIR, name);
    if (!(await fileExists(dst))) {
      await copyFile(path.join(B5_VOICES_DIR, name), dst);
      copied += 1;
    }
  }
  const b5Manifest = JSON.parse(await readFile(path.join(B5_VOICES_DIR, "voices_manifest.json"), "utf8"));
  for (const spk of Object.values(b5Manifest.speakers)) {
    spk.wav = path.join(OUT_DIR, path.basename(spk.wav));
  }
  b5Manifest.speakers["İzadora"] = {
    key: "izadora_alluring",
    voice: "Despina",
    wav: path.join(OUT_DIR, "voice_izadora_alluring.wav"),
  };
  b5Manifest.speakers["Nasır"] = {
    key: "nasir_scheming",
    voice: "Algenib",
    wav: path.join(OUT_DIR, "voice_nasir_scheming.wav"),
  };
  await writeFile(path.join(OUT_DIR, "voices_manifest.json"), JSON.stringify(b5Manifest, null, 2) + "\n", "utf8");
  console.log(`Copied ${copied} WAVs from bolum5 and updated voices_manifest.json (${Object.keys(b5Manifest.speakers).length} speakers).`);
}

async function main() {
  const apiKey = await loadApiKey();
  await mkdir(OUT_DIR, { recursive: true });
  await copyBolum5Voices();

  for (let i = 0; i < NEW_EMOTION_REFS.length; i += 1) {
    const res = await synthGeminiEmotionRef({ apiKey, item: NEW_EMOTION_REFS[i] });
    if (res.synthesized && i < NEW_EMOTION_REFS.length - 1) {
      await sleep(DELAY_MS);
    }
  }
}

await main();
