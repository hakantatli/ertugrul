import { access, mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

const DEFAULT_MODEL = "gemini-3.8-flash-tts";
const NARRATOR_VOICE = "Orus";
const DELAY_MS = 6500;
const MAX_RETRIES = 6;

const DOC_CUE_PREFIX =
  "Speak in a deep, warm, calm, authoritative English historical documentary narrator tone, with measured gravitas, rich baritone resonance, and deliberate cinematic documentary pacing: ";

const ROOT_DIR = "/Users/hakantatli/Video";
const BOLUM7_DIR = path.join(ROOT_DIR, "bolum7");
const OUT_DIR = path.join(BOLUM7_DIR, "audio_en");
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");
const EN_SCRIPT_PATH = path.join(BOLUM7_DIR, "seslendirme-bolum7-EN.txt");

const NARRATOR_SCENES = [0, 2, 3, 4, 5, 7, 8, 11, 12, 14, 17, 20, 21, 23, 27, 28, 30, 31, 34, 36, 40, 41, 43, 44, 46];
const BLOCKS = [
  { name: "block_b7_en_01_doc", scenes: [0, 2, 3, 4, 5, 7] },
  { name: "block_b7_en_02_doc", scenes: [8, 11, 12, 14, 17, 20] },
  { name: "block_b7_en_03_doc", scenes: [21, 23, 27, 28, 30, 31] },
  { name: "block_b7_en_04_doc", scenes: [34, 36, 40, 41, 43, 44, 46] },
];

// Character-matched English voices + emotional delivery cues for documentary voice-over dubbing.
const DIALOGUE_LINES = [
  {
    scene: 6,
    speaker: "ertugrul",
    voice: "Charon",
    cue: "Speak in English with a deep, hushed, shocked and anguished male warrior voice: ",
    text: "Turgut's axe... He and Yigit have fallen into the Templars' hands!",
  },
  {
    scene: 9,
    speaker: "titus",
    voice: "Fenrir",
    cue: "Speak in English with a fierce, menacing, barking gravelly male commander voice: ",
    text: "Tell me where Ertugrul is, Turkmen—or you rot in those chains!",
  },
  {
    scene: 10,
    speaker: "turgut",
    voice: "Algenib",
    cue: "Speak in English with a bruised, defiant, booming courageous male warrior voice: ",
    text: "Take my life, Crusader—but never my faith, and never my secret!",
  },
  {
    scene: 11,
    speaker: "petruccio",
    voice: "Enceladus",
    cue: "Speak in English with a soft, calm, eerie manipulative older male voice: ",
    text: "Do not fear, Yigit. Your brothers forgot you—but we will protect you.",
  },
  {
    scene: 16,
    speaker: "izadora",
    voice: "Aoede",
    cue: "Speak in English with a low, velvety, triumphant whispering female voice: ",
    text: "Atabey's death warrant is ready, Titus. Tonight, the palace is ours.",
  },
  {
    scene: 19,
    speaker: "nasir",
    voice: "Schedar",
    cue: "Speak in English with a cold, sharp, booming commanding male voice: ",
    text: "Your treason is proven, Shahabettin! Throw this traitor in the dungeon—he dies at dawn!",
  },
  {
    scene: 20,
    speaker: "atabey",
    voice: "Rasalgethi",
    cue: "Speak in English with a dignified, calm, defiant elder statesman male voice: ",
    text: "Truth is sharper than any blade, Nasir. This trap will close around your own throat!",
  },
  {
    scene: 22,
    speaker: "kurdoglu",
    voice: "Umbriel",
    cue: "Speak in English with a fierce, arrogant, shouting ambitious male elder voice: ",
    text: "Get out of my way, Demir! The sword and the voice of this tribe are mine now!",
  },
  {
    scene: 24,
    speaker: "selcan",
    voice: "Despina",
    cue: "Speak in English with an urgent, alluring, intense whispering female voice: ",
    text: "Kurdoglu will burn us all, Gundogdu. Get us out of here—now!",
  },
  {
    scene: 25,
    speaker: "hayme",
    voice: "Gacrux",
    cue: "Speak in English with a warm, dignified, resolute matriarchal older female voice: ",
    text: "This tribe will not shatter, Demir. The beys will stand united around the tent.",
  },
  {
    scene: 26,
    speaker: "ertugrul",
    voice: "Charon",
    cue: "Speak in English with a low, intense, resolute commanding male warrior voice: ",
    text: "If Atabey is executed, we lose Aleppo. Tonight, we raid the dungeon!",
  },
  {
    scene: 33,
    speaker: "ertugrul",
    voice: "Charon",
    cue: "Speak in English with an urgent, protective, breathless male warrior voice: ",
    text: "Hold on, Atabey! We will get you out alive—the Emir will know the truth!",
  },
  {
    scene: 35,
    speaker: "atabey",
    voice: "Rasalgethi",
    cue: "Speak in English with a tired yet resolute, dignified elder male voice: ",
    text: "Ibn Arabi saved my life. I will never leave Aleppo to these traitors.",
  },
  {
    scene: 38,
    speaker: "halime",
    voice: "Kore",
    cue: "Speak in English with a tender, trembling, tearful young female voice: ",
    text: "Never scare me like that again, Ertugrul... I cannot breathe without you.",
  },
  {
    scene: 39,
    speaker: "titus",
    voice: "Fenrir",
    cue: "Speak in English with a furious, snarling, enraged male commander voice: ",
    text: "Ertugrul freed Atabey! At dawn, both of your heads will hang from the walls!",
  },
  {
    scene: 45,
    speaker: "titus",
    voice: "Fenrir",
    cue: "Speak in English with a manic, desperate, barking male commander voice: ",
    text: "Drop your sword, Ertugrul! One more step and the prince dies!",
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

async function loadApiKey() {
  if (process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY) {
    return process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;
  }
  const rawEnv = await readFile(ENV_LOCAL_PATH, "utf8");
  for (const line of rawEnv.split(/\r?\n/)) {
    const m = /^\s*(?:export\s+)?(GEMINI_API_KEY|GOOGLE_API_KEY)\s*=\s*(.+?)\s*$/.exec(line);
    if (m) return m[2].replace(/^['"]|['"]$/g, "");
  }
  throw new Error(`Missing GEMINI_API_KEY in environment or ${ENV_LOCAL_PATH}.`);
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
      if (Number.isFinite(seconds) && seconds > 0) return Math.ceil((seconds + 2) * 1000);
    }
  } catch {}
  return 10000 * attempt;
}

async function synthesize({ apiKey, model, voiceName, name, text, force }) {
  const outPath = path.join(OUT_DIR, `${name}.wav`);
  if (!force && (await fileExists(outPath))) {
    console.log(`Skipped (exists): ${outPath}`);
    return false;
  }
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
  const payload = {
    contents: [{ parts: [{ text }] }],
    generationConfig: {
      responseModalities: ["AUDIO"],
      speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName } } },
    },
  };
  for (let attempt = 1; attempt <= MAX_RETRIES; attempt += 1) {
    const response = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
      body: JSON.stringify(payload),
    });
    if (response.ok) {
      const data = await response.json();
      const audioPart = data.candidates?.[0]?.content?.parts?.find((p) => p.inlineData);
      if (!audioPart?.inlineData?.data) throw new Error(`No audio data for ${name}`);
      const mimeType = audioPart.inlineData.mimeType || "audio/L16;codec=pcm;rate=24000";
      const raw = Buffer.from(audioPart.inlineData.data, "base64");
      const wav = mimeType.toLowerCase().includes("wav") ? raw : wrapPcmAsWav(raw, parseSampleRate(mimeType));
      await writeFile(outPath, wav);
      console.log(`Saved [${name} | ${model}/${voiceName}]: ${(wav.length / 1024).toFixed(1)} KB`);
      return true;
    }
    const errBody = await response.text();
    const isDaily = errBody.includes("PerDay") || errBody.includes("daily");
    if ((response.status === 429 && !isDaily) || response.status >= 500) {
      if (attempt < MAX_RETRIES) {
        const waitMs = parseRetryDelayMs(errBody, attempt);
        console.warn(`Retry ${attempt}/${MAX_RETRIES} for ${name} after HTTP ${response.status} (${Math.round(waitMs / 1000)}s)...`);
        await sleep(waitMs);
        continue;
      }
    }
    throw new Error(`Gemini TTS error (${response.status}) on ${name}: ${errBody}`);
  }
}

