#!/usr/bin/env python3
"""
Regenerate missing narrator audio and re-mix final video.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).parent
SAHNE_DIR = BASE_DIR / "Sahne"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

SCRIPT_MD = BASE_DIR / "ertugrul-bolum5-comfy-16x9-8.5dk.md"
NARRATOR_TEXT_FILE = BASE_DIR / "seslendirme-bolum5-TR.txt"
ENV_FILE = Path("/Users/hakantatli/Video/.env.local")
FFMPEG = "/opt/homebrew/bin/ffmpeg"

SCENE_DURATIONS = {
    0: 11.54, 1: 11.54, 2: 11.54, 3: 12.25, 4: 11.54, 5: 11.54,
    6: 12.25, 7: 10.12, 8: 11.54, 9: 12.25,
    10: 23.08, 11: 11.54, 12: 12.25, 13: 11.54, 14: 11.54, 15: 11.54,
    16: 11.54, 17: 11.54, 18: 11.54, 19: 11.54,
    20: 11.54, 21: 11.54, 22: 12.25, 23: 12.25, 24: 12.25, 25: 12.25,
    26: 11.54, 27: 12.25, 28: 11.54, 29: 11.54,
    30: 12.25, 31: 12.25, 32: 11.54, 33: 11.54, 34: 12.25, 35: 11.54,
    36: 11.54, 37: 11.54, 38: 12.25, 39: 12.25, 40: 11.54, 41: 12.25,
}

def parse_narrator_lines():
    with open(SCRIPT_MD, 'r', encoding='utf-8') as f:
        text = f.read()
    scene_blocks = re.split(r'#### Sahne (\d+)', text)[1:]
    narrator_lines = []
    for i in range(0, len(scene_blocks), 2):
        num = int(scene_blocks[i])
        content = scene_blocks[i+1] if i+1 < len(scene_blocks) else ""
        narrator_match = re.search(r'\*\*Dış Ses \(TR\):\*\*\s*\n\s*"([^"]*)"', content)
        narrator = narrator_match.group(1).strip() if narrator_match else ""
        if narrator and narrator != "(Yok — saf diyalog)" and narrator != "(none)":
            narrator_lines.append((num, narrator))
    return narrator_lines

NARRATOR_LINES = parse_narrator_lines()
print(f"Total narrator lines: {len(NARRATOR_LINES)}")

def load_gemini_key():
    if not ENV_FILE.exists():
        raise FileNotFoundError(f"{ENV_FILE} not found")
    with open(ENV_FILE) as f:
        for line in f:
            line = line.strip()
            if line.startswith('GEMINI_API_KEY='):
                return line.split('=', 1)[1].strip().strip('"\'')
    raise ValueError("GEMINI_API_KEY not found in .env.local")

GEMINI_API_KEY = load_gemini_key()

def generate_narrator_audio(text: str, output_path: Path, voice_name: str = "Orus", max_retries: int = 3) -> bool:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent?key={GEMINI_API_KEY}"
    payload = {
        "contents": [{"parts": [{"text": text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}
            }
        }
    }
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                result = json.loads(resp.read().decode('utf-8'))
            audio_part = result.get('candidates', [{}])[0].get('content', {}).get('parts', [])
            audio_data = next((p.get('inlineData') for p in audio_part if p.get('inlineData')), None)
            if not audio_data:
                print(f"  No audio data returned")
                return False
            import base64
            audio_bytes = base64.b64decode(audio_data['data'])
            raw_path = output_path.with_suffix('.raw.wav')
            with open(raw_path, 'wb') as f:
                f.write(audio_bytes)
            subprocess.run([
                FFMPEG, '-y', '-i', str(raw_path),
                '-af', 'silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB,'
                       'areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB,'
                       'areverse,loudnorm=I=-16:TP=-1.5:LRA=7',
                '-ac', '2', '-ar', '32000', '-sample_fmt', 's16',
                str(output_path)
            ], check=True, capture_output=True)
            raw_path.unlink(missing_ok=True)
            print(f"  Generated: {output_path.name}")
            return True
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_time = 30 * (attempt + 1)
                print(f"  Rate limited (429), waiting {wait_time}s before retry {attempt+1}/{max_retries}...")
                time.sleep(wait_time)
                continue
            else:
                print(f"  HTTP Error {e.code}: {e.reason}")
                return False
        except Exception as e:
            print(f"  Error: {e}")
            if attempt < max_retries - 1:
                time.sleep(10 * (attempt + 1))
                continue
            return False
    return False

def generate_all_narrator_audio(narrator_dir: Path):
    narrator_dir.mkdir(parents=True, exist_ok=True)
    audio_files = []
    for idx, (scene_num, text) in enumerate(NARRATOR_LINES):
        out_path = narrator_dir / f"narrator_{scene_num:02d}_{idx:02d}.wav"
        if out_path.exists():
            print(f"  [{idx+1}/{len(NARRATOR_LINES)}] Scene {scene_num:02d}: exists, skipping")
            audio_files.append((scene_num, out_path, text))
            continue
        print(f"  [{idx+1}/{len(NARRATOR_LINES)}] Scene {scene_num:02d}: generating...")
        if not generate_narrator_audio(text, out_path, max_retries=3):
            print(f"  FAILED after retries: Scene {scene_num:02d}")
            continue
        audio_files.append((scene_num, out_path, text))
        if idx < len(NARRATOR_LINES) - 1:
            print(f"  Waiting 15s...")
            time.sleep(15)
    return audio_files

def calculate_narrator_timestamps(audio_files):
    timestamps = []
    current_time = 0.0
    for scene_num, audio_path, text in audio_files:
        timestamps.append({
            'scene': scene_num,
            'start_time': current_time,
            'audio_path': audio_path,
            'text': text,
        })
        current_time += SCENE_DURATIONS.get(scene_num, 11.54)
    return timestamps

def create_narrator_mix(timestamps, total_duration, output_path: Path):
    filter_parts = [f"[0:a]volume=0[base]"]
    input_files = []
    for i, ts in enumerate(timestamps):
        input_files.append(str(ts['audio_path']))
        start_ms = int(ts['start_time'] * 1000)
        filter_parts.append(f"[{i+1}:a]adelay={start_ms}|{start_ms}[n{i}]")
    mix_inputs = "[base]" + "".join([f"[n{i}]" for i in range(len(timestamps))])
    filter_parts.append(f"{mix_inputs}amix=inputs={len(timestamps)+1}:duration=first:dropout_transition=0[narrator_mix]")
    filter_complex = ";".join(filter_parts)
    cmd = [
        FFMPEG, '-y',
        '-f', 'lavfi', '-i', f'anullsrc=r=32000:cl=stereo:d={total_duration:.2f}',
    ]
    for f in input_files:
        cmd.extend(['-i', f])
    cmd.extend([
        '-filter_complex', filter_complex,
        '-map', '[narrator_mix]',
        '-c:a', 'pcm_s16le', '-ar', '32000', '-ac', '2',
        str(output_path)
    ])
    print(f"Creating narrator mix: {output_path}")
    subprocess.run(cmd, check=True)

def find_or_create_bgm(bgm_dir: Path) -> Path:
    bgm_dir.mkdir(parents=True, exist_ok=True)
    for ext in ['.mp3', '.wav', '.m4a', '.ogg']:
        bgm_files = list(bgm_dir.glob(f'*{ext}'))
        if bgm_files:
            print(f"Using existing BGM: {bgm_files[0]}")
            return bgm_files[0]
    placeholder_bgm = bgm_dir / "bgm_placeholder.wav"
    if not placeholder_bgm.exists():
        print("Creating placeholder BGM...")
        subprocess.run([
            FFMPEG, '-y', '-f', 'lavfi',
            '-i', 'sine=frequency=110:duration=600',
            '-af', 'lowpass=f=200,volume=0.1',
            '-c:a', 'pcm_s16le', '-ar', '32000', '-ac', '2',
            str(placeholder_bgm)
        ], check=True)
    return placeholder_bgm

def add_bgm_and_narrator(video_path: Path, narrator_path: Path, bgm_path: Path, output_path: Path):
    filter_complex = (
        "[0:a]volume=1.0[original];"
        "[1:a]volume=1.0[narrator];"
        "[2:a]volume=0.15[bgm];"
        "[original][narrator][bgm]amix=inputs=3:duration=first:dropout_transition=0[final_audio]"
    )
    cmd = [
        FFMPEG, '-y',
        '-i', str(video_path),
        '-i', str(narrator_path),
        '-i', str(bgm_path),
        '-filter_complex', filter_complex,
        '-map', '0:v',
        '-map', '[final_audio]',
        '-c:v', 'copy',
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
        '-shortest',
        str(output_path)
    ]
    print(f"Mixing final output: {output_path}")
    subprocess.run(cmd, check=True)

def main():
    print("=" * 60)
    print("BÖLÜM 5 - NARRATOR REGENERATION & FINAL MIX")
    print("=" * 60)

    concat_video = OUTPUT_DIR / "bolum5_concat.mp4"
    if not concat_video.exists():
        print("ERROR: Concatenated video not found. Run full assembly first.")
        return

    total_duration = sum(SCENE_DURATIONS.values())
    print(f"Total video duration: {total_duration:.2f}s ({total_duration/60:.1f} min)")

    # Step 1: Generate missing narrator audio
    print("\n[1/3] Generating missing narrator audio...")
    narrator_dir = OUTPUT_DIR / "narrator"
    audio_files = generate_all_narrator_audio(narrator_dir)
    print(f"Generated {len(audio_files)}/{len(NARRATOR_LINES)} narrator files")

    # Step 2: Create narrator mix
    print("\n[2/3] Creating narrator mix...")
    timestamps = calculate_narrator_timestamps(audio_files)
    narrator_mix = OUTPUT_DIR / "narrator_mix.wav"
    create_narrator_mix(timestamps, total_duration, narrator_mix)

    # Step 3: Final mix
    print("\n[3/3] Final mixing...")
    bgm_dir = BASE_DIR / "bgm"
    bgm_path = find_or_create_bgm(bgm_dir)
    final_output = OUTPUT_DIR / "bolum5_final.mp4"
    add_bgm_and_narrator(concat_video, narrator_mix, bgm_path, final_output)

    print("\n" + "=" * 60)
    print(f"DONE! Final output: {final_output}")
    print("=" * 60)

if __name__ == "__main__":
    main()