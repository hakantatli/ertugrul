#!/usr/bin/env python3
"""
Generate ONLY missing narrator audio with extended rate limiting.
"""
import json
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
NARRATOR_DIR = OUTPUT_DIR / "narrator"

SCRIPT_MD = BASE_DIR / "ertugrul-bolum5-comfy-16x9-8.5dk.md"
ENV_FILE = Path("/Users/hakantatli/Video/.env.local")
FFMPEG = "/opt/homebrew/bin/ffmpeg"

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

def load_gemini_key():
    with open(ENV_FILE) as f:
        for line in f:
            line = line.strip()
            if line.startswith('GEMINI_API_KEY='):
                return line.split('=', 1)[1].strip().strip('"\'')
    raise ValueError("GEMINI_API_KEY not found")

GEMINI_API_KEY = load_gemini_key()

def generate_narrator_audio(text: str, output_path: Path, voice_name: str = "Orus", max_retries: int = 5) -> bool:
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
            with urllib.request.urlopen(req, timeout=120) as resp:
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
                wait_time = 60 * (attempt + 1)  # 60s, 120s, 180s, 240s, 300s
                print(f"  Rate limited (429), waiting {wait_time}s before retry {attempt+1}/{max_retries}...")
                time.sleep(wait_time)
                continue
            else:
                print(f"  HTTP Error {e.code}: {e.reason}")
                return False
        except Exception as e:
            print(f"  Error: {e}")
            if attempt < max_retries - 1:
                time.sleep(30 * (attempt + 1))
                continue
            return False
    return False

def main():
    print("=" * 60)
    print("GENERATING MISSING NARRATOR AUDIO ONLY")
    print("=" * 60)

    existing = set()
    for f in NARRATOR_DIR.glob("narrator_*_*.wav"):
        parts = f.stem.split('_')
        if len(parts) >= 2:
            existing.add(int(parts[1]))

    expected = [num for num, _ in NARRATOR_LINES]
    missing = sorted(set(expected) - existing)
    print(f"Missing scenes: {missing}")

    if not missing:
        print("All narrator files exist!")
        return

    for idx, (scene_num, text) in enumerate(NARRATOR_LINES):
        if scene_num not in missing:
            continue
        out_path = NARRATOR_DIR / f"narrator_{scene_num:02d}_{idx:02d}.wav"
        print(f"[{missing.index(scene_num)+1}/{len(missing)}] Scene {scene_num:02d}: generating...")
        if not generate_narrator_audio(text, out_path, max_retries=5):
            print(f"  FAILED after retries: Scene {scene_num:02d}")
            continue
        # Longer delay between requests
        if scene_num != missing[-1]:
            print(f"  Waiting 45s before next request...")
            time.sleep(45)

    print("\nDone!")

if __name__ == "__main__":
    main()