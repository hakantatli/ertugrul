from __future__ import annotations

import array
import json
import math
import re
import subprocess
import tempfile
import wave
from pathlib import Path

BOLUM6_DIR = Path("/Users/hakantatli/Video/bolum6")
SAHNE_DIR = BOLUM6_DIR / "Sahne"
AUDIO_DIR = BOLUM6_DIR / "audio_tr"
BGM_DIR = Path("/Users/hakantatli/Video/bolum4/audio_tr/bgm")

TIMECODES_TXT = BOLUM6_DIR / "bolum6_timecodes.txt"
SPEECH_WINDOWS_TXT = AUDIO_DIR / "speech_windows.txt"
FINAL_DRY_MP4 = BOLUM6_DIR / "Bolum6_TR_Final.mp4"
FINAL_BGM_MP4 = BOLUM6_DIR / "Bolum6_TR_Final_Muzikli.mp4"

FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg"
FFPROBE_BIN = "/opt/homebrew/bin/ffprobe"
SR = 48000
FPS = 24.0
SAMPLES_PER_FRAME = SR // int(FPS)
assert SR % int(FPS) == 0

NO_NARRATOR_SCENES = {1, 6, 9, 11, 16, 20, 26, 32, 34, 36, 39, 40}
# S00 continues from Episode 5 S41, so keep frame 0 of S00 intact.
EXTEND_SCENES = {10, 11, 27, 40}
LEAD_SCENES = {12, 17, 18, 23, 24, 37}

MAX_TEMPO = 1.05
MAX_SILENT_STRETCH = 2.40
SCENE_MAX_STRETCH: dict[int, float] = {
    41: 2.80,
}

# Mute unwanted MiniMax artifacts inside specific scenes (duplicate tail, shout, baked-in music).
NAT_MUTE_WINDOWS: dict[int, list[tuple[float, float]]] = {
    2: [(7.45, 9.65)],     # brief non-Turkish combat shout
    4: [(7.35, 14.00)],    # Titus repeats his second sentence (stretched tail)
    12: [(11.70, 16.00)],  # baked-in dramatic music sting after dialogue
    39: [(7.60, 12.30)],   # baked-in music fade-in after dialogue
    40: [(8.20, 11.60)],   # baked-in music fade-in after dialogue
}

# Silent scenes where MiniMax baked in underscore music; replace with clean zero-music ambience from sibling clips.
CLEAN_AMBIENCE_REPLACE: dict[int, tuple[str, float, float, float]] = {
    # scene: (source_clip_name, start_sec, end_sec, gain_db)
    0: ("01.mp4", 0.4, 5.2, -3.0),     # night campfire & wind
    7: ("05.mp4", 0.5, 11.5, -9.0),    # snowy galloping hooves & wind
    8: ("11.mp4", 0.4, 10.8, -1.0),    # quiet cave fire & rain
    10: ("11.mp4", 0.4, 10.8, -1.0),   # quiet cave fire & rain
    13: ("16.mp4", 8.0, 11.8, -5.0),   # winter yurt hearth stillness
    14: ("16.mp4", 8.0, 11.8, -8.0),   # soft bedside hearth
    19: ("05.mp4", 0.5, 11.5, -10.0),  # canyon riding hooves & wind
    25: ("31.mp4", 0.5, 11.5, -3.0),   # quiet stone bazaar footsteps
    30: ("31.mp4", 0.5, 11.0, -6.0),   # twilight stone courtyard stillness
    38: ("35.mp4", 0.5, 12.0, -5.0),   # quiet candlelit room stillness
    41: ("31.mp4", 0.5, 11.5, -4.0),   # midnight stone palace echo
}

SFX_DUCK_DB: dict[int, float] = {
    2: -8.0,
    3: -7.0,
    5: -5.0,
    21: -7.0,
    22: -7.0,
    28: -7.0,
    41: -6.0,
}

VOCAL_POCKET_EQ = (
    "highpass=f=50,"
    "acompressor=threshold=-24dB:ratio=4:attack=30:release=300:makeup=4,"
    "dynaudnorm=f=400:g=15:p=0.9:m=6,"
    "alimiter=limit=0.55:attack=5:release=60:level=false,"
    "equalizer=f=1200:t=q:w=0.9:g=-3.5,"
    "lowpass=f=8500"
)
BGM_BASE_DB = -21.5
BGM_DUCK_GAIN = 0.72
DUCK_RAMP_SEC = 0.90
THEME_XFADE_SEC = 5.0
EDGE_FADE_SEC = 2.0

BGM_ARC_DEFS = [
    (0, 6, "bgm_theme2_tension.wav"),
    (7, 11, "bgm_theme3a_healing.wav"),
    (12, 18, "bgm_theme1_winter_oba.wav"),
    (19, 28, "bgm_theme2_tension.wav"),
    (29, 39, "bgm_theme3b_aleppo.wav"),
    (40, 41, "bgm_theme2_tension.wav"),
]

