#!/usr/bin/env python3
"""
Rebuild final video with available narrator audio (20/34 lines).
"""
import json
import re
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).parent
SAHNE_DIR = BASE_DIR / "Sahne"
OUTPUT_DIR = BASE_DIR / "output"

SCRIPT_MD = BASE_DIR / "ertugrul-bolum5-comfy-16x9-8.5dk.md"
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

def find_bgm(bgm_dir: Path) -> Path:
    for ext in ['.mp3', '.wav', '.m4a', '.ogg']:
        bgm_files = list(bgm_dir.glob(f'*{ext}'))
        if bgm_files:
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

def main():
    print("=" * 60)
    print("REBUILD FINAL VIDEO WITH AVAILABLE NARRATOR (20/34)")
    print("=" * 60)

    concat_video = OUTPUT_DIR / "bolum5_concat.mp4"
    if not concat_video.exists():
        print("ERROR: Concatenated video not found")
        return

    total_duration = sum(SCENE_DURATIONS.values())
    print(f"Total video duration: {total_duration:.2f}s ({total_duration/60:.1f} min)")

    # Get available narrator files
    narrator_dir = OUTPUT_DIR / "narrator"
    audio_files = []
    for idx, (scene_num, text) in enumerate(NARRATOR_LINES):
        out_path = narrator_dir / f"narrator_{scene_num:02d}_{idx:02d}.wav"
        if out_path.exists():
            audio_files.append((scene_num, out_path, text))
            print(f"  Scene {scene_num:02d}: OK")
        else:
            print(f"  Scene {scene_num:02d}: MISSING (will be silent)")

    print(f"\nAvailable: {len(audio_files)}/{len(NARRATOR_LINES)} narrator lines")

    # Calculate timestamps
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

    # Create narrator mix
    print("\nCreating narrator mix...")
    filter_parts = [f"[0:a]volume=0[base]"]
    input_files = []
    for i, ts in enumerate(timestamps):
        input_files.append(str(ts['audio_path']))
        start_ms = int(ts['start_time'] * 1000)
        filter_parts.append(f"[{i+1}:a]adelay={start_ms}|{start_ms}[n{i}]")
    mix_inputs = "[base]" + "".join([f"[n{i}]" for i in range(len(timestamps))])
    filter_parts.append(f"{mix_inputs}amix=inputs={len(timestamps)+1}:duration=first:dropout_transition=0[narrator_mix]")
    filter_complex = ";".join(filter_parts)

    narrator_mix = OUTPUT_DIR / "narrator_mix.wav"
    cmd = [FFMPEG, '-y', '-f', 'lavfi', '-i', f'anullsrc=r=32000:cl=stereo:d={total_duration:.2f}']
    for f in input_files:
        cmd.extend(['-i', f])
    cmd.extend([
        '-filter_complex', filter_complex,
        '-map', '[narrator_mix]',
        '-c:a', 'pcm_s16le', '-ar', '32000', '-ac', '2',
        str(narrator_mix)
    ])
    subprocess.run(cmd, check=True)

    # Final mix with BGM
    print("Final mixing with BGM...")
    bgm_dir = BASE_DIR / "bgm"
    bgm_path = find_bgm(bgm_dir)
    final_output = OUTPUT_DIR / "bolum5_final.mp4"

    filter_complex = (
        "[0:a]volume=1.0[original];"
        "[1:a]volume=1.0[narrator];"
        "[2:a]volume=0.15[bgm];"
        "[original][narrator][bgm]amix=inputs=3:duration=first:dropout_transition=0[final_audio]"
    )
    cmd = [
        FFMPEG, '-y',
        '-i', str(concat_video),
        '-i', str(narrator_mix),
        '-i', str(bgm_path),
        '-filter_complex', filter_complex,
        '-map', '0:v',
        '-map', '[final_audio]',
        '-c:v', 'copy',
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
        '-shortest',
        str(final_output)
    ]
    subprocess.run(cmd, check=True)

    print("\n" + "=" * 60)
    print(f"DONE! Final output: {final_output}")
    print("=" * 60)

if __name__ == "__main__":
    main()