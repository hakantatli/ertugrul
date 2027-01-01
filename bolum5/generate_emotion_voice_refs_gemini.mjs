import { execFile } from "node:child_process";
import { access, copyFile, mkdir, readdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const B4_VOICES_DIR = "/Users/hakantatli/Video/bolum4/refs/voices";
const OUT_DIR = "/Users/hakantatli/Video/bolum5/refs/voices";
const ENV_LOCAL_PATH = "/Users/hakantatli/Video/.env.local";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";
const MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"];
const DELAY_MS = 3500;
const MAX_RETRIES_PER_MODEL = 2;

const EMOTION_REFS = [
  {
    key: "atabey_sahabettin_grave",
    voiceName: "Algieba",
    text: "Sultanım... ister ki sarayların cehenneminden bir an evvel kurtulsun.\nUlaklar gün be gün yeni ölüm haberleri getirmekte efendim.\nKendi sarayımızda dahi kim kime hizmet eder bilemez olduk.",
  },
  {
    key: "akcakoca_grave",
    voiceName: "Alnilam",
    text: "Vaziyet vahimdir beyim... hastalıklı hayvanları tek tek kırmızı mürekkeple işaretledim.\nBu hastalık senin bildiğin marazlardan değildir; adı vebadır!\nŞayet hepsini gizlice yakmazsak bütün oba mahvolur beyim!",
  },
  {
    key: "claudius_anguished",
    voiceName: "Sadachbia",
    text: "Defol git buradan! Şeyhime ihanet edeceğime dair hâlâ umudun var mı?!\nElenora'm burada mı?! Kızım... yıllardır hep aklımdaydınız.\nYavrum! Elenora'm! Medet ya Rab, medet!",
  },
  {
    key: "elenora_tearful",
    voiceName: "Zephyr",
    text: "Baba! Yıllarca senin öldürüldüğünü zannediyordum!\nSize kavuşma umudum beni hayatta tuttu baba... Annemi geçen yıl vebadan kaybettik.\nAmcamla konuşup seni buradan hemen çıkartacağım!",
  },
  {
    key: "bamsi_jovial",
    voiceName: "Puck",
    text: "Ulan hisli teke! Ertuğrul Beyimizin bu aşk işlerine tenezzül edeceği kırk yıl düşünsem aklıma gelmezdi!\nErtuğrul Beyimiz şimdi bu kızı sevmiyor mu? E babasından istesin o zaman!\nEn olmadı, gider kaçırırız artık Halime Sultan'ı!",
  },
  {
    key: "dogan_fierce",
    voiceName: "Algenib",
    text: "Densiz herifler! Bu ne terbiyesizliktir?!\nErtuğrul Beyimize ok atmak da nedir?!\nSenin dilin fazla uzamış! Varın obaya geri dönün, kılıcıma kanınızı bulaştırmayın!",
  },
  {
    key: "gokce_sorrowful",
    voiceName: "Leda",
    text: "Dua edelim onlar iyi olsunlar ana... gerçek elbet ortaya çıkar.\nAma Ertuğrul'la benim aramdaki mesafe yollar değil.\nO yoldan dönüp şuracığa otursa, ben yine aşılmaz dağların ardındaki bir güneşe bakar gibi ona uzaktan bakacağım.",
  },
  {
    key: "turgut_alp_warm",
    voiceName: "Fenrir",
    text: "Söyle aslan parçası... Bizler kan kardeşleriz.\nDünya o kadar da büyük değil be Yiğit'im.\nDağ dağa kavuşmaz, insan elbet insana kavuşur... sen hiç merak etme.",
  },
  {
    key: "ertugrul_pleading",
    voiceName: "Schedar",
    text: "Halime... ben seni ilk gördüğüm günden beri yüreğim aşk ateşiyle yanar.\nGitme! Benimle kal... Gönlümün sultanı, çocuklarımın anası, ömrümün candaşı ol!\nBunu dilin söyler... ya yüreğin? Yüreğin ne der Halime?!",
  },
  {
    key: "halime_sorrowful",
    voiceName: "Aoede",
    text: "Deme Ertuğrul, sus! Cesur, güzel yürekli bir yiğitsin sen.\nAma benim kaderim çok önceden yazılmıştır; babamı ve kardeşimi meçhule bırakıp sevda peşinden gidemem.\nDoğduğum sarayın bile sultanı olamamışken, senin yüreğinin sultanı olamam.",
  },
  {
    key: "gundogdu_firm",
    voiceName: "Iapetus",
    text: "Berat da şehzadeler de sana emanet kardeşim.\nİkimiz de bildiğimiz işi yapalım Ertuğrul.\nGözün arkada kalmasın, yolun açık olsun.",
  },
  {
    key: "hayme_ana_warm",
    voiceName: "Gacrux",
    text: "Babanı yarın sabah Halep'e götürelim oğul.\nDerdine orada şifa buluruz, hiç merak etme.\nAllah bizimledir; bu zor günleri elbet birlikte aşacağız.",
  },
  {
    key: "selcan_distressed",
    voiceName: "Kore",
    text: "Ah! Dayanamıyorum ana... sancım tuttu!\nGündoğdu, bir şey oluyor! Koş, Hayme Ana'yı çağır, ebe hatunu tez getir!",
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
    throw new Error(`Missing GEMINI_API_KEY or GOOGLE_API_KEY in environment or ${ENV_LOCAL_PATH}.`);
  }
  return geminiKey;
}

function parseArgs(argv) {
  let force = false;
  let only = null;
  for (let i = 0; i < argv.length; i += 1) {
    if (argv[i] === "--force") {
      force = true;
    } else if (argv[i] === "--only" && argv[i + 1]) {
      only = new Set(argv[++i].split(",").map((s) => s.trim()).filter(Boolean));
    }
  }
  return { force, only };
}

function parseRetryDelayMs(errText, attempt) {
  try {
    const parsed = JSON.parse(errText);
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

function isDailyQuotaError(errText) {
  return /PerDay|daily/i.test(errText || "");
}

async function synthGeminiEmotionRef({ apiKey, item, force }) {
  const outPath = path.join(OUT_DIR, `voice_${item.key}.wav`);
  if (!force && (await fileExists(outPath))) {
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
          console.warn(`Gemini [${model}] returned empty audio for ${item.key}`);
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
      console.warn(`Gemini [${model}] HTTP ${resp.status} (attempt ${attempt}/${MAX_RETRIES_PER_MODEL}) for ${item.key}: ${errText.slice(0, 220)}`);
      if (resp.status === 429) {
        if (isDailyQuotaError(errText) || attempt >= MAX_RETRIES_PER_MODEL) {
          break;
        }
        const waitMs = parseRetryDelayMs(errText, attempt);
        console.log(`Waiting ${Math.round(waitMs / 1000)}s before retrying ${model} for ${item.key}...`);
        await sleep(waitMs);
        continue;
      }
      if (resp.status >= 500 && attempt < MAX_RETRIES_PER_MODEL) {
        await sleep(5000 * attempt);
        continue;
      }
      break;
    }
  }

  throw new Error(`Failed all Gemini TTS models for ${item.key}`);
}

async function copyBolum4Voices() {
  const entries = await readdir(B4_VOICES_DIR);
  let copied = 0;
  for (const name of entries) {
    if (!name.endsWith(".wav")) continue;
    const dst = path.join(OUT_DIR, name);
    if (!(await fileExists(dst))) {
      await copyFile(path.join(B4_VOICES_DIR, name), dst);
      copied += 1;
    }
  }
  console.log(`Copied ${copied} existing WAVs from bolum4/refs/voices.`);
}

async function main() {
  const { force, only } = parseArgs(process.argv.slice(2));
  const apiKey = await loadApiKey();
  await mkdir(OUT_DIR, { recursive: true });
  await copyBolum4Voices();

  const items = only ? EMOTION_REFS.filter((item) => only.has(item.key)) : EMOTION_REFS;
  for (let i = 0; i < items.length; i += 1) {
    const res = await synthGeminiEmotionRef({ apiKey, item: items[i], force });
    if (res.synthesized && i < items.length - 1) {
      await sleep(DELAY_MS);
    }
  }
}

await main();