CHAR_SPEECH_INTERVALS: dict[int, tuple[float, float]] = {
    1: (5.80, 11.20),
    4: (3.10, 7.15),
    6: (2.40, 8.70),
    9: (3.60, 10.65),
    12: (4.45, 8.65),
    15: (0.65, 5.10),
    16: (0.45, 7.35),
    17: (7.05, 11.85),
    18: (7.35, 11.85),
    20: (6.30, 11.15),
    23: (7.40, 12.00),
    24: (7.90, 12.10),
    26: (6.20, 11.35),
    27: (2.95, 7.25),
    29: (0.85, 5.55),
    32: (2.45, 5.60),
    33: (0.15, 5.00),
    34: (1.85, 6.95),
    36: (8.15, 11.05),
    37: (7.15, 11.65),
    39: (2.95, 7.15),
    40: (4.55, 9.80),
}

VOCAL_EQ = (
    "highpass=f=70,equalizer=f=130:t=q:w=1.2:g=3.0,"
    "equalizer=f=320:t=q:w=1.4:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2.0,"
    "acompressor=threshold=-20dB:ratio=2.5:attack=15:release=180:makeup=2,"
    "loudnorm=I=-16:TP=-1.5:LRA=9"
)


def probe_duration(path: Path) -> float:
    return float(
        subprocess.check_output(
            [FFPROBE_BIN, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            text=True,
        ).strip()
    )


def probe_nb_frames(path: Path) -> int:
    return int(
        subprocess.check_output(
            [
                FFPROBE_BIN, "-v", "error", "-select_streams", "v:0",
                "-show_entries", "stream=nb_frames", "-of", "default=nw=1:nk=1", str(path),
            ],
            text=True,
        ).strip()
    )


def concat_pcm_wavs(wav_paths: list[Path], out_wav: Path) -> int:
    total_frames = 0
    with wave.open(str(out_wav), "wb") as dst:
        dst.setnchannels(2)
        dst.setsampwidth(2)
        dst.setframerate(SR)
        for wav_path in wav_paths:
            with wave.open(str(wav_path), "rb") as src:
                if src.getnchannels() != 2 or src.getsampwidth() != 2 or src.getframerate() != SR:
                    raise RuntimeError(f"Unexpected WAV format in {wav_path}")
                frames = src.getnframes()
                dst.writeframes(src.readframes(frames))
                total_frames += frames
    return total_frames


def compact_silence_wav(src_wav: Path, dst_wav: Path, max_gap_sec: float = 0.22) -> None:
    """Shorten internal pauses > max_gap_sec cleanly in mono 16-bit PCM without altering pitch."""
    with wave.open(str(src_wav), "rb") as wf:
        sr = wf.getframerate()
        if wf.getnchannels() != 1 or wf.getsampwidth() != 2:
            raise RuntimeError(f"Expected mono 16-bit PCM WAV: {src_wav}")
        samples = array.array("h")
        samples.frombytes(wf.readframes(wf.getnframes()))

    win = int(0.02 * sr)
    n_frames = len(samples) // win
    if n_frames < 4:
        dst_wav.write_bytes(src_wav.read_bytes())
        return

    rms_vals = [
        math.sqrt(sum(x * x for x in samples[k * win : (k + 1) * win]) / win) / 32768.0
        for k in range(n_frames)
    ]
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


def prepare_narrator(scene_num: int, work_dir: Path, max_dur_opt: float | None = None) -> tuple[Path, float, float]:
    stem = f"narrator_s{scene_num:02d}_doc"
    raw_wav = AUDIO_DIR / f"{stem}.wav"
    if not raw_wav.is_file():
        raise FileNotFoundError(f"Missing narrator WAV: {raw_wav}")

    trimmed = work_dir / f"n_trim_{stem}.wav"
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(raw_wav),
            "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-42dB:stop_periods=-1:stop_duration=0.12:stop_threshold=-42dB",
            "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(trimmed),
        ],
        check=True,
    )
    compacted = work_dir / f"n_comp_{stem}.wav"
    compact_silence_wav(trimmed, compacted, max_gap_sec=0.22)
    comp_dur = probe_duration(compacted)

    tempo = 1.0
    if max_dur_opt is not None and comp_dur > max_dur_opt:
        tempo = min(MAX_TEMPO, comp_dur / max_dur_opt)
        if comp_dur / tempo > max_dur_opt + 0.05:
            raise RuntimeError(
                f"Scene {scene_num:02d} narrator exceeds budget ({comp_dur:.2f}s > {max_dur_opt:.2f}s even at {MAX_TEMPO:.2f}x)."
            )

    proc_wav = work_dir / f"n_proc_{stem}.wav"
    af_parts = [f"atempo={tempo:.4f}"] if tempo > 1.0 else []
    af_parts.append(VOCAL_EQ)
    est_dur = comp_dur / tempo
    if est_dur > 0.1:
        af_parts.append("afade=t=in:st=0:d=0.015")
        af_parts.append(f"afade=t=out:st={max(0.0, est_dur - 0.025):.3f}:d=0.025")
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(compacted),
            "-af", ",".join(af_parts),
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(proc_wav),
        ],
        check=True,
    )
    return proc_wav, probe_duration(proc_wav), tempo


