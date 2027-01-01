import { execFile } from "node:child_process";
import { access, mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const MODEL_ID = "eleven_multilingual_v2";
const OUT_DIR = "/Users/hakantatli/Video/bolum4/refs/voices";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";

const REUSED_SPEAKERS = [
  { key: "ertugrul", speaker: "Ertuğrul", voiceName: "Adam", voiceId: "pNInz6obpgDQGcFmaJgB" },
  { key: "suleyman_sah", speaker: "Süleyman Şah", voiceName: "Bill", voiceId: "pqHfZKP75CvOlQylNhV4" },
  { key: "kara_toygar", speaker: "Kara Toygar", voiceName: "Callum", voiceId: "N2lVS1w4EtoT3dr4eOWO" },
  { key: "emir_el_aziz", speaker: "Emir El Aziz", voiceName: "Daniel", voiceId: "onwK4e9ZLuTAKqWW03F9" },
  { key: "gundogdu_bey", speaker: "Gündoğdu", voiceName: "Liam", voiceId: "TX3LPaxmHKxFdv7VOQHJ" },
  { key: "deli_demir", speaker: "Deli Demir", voiceName: "George", voiceId: "JBFqnCBsd6RMkjVDRZzb" },
  { key: "kurdoglu", speaker: "Kurdoğlu", voiceName: "Brian", voiceId: "nPczCjzI2devNBz1zQrb" },
  { key: "afsin_bey", speaker: "Afşin Bey", voiceName: "Chris", voiceId: "iP95p4xoKVk53GoZ742B" },
  { key: "sehzade_numan", speaker: "Şehzade Numan", voiceName: "Eric", voiceId: "cjVigY5qzO86Huf0OWal" },
  { key: "halime_hatun", speaker: "Halime", voiceName: "Sarah", voiceId: "EXAVITQu4vr4xnSDxMaL" },
  { key: "selcan_hatun", speaker: "Selcan", voiceName: "Laura", voiceId: "FGY2WhTYpPnrIDTdsKH5" },
];

const NEW_CHARACTER_VOICES = [
  {
    key: "hayme_ana",
    speaker: "Hayme Ana",
    voiceId: "Xb7hH8MSUJpSbSDYk0k2",
    voiceName: "Alice",
    text: "Oba dediğin birlik ve beraberlik içinde ayakta kalır; bundan sonra töreye taş atan bana taş atmış olur.",
  },
  {
    key: "turgut_alp",
    speaker: "Turgut Alp",
    voiceId: "IKne3meq5aSn9XLyUdCD",
    voiceName: "Charlie",
    text: "Söyle ulan köpek, kim ateşleyip saldı ortalığa sizi? Doğruyu konuş ki bir kurtuluşun olsun!",
  },
  {
    key: "titus",
    speaker: "Titus",
    voiceId: "CwhRBWXzGAHq8TQ4Fs17",
    voiceName: "Roger",
    text: "Kayı obasının sonu geldi; şimdi gidip Sultan'ın önünde bütün isyan yalanını tek tek anlatacaksın.",
  },
  {
    key: "ustad_petruccio",
    speaker: "Üstad Petruccio",
    voiceId: "SOYHLrjzK2X1ezoPC6cr",
    voiceName: "Harry",
    text: "Unutma, oyun bitince şah da piyonlar da aynı kutuya girer; şimdi Kayıların üzerine gazap ateşi salın.",
  },
  {
    key: "ibni_arabi",
    speaker: "İbn-i Arabi",
    voiceId: "bIHbv24MWmeRgasZH58o",
    voiceName: "Will",
    text: "Her kuş kendi cinsiyle uçar evlat; kartallar kartallarla, kargalar kargalarla kanat çırpar.",
  },
];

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

async function convertToMinimaxStereoWav(inputPath, outPath) {
  await execFileAsync(FFMPEG_BIN, [
    "-y",
    "-i",
    inputPath,
    "-ac",
    "2",
    "-ar",
    "32000",
    "-sample_fmt",
    "s16",
    outPath,
  ]);
  await execFileAsync("/bin/rm", ["-f", inputPath]);
}

async function synthesizeElevenLabsWav({ apiKey, voiceId, text, outPath, force }) {
  if (!force && (await fileExists(outPath))) {
    console.log(`Skipped (exists): ${outPath}`);
    return outPath;
  }

  const body = JSON.stringify({
    text,
    model_id: MODEL_ID,
    voice_settings: {
      stability: 0.55,
      similarity_boost: 0.80,
      style: 0.20,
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
    const tmpWav = `${outPath}.tmp.wav`;
    await writeFile(tmpWav, wrapPcmAsWav(pcmBuf, 24000, 1, 16));
    await convertToMinimaxStereoWav(tmpWav, outPath);
    return outPath;
  }

  const errText = await resp.text();
  if (resp.status === 400 || resp.status === 402 || resp.status === 403 || errText.includes("output_format")) {
    const mp3Url = `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}`;
    const mp3Resp = await fetch(mp3Url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "xi-api-key": apiKey,
        Accept: "audio/mpeg",
      },
      body,
    });
    if (!mp3Resp.ok) {
      const mp3Err = await mp3Resp.text();
      throw new Error(`ElevenLabs TTS failed (${mp3Resp.status}) for ${voiceId}: ${mp3Err}`);
    }
    const tmpMp3 = `${outPath}.tmp.mp3`;
    await writeFile(tmpMp3, Buffer.from(await mp3Resp.arrayBuffer()));
    await convertToMinimaxStereoWav(tmpMp3, outPath);
    return outPath;
  }

  throw new Error(`ElevenLabs TTS failed (${resp.status}) for ${voiceId}: ${errText}`);
}

async function main() {
  const force = process.argv.includes("--force");
  const apiKey = process.env.ELEVENLABS_API_KEY;
  if (!apiKey) {
    throw new Error("Missing ELEVENLABS_API_KEY in environment (.env.local).");
  }

  await mkdir(OUT_DIR, { recursive: true });

  const manifest = {
    provider: "elevenlabs",
    model_id: MODEL_ID,
    narrator: {
      provider: "gemini-tts",
      voice: "Orus",
      model: "gemini-3.8-flash-tts",
      fallback_model: "gemini-3.8-flash-lite-tts",
    },
    speakers: {},
  };

  for (const item of REUSED_SPEAKERS) {
    const wavPath = path.join(OUT_DIR, `voice_${item.key}.wav`);
    if (!(await fileExists(wavPath))) {
      throw new Error(`Missing reused Episode 3 voice WAV: ${wavPath}`);
    }
    manifest.speakers[item.speaker] = {
      key: item.key,
      voice: `${item.voiceName} (${item.voiceId})`,
      voice_id: item.voiceId,
      reused_from: "bolum3",
      wav: wavPath,
    };
  }

  for (const item of NEW_CHARACTER_VOICES) {
    const outPath = path.join(OUT_DIR, `voice_${item.key}.wav`);
    await synthesizeElevenLabsWav({
      apiKey,
      voiceId: item.voiceId,
      text: item.text,
      outPath,
      force,
    });
    manifest.speakers[item.speaker] = {
      key: item.key,
      voice: `${item.voiceName} (${item.voiceId})`,
      voice_id: item.voiceId,
      reused_from: null,
      wav: outPath,
    };
    console.log(`Saved [${item.speaker} | ${item.voiceName}]: ${outPath}`);
  }

  const manifestPath = path.join(OUT_DIR, "voices_manifest.json");
  await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + "\n", "utf8");
  console.log(`Saved voices manifest (${Object.keys(manifest.speakers).length} speakers): ${manifestPath}`);
}

await main();
