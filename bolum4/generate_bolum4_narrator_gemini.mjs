import { access, mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

const DEFAULT_MODEL = "gemini-3.8-flash-tts";
const VOICE_NAME = "Orus";
const DELAY_MS = 7000;
const MAX_RETRIES = 6;

const DOC_CUE_PREFIX =
  "Speak in a deep, warm, calm, authoritative Turkish historical documentary narrator tone, with measured gravitas, rich baritone resonance, and deliberate cinematic documentary pacing: ";

const ROOT_DIR = "/Users/hakantatli/Video";
const BOLUM4_DIR = path.join(ROOT_DIR, "bolum4");
const OUT_DIR = path.join(BOLUM4_DIR, "audio_tr");
const DEFAULT_LINES_PATH = path.join(OUT_DIR, "bolum4_narrator_lines.json");
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");

const BLOCKS = [
  { name: "block_b4_01_doc", scenes: [0, 2, 3, 4, 5, 6, 7, 8, 9, 10] },
  { name: "block_b4_02_doc", scenes: [11, 12, 13, 14, 15, 16, 17, 18, 19, 20] },
  { name: "block_b4_03_doc", scenes: [21, 22, 23, 24, 25, 26, 27, 28, 29, 30] },
  { name: "block_b4_04_doc", scenes: [31, 32, 33, 34, 35, 36, 37, 38, 39, 41] },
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

async function loadApiKey() {
  if (process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY) {
    return process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;
  }
  const rawEnv = await readFile(ENV_LOCAL_PATH, "utf8");
  for (const line of rawEnv.split(/\r?\n/)) {
    const m = /^\s*(?:export\s+)?(GEMINI_API_KEY|GOOGLE_API_KEY)\s*=\s*(.+?)\s*$/.exec(line);
    if (m) {
      return m[2].replace(/^['"]|['"]$/g, "");
    }
  }
  throw new Error(`Missing GEMINI_API_KEY in environment or ${ENV_LOCAL_PATH}.`);
}

function parseArgs(argv) {
  let force = false;
  let model = DEFAULT_MODEL;
  let linesPath = DEFAULT_LINES_PATH;
  let singleMode = false;
  let blockName = null;
  const scenes = [];

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--force") {
      force = true;
    } else if (arg === "--model" && argv[i + 1]) {
      model = argv[++i];
    } else if (arg === "--lines" && argv[i + 1]) {
      linesPath = argv[++i];
    } else if (arg === "--single") {
      singleMode = true;
    } else if (arg === "--block-name" && argv[i + 1]) {
      blockName = argv[++i];
    } else if (arg === "--scenes") {
      while (i + 1 < argv.length && /^\d+$/.test(argv[i + 1])) {
        scenes.push(Number.parseInt(argv[++i], 10));
      }
    }
  }

  return { force, model, linesPath, singleMode, blockName, scenes };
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

function parseRetryDelayMs(errorBody, attempt) {
  try {
    const parsed = JSON.parse(errorBody);
    const retryInfo = parsed?.error?.details?.find((d) => typeof d?.retryDelay === "string");
    if (retryInfo?.retryDelay) {
      const seconds = Number.parseFloat(retryInfo.retryDelay.replace(/s$/i, ""));
      if (Number.isFinite(seconds) && seconds > 0) {
        return Math.ceil((seconds + 2) * 1000);
      }
    }
  } catch {
    // Fall back to linear backoff.
  }
  return 10000 * attempt;
}

async function fetchTtsWithRetry({ url, apiKey, payload }) {
  for (let attempt = 1; attempt <= MAX_RETRIES; attempt += 1) {
    const response = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-goog-api-key": apiKey,
      },
      body: JSON.stringify(payload),
    });

    if (response.ok) {
      return response.json();
    }

    const errorBody = await response.text();
    const isDailyQuota = errorBody.includes("PerDay") || errorBody.includes("daily");
    const isRetryable = (response.status === 429 && !isDailyQuota) || response.status >= 500;
    if (!isRetryable || attempt === MAX_RETRIES) {
      const err = new Error(`Gemini TTS API error (${response.status}): ${errorBody}`);
      err.status = response.status;
      throw err;
    }

    const backoffMs = parseRetryDelayMs(errorBody, attempt);
    console.warn(`Retry ${attempt}/${MAX_RETRIES} after HTTP ${response.status} (${Math.round(backoffMs / 1000)}s)...`);
    await sleep(backoffMs);
  }
}

