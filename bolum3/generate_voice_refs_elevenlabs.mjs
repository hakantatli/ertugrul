import { execFile } from "node:child_process";
import { access, mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const MODEL_ID = "eleven_multilingual_v2";
const OUT_DIR = "/Users/hakantatli/Video/bolum3/refs/voices";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";

const CHARACTER_VOICES = [
  {
    key: "ertugrul",
    speaker: "Ertuğrul",
    voiceId: "pNInz6obpgDQGcFmaJgB",
    voiceName: "Adam",
    text: "Obamızın selameti ve Türk töresi uğruna canımızı ortaya koymaktan bir an bile geri durmayız.",
  },
  {
    key: "suleyman_sah",
    speaker: "Süleyman Şah",
    voiceId: "pqHfZKP75CvOlQylNhV4",
    voiceName: "Bill",
    text: "Kayı obası zorbalığa boyun eğmez evlat; biz kapımıza sığınan mazlumu asla düşmana vermeyiz.",
  },
  {
    key: "kara_toygar",
    speaker: "Kara Toygar",
    voiceId: "N2lVS1w4EtoT3dr4eOWO",
    voiceName: "Callum",
    text: "Sözümü dinlemeyen herkes bu soğuk taş zindanlarda kılıç altında can verecektir.",
  },
  {
    key: "emir_el_aziz",
    speaker: "Emir El Aziz",
    voiceId: "onwK4e9ZLuTAKqWW03F9",
    voiceName: "Daniel",
    text: "Halep sarayının kapıları yalnızca sözünün eri olan cesur beylere açılır.",
  },
  {
    key: "gundogdu_bey",
    speaker: "Gündoğdu",
    voiceId: "TX3LPaxmHKxFdv7VOQHJ",
    voiceName: "Liam",
    text: "Bizi zincire vursan da Kayı beyinin başı düşman karşısında asla öne eğilmez.",
  },
  {
    key: "deli_demir",
    speaker: "Deli Demir",
    voiceId: "JBFqnCBsd6RMkjVDRZzb",
    voiceName: "George",
    text: "Korkmayın yiğitler, çelik ocakta dövüldükçe sertleşir; toprağı yurt yapan mezardır!",
  },
  {
    key: "kurdoglu",
    speaker: "Kurdoğlu",
    voiceId: "nPczCjzI2devNBz1zQrb",
    voiceName: "Brian",
    text: "Obayı kurtarmak için aklımızı kullanmalıyız; her işin gizli bir hesabı vardır.",
  },
  {
    key: "afsin_bey",
    speaker: "Afşin Bey",
    voiceId: "iP95p4xoKVk53GoZ742B",
    voiceName: "Chris",
    text: "Devletin bekası her şeyden üstündür; gölgede kalıp hainlerin izini sessizce süreriz.",
  },
  {
    key: "sehzade_numan",
    speaker: "Şehzade Numan",
    voiceId: "cjVigY5qzO86Huf0OWal",
    voiceName: "Eric",
    text: "Yıllardır yollardayız beyim; fakat ailemin onurunu korumaktan asla vazgeçmedim.",
  },
  {
    key: "halime_hatun",
    speaker: "Halime",
    voiceId: "EXAVITQu4vr4xnSDxMaL",
    voiceName: "Sarah",
    text: "Korkma kardeşim, karanlık geceler elbette geçecek ve yeniden güneşe kavuşacağız.",
  },
  {
    key: "selcan_hatun",
    speaker: "Selcan",
    voiceId: "FGY2WhTYpPnrIDTdsKH5",
    voiceName: "Laura",
    text: "Eğer sevdiğimin kılına zarar gelirse, buna sebep olanlardan hesabını tek tek sorarım!",
  },
  {
    key: "rachelle",
    speaker: "Rachelle",
    voiceId: "pFZP5JQG7iQjIQuC4Bku",
    voiceName: "Lily",
    text: "Bu soğuk gecede bütün obaya karanlığın ve ölümün selamını getirdim.",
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

  // Try raw 24 kHz PCM first; fall back to default MP3 + ffmpeg conversion if plan rejects pcm_24000.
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
    const wavBuf = wrapPcmAsWav(pcmBuf, 24000, 1, 16);
    await writeFile(outPath, wavBuf);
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
    await execFileAsync(FFMPEG_BIN, ["-y", "-i", tmpMp3, "-ac", "1", "-ar", "24000", "-sample_fmt", "s16", outPath]);
    await execFileAsync("/bin/rm", ["-f", tmpMp3]);
    return outPath;
  }

  throw new Error(`ElevenLabs TTS failed (${resp.status}) for ${voiceId}: ${errText}`);
}

async function main() {
  const force = process.argv.includes("--force");
  const apiKey = process.env.ELEVENLABS_API_KEY;
  const narratorVoiceId = process.env.ELEVENLABS_NARRATOR_VOICE_ID || "mF7tIc9VLrznhGooGjaT";
  if (!apiKey) {
    throw new Error("Missing ELEVENLABS_API_KEY in environment (.env.local).");
  }

  await mkdir(OUT_DIR, { recursive: true });

  const manifest = {
    provider: "elevenlabs",
    model_id: MODEL_ID,
    narrator: {
      voice_id: narratorVoiceId,
      provider: "elevenlabs",
      model: MODEL_ID,
    },
    speakers: {},
  };

  for (const item of CHARACTER_VOICES) {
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
      wav: outPath,
    };
    console.log(`Saved [${item.speaker} | ${item.voiceName}]: ${outPath}`);
  }

  const narratorSamplePath = path.join(OUT_DIR, "voice_narrator_sample.wav");
  await synthesizeElevenLabsWav({
    apiKey,
    voiceId: narratorVoiceId,
    text: "Halep'in görkemli taht salonunda Ertuğrul, obasının kaderini sırtlamıştı. Emir El Aziz'in soğuk bakışları karşısında diz çökmedi.",
    outPath: narratorSamplePath,
    force,
  });
  console.log(`Saved [Narrator Sample | ${narratorVoiceId}]: ${narratorSamplePath}`);

  const manifestPath = path.join(OUT_DIR, "voices_manifest.json");
  await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + "\n", "utf8");
  console.log(`Saved voices manifest: ${manifestPath}`);
}

await main();
