from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

AUDIO_DIR = Path("/Users/hakantatli/Video/bolum4/audio_tr")
LINES_JSON = AUDIO_DIR / "bolum4_narrator_lines.json"
FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg"
FFPROBE_BIN = "/opt/homebrew/bin/ffprobe"

DEFAULT_BLOCKS = [
    ("block_b4_01_doc.wav", [0, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    ("block_b4_02_doc.wav", [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]),
    ("block_b4_03_doc.wav", [21, 22, 23, 24, 25, 26, 27, 28, 29, 30]),
    ("block_b4_04_doc.wav", [31, 32, 33, 34, 35, 36, 37, 38, 39, 41]),
]


def probe_duration(path: Path) -> float:
    return float(
        subprocess.check_output(
            [FFPROBE_BIN, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            text=True,
        ).strip()
    )


def detect_interior_silences(wav_path: Path, start_offset: float, total_sec: float) -> list[tuple[float, float]]:
    proc = subprocess.run(
        [FFMPEG_BIN, "-hide_banner", "-i", str(wav_path), "-af", "silencedetect=noise=-38dB:d=0.16", "-f", "null", "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    gaps: list[tuple[float, float]] = []
    cur_start: float | None = None
    for line in proc.stderr.splitlines():
        ms = re.search(r"silence_start:\s*([0-9.]+)", line)
        if ms:
            cur_start = float(ms.group(1))
            continue
        me = re.search(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", line)
        if me and cur_start is not None:
            end_t = float(me.group(1))
            dur = float(me.group(2))
            mid_t = 0.5 * (cur_start + end_t)
            if (start_offset + 0.8) < mid_t < (total_sec - 0.8):
                gaps.append((mid_t, dur))
            cur_start = None
    return gaps


def split_block(block_wav: Path, scene_nums: list[int], start_offset: float = 0.0) -> list[tuple[int, float, int]]:
    lines_map = json.loads(LINES_JSON.read_text(encoding="utf-8"))
    texts = [lines_map[str(s)] for s in scene_nums]
    total_sec = probe_duration(block_wav)
    eff_sec = total_sec - start_offset
    gaps = detect_interior_silences(block_wav, start_offset, total_sec)

    char_counts = [len(t) for t in texts]
    total_chars = sum(char_counts)
    cum = 0
    target_times = []
    for c in char_counts[:-1]:
        cum += c
        target_times.append(start_offset + (cum / total_chars) * eff_sec)

    n_cuts = len(target_times)
    if len(gaps) < n_cuts:
        raise RuntimeError(f"{block_wav.name}: expected >= {n_cuts} gaps, found {len(gaps)}")

    inf = 1e12
    m = len(gaps)
    dp = [[inf] * m for _ in range(n_cuts)]
    parent = [[-1] * m for _ in range(n_cuts)]

    for j, (mid_t, dur) in enumerate(gaps):
        dp[0][j] = (mid_t - target_times[0]) ** 2 - min(dur, 1.2) * 3.0

    for i in range(1, n_cuts):
        for j in range(i, m):
            mid_t, dur = gaps[j]
            cost = (mid_t - target_times[i]) ** 2 - min(dur, 1.2) * 3.0
            for k in range(i - 1, j):
                if (mid_t - gaps[k][0]) < 1.2:
                    continue
                cand = dp[i - 1][k] + cost
                if cand < dp[i][j]:
                    dp[i][j] = cand
                    parent[i][j] = k

    last_j = min(range(m), key=lambda j: dp[n_cuts - 1][j])
    cut_indices = [last_j]
    cur = last_j
    for i in range(n_cuts - 1, 0, -1):
        cur = parent[i][cur]
        cut_indices.append(cur)
    cut_indices.reverse()

    bounds = [start_offset] + [gaps[j][0] for j in cut_indices] + [total_sec]
    results: list[tuple[int, float, int]] = []
    print(f"\n=== {block_wav.name} (total={total_sec:.2f}s, offset={start_offset:.2f}s) ===")
    for idx, s_num in enumerate(scene_nums):
        t0, t1 = bounds[idx], bounds[idx + 1]
        out_wav = AUDIO_DIR / f"narrator_s{s_num:02d}_doc.wav"
        subprocess.run(
            [
                FFMPEG_BIN, "-y", "-v", "error", "-ss", f"{t0:.4f}", "-to", f"{t1:.4f}", "-i", str(block_wav),
                "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB:stop_periods=-1:stop_duration=0.10:stop_threshold=-40dB",
                "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(out_wav),
            ],
            check=True,
        )
        dur = probe_duration(out_wav)
        cps = len(texts[idx]) / max(dur, 0.01)
        flag = "  [OUTLIER]" if cps < 10.0 or cps > 22.0 else ""
        print(f"  S{s_num:02d}: [{t0:6.2f}s -> {t1:6.2f}s] -> {out_wav.name} ({dur:5.2f}s, {cps:4.1f} ch/s){flag} | {texts[idx]}")
        results.append((s_num, dur, len(texts[idx])))
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--block", help="Single block WAV filename in audio_tr/")
    parser.add_argument("--scenes", nargs="+", type=int)
    parser.add_argument("--start-offset", type=float, default=0.0)
    args = parser.parse_args()

    all_rows: list[tuple[int, float, int]] = []
    if args.block:
        if not args.scenes:
            raise SystemExit("--scenes is required when --block is provided")
        all_rows.extend(split_block(AUDIO_DIR / args.block, args.scenes, start_offset=args.start_offset))
    else:
        for bname, snums in DEFAULT_BLOCKS:
            all_rows.extend(split_block(AUDIO_DIR / bname, snums, start_offset=args.start_offset))

    outliers = [(s, d, c, c / max(d, 0.01)) for s, d, c in all_rows if (c / max(d, 0.01)) < 10.0 or (c / max(d, 0.01)) > 22.0]
    print(f"\nSplit {len(all_rows)} files cleanly. Outliers={outliers}")


if __name__ == "__main__":
    main()
