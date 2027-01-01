import { execFile } from "node:child_process";
import { mkdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const ENV_LOCAL_PATH = "/Users/hakantatli/Video/.env.local";
const OUT_DIR = "/Users/hakantatli/Video/bolum2/refs/voices/regenerated";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";
const MODELS = [
  "gemini-2.5-flash-preview-tts",
  "gemini-3.8-flash-tts",
  "gemini-3.1-flash-tts-preview",
  "gemini-3.8-flash-lite-tts",
];

const TARGET_LINES = [
  {
    "key": "s01_suleyman_sah_line_clean",
    "voiceName": "Charon",
    "text": "Gündoğdu, göç kervanını hazırla. Halep şehrine Ertuğrul gidecek, sözümüzü o taşıyacak."
  },
  {
    "key": "s02_gundogdu_line_clean",
    "voiceName": "Iapetus",
    "text": "Her yükü yine ona emanet ediyorsun baba. Bu obanın büyük oğlu benim!"
  },
  {
    "key": "s04_suleyman_sah_line_clean",
    "voiceName": "Charon",
    "text": "Yolun açık olsun Ertuğrul. Halep'te Kayı'nın onurunu başın dik taşı."
  },
  {
    "key": "s07_kara_toygar_line_clean",
    "voiceName": "Algenib",
    "text": "Tüccar kılığında peşlerine düş Titus. Obadaki emanetleri bu gece alacağız!"
  },
  {
    "key": "s11_afsin_bey_line_clean",
    "voiceName": "Orus",
    "text": "Beyim, bunlar basit eşkıya değil. Obamızın içine kadar giren bir el var!"
  },
  {
    "key": "s15_titus_line_clean",
    "voiceName": "Rasalgethi",
    "text": "Yol tehlikelidir yiğidim. Halep'e kimin adına gittiğinizi bilseniz iyi olur."
  },
  {
    "key": "s19_dogan_alp_line_clean",
    "voiceName": "Algenib",
    "text": "Ertuğrul, kaçanlar Halep yönüne sürdü. Turgut'u hemen bir hekime yetiştirmeliyiz!"
  },
  {
    "key": "s21_ibni_arabi_line_clean",
    "voiceName": "Zubenelgenubi",
    "text": "Sabret yiğit evlat. Çelik yara açar, ama iman her karanlığı şifaya çevirir."
  },
  {
    "key": "s24_selcan_line_clean",
    "voiceName": "Kore",
    "text": "Gelişinizle obaya bela getirdiniz! Kendi yükünüzü başkalarına yıkmayın."
  },
  {
    "key": "s25_halime_line_clean",
    "voiceName": "Aoede",
    "text": "Biz kimseye yük olmaya gelmedik. Allah şahittir, hesabımızı kendimiz veririz."
  },
  {
    "key": "s26_kurdoglu_line_clean",
    "voiceName": "Umbriel",
    "text": "Babanın devri kapanıyor Gündoğdu. Obayı kurtaracak el artık seninkidir."
  },
  {
    "key": "s29_ertugrul_line_clean",
    "voiceName": "Schedar",
    "text": "Emir El-Aziz, obamıza kışlık yurt isteriz. Kılıcımız adaletin yanındadır."
  },
  {
    "key": "s30_emir_el_aziz_line_clean",
    "voiceName": "Achird",
    "text": "Sözün cesurdur Ertuğrul. Dileğini divanda görüşeceğiz, sarayımda misafirimsin."
  },
  {
    "key": "s36_ibni_arabi_line_clean",
    "voiceName": "Zubenelgenubi",
    "text": "Uyanık ol Ertuğrul. Bu sarayın karanlığı kılıçtan daha keskin tuzaklarla doludur."
  },
  {
    "key": "s38_ustad_petruccio_line_clean",
    "voiceName": "Sadaltager",
    "text": "Kayı'nın gözünü korkutun. Bu topraklarda hiçbir Türkmen rahat uyuyamayacak!"
  },
  {
    "key": "s39_halime_line_clean",
    "voiceName": "Aoede",
    "text": "Gündüz gece yolunu gözlüyorum Gökçe. Acaba Ertuğrul sağ salim dönecek mi?"
  },
  {
    "key": "s40_turgut_alp_line_clean",
    "voiceName": "Fenrir",
    "text": "Omzum iyileşti Ertuğrul. Şimdi obamız için savaşma vaktidir!"
  }
];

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
  // Gemini 3.8 TTS can truncate the last syllable at full level, which clicks. Trim digital
  // silence, fade the tail out over 120 ms, then pad 0.6 s head / 1.0 s tail.
  const filter = [
    "silenceremove=start_periods=1:start_threshold=-60dB:start_silence=0",
    "areverse",
    "silenceremove=start_periods=1:start_threshold=-60dB:start_silence=0",
    "afade=t=in:d=0.12:curve=qsin",
    "areverse",
    "afade=t=in:d=0.01",
    "loudnorm=I=-16:TP=-1.5:LRA=7",
    "adelay=600|600",
    "apad=pad_dur=1.0",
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
  const raw = await readFile(ENV_LOCAL_PATH, "utf8");
  for (const line of raw.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    const eq = trimmed.indexOf("=");
    if (eq === -1) continue;
    const k = trimmed.slice(0, eq).trim();
    const v = trimmed.slice(eq + 1).trim().replace(/^['"]|['"]$/g, "");
    if (k === "GEMINI_API_KEY" && v) return v;
  }
  throw new Error("GEMINI_API_KEY not found in .env.local");
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function synthesize(apiKey, item) {
  let lastErr;
  const models = process.env.BOLUM2_TTS_MODELS?.split(",") ?? MODELS;
  for (const model of models) {
    const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${apiKey}`;
    try {
      const resp = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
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
      if (!resp.ok) {
        const body = await resp.text();
        lastErr = new Error(`${model} HTTP ${resp.status}: ${body.slice(0, 300)}`);
        continue;
      }
      const data = await resp.json();
      const inline = data?.candidates?.[0]?.content?.parts?.[0]?.inlineData;
      if (!inline?.data) {
        lastErr = new Error(`${model} returned no audio data`);
        continue;
      }
      const pcm = Buffer.from(inline.data, "base64");
      const sr = parseSampleRate(inline.mimeType);
      const rawWav = path.join(OUT_DIR, `${item.key}.raw.wav`);
      const finalWav = path.join(OUT_DIR, `${item.key}.wav`);
      await writeFile(rawWav, wrapPcmAsWav(pcm, sr, 1, 16));
      await normalizeToMinimaxWav(rawWav, finalWav);
      console.log(`OK ${item.key} via ${model} (${item.voiceName}) -> ${finalWav}`);
      return finalWav;
    } catch (err) {
      lastErr = err;
    }
  }
  throw lastErr || new Error(`All models failed for ${item.key}`);
}

await mkdir(OUT_DIR, { recursive: true });
const apiKey = await loadApiKey();
const selectedScenes = process.argv.slice(2);
for (const item of TARGET_LINES) {
  if (selectedScenes.length && !selectedScenes.includes(item.key.slice(1, 3))) continue;
  await synthesize(apiKey, item);
  await sleep(3000);
}
