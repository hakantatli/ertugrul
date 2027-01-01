import array
import json
import math
import re
import subprocess
import tempfile
import wave
from pathlib import Path

BOLUM8_DIR = Path("/Users/hakantatli/Video/bolum8")
BGM_DIR = Path("/Users/hakantatli/Video/bolum4/audio_tr/bgm")
DRY_MP4 = BOLUM8_DIR / "Bolum8_TR_Final.mp4"
DRY_NORM_WAV = BOLUM8_DIR / "mix_work" / "dry_mix_norm.wav"
TIMECODES_TXT = BOLUM8_DIR / "bolum8_timecodes.txt"
OUT_MP4 = BOLUM8_DIR / "Bolum8_TR_Final_Muzikli.mp4"

SR = 48000
FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

VOCAL_POCKET_EQ = "highpass=f=45,equalizer=f=1200:t=q:w=0.8:g=-4.5,lowpass=f=8000"
BGM_BASE_DB = -22.4
THEME_XFADE_SEC = 3.0
EDGE_FADE_SEC = 1.5

BGM_ARC_DEFS: list[tuple[int, int, str]] = [
    (0, 8, "bgm_theme2_tension.wav"),
    (9, 18, "bgm_theme1_winter_oba.wav"),
    (19, 27, "bgm_theme3b_aleppo.wav"),
    (28, 35, "bgm_theme3a_healing.wav"),
    (36, 44, "bgm_theme2_tension.wav"),
    (45, 49, "bgm_theme3b_aleppo.wav"),
    (50, 61, "bgm_theme2_tension.wav"),
]


def parse_scene_bounds(tc_path: Path) -> dict[int, tuple[float, float]]:
    bounds: dict[int, tuple[float, float]] = {}
    pat = re.compile(r"^S(\d+):\s+\d+:\d+\s+-\s+\d+:\d+\s+\(([\d.]+)s,")
    cursor = 0.0
    for line in tc_path.read_text(encoding="utf-8").splitlines():
        m = pat.match(line.strip())
        if not m:
            continue
        num = int(m.group(1))
        dur = float(m.group(2))
        bounds[num] = (cursor, cursor + dur)
        cursor += dur
    return bounds