def encode_video_simple(src_mp4: Path, out_mp4: Path, start_f: int, fade_out_dur: float | None = None) -> int:
    vf_parts: list[str] = []
    if start_f > 0:
        vf_parts.extend([f"trim=start_frame={start_f}", "setpts=PTS-STARTPTS"])
    if fade_out_dur is not None:
        vf_parts.append(f"fade=t=out:st={fade_out_dur - 1.0:.3f}:d=1.000")
    vf_args = ["-vf", ",".join(vf_parts)] if vf_parts else []
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_mp4),
            *vf_args, "-an", "-r", "24", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-video_track_timescale", "12288", str(out_mp4),
        ],
        check=True,
    )
    return probe_nb_frames(out_mp4)


def build_split_video(
    src_mp4: Path,
    out_mp4: Path,
    start_f: int,
    split_rel_f: int,
    stretch: float,
    stretch_head: bool,
) -> int:
    cut_f = start_f + split_rel_f
    if stretch_head:
        fg = (
            f"[0:v]split=2[va0][vb0];"
            f"[va0]trim=start_frame={start_f}:end_frame={cut_f},"
            f"setpts=(PTS-STARTPTS)*{stretch:.6f},"
            f"framerate=fps=24:interp_start=0:interp_end=255:scene=100[va];"
            f"[vb0]trim=start_frame={cut_f},setpts=PTS-STARTPTS[vb];"
            f"[va][vb]concat=n=2:v=1:a=0[vout]"
        )
    else:
        fg = (
            f"[0:v]split=2[va0][vb0];"
            f"[va0]trim=start_frame={start_f}:end_frame={cut_f},setpts=PTS-STARTPTS[va];"
            f"[vb0]trim=start_frame={cut_f},"
            f"setpts=(PTS-STARTPTS)*{stretch:.6f},"
            f"framerate=fps=24:interp_start=0:interp_end=255:scene=100[vb];"
            f"[va][vb]concat=n=2:v=1:a=0[vout]"
        )
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_mp4),
            "-filter_complex", fg, "-map", "[vout]", "-an", "-r", "24",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-video_track_timescale", "12288", str(out_mp4),
        ],
        check=True,
    )
    return probe_nb_frames(out_mp4)


def build_split_nat_graph(
    start_s: int,
    split_s: int,
    a_samples: int,
    b_samples: int,
    stretch: float,
    stretch_head: bool,
) -> str:
    base = f"[0:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,asplit=2[aa0][ab0];"
    rate = 1.0 / stretch
    tempo_parts: list[str] = []
    while rate < 0.5:
        tempo_parts.append("atempo=0.5")
        rate *= 2.0
    tempo_parts.append(f"atempo={rate:.6f}")
    tempo_str = ",".join(tempo_parts)
    if stretch_head:
        a_chain = (
            f"[aa0]atrim=start_sample={start_s}:end_sample={split_s},asetpts=PTS-STARTPTS,"
            f"{tempo_str},apad,atrim=0:end_sample={a_samples},asetpts=PTS-STARTPTS[aa];"
        )
        b_chain = (
            f"[ab0]atrim=start_sample={split_s},asetpts=PTS-STARTPTS,"
            f"apad,atrim=0:end_sample={b_samples},asetpts=PTS-STARTPTS[ab];"
        )
    else:
        a_chain = (
            f"[aa0]atrim=start_sample={start_s}:end_sample={split_s},asetpts=PTS-STARTPTS,"
            f"apad,atrim=0:end_sample={a_samples},asetpts=PTS-STARTPTS[aa];"
        )
        b_chain = (
            f"[ab0]atrim=start_sample={split_s},asetpts=PTS-STARTPTS,"
            f"{tempo_str},apad,atrim=0:end_sample={b_samples},asetpts=PTS-STARTPTS[ab];"
        )
    return f"{base}{a_chain}{b_chain}[aa][ab]concat=n=2:v=0:a=1[nat0];"