async function synthesizeText({ apiKey, model, name, text, force }) {
  const outPath = path.join(OUT_DIR, `${name}.wav`);
  if (!force && (await fileExists(outPath))) {
    console.log(`Skipped (exists): ${outPath}`);
    return { outPath, skipped: true };
  }

  const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
  const payload = {
    contents: [{ parts: [{ text }] }],
    generationConfig: {
      responseModalities: ["AUDIO"],
      speechConfig: {
        voiceConfig: {
          prebuiltVoiceConfig: { voiceName: VOICE_NAME },
        },
      },
    },
  };

  const data = await fetchTtsWithRetry({ url, apiKey, payload });
  const audioPart = data.candidates?.[0]?.content?.parts?.find((part) => part.inlineData);
  if (!audioPart?.inlineData?.data) {
    throw new Error(`No audio data returned for ${name}.`);
  }

  const mimeType = audioPart.inlineData.mimeType || "audio/L16;codec=pcm;rate=24000";
  const rawAudio = Buffer.from(audioPart.inlineData.data, "base64");
  const outputBuffer = mimeType.toLowerCase().includes("wav")
    ? rawAudio
    : wrapPcmAsWav(rawAudio, parseSampleRate(mimeType));

  await writeFile(outPath, outputBuffer);
  console.log(`Saved [${name} | ${model}/${VOICE_NAME}]: ${outPath} (${(outputBuffer.length / 1024).toFixed(1)} KB)`);
  return { outPath, skipped: false };
}

async function main() {
  const { force, model, linesPath, singleMode, blockName, scenes } = parseArgs(process.argv.slice(2));
  const apiKey = await loadApiKey();
  const linesObj = JSON.parse(await readFile(linesPath, "utf8"));
  await mkdir(OUT_DIR, { recursive: true });

  if (singleMode) {
    const targetNums =
      scenes.length > 0
        ? scenes
        : Object.keys(linesObj)
            .map((k) => Number.parseInt(k, 10))
            .filter(Number.isFinite)
            .sort((a, b) => a - b);
    console.log(`Synthesizing ${targetNums.length} single Gemini TTS clips (${model}, ${VOICE_NAME})...`);
    for (let i = 0; i < targetNums.length; i += 1) {
      const s = targetNums[i];
      const text = linesObj[String(s)];
      if (!text) throw new Error(`Missing line for scene ${s} in ${linesPath}`);
      const res = await synthesizeText({
        apiKey,
        model,
        name: `narrator_s${String(s).padStart(2, "0")}_doc`,
        text: `${DOC_CUE_PREFIX}"${text}"`,
        force,
      });
      if (!res.skipped && i < targetNums.length - 1) {
        await sleep(DELAY_MS);
      }
    }
    return;
  }

  if (blockName) {
    if (scenes.length === 0) throw new Error("--block-name requires --scenes <s1> <s2> ...");
    const paragraphs = scenes.map((s) => {
      const text = linesObj[String(s)];
      if (!text) throw new Error(`Missing line for scene ${s} in ${linesPath}`);
      return text;
    });
    const docText = `${DOC_CUE_PREFIX}"${paragraphs.join("\n\n")}"`;
    await synthesizeText({ apiKey, model, name: blockName, text: docText, force });
    return;
  }

  console.log(`Synthesizing 4 Episode 4 documentary narrator blocks (${model}, ${VOICE_NAME})...`);
  for (let i = 0; i < BLOCKS.length; i += 1) {
    const block = BLOCKS[i];
    const paragraphs = block.scenes.map((s) => {
      const text = linesObj[String(s)];
      if (!text) throw new Error(`Missing line for scene ${s} in ${linesPath}`);
      return text;
    });
    const docText = `${DOC_CUE_PREFIX}"${paragraphs.join("\n\n")}"`;
    const res = await synthesizeText({ apiKey, model, name: block.name, text: docText, force });
    if (!res.skipped && i < BLOCKS.length - 1) {
      await sleep(DELAY_MS);
    }
  }
  console.log("Done generating Episode 4 narrator blocks.");
}

await main();
