import { execFile } from "node:child_process";
import { mkdir, readFile, rm, stat, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const ROOT_DIR = "/Users/hakantatli/Video";
const ENV_LOCAL_PATH = path.join(ROOT_DIR, ".env.local");
const OUT_DIR = path.join(ROOT_DIR, "bolum8", "refs", "voices", "dialogue");
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";
const MODELS = process.env.TTS_MODEL
  ? [process.env.TTS_MODEL]
  : ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"];

// 31 pure Turkish dialogue lines (zero English cue prefix) for MiniMax-H3 Ref2VA fully_copy binding.
const TARGET_LINES = [
  {
    scene: 5,
    key: "s05_turgut_alp_line_clean",
    voiceName: "Fenrir",
    text: "Zehriniz de zindanınız da beni yıkamaz. Allah'ın adı yüreğimde diri!",
  },
  {
    scene: 6,
    key: "s06_ustad_petruccio_line_clean",
    voiceName: "Sadaltager",
    text: "Bize güvenirsen büyük bir gelecek seni bekler şehzade. Dostluğumuzu hafife alma.",
  },
  {
    scene: 7,
    key: "s07_izadora_line_clean",
    voiceName: "Despina",
    text: "Yine Turgut abini mi düşünüyorsun şehzade? İstersen amcamla senin için konuşurum.",
  },
  {
    scene: 10,
    key: "s10_suleyman_sah_line_clean",
    voiceName: "Charon",
    text: "Artık geri dönmek olmaz Hayme. Oba göçe çıktı, Ertuğrul'dan haber gelmeden dönmeyiz.",
  },
  {
    scene: 11,
    key: "s11_hayme_ana_line_clean",
    voiceName: "Gacrux",
    text: "Kayı'nın hatunları dağ gibi duracak ki, yiğitlerimiz aslan gibi kükresin beyim.",
  },
  {
    scene: 13,
    key: "s13_deli_demir_line_clean",
    voiceName: "Umbriel",
    text: "Zaferle değil, seferle yükümlüyüz beyim. Hayber kapısını açan Allah, Halep'i de açar!",
  },
  {
    scene: 15,
    key: "s15_gundogdu_line_clean",
    voiceName: "Iapetus",
    text: "Yolumuz zorludur hatun. Lakin evladımızı yeni yurdumuz Halep'te huzurla büyüteceğiz.",
  },
  {
    scene: 16,
    key: "s16_selcan_line_clean",
    voiceName: "Kore",
    text: "Hava iyice sertleşti Gündoğdu. Senin yanında oldukça bana hiçbir şey olmaz.",
  },
  {
    scene: 17,
    key: "s17_kurdoglu_line_clean",
    voiceName: "Umbriel",
    text: "Selcan kızımız bu baldan yesin, güçlensin. Bu obaya bey olma sırası sendedir Gündoğdu.",
  },
  {
    scene: 21,
    key: "s21_leyla_hatun_line_clean",
    voiceName: "Erinome",
    text: "Merak etme misafir. Yaraların iyileşene kadar kendi odamda güvendesin.",
  },
  {
    scene: 23,
    key: "s23_emir_el_aziz_line_clean",
    voiceName: "Achird",
    text: "Kızın şifa bulana kadar sarayımda kal Numan Efendi. Sana da hemen bir oda hazırlattım.",
  },
  {
    scene: 24,
    key: "s24_emir_el_aziz_line_clean",
    voiceName: "Achird",
    text: "Senin güvendiğin adama ben de güvenirim Nasır. Halep'in bütün ticaret yolları artık avuçlarındadır.",
  },
  {
    scene: 26,
    key: "s26_izadora_line_clean",
    voiceName: "Despina",
    text: "El-Aziz'in aklı o yeni kızda Nasır. Onu avucumuzda tutmak için şahitleri hemen susturmalıyız.",
  },
  {
    scene: 27,
    key: "s27_nasir_line_clean",
    voiceName: "Algenib",
    text: "Merak etme. Yalancı şahitlerin işini bu gece bitiriyorum. Sen gözünü Emir'den ayırma.",
  },
  {
    scene: 29,
    key: "s29_nasir_line_clean",
    voiceName: "Algenib",
    text: "Emir'in emridir! Şahabettin'i arıyoruz. Sakın engel olmayın!",
  },
  {
    scene: 30,
    key: "s30_ibni_arabi_line_clean",
    voiceName: "Zubenelgenubi",
    text: "Aşık isen can baş üzere gel beri. Münkir isen bak kapıdan dön geri. Nice içi kafir dışı Müslüman vardır.",
  },
  {
    scene: 32,
    key: "s32_dogan_alp_line_clean",
    voiceName: "Algenib",
    text: "Nasır dergahı bastı ama eli boş döndü beyim. Lakin Halime Sultan'ın yarası ağırlaşmış, saraya almışlar!",
  },
  {
    scene: 34,
    key: "s34_ertugrul_line_clean",
    voiceName: "Schedar",
    text: "O saray tehlikeli bir yılan yuvasıdır şehzadem. Halime'yi de kendinizi de oradan çıkarmanız gerek.",
  },
  {
    scene: 35,
    key: "s35_sehzade_numan_line_clean",
    voiceName: "Enceladus",
    text: "Sana inanıyorum Ertuğrul. Bir yolunu bulup El Aziz'i atlatarak kızımı çıkaracağım.",
  },
  {
    scene: 38,
    key: "s38_afsin_bey_line_clean",
    voiceName: "Iapetus",
    text: "Şimdi konuşacak zaman değil Turgut. Acılarını bilirim, en kısa zamanda seni buradan çıkaracağız.",
  },
  {
    scene: 39,
    key: "s39_atabey_sahabettin_line_clean",
    voiceName: "Algieba",
    text: "El-Aziz'in önünde aklanmalıyım Ertuğrul. Mahkemedeki yalancı şahitleri konuşturursak bütün oyun bozulur.",
  },
  {
    scene: 40,
    key: "s40_ertugrul_line_clean",
    voiceName: "Schedar",
    text: "Bu oyunu biz bozacağız Atabeyim. Önce seni aklayıp sonra obamızın yurdunu kurtaracağız.",
  },
  {
    scene: 41,
    key: "s41_titus_line_clean",
    voiceName: "Rasalgethi",
    text: "Ertuğrul şahitlerin peşine düşecek Nasır. Onları biz susturalım, tuzağı da tam önüne kuralım.",
  },
  {
    scene: 42,
    key: "s42_suleyman_sah_line_clean",
    voiceName: "Charon",
    text: "Halep'te neler döndüğünü bilmeliyiz Deli Demir. Gökçe'yi yanına al, şehre girip Ertuğrul'u bul.",
  },
  {
    scene: 47,
    key: "s47_ertugrul_line_clean",
    voiceName: "Schedar",
    text: "Üç şahide de yetişemedik. Kazanmış sandıkları an sarayın içine bizzat biz gireceğiz.",
  },
  {
    scene: 48,
    key: "s48_bamsi_line_clean",
    voiceName: "Puck",
    text: "Beyimizi o yılan yuvasında yalnız koyduk Doğan kardeş. Vallahi bu içime dokunur.",
  },
  {
    scene: 49,
    key: "s49_dogan_alp_line_clean",
    voiceName: "Algenib",
    text: "Beyimiz başının çaresine bakar Bamsı kardeş. Allah büyüktür, işler yoluna girecek.",
  },
  {
    scene: 53,
    key: "s53_titus_line_clean",
    voiceName: "Rasalgethi",
    text: "Tuzağa kuş gibi uçtun Ertuğrul! Artık kurtuluşun yok!",
  },
  {
    scene: 54,
    key: "s54_ertugrul_line_clean",
    voiceName: "Schedar",
    text: "Bizde kuş avlanmaz, yemlenir! Kuş avlayacağım derken kurda yem oldunuz!",
  },
  {
    scene: 59,
    key: "s59_nasir_line_clean",
    voiceName: "Algenib",
    text: "Masum şahitleri ve Emir'in muhafızlarını öldürmekten hapis altına alındın Ertuğrul!",
  },
  {
    scene: 60,
    key: "s60_ertugrul_line_clean",
    voiceName: "Schedar",
    text: "Bu kadar muhafızı görünce sarayın emniyetiyle ilgili şüphe ettim. Sen ne dersin Nasır?",
  },
];

function stripTrailingGlitchBurst(pcmBuffer, sampleRate = 24000, channels = 1) {
  const totalSamples = Math.floor(pcmBuffer.length / (2 * channels));
  if (totalSamples < Math.floor(sampleRate * 0.5)) return { buf: pcmBuffer, stripped: false };

  const getL = (idx) => pcmBuffer.readInt16LE(idx * channels * 2);
  let end = totalSamples - 1;
  while (end > 0 && Math.abs(getL(end)) <= 50) end--;

  const win = Math.max(2, Math.floor(sampleRate * 0.01));
  const scanStart = Math.max(0, end - Math.floor(sampleRate * 0.35));
  let burstStart = -1;
  for (let s = scanStart; s < end; s += win) {
    const segEnd = Math.min(end, s + win);
    let pk = 0;
    let dmax = 0;
    let prev = getL(s);
    for (let i = s; i < segEnd; i++) {
      const v = getL(i);
      const av = Math.abs(v);
      if (av > pk) pk = av;
      const diff = Math.abs(v - prev);
      if (diff > dmax) dmax = diff;
      prev = v;
    }
    if (pk > 12000 && dmax > 18000) {
      burstStart = s;
      break;
    }
  }
  if (burstStart === -1) return { buf: pcmBuffer, stripped: false };

  const cutFrame = Math.max(0, burstStart - Math.floor(sampleRate * 0.01));
  const fadeLen = Math.min(Math.floor(sampleRate * 0.025), cutFrame);
  const out = Buffer.from(pcmBuffer.subarray(0, cutFrame * channels * 2));
  for (let k = 0; k < fadeLen; k++) {
    const idx = cutFrame - fadeLen + k;
    const gain = 0.5 * (1 + Math.cos(Math.PI * (k / fadeLen)));
    for (let c = 0; c < channels; c++) {
      const off = (idx * channels + c) * 2;
      out.writeInt16LE(Math.round(out.readInt16LE(off) * gain), off);
    }
  }
  return { buf: out, stripped: true };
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
  if (process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY) {
    return process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;
  }
  const raw = await readFile(ENV_LOCAL_PATH, "utf8");
  for (const line of raw.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    const eq = trimmed.indexOf("=");
    if (eq === -1) continue;
    const k = trimmed.slice(0, eq).trim();
    const v = trimmed.slice(eq + 1).trim().replace(/^['"]|['"]$/g, "");
    if ((k === "GEMINI_API_KEY" || k === "GOOGLE_API_KEY") && v) return v;
  }
  throw new Error(`GEMINI_API_KEY not found in ${ENV_LOCAL_PATH}`);
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function existsNonEmpty(filePath) {
  try {
    const st = await stat(filePath);
    return st.size > 1000;
  } catch {
    return false;
  }
}

async function synthesize(apiKey, item, force) {
  const finalWav = path.join(OUT_DIR, `${item.key}.wav`);
  if (!force && (await existsNonEmpty(finalWav))) {
    console.log(`SKIP ${item.key} (already exists)`);
    return finalWav;
  }
  let lastErr;
  for (const model of MODELS) {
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
      const inline = data?.candidates?.[0]?.content?.parts?.find((p) => p.inlineData)?.inlineData;
      if (!inline?.data) {
        lastErr = new Error(`${model} returned no audio data`);
        continue;
      }
      const rawPcm = Buffer.from(inline.data, "base64");
      const sr = parseSampleRate(inline.mimeType);
      const { buf: pcm, stripped } = stripTrailingGlitchBurst(rawPcm, sr, 1);
      const rawWav = path.join(OUT_DIR, `${item.key}.raw.wav`);
      await writeFile(rawWav, wrapPcmAsWav(pcm, sr, 1, 16));
      await normalizeToMinimaxWav(rawWav, finalWav);
      console.log(`OK ${item.key} via ${model} (${item.voiceName}, glitch_stripped=${stripped}) -> ${finalWav}`);
      return finalWav;
    } catch (err) {
      lastErr = err;
    }
  }
  throw lastErr || new Error(`All models failed for ${item.key}`);
}

const force = process.argv.includes("--force");
const scenesIdx = process.argv.indexOf("--scenes");
const filterScenes =
  scenesIdx !== -1
    ? new Set(
        process.argv
          .slice(scenesIdx + 1)
          .filter((a) => /^\d+$/.test(a))
          .map((a) => Number.parseInt(a, 10))
      )
    : null;

await mkdir(OUT_DIR, { recursive: true });
const apiKey = await loadApiKey();
const queue = filterScenes ? TARGET_LINES.filter((x) => filterScenes.has(x.scene)) : TARGET_LINES;
for (let i = 0; i < queue.length; i++) {
  await synthesize(apiKey, queue[i], force);
  if (i < queue.length - 1) await sleep(3000);
}
console.log(`DONE: ${queue.length} Episode 8 dialogue WAV(s) ready in ${OUT_DIR}`);