async function main() {
  const argv = process.argv.slice(2);
  const force = argv.includes("--force");
  const narratorOnly = argv.includes("--narrator-only");
  const dialogueOnly = argv.includes("--dialogue-only");
  const modelIdx = argv.indexOf("--model");
  const model = modelIdx >= 0 && argv[modelIdx + 1] ? argv[modelIdx + 1] : DEFAULT_MODEL;

  const apiKey = await loadApiKey();
  await mkdir(OUT_DIR, { recursive: true });

  const rawEn = await readFile(EN_SCRIPT_PATH, "utf8");
  const paragraphs = rawEn
    .split(/\n\s*\n/)
    .map((p) => p.trim())
    .filter(Boolean);
  if (paragraphs.length !== NARRATOR_SCENES.length) {
    throw new Error(`Expected ${NARRATOR_SCENES.length} EN paragraphs, got ${paragraphs.length}`);
  }
  const linesObj = {};
  NARRATOR_SCENES.forEach((s, i) => {
    linesObj[String(s)] = paragraphs[i];
  });
  await writeFile(path.join(OUT_DIR, "bolum7_en_narrator_lines.json"), JSON.stringify(linesObj, null, 2), "utf8");

  if (!dialogueOnly) {
    console.log(`Synthesizing 4 EN Orus narrator blocks (${model})...`);
    for (let i = 0; i < BLOCKS.length; i += 1) {
      const b = BLOCKS[i];
      const text = `${DOC_CUE_PREFIX}"${b.scenes.map((s) => linesObj[String(s)]).join("\n\n")}"`;
      const did = await synthesize({ apiKey, model, voiceName: NARRATOR_VOICE, name: b.name, text, force });
      if (did && i < BLOCKS.length - 1) await sleep(DELAY_MS);
    }
  }

  if (!narratorOnly) {
    console.log(`Synthesizing ${DIALOGUE_LINES.length} EN character dialogue clips (${model})...`);
    for (let i = 0; i < DIALOGUE_LINES.length; i += 1) {
      const d = DIALOGUE_LINES[i];
      const name = `char_en_s${String(d.scene).padStart(2, "0")}_${d.speaker}`;
      const text = `${d.cue}"${d.text}"`;
      const did = await synthesize({ apiKey, model, voiceName: d.voice, name, text, force });
      if (did && i < DIALOGUE_LINES.length - 1) await sleep(DELAY_MS);
    }
  }
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
