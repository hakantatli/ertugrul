#!/usr/bin/env python3
"""
Final assembly for Bölüm 5: Concatenate scenes, add narrator (Orus voice), add BGM.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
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

# Scene durations (from ffprobe)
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

# Parse narrator lines from script markdown
def parse_narrator_lines():
    with open(SCRIPT_MD, 'r', encoding='utf-8') as f:
        text = f.read()

    # Split by scene headers
    scene_blocks = re.split(r'#### Sahne (\d+)', text)[1:]

    narrator_lines = []
    for i in range(0, len(scene_blocks), 2):
        num = int(scene_blocks[i])
        content = scene_blocks[i+1] if i+1 < len(scene_blocks) else ""

        narrator_match = re.search(r'\*\*Dış Ses \(TR\):\*\*\s*\n\s*"([^"]*)"', content)
        narrator = narrator_match.group(1).strip() if narrator_match else ""

        # Skip empty or "none" narrators
        if narrator and narrator != "(Yok — saf diyalog)" and narrator != "(none)":
            narrator_lines.append((num, narrator))

    return narrator_lines

NARRATOR_LINES = parse_narrator_lines()
print(f"Found {len(NARRATOR_LINES)} narrator lines")

def load_gemini_key():
    """Load GEMINI_API_KEY from .env.local"""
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
    """Generate narrator audio using Gemini TTS with retry logic."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [{"parts": [{"text": text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {
                    "prebuiltVoiceConfig": {"voiceName": voice_name}
                }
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
                print(f"  No audio data returned for: {text[:50]}...")
                return False

            # Gemini returns base64 PCM or WAV
            import base64
            audio_bytes = base64.b64decode(audio_data['data'])
            mime_type = audio_data.get('mimeType', 'audio/L16;codec=pcm;rate=24000')

            # Save raw audio
            raw_path = output_path.with_suffix('.raw.wav')
            with open(raw_path, 'wb') as f:
                f.write(audio_bytes)

            # Convert to standard WAV using ffmpeg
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
                wait_time = 30 * (attempt + 1)  # 30s, 60s, 90s
                print(f"  Rate limited (429), waiting {wait_time}s before retry {attempt+1}/{max_retries}...")
                time.sleep(wait_time)
                continue
            else:
                print(f"  HTTP Error {e.code}: {e.reason}")
                return False
        except Exception as e:
            print(f"  Error generating audio for '{text[:50]}...': {e}")
            if attempt < max_retries - 1:
                time.sleep(10 * (attempt + 1))
                continue
            return False

    return False

def get_audio_duration(path: Path) -> float:
    """Get audio duration in seconds using ffprobe."""
    result = subprocess.run([
        FFMPEG, '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nk=1', str(path)
    ], capture_output=True, text=True)
    try:
        return float(result.stdout.strip())
    except:
        return 0.0

def build_concat_list():
    """Create ffmpeg concat file list for all scenes in order."""
    concat_file = OUTPUT_DIR / "concat_list.txt"
    with open(concat_file, 'w') as f:
        for i in range(42):
            scene_file = SAHNE_DIR / f"{i:02d}.mp4"
            if scene_file.exists():
                f.write(f"file '{scene_file.absolute()}'\n")
            else:
                print(f"WARNING: Missing scene {i:02d}.mp4")
    return concat_file

def concatenate_scenes(concat_file: Path, output_path: Path):
    """Concatenate all scenes using ffmpeg concat demuxer."""
    print(f"Concatenating scenes to {output_path}...")
    subprocess.run([
        FFMPEG, '-y', '-f', 'concat', '-safe', '0',
        '-i', str(concat_file),
        '-c', 'copy', str(output_path)
    ], check=True)
    print("Concatenation complete.")

def generate_all_narrator_audio(narrator_dir: Path):
    """Generate audio for all narrator lines."""
    narrator_dir.mkdir(parents=True, exist_ok=True)
    audio_files = []

    for idx, (scene_num, text) in enumerate(NARRATOR_LINES):
        out_path = narrator_dir / f"narrator_{scene_num:02d}_{idx:02d}.wav"
        if out_path.exists():
            print(f"  Skipping existing: {out_path.name}")
            audio_files.append((scene_num, out_path, text))
            continue

        print(f"Generating narrator {idx+1}/{len(NARRATOR_LINES)} (Scene {scene_num:02d})...")
        if not generate_narrator_audio(text, out_path, max_retries=3):
            print(f"  FAILED after retries: Scene {scene_num:02d}")
            continue
        audio_files.append((scene_num, out_path, text))
        # Rate limiting: wait between requests
        if idx < len(NARRATOR_LINES) - 1:
            print(f"  Waiting 15s before next request...")
            time.sleep(15)

    return audio_files

def calculate_narrator_timestamps(audio_files):
    """Calculate when each narrator line should start based on scene durations."""
    timestamps = []
    current_time = 0.0

    for scene_num, audio_path, text in audio_files:
        # Narrator typically plays at the START of the scene
        # But some scenes have dialogue first, so narrator might come after
        # For simplicity, place narrator at scene start
        timestamps.append({
            'scene': scene_num,
            'start_time': current_time,
            'audio_path': audio_path,
            'text': text,
        })
        current_time += SCENE_DURATIONS.get(scene_num, 11.54)

    return timestamps