def normalize_master_audio(src_wav: Path, dst_wav: Path, total_samples: int) -> None:
    pass1 = subprocess.run(
        [
            FFMPEG_BIN, "-y", "-hide_banner", "-i", str(src_wav),
            "-af", "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    matches = re.findall(r"\{[^{}]*\}", pass1.stderr, re.S)
    if not matches:
        raise RuntimeError(f"Failed to parse loudnorm stats from stderr:\n{pass1.stderr[-500:]}")
    m = json.loads(matches[-1])
    af_pass2 = (
        f"loudnorm=I=-14:TP=-2.0:LRA=11"
        f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
        f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
        f":offset={m['target_offset']}:linear=true,"
        f"aresample=192000,"
        f"alimiter=limit=0.79:attack=1:release=50:level=false:latency=true,"
        f"aresample={SR},"
        f"apad=whole_len={total_samples},atrim=end_sample={total_samples}"
    )
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_wav),
            "-af", af_pass2, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(dst_wav),
        ],
        check=True,
    )


def build_nat_edge_filters(s_num: int, out_dur: float) -> list[str]:
    filters: list[str] = []
    if s_num in {3, 15, 21, 22, 28, 33}:
        filters.append("afade=t=in:st=0:d=0.04")
    else:
        filters.extend(["volume=0:enable='lt(t,0.22)'", "afade=t=in:st=0.22:d=0.08"])

    if s_num == 41:
        filters.append(f"afade=t=out:st={out_dur - 1.0:.3f}:d=1.000")
    elif s_num in {3, 5, 11, 35, 38}:
        filters.append(f"afade=t=out:st={out_dur - 0.06:.3f}:d=0.06")
    else:
        filters.extend(
            [
                f"afade=t=out:st={out_dur - 0.25:.3f}:d=0.20",
                f"volume=0:enable='gt(t,{out_dur - 0.05:.3f})'",
            ]
        )
    return filters


