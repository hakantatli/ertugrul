import { execFile } from "node:child_process";
import { access, mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const MODEL_ID = "eleven_multilingual_v2";
const BASE_DIR = "/Users/hakantatli/Video/bolum3";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";

function parseArgs(argv) {
  let lang = "tr";
  let force = false;
  let fromScene = 1;
  let toScene = 40;

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--lang" && argv[i + 1]) {
      lang = argv[i + 1].toLowerCase();
      i += 1;
    } else if (arg === "--force") {
      force = true;
    } else if (arg === "--from" && argv[i + 1]) {
      fromScene = Number.parseInt(argv[i + 1], 10);
      i += 1;
    } else if (arg === "--to" && argv[i + 1]) {
      toScene = Number.parseInt(argv[i + 1], 10);
      i += 1;
    }
  }

  if (lang !== "tr" && lang !== "en") {
    throw new Error(`Unsupported --lang '${lang}'. Expected 'tr' or 'en'.`);
  }
  return { lang, force, fromScene, toScene };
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

async function synthesizeScene({ apiKey, voiceId, text, outPath, force }) {
  if (!force && (await fileExists(outPath))) {
    console.log(`Skipped (exists): ${outPath}`);
    return;
  }

  const body = JSON.stringify({
    text,
    model_id: MODEL_ID,
    voice_settings: {
      stability: 0.60,
      similarity_boost: 0.80,
      style: 0.15,
      use_speaker_boost: true,
    },
  });

  const pcmUrl = `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}?output_format=pcm_24000`;
  const resp = await fetch(pcmUrl, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "xi-api-key": apiKey,
    },
    body,
  });

  if (resp.ok) {
    const pcmBuf = Buffer.from(await resp.arrayBuffer());
    await writeFile(outPath, wrapPcmAsWav(pcmBuf, 24000, 1, 16));
    console.log(`Saved: ${outPath}`);
    return;
  }

  const errText = await resp.text();
  if (resp.status === 400 || resp.status === 402 || resp.status === 403 || errText.includes("output_format")) {
    const mp3Resp = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "xi-api-key": apiKey,
        Accept: "audio/mpeg",
      },
      body,
    });
    if (!mp3Resp.ok) {
      throw new Error(`ElevenLabs narrator TTS failed (${mp3Resp.status}): ${await mp3Resp.text()}`);
    }
    const tmpMp3 = `${outPath}.tmp.mp3`;
    await writeFile(tmpMp3, Buffer.from(await mp3Resp.arrayBuffer()));
    await execFileAsync(FFMPEG_BIN, ["-y", "-i", tmpMp3, "-ac", "1", "-ar", "24000", "-sample_fmt", "s16", outPath]);
    await execFileAsync("/bin/rm", ["-f", tmpMp3]);
    console.log(`Saved: ${outPath}`);
    return;
  }

  throw new Error(`ElevenLabs narrator TTS failed (${resp.status}): ${errText}`);
}

async function main() {
  const { lang, force, fromScene, toScene } = parseArgs(process.argv.slice(2));
  const apiKey = process.env.ELEVENLABS_API_KEY;
  const voiceId = process.env.ELEVENLABS_NARRATOR_VOICE_ID || "mF7tIc9VLrznhGooGjaT";
  if (!apiKey) {
    throw new Error("Missing ELEVENLABS_API_KEY in environment (.env.local).");
  }

  const scriptFile = lang === "tr" ? "seslendirme-bolum3-TR.txt" : "seslendirme-bolum3-EN.txt";
  const outDir = path.join(BASE_DIR, lang === "tr" ? "audio_tr" : "audio_en");
  const raw = await readFile(path.join(BASE_DIR, scriptFile), "utf8");
  const lines = raw
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter(Boolean);

  if (lines.length !== 40) {
    throw new Error(`Expected 40 narration lines in ${scriptFile}, got ${lines.length}.`);
  }

  await mkdir(outDir, { recursive: true });
  for (let sceneNum = fromScene; sceneNum <= toScene; sceneNum += 1) {
    const outPath = path.join(outDir, `narr_s${String(sceneNum).padStart(2, "0")}.wav`);
    await synthesizeScene({
      apiKey,
      voiceId,
      text: lines[sceneNum - 1],
      outPath,
      force,
    });
  }
}

await main();
