from __future__ import annotations

import argparse
import array
import json
import math
import re
import subprocess
import tempfile
import wave
from pathlib import Path

BOLUM3_DIR = Path("/Users/hakantatli/Video/bolum3")
SAHNE_DIR = BOLUM3_DIR / "Sahne"
AUDIO_DIR = BOLUM3_DIR / "audio_tr"
LINES_JSON = AUDIO_DIR / "test_s00_s04_lines.json"
OUT_MP4 = BOLUM3_DIR / "test_s00_s04_introlu.mp4"

FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg"
FFPROBE_BIN = "/opt/homebrew/bin/ffprobe"
SR = 48000
FPS = 24.0

VOCAL_EQ = (
    "highpass=f=70,equalizer=f=130:t=q:w=1.2:g=3.0,"
    "equalizer=f=320:t=q:w=1.4:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2.0,"
    "acompressor=threshold=-20dB:ratio=2.5:attack=15:release=180:makeup=2,"
    "loudnorm=I=-16:TP=-1.5:LRA=9"
)

# (scene_num, has_narrator, max_narr_sec, delay_ms, speech_start_sec, trim_1f, sfx_duck_db, duck_end_sec)
SCENE_CONFIGS = [
    (0, True, 10.75, 250, 11.54, False, -4.0, 11.15),
    (1, False, 0.0, 0, 4.05, False, 0.0, 0.0),
    (2, True, 4.10, 200, 4.57, False, 0.0, 0.0),
    (3, True, 7.50, 250, 8.50, False, -6.0, 7.90),
    (4, True, 6.60, 250, 7.25, True, 0.0, 0.0),
]


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [FFPROBE_BIN, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        text=True,
    ).strip()
    return float(out)