def build_stereo_ambient_theme(
    wav_path: Path, target_samples: int, target_db: float, work_dir: Path, idx: int
) -> array.array:
    eq_wav = work_dir / f"bgm_eq_{idx}.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(wav_path),
            "-af", VOCAL_POCKET_EQ, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(eq_wav),
        ],
        check=True,
    )
    with wave.open(str(eq_wav), "rb") as wf:
        raw = array.array("h")
        raw.frombytes(wf.readframes(wf.getnframes()))

    n_pairs = len(raw) // 2
    rms = math.sqrt(sum(x * x for x in raw) / max(len(raw), 1)) / 32768.0
    max_abs = max((abs(x) for x in raw), default=1) / 32768.0
    gain = min((10.0 ** (target_db / 20.0)) / max(rms, 1e-6), 0.35 / max(max_abs, 1e-6))
    scaled = [int(max(-32767, min(32767, round(x * gain)))) for x in raw]

    xfade_pairs = min(int(0.25 * SR), n_pairs // 4)
    step = n_pairs - xfade_pairs
    out = [0.0] * (target_samples * 2)
    cur = 0
    first = True
    while cur < target_samples:
        avail = min(n_pairs, target_samples - cur)
        for p in range(avail):
            if not first and p < xfade_pairs:
                g_in = p / xfade_pairs
                g_old = 1.0 - g_in
                out[2 * (cur + p)] = out[2 * (cur + p)] * g_old + scaled[2 * p] * g_in
                out[2 * (cur + p) + 1] = out[2 * (cur + p) + 1] * g_old + scaled[2 * p + 1] * g_in
            else:
                out[2 * (cur + p)] += scaled[2 * p]
                out[2 * (cur + p) + 1] += scaled[2 * p + 1]
        cur += step
        first = False
    return array.array("h", (int(max(-32767, min(32767, round(v)))) for v in out))


def normalize_loudness(src_wav: Path, dst_wav: Path) -> str:
    p1 = subprocess.run(
        [
            FFMPEG, "-hide_banner", "-y", "-i", str(src_wav),
            "-af", "loudnorm=I=-14.0:TP=-1.0:LRA=11:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
    if not m:
        raise RuntimeError("Could not parse loudnorm pass-1 JSON")
    stats = json.loads(m.group(0))
    ln = (
        f"loudnorm=I=-14.0:TP=-1.0:LRA=11:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", "-i", str(src_wav), "-af", ln, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(dst_wav)],
        check=True,
    )
    return stats["input_i"]


def probe_duration(path: Path) -> float:
    pr = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(pr.stdout.strip())


def main() -> None:
    if not DRY_MP4.is_file():
        raise FileNotFoundError(DRY_MP4)
    if not DRY_NORM_WAV.is_file():
        raise FileNotFoundError(DRY_NORM_WAV)

    bounds = parse_scene_bounds(TIMECODES_TXT)
    with wave.open(str(DRY_NORM_WAV), "rb") as wf:
        n_pairs = wf.getnframes()

    with tempfile.TemporaryDirectory(prefix="b8_bgm_") as tmp:
        work_dir = Path(tmp)
        bed_f = [0.0] * (n_pairs * 2)
        xfade_p = int(THEME_XFADE_SEC * SR)

        for idx, (s_start, s_end, fname) in enumerate(BGM_ARC_DEFS):
            t0 = bounds[s_start][0]
            t1 = bounds[s_end][1]
            p0 = max(0, int(round(t0 * SR)) - (xfade_p // 2 if idx > 0 else 0))
            p1 = min(n_pairs, int(round(t1 * SR)) + (xfade_p // 2 if idx < len(BGM_ARC_DEFS) - 1 else 0))
            seg_len = p1 - p0
            if seg_len <= 0:
                continue
            seg = build_stereo_ambient_theme(BGM_DIR / fname, seg_len, BGM_BASE_DB, work_dir, idx)
            for p in range(seg_len):
                g = 1.0
                if idx > 0 and p < xfade_p:
                    g *= p / xfade_p
                if idx < len(BGM_ARC_DEFS) - 1 and p >= seg_len - xfade_p:
                    g *= (seg_len - 1 - p) / xfade_p
                bed_f[2 * (p0 + p)] += seg[2 * p] * g
                bed_f[2 * (p0 + p) + 1] += seg[2 * p + 1] * g

        edge_p = int(EDGE_FADE_SEC * SR)
        for p in range(min(edge_p, n_pairs)):
            g = p / edge_p
            bed_f[2 * p] *= g
            bed_f[2 * p + 1] *= g
            end_i = n_pairs - 1 - p
            bed_f[2 * end_i] *= g
            bed_f[2 * end_i + 1] *= g

        bed_pcm = array.array("h", (int(max(-32100, min(32100, round(v)))) for v in bed_f))
        bed_wav = work_dir / "bgm_bed.wav"
        with wave.open(str(bed_wav), "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(bed_pcm.tobytes())

        raw_mix = work_dir / "bgm_mix_raw.wav"
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error",
                "-i", str(DRY_NORM_WAV),
                "-i", str(bed_wav),
                "-filter_complex",
                "[0:a]asplit=2[dry_sc][dry_main];"
                "[1:a][dry_sc]sidechaincompress=threshold=0.03:ratio=2.8:attack=180:release=550:makeup=1[bgm_duck];"
                "[dry_main][bgm_duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[mix]",
                "-map", "[mix]", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(raw_mix),
            ],
            check=True,
        )

        norm_wav = work_dir / "bgm_mix_norm.wav"
        measured_i = normalize_loudness(raw_mix, norm_wav)
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error",
                "-i", str(DRY_MP4), "-i", str(norm_wav),
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
                "-movflags", "+faststart", "-shortest",
                str(OUT_MP4),
            ],
            check=True,
        )

    size_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"DONE! BGM master: {OUT_MP4} ({size_mb:.2f} MB, {probe_duration(OUT_MP4):.2f}s, measured_I={measured_i} -> -14.0 LUFS)")


if __name__ == "__main__":
    main()
