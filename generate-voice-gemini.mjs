import { access, mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

const DEFAULT_MODEL = "gemini-3.8-flash-tts";
const DEFAULT_VOICE = "Orus";
const DEFAULT_STYLE = "";
const DEFAULT_DELAY_MS = 21000;
const MAX_RETRIES = 6;

const SCRIPT_FILES = {
  en: "seslendirme-youtube-8.5dk-EN.txt",
  tr: "seslendirme-youtube-8.5dk.txt",
};

function parseArgs(argv) {
  const options = {
    lang: "en",
    scene: 1,
    all: false,
    force: false,
    from: null,
    to: null,
    blocks: 0,
    voice: DEFAULT_VOICE,
    model: DEFAULT_MODEL,
    style: DEFAULT_STYLE,
    delayMs: DEFAULT_DELAY_MS,
  };

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    const next = argv[i + 1];
    if (arg === "--all") {
      options.all = true;
    } else if (arg === "--force") {
      options.force = true;
    } else if (arg === "--lang" && next) {
      options.lang = next.toLowerCase();
      i += 1;
    } else if (arg === "--scene" && next) {
      options.scene = Number.parseInt(next, 10);
      i += 1;
    } else if (arg === "--from" && next) {
      options.from = Number.parseInt(next, 10);
      i += 1;
    } else if (arg === "--to" && next) {
      options.to = Number.parseInt(next, 10);
      i += 1;
    } else if (arg === "--blocks" && next) {
      options.blocks = Number.parseInt(next, 10);
      i += 1;
    } else if (arg === "--voice" && next) {
      options.voice = next;
      i += 1;
    } else if (arg === "--model" && next) {
      options.model = next;
      i += 1;
    } else if (arg === "--style" && next) {
      options.style = next;
      i += 1;
    } else if (arg === "--delay" && next) {
      options.delayMs = Number.parseInt(next, 10);
      i += 1;
    }
  }

  return options;
}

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

async function loadScenes(lang) {
  const fileName = SCRIPT_FILES[lang];
  if (!fileName) {
    throw new Error(`Unsupported language "${lang}". Use "en" or "tr".`);
  }

  const raw = await readFile(path.resolve(process.cwd(), fileName), "utf8");
  return raw
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter(Boolean);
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
    // Fall back to exponential backoff when response is not JSON.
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
      throw new Error(`Gemini TTS API error (${response.status}): ${errorBody}`);
    }

    const backoffMs = parseRetryDelayMs(errorBody, attempt);
    console.warn(`Retry ${attempt}/${MAX_RETRIES} after HTTP ${response.status} (${Math.round(backoffMs / 1000)}s)...`);
    await sleep(backoffMs);
  }
}

async function generateChunk({ apiKey, lang, outName, text, voice, model, style, force }) {
  const outDir = path.resolve(process.cwd(), "audio", lang);
  await mkdir(outDir, { recursive: true });
  const voiceSlug = voice.toLowerCase().replace(/[^a-z0-9-_]/g, "");
  const outPath = path.join(outDir, `${outName}-gemini-${voiceSlug}.wav`);

  if (!force && (await fileExists(outPath))) {
    console.log(`Skipped (exists): ${outPath}`);
    return { outPath, skipped: true };
  }

  const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
  const textPayload = style ? `${style}: "${text}"` : text;

  const payload = {
    contents: [{ parts: [{ text: textPayload }] }],
    generationConfig: {
      responseModalities: ["AUDIO"],
      speechConfig: {
        voiceConfig: {
          prebuiltVoiceConfig: {
            voiceName: voice,
          },
        },
      },
    },
  };

  const data = await fetchTtsWithRetry({ url, apiKey, payload });
  const audioPart = data.candidates?.[0]?.content?.parts?.find((part) => part.inlineData);
  if (!audioPart?.inlineData?.data) {
    throw new Error(`No audio data returned for ${outName}.`);
  }

  const mimeType = audioPart.inlineData.mimeType || "audio/L16;codec=pcm;rate=24000";
  const rawAudio = Buffer.from(audioPart.inlineData.data, "base64");
  const isWav = mimeType.toLowerCase().includes("wav");
  const outputBuffer = isWav ? rawAudio : wrapPcmAsWav(rawAudio, parseSampleRate(mimeType));

  await writeFile(outPath, outputBuffer);
  console.log(`Saved [${outName}]: ${outPath}`);
  return { outPath, skipped: false };
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const apiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;
  if (!apiKey) {
    throw new Error("Missing GEMINI_API_KEY in environment (.env.local).");
  }

  const scenes = await loadScenes(options.lang);

  if (options.blocks > 0) {
    const start = options.from ?? 1;
    const end = options.to ?? scenes.length;
    const count = end - start + 1;
    if (start < 1 || end > scenes.length || count < 1) {
      throw new Error(`Invalid scene range ${start}-${end} (total: ${scenes.length}).`);
    }

    const baseSize = Math.floor(count / options.blocks);
    const remainder = count % options.blocks;
    let cursor = start;

    for (let b = 0; b < options.blocks; b += 1) {
      const size = baseSize + (b < remainder ? 1 : 0);
      if (size === 0) continue;
      const bStart = cursor;
      const bEnd = cursor + size - 1;
      cursor = bEnd + 1;

      const text = scenes.slice(bStart - 1, bEnd).join("\n\n");
      const outName = `block-${String(bStart).padStart(2, "0")}-${String(bEnd).padStart(2, "0")}`;
      const result = await generateChunk({
        apiKey,
        lang: options.lang,
        outName,
        text,
        voice: options.voice,
        model: options.model,
        style: options.style,
        force: options.force,
      });

      if (!result.skipped && b < options.blocks - 1 && options.delayMs > 0) {
        await sleep(options.delayMs);
      }
    }

    console.log(`Done: ${options.blocks} blocks generated for scenes ${start}-${end} (${options.lang}, ${options.voice}).`);
    return;
  }

  if (!options.all) {
    if (!Number.isInteger(options.scene) || options.scene < 1 || options.scene > scenes.length) {
      throw new Error(`Scene must be between 1 and ${scenes.length}.`);
    }
    await generateChunk({
      apiKey,
      lang: options.lang,
      outName: `scene-${String(options.scene).padStart(2, "0")}`,
      text: scenes[options.scene - 1],
      voice: options.voice,
      model: options.model,
      style: options.style,
      force: true,
    });
    return;
  }

  for (let i = 0; i < scenes.length; i += 1) {
    const result = await generateChunk({
      apiKey,
      lang: options.lang,
      outName: `scene-${String(i + 1).padStart(2, "0")}`,
      text: scenes[i],
      voice: options.voice,
      model: options.model,
      style: options.style,
      force: options.force,
    });
    if (!result.skipped && i < scenes.length - 1 && options.delayMs > 0) {
      await sleep(options.delayMs);
    }
  }

  console.log(`Done: ${scenes.length} scenes processed for "${options.lang}" (${options.voice}).`);
}

await main();
