import { execFile } from "node:child_process";
import { access, mkdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const OUT_DIR = "/Users/hakantatli/Video/bolum4/refs/voices";
const ENV_LOCAL_PATH = "/Users/hakantatli/Video/.env.local";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";
const MODELS = ["gemini-3.1-flash-tts-preview", "gemini-3.8-flash-lite-tts", "gemini-2.5-flash-preview-tts", "gemini-3.8-flash-tts"];
const DELAY_MS = 4000;
const MAX_RETRIES_PER_MODEL = 2;

const EMOTION_REFS = [
  {
    key: "hayme_ana_commanding",
    voiceName: "Gacrux",
    text: "Yeter! Yeter artık!\nNe yaptığınızı sanıyorsunuz siz?!\nTöreyi ezmeye kalkarsanız elbet ezilirsiniz!\nBundan sonra Halime'ye taş atan, bana taş atmış olur!",
  },
  {
    key: "hayme_ana_tearful",
    voiceName: "Gacrux",
    text: "Süleyman'ım... ne olur gözlerini aç...\nAllah'ım... sen onu bize, bu mazlum Kayılara bağışla...\nYalnız bırakma bizi ya Rabbim...",
  },
  {
    key: "turgut_alp_fierce",
    voiceName: "Fenrir",
    text: "Söyle ulan köpek! Kim ateşleyip saldı ortalığa sizi?!\nKonuş! Doğruyu söylemezsen seni burada ezerim!\nHalime bacının çadırına attığın taşların hesabını vereceksin!",
  },
  {
    key: "gundogdu_bitter",
    voiceName: "Iapetus",
    text: "Yetti artık! Yeter!\nBenimle yola çıkan alplerin kanı yerde kaldı!\nBaşımıza bu bela geldiyse, bunun tek sorumlusu Ertuğrul'dur baba!\nO hakir gördüğün kız sultan, Numan da Selçuklu şehzadesi!",
  },
  {
    key: "selcan_urgent",
    voiceName: "Kore",
    text: "Dinle beni Kurdoğlu... artık suç ortağıyız!\nSöyleyeceklerimi duyunca buraya geldiğim için şükredeceksin!\nKendini tüccar diye tanıtan Numan meğerse Selçuklu şehzadesiymiş!",
  },
  {
    key: "emir_commanding",
    voiceName: "Achird",
    text: "Sakın! Kayıları sınırdan geri döndürmeyin Nasır!\nAnladın mı beni?! Emir benim, son söz benimdir!\nBerat geldiğinde Ertuğrul'la bizzat kendim görüşeceğim!",
  },
  {
    key: "suleyman_sah_commanding",
    voiceName: "Charon",
    text: "Durun! Herkes olduğu yerde dursun!\nTöre konuştu mu, bey de susar sultan da!\nGündoğdu'nun kılına zarar verirsen, Sultan Alaaddin ihanetini bilecek!\nBu soysuzun hesabını devlet soracaktır; alın bunu kütüğe bağlayın!",
  },
  {
    key: "suleyman_sah_warm",
    voiceName: "Charon",
    text: "Endişelenme Hayme... sadece biraz yorgunum.\nSeni serbest bıraktı Gündoğdu... durma, hemen obaya dön evlat.\nOba sana emanet oğlum... gözün arkada kalmasın.",
  },
  {
    key: "kurdoglu_commanding",
    voiceName: "Umbriel",
    text: "Artık söz benimdir Hayme Ana! Ya devlet başa, ya kuzgun leşe!\nÖyle bir hain varsa beyim, obanın ortasında kendi ellerimle derisini yüzerim!\nHaydi beyler! Şehzadelerin çadırına baskın için hazır olun!",
  },
  {
    key: "kurdoglu_scheming",
    voiceName: "Umbriel",
    text: "Vekalet bendedir beyler... akıbeti meçhul yollara gitmeye gönlüm razı değildir.\nKara Toygar'ı obadan kaçırmam mümkün değil... güçlüyseniz onu sen kurtarabilirsin.\nGündoğdu... vazgeç bu göçten; bu gece şehzadeleri alıp Sultan'a verelim!",
  },
  {
    key: "ertugrul_fierce",
    voiceName: "Schedar",
    text: "Kara Toygar! Duy beni!\nŞehzadeleri istiyorsan, önce babam Süleyman Şah'ı bize gönder!\nKayı'nın yiğitleri zulme asla boyun eğmez!",
  },
  {
    key: "ertugrul_tender",
    voiceName: "Schedar",
    text: "Korkma Halime... artık güvendesin.\nO artık senin; eğer sen de müsaade edersen adını Sultan koydum.\nRüzgar gibi yürüsün, seninle dağları aşsın...",
  },
  {
    key: "halime_tender",
    voiceName: "Aoede",
    text: "Hayme Ana... ömrüm boyunca yaşamadığım huzuru ben sizin obanızda buldum.\nSağ ol Ertuğrul Bey... Sultan'a ömrüm yettiğince gözüm gibi bakacağım.\nAllah sizden razı olsun...",
  },
  {
    key: "deli_demir_grave",
    voiceName: "Umbriel",
    text: "Yaklaş Ertuğrul... kimse duymasın.\nO baskın gecesi beni çadırların yanından uzaklaştıran Kurdoğlu'ydu!\nGözünü dört aç oğul; yılan bizim kendi otağımızda çöreklenmiş!",
  },
  {
    key: "deli_demir_warm",
    voiceName: "Umbriel",
    text: "Dinle beni evlat... demir ateşte dövülmeden çelik olmaz.\nYüreğini sevdiğine açmazsan, koca bir çınar bile olsan devrilirsin!\nSevda yük değil, yiğidin pusatından keskin gücüdür oğul.",
  },
  {
    key: "ustad_petruccio_sinister",
    voiceName: "Sadaltager",
    text: "Şah ve mat... oyun benim kurallarımla oynanır.\nKara Toygar'ı Kayıların üstüne gazap ateşi gibi salın.\nEl Aziz'e gidip obada veba olduğunu söyle... sınırı kapat!",
  },
  {
    key: "afsin_bey_resolute",
    voiceName: "Iapetus",
    text: "Devletin bekası her şeyden üstündür Ertuğrul.\nBugün mazlumun yanında, o zalime karşı saf tutacağız!\nOkçular benim işaretimle yaylarını indirecek; hiç merak etme.",
  },
  {
    key: "sehzade_numan_urgent",
    voiceName: "Enceladus",
    text: "Vaktimiz daralıyor beyim... düşman izimizi yeniden buldu.\nOrtalık yeniden yangın yerine dönmeden Selçuklu topraklarından çıkmalıyız!\nEvlatlarımın canı artık senin sözüne emanet Ertuğrul Bey.",
  },
  {
    key: "titus_vengeful",
    voiceName: "Rasalgethi",
    text: "Ayağa kalk komutan! Zincirlerin kırıldı, şimdi sıra intikamda.\nKonya'ya gidip Kayıların isyan ettiği yalanını Sultan'a anlatacaksın!\nKardeşimin kanını o obanın küllerinde boğacağım!",
    elevenlabsFallback: {
      voiceId: "CwhRBWXzGAHq8TQ4Fs17",
      voiceLabel: "Roger",
      attempts: [
        {
          modelId: "eleven_v3",
          text: "[coldly, menacingly] Ayağa kalk komutan! Zincirlerin kırıldı, şimdi sıra intikamda. [sharply, darkly] Konya'ya gidip Kayıların isyan ettiği yalanını Sultan'a anlatacaksın! [with quiet venom] Kardeşimin kanını o obanın küllerinde boğacağım!",
          voice_settings: { stability: 0.0, similarity_boost: 0.80, style: 0.85, use_speaker_boost: true },
        },
        {
          modelId: "eleven_multilingual_v2",
          text: "Ayağa kalk komutan! Zincirlerin kırıldı, şimdi sıra intikamda. Konya'ya gidip Kayıların isyan ettiği yalanını Sultan'a anlatacaksın! Kardeşimin kanını o obanın küllerinde boğacağım!",
          voice_settings: { stability: 0.25, similarity_boost: 0.78, style: 0.92, use_speaker_boost: true },
        },
      ],
    },
  },
  {
    key: "ibni_arabi_serene",
    voiceName: "Zubenelgenubi",
    text: "Sabret yolcu... her karanlık gecenin ardında mutlaka bir şafak vardır.\nHer kuş kendi cinsiyle uçar; kartallar kartallarla, kargalar kargalarla.\nHakikati ancak kalp gözü açık olanlar görür...",
    elevenlabsFallback: {
      voiceId: "bIHbv24MWmeRgasZH58o",
      voiceLabel: "Will",
      attempts: [
        {
          modelId: "eleven_v3",
          text: "[calmly, warmly] Sabret yolcu... her karanlık gecenin ardında mutlaka bir şafak vardır. [gently, peacefully] Her kuş kendi cinsiyle uçar; kartallar kartallarla, kargalar kargalarla. [softly] Hakikati ancak kalp gözü açık olanlar görür...",
          voice_settings: { stability: 0.5, similarity_boost: 0.80, style: 0.65, use_speaker_boost: true },
        },
        {
          modelId: "eleven_multilingual_v2",
          text: "Sabret yolcu... her karanlık gecenin ardında mutlaka bir şafak vardır. Her kuş kendi cinsiyle uçar; kartallar kartallarla, kargalar kargalarla. Hakikati ancak kalp gözü açık olanlar görür...",
          voice_settings: { stability: 0.55, similarity_boost: 0.80, style: 0.55, use_speaker_boost: true },
        },
      ],
    },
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

async function loadApiKeys() {
  let geminiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY || "";
  let elevenKey = process.env.ELEVENLABS_API_KEY || "";
  try {
    const rawEnv = await readFile(ENV_LOCAL_PATH, "utf8");
    for (const line of rawEnv.split(/\r?\n/)) {
      const m = /^\s*(?:export\s+)?(GEMINI_API_KEY|GOOGLE_API_KEY|ELEVENLABS_API_KEY)\s*=\s*(.+?)\s*$/.exec(line);
      if (!m) continue;
      const val = m[2].replace(/^['"]|['"]$/g, "");
      if ((m[1] === "GEMINI_API_KEY" || m[1] === "GOOGLE_API_KEY") && !geminiKey) geminiKey = val;
      if (m[1] === "ELEVENLABS_API_KEY" && !elevenKey) elevenKey = val;
    }
  } catch {
    // Env file optional if env vars are set.
  }
  if (!geminiKey && !elevenKey) {
    throw new Error(`Missing GEMINI_API_KEY or ELEVENLABS_API_KEY in environment or ${ENV_LOCAL_PATH}.`);
  }
  return { geminiKey, elevenKey };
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

async function synthElevenLabsEmotionRef({ elevenKey, item, outPath }) {
  const cfg = item.elevenlabsFallback;
  if (!elevenKey || !cfg) {
    return null;
  }
  for (const att of cfg.attempts) {
    const resp = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${cfg.voiceId}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "xi-api-key": elevenKey,
        Accept: "audio/mpeg",
      },
      body: JSON.stringify({
        text: att.text,
        model_id: att.modelId,
        voice_settings: att.voice_settings,
      }),
    });
    if (resp.ok) {
      const tmpMp3 = `${outPath}.tmp.mp3`;
      await writeFile(tmpMp3, Buffer.from(await resp.arrayBuffer()));
      await normalizeToMinimaxWav(tmpMp3, outPath);
      console.log(`Saved [${item.key} | elevenlabs/${att.modelId}/${cfg.voiceLabel}]: ${outPath}`);
      return { outPath, synthesized: true };
    }
    const errText = await resp.text();
    console.warn(`ElevenLabs [${att.modelId}] HTTP ${resp.status} for ${item.key}: ${errText.slice(0, 220)}`);
  }
  return null;
}

async function synthGeminiEmotionRef({ apiKey, elevenKey, item, force }) {
  const outPath = path.join(OUT_DIR, `voice_${item.key}.wav`);
  if (!force && (await fileExists(outPath))) {
    console.log(`Skipped (exists): ${outPath}`);
    return { outPath, synthesized: false };
  }

  if (apiKey) {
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
  }

  const elRes = await synthElevenLabsEmotionRef({ elevenKey, item, outPath });
  if (elRes) {
    return elRes;
  }

  throw new Error(`Failed all Gemini and ElevenLabs TTS models for ${item.key}`);
}

async function main() {
  const { force, only } = parseArgs(process.argv.slice(2));
  const { geminiKey, elevenKey } = await loadApiKeys();
  await mkdir(OUT_DIR, { recursive: true });

  const items = only ? EMOTION_REFS.filter((item) => only.has(item.key)) : EMOTION_REFS;
  for (let i = 0; i < items.length; i += 1) {
    const res = await synthGeminiEmotionRef({ apiKey: geminiKey, elevenKey, item: items[i], force });
    if (res.synthesized && i < items.length - 1) {
      await sleep(DELAY_MS);
    }
  }
}

await main();