def build_stereo_ambient_theme(wav_path: Path, target_samples: int, target_db: float, work_dir: Path, idx: int) -> array.array:
    eq_wav = work_dir / f"bgm_eq_{idx}.wav"
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(wav_path),
            "-af", VOCAL_POCKET_EQ, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(eq_wav),
        ],
        check=True,
    )
    with wave.open(str(eq_wav), "rb") as wf:
        raw = array.array("h")
        raw.frombytes(wf.readframes(wf.getnframes()))

    n_pairs = len(raw) // 2
    rms = math.sqrt(sum(x * x for x in raw) / max(len(raw), 1)) / 32768.0
    gain = (10.0 ** (target_db / 20.0)) / max(rms, 1e-6)

    scaled = [int(max(-32767, min(32767, round(x * gain)))) for x in raw]
    xfade_pairs = min(int(2.0 * SR), n_pairs // 4)
    step = n_pairs - xfade_pairs

    out = [0.0] * (target_samples * 2)
    cur = 0
    first = True
    while cur < target_samples:
        avail = min(n_pairs, target_samples - cur)
        for p in range(avail):
            if not first and p < xfade_pairs:
                ang = (p / xfade_pairs) * (math.pi * 0.5)
                g_in = math.sin(ang)
                g_old = math.cos(ang)
                out[2 * (cur + p)] = out[2 * (cur + p)] * g_old + scaled[2 * p] * g_in
                out[2 * (cur + p) + 1] = out[2 * (cur + p) + 1] * g_old + scaled[2 * p + 1] * g_in
            else:
                out[2 * (cur + p)] += scaled[2 * p]
                out[2 * (cur + p) + 1] += scaled[2 * p + 1]
        cur += step
        first = False
    return array.array("h", (int(max(-32767, min(32767, round(v)))) for v in out))


def mix_bgm_onto_video(
    video_only_mp4: Path,
    dry_norm_wav: Path,
    out_mp4: Path,
    scene_bounds: dict[int, tuple[float, float]],
    speech_windows: list[tuple[float, float]],
    work_dir: Path,
    total_samples: int,
) -> None:
    with wave.open(str(dry_norm_wav), "rb") as wf:
        dry_pcm = array.array("h")
        dry_pcm.frombytes(wf.readframes(wf.getnframes()))
    n_pairs = len(dry_pcm) // 2

    bed_f = [0.0] * (n_pairs * 2)
    xfade_p = int(THEME_XFADE_SEC * SR)
    for idx, (s_start, s_end, fname) in enumerate(BGM_ARC_DEFS):
        t0 = scene_bounds[s_start][0]
        t1 = scene_bounds[s_end][1]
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

    block_sz = int(0.02 * SR)
    n_blocks = (n_pairs + block_sz - 1) // block_sz
    mask = [0.0] * n_blocks
    for w0, w1 in speech_windows:
        b0 = max(0, int(w0 / 0.02))
        b1 = min(n_blocks, int(math.ceil(w1 / 0.02)))
        for b in range(b0, b1):
            mask[b] = 1.0

    ramp_blocks = max(1, int(round(DUCK_RAMP_SEC / 0.02)))
    half = ramp_blocks // 2
    smooth_mask = [0.0] * n_blocks
    for b in range(n_blocks):
        lo = max(0, b - half)
        hi = min(n_blocks, b + half + 1)
        avg = sum(mask[lo:hi]) / (hi - lo)
        smooth_mask[b] = min(1.0, avg * 1.4)

    mix_pcm = array.array("h", [0] * (n_pairs * 2))
    for p in range(n_pairs):
        b = min(n_blocks - 1, p // block_sz)
        duck = 1.0 - smooth_mask[b] * (1.0 - BGM_DUCK_GAIN)
        l_val = dry_pcm[2 * p] + bed_f[2 * p] * duck
        r_val = dry_pcm[2 * p + 1] + bed_f[2 * p + 1] * duck
        mix_pcm[2 * p] = int(max(-32100, min(32100, round(l_val))))
        mix_pcm[2 * p + 1] = int(max(-32100, min(32100, round(r_val))))

    raw_bgm_wav = work_dir / "bgm_raw_master.wav"
    with wave.open(str(raw_bgm_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(mix_pcm.tobytes())

    norm_bgm_wav = work_dir / "bgm_norm_master.wav"
    normalize_master_audio(raw_bgm_wav, norm_bgm_wav, total_samples)
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(video_only_mp4), "-i", str(norm_bgm_wav),
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-movflags", "+faststart", str(out_mp4),
        ],
        check=True,
    )


def build_clean_ambience_wav(
    src_name: str,
    t0: float,
    t1: float,
    gain_db: float,
    target_samples: int,
    out_wav: Path,
) -> None:
    """Loop a clean zero-music ambience segment from a sibling clip to exact target_samples."""
    src_path = SAHNE_DIR / src_name
    tmp_seg = out_wav.with_suffix(".seg.wav")
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}",
            "-i", str(src_path), "-vn",
            "-af", f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,volume={gain_db:.1f}dB",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(tmp_seg),
        ],
        check=True,
    )
    with wave.open(str(tmp_seg), "rb") as wf:
        raw = array.array("h")
        raw.frombytes(wf.readframes(wf.getnframes()))
    n_pairs = len(raw) // 2
    xfade_p = min(int(0.4 * SR), n_pairs // 4)
    step = max(1, n_pairs - xfade_p)
    out = [0.0] * (target_samples * 2)
    cur = 0
    first = True
    while cur < target_samples:
        avail = min(n_pairs, target_samples - cur)
        for p in range(avail):
            if not first and p < xfade_p:
                ang = (p / xfade_p) * (math.pi * 0.5)
                g_in, g_old = math.sin(ang), math.cos(ang)
                out[2 * (cur + p)] = out[2 * (cur + p)] * g_old + raw[2 * p] * g_in
                out[2 * (cur + p) + 1] = out[2 * (cur + p) + 1] * g_old + raw[2 * p + 1] * g_in
            else:
                out[2 * (cur + p)] += raw[2 * p]
                out[2 * (cur + p) + 1] += raw[2 * p + 1]
        cur += step
        first = False
    pcm = array.array("h", (int(max(-32767, min(32767, round(v)))) for v in out))
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    tmp_seg.unlink(missing_ok=True)


def main() -> None:
    import sys
    with_bgm = "--with-bgm" in sys.argv
    with tempfile.TemporaryDirectory(prefix="b6_final_") as tmp:
        work_dir = Path(tmp)
        vsegs: list[Path] = []
        asegs: list[Path] = []
        timecode_lines: list[str] = []
        speech_windows: list[tuple[float, float]] = []
        scene_bounds: dict[int, tuple[float, float]] = {}

        t_cursor = 0.0
        for s_num in range(42):
            src_mp4 = SAHNE_DIR / f"{s_num:02d}.mp4"
            if not src_mp4.is_file():
                raise FileNotFoundError(f"Missing rendered clip: {src_mp4}")

            src_frames = probe_nb_frames(src_mp4)
            is_ext = s_num in EXTEND_SCENES
            start_f = 1 if is_ext else 0
            base_frames = src_frames - start_f
            base_dur = base_frames / FPS
            trim_offset = start_f / FPS
            start_s = start_f * SAMPLES_PER_FRAME
            max_stretch = SCENE_MAX_STRETCH.get(s_num, MAX_SILENT_STRETCH)

            vseg = work_dir / f"vseg_{s_num:02d}.mp4"
            aseg = work_dir / f"aseg_{s_num:02d}.wav"
            tail_af = "alimiter=limit=0.89:attack=5:release=60:latency=1,apad,atrim=0:end_sample={samples}"

            if s_num in NO_NARRATOR_SCENES:
                actual_frames = encode_video_simple(src_mp4, vseg, start_f)
                if actual_frames != base_frames:
                    raise RuntimeError(f"Scene {s_num:02d} video frames {actual_frames} != {base_frames}")
                out_dur = actual_frames / FPS
                target_samples = actual_frames * SAMPLES_PER_FRAME

                if s_num in CHAR_SPEECH_INTERVALS:
                    c0, c1 = CHAR_SPEECH_INTERVALS[s_num]
                    c0_adj = max(0.0, c0 - trim_offset)
                    c1_adj = min(out_dur, c1 - trim_offset)
                    speech_windows.append((t_cursor + c0_adj, t_cursor + c1_adj))
                    label = f"char@{c0_adj:.2f}->{c1_adj:.2f}s"
                else:
                    label = "silent ambient/music peak"

                print(f"S{s_num:02d} [PURE ]: dur={out_dur:5.2f}s (1.00x) | {label}", flush=True)
                nat_chain = f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"
                if start_s > 0:
                    nat_chain += f",atrim=start_sample={start_s},asetpts=PTS-STARTPTS"
                nat_chain += "," + ",".join(
                    [f"volume=0:enable='between(t,{m0:.3f},{m1:.3f})'" for m0, m1 in NAT_MUTE_WINDOWS.get(s_num, [])]
                    + build_nat_edge_filters(s_num, out_dur)
                )
                subprocess.run(
                    [
                        FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_mp4),
                        "-vn", "-af", f"{nat_chain},{tail_af.format(samples=target_samples)}",
                        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(aseg),
                    ],
                    check=True,
                )
            else:
                narr_wav, narr_dur, tempo = prepare_narrator(s_num, work_dir)
                nat_post_filters: list[str] = []

                if s_num not in CHAR_SPEECH_INTERVALS:
                    pos_label = "MONTG"
                    delay_sec = 0.35
                    end_pad = 1.25 if s_num == 41 else 0.70
                    needed_dur = delay_sec + narr_dur + end_pad
                    stretch = 1.0 if needed_dur <= base_dur else min(max_stretch, needed_dur / base_dur)

                    if stretch > 1.005:
                        vf_str = (
                            f"trim=start_frame={start_f},setpts=(PTS-STARTPTS)*{stretch:.6f},"
                            f"framerate=fps=24:interp_start=0:interp_end=255:scene=100"
                        )
                        if s_num == 41:
                            vseg_pre = work_dir / f"vseg_{s_num:02d}_pre.mp4"
                            subprocess.run(
                                [
                                    FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_mp4),
                                    "-vf", vf_str, "-an", "-r", "24", "-c:v", "libx264", "-preset", "medium",
                                    "-crf", "18", "-pix_fmt", "yuv420p", "-video_track_timescale", "12288", str(vseg_pre),
                                ],
                                check=True,
                            )
                            actual_frames = encode_video_simple(
                                vseg_pre, vseg, start_f=0, fade_out_dur=probe_nb_frames(vseg_pre) / FPS
                            )
                        else:
                            subprocess.run(
                                [
                                    FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_mp4),
                                    "-vf", vf_str, "-an", "-r", "24", "-c:v", "libx264", "-preset", "medium",
                                    "-crf", "18", "-pix_fmt", "yuv420p", "-video_track_timescale", "12288", str(vseg),
                                ],
                                check=True,
                            )
                            actual_frames = probe_nb_frames(vseg)
                    else:
                        actual_frames = encode_video_simple(
                            src_mp4, vseg, start_f, fade_out_dur=base_dur if s_num == 41 else None
                        )

                    out_dur = actual_frames / FPS
                    target_samples = actual_frames * SAMPLES_PER_FRAME
                    nat_prefix = f"[0:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"
                    if start_s > 0:
                        nat_prefix += f",atrim=start_sample={start_s},asetpts=PTS-STARTPTS"
                    if stretch > 1.005:
                        nat_prefix += f",atempo={1.0 / stretch:.6f}"
                    nat_graph = f"{nat_prefix}[nat0];"

                    req_pad = 1.05 if s_num == 41 else 0.50
                    if delay_sec + narr_dur > out_dur - req_pad:
                        narr_wav, narr_dur, tempo = prepare_narrator(
                            s_num, work_dir, max_dur_opt=out_dur - delay_sec - req_pad
                        )
                    margin = out_dur - (delay_sec + narr_dur)

                elif s_num in LEAD_SCENES:
                    pos_label = "LEAD "
                    c0, c1 = CHAR_SPEECH_INTERVALS[s_num]
                    c0_adj = max(0.0, c0 - trim_offset)
                    c1_adj = min(base_dur, c1 - trim_offset)
                    split_rel_f = max(12, int(math.floor((c0_adj - 0.30) * FPS)))
                    split_t = split_rel_f / FPS
                    split_s = (start_f + split_rel_f) * SAMPLES_PER_FRAME
                    delay_sec = 0.30
                    needed_c0 = delay_sec + narr_dur + 0.45

                    if needed_c0 <= c0_adj:
                        stretch = 1.0
                        actual_frames = encode_video_simple(src_mp4, vseg, start_f)
                        out_dur = actual_frames / FPS
                        target_samples = actual_frames * SAMPLES_PER_FRAME
                        actual_c0, actual_c1 = c0_adj, c1_adj
                        nat_chain = f"[0:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"
                        if start_s > 0:
                            nat_chain += f",atrim=start_sample={start_s},asetpts=PTS-STARTPTS"
                        nat_graph = f"{nat_chain}[nat0];"
                    else:
                        stretch = min(max_stretch, (split_t + (needed_c0 - c0_adj)) / split_t)
                        actual_frames = build_split_video(src_mp4, vseg, start_f, split_rel_f, stretch, stretch_head=True)
                        out_dur = actual_frames / FPS
                        b_frames = base_frames - split_rel_f
                        a_frames = actual_frames - b_frames
                        target_samples = actual_frames * SAMPLES_PER_FRAME
                        nat_graph = build_split_nat_graph(
                            start_s, split_s, a_frames * SAMPLES_PER_FRAME, b_frames * SAMPLES_PER_FRAME, stretch, stretch_head=True
                        )
                        shift = (a_frames - split_rel_f) / FPS
                        actual_c0, actual_c1 = c0_adj + shift, c1_adj + shift

                    if delay_sec + narr_dur > actual_c0 - 0.35:
                        narr_wav, narr_dur, tempo = prepare_narrator(
                            s_num, work_dir, max_dur_opt=actual_c0 - delay_sec - 0.35
                        )
                    margin = actual_c0 - (delay_sec + narr_dur)
                    speech_windows.append((t_cursor + actual_c0, t_cursor + actual_c1))

                else:
                    pos_label = "TRAIL"
                    c0, c1 = CHAR_SPEECH_INTERVALS[s_num]
                    c0_adj = max(0.0, c0 - trim_offset)
                    c1_adj = min(base_dur, c1 - trim_offset)
                    split_rel_f = min(base_frames - 12, int(math.ceil((c1_adj + 0.25) * FPS)))
                    split_t = split_rel_f / FPS
                    split_s = (start_f + split_rel_f) * SAMPLES_PER_FRAME
                    delay_sec = c1_adj + 0.40
                    needed_dur = delay_sec + narr_dur + 0.65

                    if needed_dur <= base_dur:
                        stretch = 1.0
                        actual_frames = encode_video_simple(src_mp4, vseg, start_f)
                        out_dur = actual_frames / FPS
                        target_samples = actual_frames * SAMPLES_PER_FRAME
                        nat_chain = f"[0:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"
                        if start_s > 0:
                            nat_chain += f",atrim=start_sample={start_s},asetpts=PTS-STARTPTS"
                        nat_graph = f"{nat_chain}[nat0];"
                    else:
                        stretch = min(max_stretch, (needed_dur - split_t) / (base_dur - split_t))
                        actual_frames = build_split_video(src_mp4, vseg, start_f, split_rel_f, stretch, stretch_head=False)
                        out_dur = actual_frames / FPS
                        a_frames = split_rel_f
                        b_frames = actual_frames - a_frames
                        target_samples = actual_frames * SAMPLES_PER_FRAME
                        nat_graph = build_split_nat_graph(
                            start_s, split_s, a_frames * SAMPLES_PER_FRAME, b_frames * SAMPLES_PER_FRAME, stretch, stretch_head=False
                        )

                    if delay_sec + narr_dur > out_dur - 0.50:
                        narr_wav, narr_dur, tempo = prepare_narrator(
                            s_num, work_dir, max_dur_opt=out_dur - delay_sec - 0.50
                        )
                    margin = out_dur - (delay_sec + narr_dur)
                    speech_windows.append((t_cursor + c0_adj, t_cursor + c1_adj))

                narr_end = delay_sec + narr_dur
                delay_ms = int(round(delay_sec * 1000))
                speech_windows.append((t_cursor + delay_sec, t_cursor + narr_end))

                for m0, m1 in NAT_MUTE_WINDOWS.get(s_num, []):
                    nat_post_filters.append(f"volume=0:enable='between(t,{m0:.3f},{m1:.3f})'")

                duck_db = SFX_DUCK_DB.get(s_num, 0.0)
                if duck_db < 0.0:
                    duck_end = min(out_dur - 0.10, narr_end + 0.25)
                    nat_post_filters.append(f"volume={duck_db}dB:enable='between(t,{delay_sec:.3f},{duck_end:.3f})':eval=frame")
                nat_post_filters.extend(build_nat_edge_filters(s_num, out_dur))

                nat_post = ",".join(nat_post_filters) if nat_post_filters else "anull"
                if s_num in CLEAN_AMBIENCE_REPLACE:
                    amb_src, amb_t0, amb_t1, amb_db = CLEAN_AMBIENCE_REPLACE[s_num]
                    amb_wav = work_dir / f"amb_clean_{s_num:02d}.wav"
                    build_clean_ambience_wav(amb_src, amb_t0, amb_t1, amb_db, target_samples, amb_wav)
                    amb_filter = (
                        f"[0:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,"
                        f"{nat_post}[nat];"
                        f"[1:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,"
                        f"adelay={delay_ms}|{delay_ms},apad[narr];"
                        f"[nat][narr]amix=inputs=2:duration=first:normalize=0,{tail_af.format(samples=target_samples)}[aout]"
                    )
                    subprocess.run(
                        [
                            FFMPEG_BIN, "-y", "-v", "error", "-i", str(amb_wav), "-i", str(narr_wav),
                            "-filter_complex", amb_filter, "-map", "[aout]",
                            "-vn", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(aseg),
                        ],
                        check=True,
                    )
                else:
                    filter_complex = (
                        f"{nat_graph}"
                        f"[nat0]{nat_post}[nat];"
                        f"[1:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,"
                        f"adelay={delay_ms}|{delay_ms},apad[narr];"
                        f"[nat][narr]amix=inputs=2:duration=first:normalize=0,{tail_af.format(samples=target_samples)}[aout]"
                    )
                    subprocess.run(
                        [
                            FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_mp4), "-i", str(narr_wav),
                            "-filter_complex", filter_complex, "-map", "[aout]",
                            "-vn", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(aseg),
                        ],
                        check=True,
                    )
                print(
                    f"S{s_num:02d} [{pos_label}]: dur={out_dur:5.2f}s (st={stretch:.2f}x) | "
                    f"narr={narr_dur:4.2f}s ({tempo:.2f}x) [{delay_sec:5.2f}->{narr_end:5.2f}] | margin={margin:4.2f}s",
                    flush=True,
                )

            with wave.open(str(aseg), "rb") as wf:
                if wf.getnframes() != target_samples:
                    raise RuntimeError(f"Scene {s_num:02d} audio samples {wf.getnframes()} != {target_samples}")

            scene_bounds[s_num] = (t_cursor, t_cursor + out_dur)
            timecode_lines.append(
                f"S{s_num:02d} | {'Extend' if is_ext else 'Base':6s} | {t_cursor:7.3f}s -> {t_cursor + out_dur:7.3f}s ({out_dur:.3f}s)"
            )
            t_cursor += out_dur
            vsegs.append(vseg)
            asegs.append(aseg)

        TIMECODES_TXT.write_text("\n".join(timecode_lines) + "\n", encoding="utf-8")
        AUDIO_DIR.mkdir(parents=True, exist_ok=True)
        SPEECH_WINDOWS_TXT.write_text(
            "".join(f"{a:.3f} {b:.3f}\n" for a, b in sorted(speech_windows)),
            encoding="utf-8",
        )

        video_only_mp4 = work_dir / "video_only.mp4"
        vconcat_txt = work_dir / "vconcat.txt"
        vconcat_txt.write_text("".join(f"file '{v}'\n" for v in vsegs), encoding="utf-8")
        subprocess.run(
            [FFMPEG_BIN, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(vconcat_txt), "-c:v", "copy", str(video_only_mp4)],
            check=True,
        )

        dry_raw_concat_wav = work_dir / "dry_raw_concat.wav"
        total_audio_samples = concat_pcm_wavs(asegs, dry_raw_concat_wav)
        total_video_frames = probe_nb_frames(video_only_mp4)
        if total_audio_samples != total_video_frames * SAMPLES_PER_FRAME:
            raise RuntimeError(
                f"Master sample mismatch: audio={total_audio_samples} != video={total_video_frames * SAMPLES_PER_FRAME}"
            )

        dry_norm_wav = work_dir / "dry_norm.wav"
        normalize_master_audio(dry_raw_concat_wav, dry_norm_wav, total_audio_samples)
        subprocess.run(
            [
                FFMPEG_BIN, "-y", "-v", "error", "-i", str(video_only_mp4), "-i", str(dry_norm_wav),
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-movflags", "+faststart", str(FINAL_DRY_MP4),
            ],
            check=True,
        )
        total_dur = total_video_frames / FPS
        mb = FINAL_DRY_MP4.stat().st_size / (1024 * 1024)
        print(f"Wrote {FINAL_DRY_MP4} ({total_dur:.2f}s, {total_video_frames}f, {mb:.2f} MB)", flush=True)

        if with_bgm:
            mix_bgm_onto_video(
                video_only_mp4,
                dry_norm_wav,
                FINAL_BGM_MP4,
                scene_bounds,
                speech_windows,
                work_dir,
                total_audio_samples,
            )
            bgm_mb = FINAL_BGM_MP4.stat().st_size / (1024 * 1024)
            print(f"Wrote {FINAL_BGM_MP4} ({total_dur:.2f}s, {total_video_frames}f, {bgm_mb:.2f} MB)", flush=True)


if __name__ == "__main__":
    main()
