import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import { createWriteStream } from "node:fs";
import { mkdir, readFile } from "node:fs/promises";
import path from "node:path";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";

const DEFAULT_VOICE_ID = "mF7tIc9VLrznhGooGjaT";
const DEFAULT_MODEL_ID = "eleven_v4";

const SCRIPT_FILES = {
  en: "seslendirme-youtube-8.5dk-EN.txt",
  tr: "seslendirme-youtube-8.5dk.txt",
};

function parseArgs(argv) {
  const options = {
    lang: "en",
    scene: 14,
    voiceId: DEFAULT_VOICE_ID,
    modelId: DEFAULT_MODEL_ID,
    label: "",
  };

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    const next = argv[i + 1];
    if (arg === "--lang" && next) {
      options.lang = next.toLowerCase();
      i += 1;
    } else if (arg === "--scene" && next) {
      options.scene = Number.parseInt(next, 10);
      i += 1;
    } else if (arg === "--voice" && next) {
      options.voiceId = next;
      i += 1;
    } else if (arg === "--model" && next) {
      options.modelId = next;
      i += 1;
    } else if (arg === "--label" && next) {
      options.label = next.toLowerCase().replace(/[^a-z0-9-_]/g, "");
      i += 1;
    }
  }

  return options;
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

async function generateSceneAudio({ lang, scene, voiceId, modelId, label }) {
  const scenes = await loadScenes(lang);
  if (!Number.isInteger(scene) || scene < 1 || scene > scenes.length) {
    throw new Error(`Scene must be between 1 and ${scenes.length}.`);
  }

  const index = scene - 1;
  const text = scenes[index];
  const previousText = index > 0 ? scenes[index - 1] : undefined;
  const nextText = index < scenes.length - 1 ? scenes[index + 1] : undefined;

  const client = new ElevenLabsClient();
  const audio = await client.textToSpeech.convert(voiceId, {
    text,
    modelId,
    outputFormat: "mp3_44100_128",
    previousText,
    nextText,
  });

  const outDir = path.resolve(process.cwd(), "audio", lang);
  await mkdir(outDir, { recursive: true });
  const suffix = label ? `-${label}` : "";
  const outPath = path.join(outDir, `scene-${String(scene).padStart(2, "0")}${suffix}.mp3`);

  await pipeline(Readable.fromWeb(audio), createWriteStream(outPath));
  console.log(`Saved: ${outPath}`);
}

const options = parseArgs(process.argv.slice(2));
await generateSceneAudio(options);