def create_narrator_mix(timestamps, total_duration, output_path: Path):
    """Create a single audio file with all narrator lines placed at correct timestamps."""
    # Build ffmpeg filter complex for mixing narrator at specific times
    filter_parts = []
    input_files = []

    # First input is silence of total duration (base)
    # We'll use anullsrc for base
    filter_parts.append(f"[0:a]volume=0[base]")

    for i, ts in enumerate(timestamps):
        input_files.append(str(ts['audio_path']))
        start_ms = int(ts['start_time'] * 1000)
        filter_parts.append(f"[{i+1}:a]adelay={start_ms}|{start_ms}[n{i}]")

    # Mix all narrator tracks onto base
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

def add_bgm_and_narrator(video_path: Path, narrator_path: Path, bgm_path: Path, output_path: Path):
    """Mix video with narrator and BGM."""
    # BGM volume should be low (e.g., 0.15-0.2)
    # Narrator volume should be clear (1.0)
    # Original video audio (dialogue/SFX) should be preserved at 1.0

    filter_complex = (
        "[0:a]volume=1.0[original];"      # Original video audio (dialogue/SFX)
        "[1:a]volume=1.0[narrator];"       # Narrator at full volume
        "[2:a]volume=0.15[bgm];"           # BGM at 15% volume
        "[original][narrator][bgm]amix=inputs=3:duration=first:dropout_transition=0[final_audio]"
    )

    cmd = [
        FFMPEG, '-y',
        '-i', str(video_path),      # Video with original audio
        '-i', str(narrator_path),   # Narrator mix
        '-i', str(bgm_path),        # BGM
        '-filter_complex', filter_complex,
        '-map', '0:v',              # Video from first input
        '-map', '[final_audio]',    # Mixed audio
        '-c:v', 'copy',             # Copy video stream (no re-encode)
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
        '-shortest',                # End when shortest input ends
        str(output_path)
    ]

    print(f"Mixing final output: {output_path}")
    subprocess.run(cmd, check=True)

def find_or_create_bgm(bgm_dir: Path) -> Path:
    """Find existing BGM or create a placeholder."""
    bgm_dir.mkdir(parents=True, exist_ok=True)

    # Check for existing BGM files
    for ext in ['.mp3', '.wav', '.m4a', '.ogg']:
        bgm_files = list(bgm_dir.glob(f'*{ext}'))
        if bgm_files:
            print(f"Using existing BGM: {bgm_files[0]}")
            return bgm_files[0]

    # Create a simple ambient BGM using ffmpeg (generates tone)
    # In practice, you'd want a proper music file
    placeholder_bgm = bgm_dir / "bgm_placeholder.wav"
    if not placeholder_bgm.exists():
        print("Creating placeholder BGM (you should replace with actual music)...")
        # Generate a long ambient tone as placeholder
        subprocess.run([
            FFMPEG, '-y', '-f', 'lavfi',
            '-i', 'sine=frequency=110:duration=600',  # 10 min low tone
            '-af', 'lowpass=f=200,volume=0.1',
            '-c:a', 'pcm_s16le', '-ar', '32000', '-ac', '2',
            str(placeholder_bgm)
        ], check=True)

    return placeholder_bgm

def main():
    print("=" * 60)
    print("BÖLÜM 5 FINAL ASSEMBLY")
    print("=" * 60)

    # Step 1: Concatenate all scenes
    print("\n[1/5] Concatenating scenes...")
    concat_file = build_concat_list()
    concat_video = OUTPUT_DIR / "bolum5_concat.mp4"
    concatenate_scenes(concat_file, concat_video)

    # Get total duration
    total_duration = sum(SCENE_DURATIONS.values())
    print(f"Total video duration: {total_duration:.2f}s ({total_duration/60:.1f} min)")

    # Step 2: Generate narrator audio
    print("\n[2/5] Generating narrator audio (Orus voice)...")
    narrator_dir = OUTPUT_DIR / "narrator"
    audio_files = generate_all_narrator_audio(narrator_dir)

    # Step 3: Create narrator mix at correct timestamps
    print("\n[3/5] Creating narrator mix...")
    timestamps = calculate_narrator_timestamps(audio_files)
    narrator_mix = OUTPUT_DIR / "narrator_mix.wav"
    create_narrator_mix(timestamps, total_duration, narrator_mix)

    # Step 4: Find or create BGM
    print("\n[4/5] Preparing BGM...")
    bgm_dir = BASE_DIR / "bgm"
    bgm_path = find_or_create_bgm(bgm_dir)

    # Step 5: Final mix
    print("\n[5/5] Final mixing (video + narrator + BGM)...")
    final_output = OUTPUT_DIR / "bolum5_final.mp4"
    add_bgm_and_narrator(concat_video, narrator_mix, bgm_path, final_output)

    print("\n" + "=" * 60)
    print(f"DONE! Final output: {final_output}")
    print("=" * 60)

if __name__ == "__main__":
    main()