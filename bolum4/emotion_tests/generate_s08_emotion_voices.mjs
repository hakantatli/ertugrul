import { execFile } from "node:child_process";
import { mkdir, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const OUT_DIR = "/Users/hakantatli/Video/bolum4/emotion_tests";
const FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg";

const KARA_TOYGAR_EL_VOICE_ID = "N2lVS1w4EtoT3dr4eOWO"; // Callum
const KARA_TOYGAR_GEMINI_VOICE = "Algenib";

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

async function normalizeToWav(inputPath, outPath, sampleRate, channels = 2) {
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
    inputPath,
    "-af",
    filter,
    "-ac",
    String(channels),
    "-ar",
    String(sampleRate),
    "-sample_fmt",
    "s16",
    outPath,
  ]);
  await rm(inputPath, { force: true });
}

async function synthElevenLabs({ apiKey, voiceId, v3Text, v2Text, outPath, sampleRate }) {
  const attempts = [
    {
      modelId: "eleven_v3",
      text: v3Text,
      voice_settings: { stability: 0.0, similarity_boost: 0.80, style: 0.85, use_speaker_boost: true },
    },
    {
      modelId: "eleven_multilingual_v2",
      text: v2Text,
      voice_settings: { stability: 0.25, similarity_boost: 0.78, style: 0.92, use_speaker_boost: true },
    },
  ];

  for (const att of attempts) {
    const resp = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "xi-api-key": apiKey,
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
      await normalizeToWav(tmpMp3, outPath, sampleRate, 2);
      console.log(`ElevenLabs OK [${att.modelId}] -> ${outPath}`);
      return att.modelId;
    }
    const errText = await resp.text();
    console.warn(`ElevenLabs [${att.modelId}] failed (${resp.status}): ${errText.slice(0, 220)}`);
  }
  throw new Error(`All ElevenLabs synthesis attempts failed for ${outPath}`);
}

async function synthGeminiActing({ apiKey, voiceName, promptText, outPaths }) {
  for (const model of ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"]) {
    const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`;
    const resp = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-goog-api-key": apiKey,
      },
      body: JSON.stringify({
        contents: [{ parts: [{ text: promptText }] }],
        generationConfig: {
          responseModalities: ["AUDIO"],
          speechConfig: {
            voiceConfig: {
              prebuiltVoiceConfig: { voiceName },
            },
          },
        },
      }),
    });

    if (!resp.ok) {
      const errText = await resp.text();
      console.warn(`Gemini [${model}] failed (${resp.status}): ${errText.slice(0, 220)}`);
      continue;
    }

    const data = await resp.json();
    const audioPart = data.candidates?.[0]?.content?.parts?.find((p) => p.inlineData);
    if (!audioPart?.inlineData?.data) {
      console.warn(`Gemini [${model}] returned no audio part`);
      continue;
    }
    const mimeType = audioPart.inlineData.mimeType || "audio/L16;codec=pcm;rate=24000";
    const rawBuf = Buffer.from(audioPart.inlineData.data, "base64");
    const wavBuf = mimeType.toLowerCase().includes("wav")
      ? rawBuf
      : wrapPcmAsWav(rawBuf, parseSampleRate(mimeType));

    for (const target of outPaths) {
      const tmpWav = `${target.path}.raw.wav`;
      await writeFile(tmpWav, wavBuf);
      await normalizeToWav(tmpWav, target.path, target.sampleRate, 2);
      console.log(`Gemini OK [${model}/${voiceName}] -> ${target.path}`);
    }
    return model;
  }
  throw new Error("All Gemini TTS attempts failed");
}

async function main() {
  const geminiOnly = process.argv.includes("--gemini-only");
  const elKey = process.env.ELEVENLABS_API_KEY;
  const gemKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY;
  if ((!geminiOnly && !elKey) || !gemKey) {
    throw new Error("Missing ELEVENLABS_API_KEY or GEMINI_API_KEY in .env.local");
  }
  await mkdir(OUT_DIR, { recursive: true });

  if (!geminiOnly) {
    // 1. Alt A: Longer 32 kHz stereo angry reference for MiniMax H3 <Audio 1>
    await synthElevenLabs({
      apiKey: elKey,
      voiceId: KARA_TOYGAR_EL_VOICE_ID,
      v3Text:
        "[shouting furiously] Hepsini öldürün! [enraged, screaming] Neden saldırmıyorsunuz?! İhanet! Alçak köpekler, hepinizi kılıçtan geçireceğim!",
      v2Text:
        "Hepsini öldürün! Neden saldırmıyorsunuz?! İhanet! Alçak köpekler, hepinizi kılıçtan geçireceğim!",
      outPath: path.join(OUT_DIR, "voice_s08_altA_el_angry.wav"),
      sampleRate: 32000,
    });

    // 2. Alt B1 (ElevenLabs take): Exact Sahne 8 line for dubbing test @ 48 kHz
    await synthElevenLabs({
      apiKey: elKey,
      voiceId: KARA_TOYGAR_EL_VOICE_ID,
      v3Text:
        "[shouting furiously] Hepsini öldürün! [screaming in rage] Neden saldırmıyorsunuz?! [furious roar] İhanet!",
      v2Text: "Hepsini öldürün! Neden saldırmıyorsunuz?! İhanet!",
      outPath: path.join(OUT_DIR, "dub_s08_el_v3.wav"),
      sampleRate: 48000,
    });
  }

  // 3. Alt B2 (32 kHz acting ref) + Alt B1 Gemini dub (exact S08 line @ 48 kHz) — pure Turkish multi-line emotional escalation (zero English cue leakage)
  await synthGeminiActing({
    apiKey: gemKey,
    voiceName: KARA_TOYGAR_GEMINI_VOICE,
    promptText:
      "Alçak köpekler, kılıç çekin!\nKorkaklar, yerinizden kıpırdamayın da göreyim!\nHepsini öldürün! Neden saldırmıyorsunuz?! İhanet!\nAlçak hainler, hepinizi kılıçtan geçireceğim!",
    outPaths: [
      { path: path.join(OUT_DIR, "voice_s08_altB2_gemini_acting.wav"), sampleRate: 32000 },
    ],
  });

  await synthGeminiActing({
    apiKey: gemKey,
    voiceName: KARA_TOYGAR_GEMINI_VOICE,
    promptText: "Hepsini öldürün! Neden saldırmıyorsunuz?! İhanet!",
    outPaths: [
      { path: path.join(OUT_DIR, "dub_s08_gemini_acting.wav"), sampleRate: 48000 },
    ],
  });
}

await main();