def detect_interior_silences(wav_path: Path, total_sec: float) -> list[tuple[float, float]]:
    proc = subprocess.run(
        [FFMPEG_BIN, "-hide_banner", "-i", str(wav_path), "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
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
            if 1.0 < mid_t < (total_sec - 1.0):
                gaps.append((mid_t, dur))
            cur_start = None
    return gaps


def split_doc_block(block_wav: Path, scene_nums: list[int]) -> dict[int, Path]:
    lines_map = json.loads(LINES_JSON.read_text(encoding="utf-8"))
    texts = [lines_map[str(s)] for s in scene_nums]
    total_sec = probe_duration(block_wav)
    gaps = detect_interior_silences(block_wav, total_sec)

    char_counts = [len(t) for t in texts]
    total_chars = sum(char_counts)
    cum = 0
    target_times = []
    for c in char_counts[:-1]:
        cum += c
        target_times.append((cum / total_chars) * total_sec)

    n_cuts = len(target_times)
    if len(gaps) < n_cuts:
        raise RuntimeError(f"Expected >= {n_cuts} interior silence gaps in {block_wav}, found {len(gaps)}")

    inf = 1e12
    m = len(gaps)
    dp = [[inf] * m for _ in range(n_cuts)]
    parent = [[-1] * m for _ in range(n_cuts)]

    for j, (mid_t, dur) in enumerate(gaps):
        dp[0][j] = (mid_t - target_times[0]) ** 2 - min(dur, 1.2) * 1.8

    for i in range(1, n_cuts):
        for j in range(i, m):
            mid_t, dur = gaps[j]
            cost = (mid_t - target_times[i]) ** 2 - min(dur, 1.2) * 1.8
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

    bounds = [0.0] + [gaps[j][0] for j in cut_indices] + [total_sec]
    out_paths: dict[int, Path] = {}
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
        out_paths[s_num] = out_wav
        print(f"Split S{s_num:02d} [{t0:.2f}s -> {t1:.2f}s] -> {out_wav.name} ({dur:.2f}s)")
    return out_paths


def compact_silence_wav(src_wav: Path, dst_wav: Path, max_gap_sec: float = 0.20) -> None:
    """Shorten internal pauses > max_gap_sec cleanly in mono PCM16 without altering pitch."""
    with wave.open(str(src_wav), "rb") as wf:
        sr = wf.getframerate()
        n_ch = wf.getnchannels()
        if n_ch != 1 or wf.getsampwidth() != 2:
            raise RuntimeError(f"Expected mono 16-bit PCM WAV: {src_wav}")
        samples = array.array("h")
        samples.frombytes(wf.readframes(wf.getnframes()))

    win = int(0.02 * sr)
    n_frames = len(samples) // win
    if n_frames < 4:
        dst_wav.write_bytes(src_wav.read_bytes())
        return

    rms_vals = []
    for k in range(n_frames):
        seg = samples[k * win : (k + 1) * win]
        rms = math.sqrt(sum(x * x for x in seg) / win) / 32768.0
        rms_vals.append(rms)

    thresh = max(0.004, max(rms_vals) * 0.03)
    sil = [r < thresh for r in rms_vals]
    keep_wins = max(1, int(round(max_gap_sec / 0.02)))

    out = array.array("h")
    idx = 0
    while idx < n_frames:
        if not sil[idx]:
            out.extend(samples[idx * win : (idx + 1) * win])
            idx += 1
        else:
            end_idx = idx
            while end_idx < n_frames and sil[end_idx]:
                end_idx += 1
            take = min(end_idx - idx, keep_wins)
            out.extend(samples[idx * win : (idx + take) * win])
            idx = end_idx
    if n_frames * win < len(samples):
        out.extend(samples[n_frames * win :])

    with wave.open(str(dst_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(out.tobytes())


def prepare_narrator_clip(raw_wav: Path, max_dur: float, work_dir: Path, scene_num: int) -> tuple[Path, float, float, float]:
    trimmed_wav = work_dir / f"narr_trim_s{scene_num:02d}.wav"
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-i", str(raw_wav),
            "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB:stop_periods=-1:stop_duration=0.12:stop_threshold=-42dB",
            "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(trimmed_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    compacted_wav = work_dir / f"narr_comp_s{scene_num:02d}.wav"
    compact_silence_wav(trimmed_wav, compacted_wav, max_gap_sec=0.20)
    raw_dur = probe_duration(compacted_wav)

    tempo = 1.0
    if raw_dur > max_dur:
        tempo = min(1.15, raw_dur / max_dur)
        if raw_dur / tempo > max_dur:
            raise RuntimeError(
                f"Scene {scene_num:02d} narrator too long ({raw_dur:.2f}s > {max_dur:.2f}s even at tempo={tempo:.2f})."
            )

    processed_wav = work_dir / f"narr_proc_s{scene_num:02d}.wav"
    af_parts = [f"atempo={tempo:.4f}"] if tempo > 1.0 else []
    af_parts.append(VOCAL_EQ)
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-i", str(compacted_wav),
            "-af", ",".join(af_parts),
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(processed_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    adj_dur = probe_duration(processed_wav)
    return processed_wav, raw_dur, adj_dur, tempo


def render_scene_preview(
    scene_num: int,
    has_narrator: bool,
    max_dur: float,
    delay_ms: int,
    speech_start: float,
    trim_first_frame: bool,
    sfx_duck_db: float,
    duck_end_sec: float,
    use_doc: bool,
    work_dir: Path,
) -> Path:
    src_mp4 = SAHNE_DIR / f"{scene_num:02d}.mp4"
    out_seg = work_dir / f"seg_s{scene_num:02d}.mp4"
    trim_offset = (1.0 / FPS) if trim_first_frame else 0.0
    trim_args = ["-ss", f"{trim_offset:.6f}"] if trim_first_frame else []

    if not has_narrator:
        clip_dur = probe_duration(src_mp4)
        print(f"S{scene_num:02d}: [NO NARRATOR] pure native dialogue ({clip_dur:.2f}s, char_speech@{speech_start:.2f}s)")
        subprocess.run(
            [
                FFMPEG_BIN, "-y",
                *trim_args, "-i", str(src_mp4),
                "-af", "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,alimiter=limit=0.89:attack=5:release=60",
                "-r", "24", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
                str(out_seg),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        return out_seg

    suffix = "_doc" if use_doc else ""
    raw_wav = AUDIO_DIR / f"narrator_s{scene_num:02d}{suffix}.wav"
    narr_wav, raw_dur, adj_dur, tempo = prepare_narrator_clip(raw_wav, max_dur, work_dir, scene_num)

    delay_sec = delay_ms / 1000.0
    narr_end = delay_sec + adj_dur
    eff_speech_start = max(0.0, speech_start - trim_offset)
    gap = eff_speech_start - narr_end

    print(
        f"S{scene_num:02d}: compacted={raw_dur:.2f}s tempo={tempo:.2f}x adj={adj_dur:.2f}s "
        f"| window=[{delay_sec:.2f}s -> {narr_end:.2f}s] | next_event@{eff_speech_start:.2f}s | gap={gap:.2f}s"
    )
    if gap < 0.25:
        raise RuntimeError(f"Scene {scene_num:02d} breathing gap too small ({gap:.2f}s < 0.25s).")

    native_filter = "[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    if sfx_duck_db < 0.0 and duck_end_sec > delay_sec:
        native_filter += (
            f",volume={sfx_duck_db}dB:enable='between(t,{delay_sec:.3f},{duck_end_sec:.3f})':eval=frame"
        )
    native_filter += "[nat]"

    narr_filter = (
        f"[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
        f"adelay={delay_ms}|{delay_ms},apad[narr]"
    )
    mix_filter = (
        f"{native_filter};{narr_filter};"
        "[nat][narr]amix=inputs=2:duration=first:normalize=0,"
        "alimiter=limit=0.89:attack=5:release=60[aout]"
    )

    subprocess.run(
        [
            FFMPEG_BIN, "-y",
            *trim_args, "-i", str(src_mp4),
            "-i", str(narr_wav),
            "-filter_complex", mix_filter,
            "-map", "0:v:0", "-map", "[aout]",
            "-r", "24", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
            str(out_seg),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return out_seg


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--doc-block", default=None, help="Path to Gemini TTS _doc block WAV to split into narrator_sNN_doc.wav")
    parser.add_argument("--use-doc", action="store_true", help="Use narrator_sNN_doc.wav splits")
    parser.add_argument("--split-only", action="store_true", help="Split doc block and exit for audio inspection")
    args = parser.parse_args()

    use_doc = args.use_doc or bool(args.doc_block)
    if args.doc_block:
        split_doc_block(Path(args.doc_block), [0, 2, 3, 4])
        if args.split_only:
            return

    with tempfile.TemporaryDirectory(prefix="b3_intro_doc_") as tmp:
        work_dir = Path(tmp)
        segs = [
            render_scene_preview(num, has_n, max_d, d_ms, sp_s, trim_1f, duck, duck_e, use_doc, work_dir)
            for num, has_n, max_d, d_ms, sp_s, trim_1f, duck, duck_e in SCENE_CONFIGS
        ]
        concat_txt = work_dir / "concat.txt"
        concat_txt.write_text("".join(f"file '{s}'\n" for s in segs), encoding="utf-8")
        subprocess.run(
            [
                FFMPEG_BIN, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
                "-c", "copy", str(OUT_MP4),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    dur = probe_duration(OUT_MP4)
    print(f"Wrote {OUT_MP4} ({dur:.2f}s, {OUT_MP4.stat().st_size / (1024 * 1024):.2f} MB)")


if __name__ == "__main__":
    main()
