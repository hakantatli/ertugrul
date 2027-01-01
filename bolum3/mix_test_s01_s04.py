from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

BOLUM3_DIR = Path("/Users/hakantatli/Video/bolum3")
SAHNE_DIR = BOLUM3_DIR / "Sahne"
AUDIO_DIR = BOLUM3_DIR / "audio_tr"
OUT_MP4 = BOLUM3_DIR / "test_s01_s04_anlaticili.mp4"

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

# (scene_num, max_narrator_sec, delay_ms, speech_start_sec, is_extend_trim_1f, sfx_duck_db, duck_end_sec)
SCENE_CONFIGS = [
    (1, 3.60, 150, 4.05, False, 0.0, 0.0),
    (2, 4.10, 200, 4.57, False, 0.0, 0.0),
    (3, 7.50, 250, 8.50, False, -6.0, 7.90),
    (4, 6.60, 250, 7.25, True, 0.0, 0.0),
]


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [FFPROBE_BIN, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        text=True,
    ).strip()
    return float(out)


def prepare_narrator_clip(raw_wav: Path, max_dur: float, work_dir: Path, scene_num: int) -> tuple[Path, float, float, float]:
    trimmed_wav = work_dir / f"narr_trim_s{scene_num:02d}.wav"
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-i", str(raw_wav),
            "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB:stop_periods=-1:stop_duration=0.12:stop_threshold=-42dB",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(trimmed_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    raw_dur = probe_duration(trimmed_wav)
    tempo = 1.0
    if raw_dur > max_dur:
        tempo = min(1.15, raw_dur / max_dur)
        if raw_dur / tempo > max_dur:
            raise RuntimeError(
                f"Scene {scene_num:02d} narrator too long ({raw_dur:.2f}s > {max_dur:.2f}s even at tempo={tempo:.2f}); shorten line."
            )

    processed_wav = work_dir / f"narr_proc_s{scene_num:02d}.wav"
    af_parts = [f"atempo={tempo:.4f}"] if tempo > 1.0 else []
    af_parts.append(VOCAL_EQ)
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-i", str(trimmed_wav),
            "-af", ",".join(af_parts),
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(processed_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    adj_dur = probe_duration(processed_wav)
    return processed_wav, raw_dur, adj_dur, tempo


def render_scene_preview(
    scene_num: int,
    max_dur: float,
    delay_ms: int,
    speech_start: float,
    trim_first_frame: bool,
    sfx_duck_db: float,
    duck_end_sec: float,
    work_dir: Path,
) -> Path:
    src_mp4 = SAHNE_DIR / f"{scene_num:02d}.mp4"
    raw_wav = AUDIO_DIR / f"narrator_s{scene_num:02d}.wav"
    narr_wav, raw_dur, adj_dur, tempo = prepare_narrator_clip(raw_wav, max_dur, work_dir, scene_num)

    delay_sec = delay_ms / 1000.0
    narr_end = delay_sec + adj_dur
    trim_offset = (1.0 / FPS) if trim_first_frame else 0.0
    eff_speech_start = max(0.0, speech_start - trim_offset)
    gap = eff_speech_start - narr_end

    print(
        f"S{scene_num:02d}: raw={raw_dur:.2f}s tempo={tempo:.2f}x adj={adj_dur:.2f}s "
        f"| window=[{delay_sec:.2f}s -> {narr_end:.2f}s] | char_speech@{eff_speech_start:.2f}s | gap={gap:.2f}s"
    )
    if gap < 0.25:
        raise RuntimeError(f"Scene {scene_num:02d} breathing gap too small ({gap:.2f}s < 0.25s).")

    out_seg = work_dir / f"seg_s{scene_num:02d}.mp4"
    trim_args = ["-ss", f"{trim_offset:.6f}"] if trim_first_frame else []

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
    with tempfile.TemporaryDirectory(prefix="b3_test_") as tmp:
        work_dir = Path(tmp)
        segs = [
            render_scene_preview(num, max_d, d_ms, sp_s, trim_1f, duck, duck_e, work_dir)
            for num, max_d, d_ms, sp_s, trim_1f, duck, duck_e in SCENE_CONFIGS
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
