import { access, mkdir, writeFile } from "node:fs/promises";
import path from "node:path";

const MODEL = "gemini-3.8-flash-tts";
const DELAY_MS = 6000;
const MAX_RETRIES = 8;
const OUT_DIR = "/Users/hakantatli/Video/bolum3/refs/voices";

const CHARACTER_VOICES = [
  {
    key: "ertugrul",
    speaker: "Ertuğrul",
    voice: "Schedar",
    text: "Obamızın selameti ve Türk töresi uğruna canımızı ortaya koymaktan bir an bile geri durmayız.",
  },
  {
    key: "suleyman_sah",
    speaker: "Süleyman Şah",
    voice: "Charon",
    text: "Kayı obası zorbalığa boyun eğmez evlat; biz kapımıza sığınan mazlumu asla düşmana vermeyiz.",
  },
  {
    key: "kara_toygar",
    speaker: "Kara Toygar",
    voice: "Algenib",
    text: "Sözümü dinlemeyen herkes bu soğuk taş zindanlarda kılıç altında can verecektir.",
  },
  {
    key: "emir_el_aziz",
    speaker: "Emir El Aziz",
    voice: "Achird",
    text: "Halep sarayının kapıları yalnızca sözünün eri olan cesur beylere açılır.",
  },
  {
    key: "gundogdu_bey",
    speaker: "Gündoğdu",
    voice: "Puck",
    text: "Bizi zincire vursan da Kayı beyinin başı düşman karşısında asla öne eğilmez.",
  },
  {
    key: "deli_demir",
    speaker: "Deli Demir",
    voice: "Umbriel",
    text: "Korkmayın yiğitler, çelik ocakta dövüldükçe sertleşir; toprağı yurt yapan mezardır!",
  },
  {
    key: "kurdoglu",
    speaker: "Kurdoğlu",
    voice: "Alnilam",
    text: "Obayı kurtarmak için aklımızı kullanmalıyız; her işin gizli bir hesabı vardır.",
  },
  {
    key: "afsin_bey",
    speaker: "Afşin Bey",
    voice: "Fenrir",
    text: "Devletin bekası her şeyden üstündür; gölgede kalıp hainlerin izini sessizce süreriz.",
  },
  {
    key: "sehzade_numan",
    speaker: "Şehzade Numan",
    voice: "Enceladus",
    text: "Yıllardır yollardayız beyim; fakat ailemin onurunu korumaktan asla vazgeçmedim.",
  },
  {
    key: "halime_hatun",
    speaker: "Halime",
    voice: "Aoede",
    text: "Korkma kardeşim, karanlık geceler elbette geçecek ve yeniden güneşe kavuşacağız.",
  },
  {
    key: "selcan_hatun",
    speaker: "Selcan",
    voice: "Kore",
    text: "Eğer sevdiğimin kılına zarar gelirse, buna sebep olanlardan hesabını tek tek sorarım!",
  },
  {
    key: "rachelle",
    speaker: "Rachelle",
    voice: "Despina",
    text: "Bu soğuk gecede bütün obaya karanlığın ve ölümün selamını getirdim.",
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

async function synthesizeVoice({ apiKey, item, force }) {
  const outPath = path.join(OUT_DIR, `voice_${item.key}.wav`);
  if (!force && (await fileExists(outPath))) {
    console.log(`Skipped (exists): ${outPath}`);
    return { outPath, skipped: true };
  }

  const url = `https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent`;
  const payload = {
    contents: [{ parts: [{ text: item.text }] }],
    generationConfig: {
      responseModalities: ["AUDIO"],
      speechConfig: {
        voiceConfig: {
          prebuiltVoiceConfig: { voiceName: item.voice },
        },
      },
    },
  };

  const data = await fetchTtsWithRetry({ url, apiKey, payload });
  const audioPart = data.candidates?.[0]?.content?.parts?.find((part) => part.inlineData);
  if (!audioPart?.inlineData?.data) {
    throw new Error(`No audio data returned for ${item.key}.`);
  }

  const mimeType = audioPart.inlineData.mimeType || "audio/L16;codec=pcm;rate=24000";
  const rawAudio = Buffer.from(audioPart.inlineData.data, "base64");
  const outputBuffer = mimeType.toLowerCase().includes("wav")
    ? rawAudio
    : wrapPcmAsWav(rawAudio, parseSampleRate(mimeType));

  await writeFile(outPath, outputBuffer);
  console.log(`Saved [${item.speaker} | ${item.voice}]: ${outPath} (${(outputBuffer.length / 1024).toFixed(1)} KB)`);
  return { outPath, skipped: false };
}

async function main() {
  const force = process.argv.includes("--force");
  const apiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;
  if (!apiKey) {
    throw new Error("Missing GEMINI_API_KEY in environment (.env.local).");
  }

  await mkdir(OUT_DIR, { recursive: true });

  const manifest = { speakers: {} };
  for (let i = 0; i < CHARACTER_VOICES.length; i += 1) {
    const item = CHARACTER_VOICES[i];
    const res = await synthesizeVoice({ apiKey, item, force });
    manifest.speakers[item.speaker] = {
      key: item.key,
      voice: item.voice,
      wav: res.outPath,
    };
    if (!res.skipped && i < CHARACTER_VOICES.length - 1) {
      await sleep(DELAY_MS);
    }
  }

  const manifestPath = path.join(OUT_DIR, "voices_manifest.json");
  await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + "\n", "utf8");
  console.log(`Saved voices manifest: ${manifestPath}`);
}

await main();
