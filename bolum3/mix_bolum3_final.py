from __future__ import annotations

import array
import math
import re
import subprocess
import tempfile
import wave
from pathlib import Path

BOLUM3_DIR = Path("/Users/hakantatli/Video/bolum3")
BOLUM2_AUDIO_DIR = Path("/Users/hakantatli/Video/bolum2/audio_tr")
SAHNE_DIR = BOLUM3_DIR / "Sahne"
AUDIO_DIR = BOLUM3_DIR / "audio_tr"
SCRIPT_MD = BOLUM3_DIR / "ertugrul-bolum3-comfy-16x9-8.5dk.md"

TIMECODES_TXT = BOLUM3_DIR / "bolum3_timecodes.txt"
SPEECH_WINDOWS_TXT = AUDIO_DIR / "speech_windows.txt"
FINAL_DRY_MP4 = BOLUM3_DIR / "Bolum3_TR_Final.mp4"
FINAL_BGM_MP4 = BOLUM3_DIR / "Bolum3_TR_Final_Muzikli.mp4"

FFMPEG_BIN = "/opt/homebrew/bin/ffmpeg"
FFPROBE_BIN = "/opt/homebrew/bin/ffprobe"
SR = 48000
FPS = 24.0
SAMPLES_PER_FRAME = SR // int(FPS)
assert SR % int(FPS) == 0

NO_NARRATOR_SCENES = {1, 11, 40}
EXTEND_SCENES = {4, 14, 22, 25, 30, 35, 40, 41}
ROOM_TONE_SCENES: dict[int, tuple[str, float]] = {
    21: ("19.mp4", 4.8),
    41: ("39.mp4", 4.5),
}
EXTRA_NARRATOR_BEATS: dict[int, tuple[str, int, float]] = {33: ("narrator_s33b_doc", 5500, 4.05)}

# Scene -> (char_speech_onset_sec_untrimmed, sfx_duck_db)
CHAR_SPEECH_ONSET: dict[int, float] = {
    1: 4.00, 2: 4.50, 3: 8.50, 4: 7.25, 6: 6.25, 7: 5.50, 8: 4.50, 9: 4.50,
    10: 5.50, 11: 2.50, 12: 5.75, 13: 5.25, 14: 5.25, 16: 6.50, 18: 8.25,
    19: 5.50, 20: 5.25, 22: 7.00, 23: 7.25, 24: 7.00, 25: 5.50, 26: 5.75,
    27: 5.50, 28: 6.25, 29: 6.00, 31: 6.75, 32: 5.00, 33: 2.75, 34: 3.25,
    37: 6.00, 38: 6.25, 39: 6.75, 40: 3.00,
}

SFX_DUCK_DB: dict[int, float] = {
    0: -4.0, 3: -6.0, 5: -5.0, 15: -9.0, 36: -7.0, 37: -7.0, 41: -6.0,
}

VOCAL_EQ = (
    "highpass=f=70,equalizer=f=130:t=q:w=1.2:g=3.0,"
    "equalizer=f=320:t=q:w=1.4:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2.0,"
    "acompressor=threshold=-20dB:ratio=2.5:attack=15:release=180:makeup=2,"
    "loudnorm=I=-16:TP=-1.5:LRA=9"
)

VOCAL_POCKET_EQ = "highpass=f=45,equalizer=f=1200:t=q:w=0.8:g=-4.5,lowpass=f=8000"
BGM_BASE_DB = -22.4
BGM_DUCK_GAIN = 0.5012  # -6 dB under speech
DUCK_RAMP_SEC = 0.35
THEME_XFADE_SEC = 3.0
EDGE_FADE_SEC = 1.5

BGM_ARC_DEFS = [
    (0, 2, "bgm_theme3b_aleppo.wav"),
    (3, 5, "bgm_theme2_tension.wav"),
    (6, 12, "bgm_theme1_winter_oba.wav"),
    (13, 14, "bgm_theme2_tension.wav"),
    (15, 16, "bgm_theme1_winter_oba.wav"),
    (17, 29, "bgm_theme2_tension.wav"),
    (30, 33, "bgm_theme3a_healing.wav"),
    (34, 41, "bgm_theme2_tension.wav"),
]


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


def compact_silence_wav(src_wav: Path, dst_wav: Path, max_gap_sec: float = 0.20) -> None:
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


def prepare_narrator(
    scene_num: int, max_dur: float, work_dir: Path, wav_stem: str | None = None
) -> tuple[Path, float, float]:
    stem = wav_stem or f"narrator_s{scene_num:02d}_doc"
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
    compact_silence_wav(trimmed, compacted, max_gap_sec=0.20)
    comp_dur = probe_duration(compacted)

    tempo = 1.0
    if comp_dur > max_dur:
        tempo = min(1.15, comp_dur / max_dur)
        if comp_dur / tempo > max_dur + 0.05:
            raise RuntimeError(
                f"Scene {scene_num:02d} narrator exceeds max_dur ({comp_dur:.2f}s > {max_dur:.2f}s even at 1.15x)."
            )

    proc_wav = work_dir / f"n_proc_{stem}.wav"
    af_parts = [f"atempo={tempo:.4f}"] if tempo > 1.0 else []
    af_parts.append(VOCAL_EQ)
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(compacted),
            "-af", ",".join(af_parts),
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(proc_wav),
        ],
        check=True,
    )
    return proc_wav, probe_duration(proc_wav), tempo


def make_room_tone(src_clip: Path, sample_sec: float, work_dir: Path, tag: str, dur_sec: float = 13.0) -> Path:
    """Extract quiet pre-dialogue room tone from a matching location clip and loop cleanly."""
    tone_base = work_dir / f"room_tone_{tag}_base.wav"
    tone_loop = work_dir / f"room_tone_{tag}.wav"
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-t", f"{sample_sec:.2f}", "-i", str(src_clip),
            "-vn", "-af", "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,loudnorm=I=-28:TP=-8:LRA=7",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(tone_base),
        ],
        check=True,
    )
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-stream_loop", "3", "-i", str(tone_base),
            "-t", f"{dur_sec:.3f}", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(tone_loop),
        ],
        check=True,
    )
    return tone_loop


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
            g_in = (p / xfade_pairs) if (not first and p < xfade_pairs) else 1.0
            if not first and p < xfade_pairs:
                g_old = 1.0 - g_in
                out[2 * (cur + p)] = out[2 * (cur + p)] * g_old + scaled[2 * p] * g_in
                out[2 * (cur + p) + 1] = out[2 * (cur + p) + 1] * g_old + scaled[2 * p + 1] * g_in
            else:
                out[2 * (cur + p)] += scaled[2 * p]
                out[2 * (cur + p) + 1] += scaled[2 * p + 1]
        cur += step
        first = False
    res = array.array("h", (int(max(-32767, min(32767, round(v)))) for v in out))
    return res


def mix_bgm_onto_video(
    video_only_mp4: Path,
    dry_norm_wav: Path,
    out_mp4: Path,
    scene_bounds: dict[int, tuple[float, float]],
    speech_windows: list[tuple[float, float]],
    work_dir: Path,
) -> None:
    with wave.open(str(dry_norm_wav), "rb") as wf:
        dry_pcm = array.array("h")
        dry_pcm.frombytes(wf.readframes(wf.getnframes()))
    n_pairs = len(dry_pcm) // 2

    # Build continuous crossfaded BGM bed across episode emotional arcs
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
        seg = build_stereo_ambient_theme(BOLUM2_AUDIO_DIR / fname, seg_len, BGM_BASE_DB, work_dir, idx)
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

    # Smooth speech ducking envelope across 20ms blocks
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
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(raw_bgm_wav),
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(norm_bgm_wav),
        ],
        check=True,
    )
    subprocess.run(
        [
            FFMPEG_BIN, "-y", "-v", "error", "-i", str(video_only_mp4), "-i", str(norm_bgm_wav),
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-movflags", "+faststart", str(out_mp4),
        ],
        check=True,
    )


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="b3_final_") as tmp:
        work_dir = Path(tmp)
        room_tones = {
            s: make_room_tone(SAHNE_DIR / clip_name, sec, work_dir, f"s{s:02d}")
            for s, (clip_name, sec) in ROOM_TONE_SCENES.items()
        }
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
            expected_frames = (src_frames - 1) if is_ext else src_frames
            eff_dur = expected_frames / FPS
            target_samples = expected_frames * SAMPLES_PER_FRAME
            trim_offset = (1.0 / FPS) if is_ext else 0.0

            vseg = work_dir / f"vseg_{s_num:02d}.mp4"
            aseg = work_dir / f"aseg_{s_num:02d}.wav"

            # Render video-only segment with exact integer frame count
            vf_parts: list[str] = []
            if is_ext:
                vf_parts.extend(["trim=start_frame=1", "setpts=PTS-STARTPTS"])
            if s_num == 41:
                vf_parts.append(f"fade=t=out:st={eff_dur - 1.0:.3f}:d=1.000")
            vf_args = ["-vf", ",".join(vf_parts)] if vf_parts else []
            subprocess.run(
                [
                    FFMPEG_BIN, "-y", "-v", "error", "-i", str(src_mp4),
                    *vf_args, "-an", "-r", "24", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-video_track_timescale", "12288", str(vseg),
                ],
                check=True,
            )
            actual_frames = probe_nb_frames(vseg)
            if actual_frames != expected_frames:
                raise RuntimeError(f"Scene {s_num:02d} video frames {actual_frames} != {expected_frames}")

            is_silent_clip = s_num not in CHAR_SPEECH_ONSET
            has_narr = s_num not in NO_NARRATOR_SCENES
            char_start = max(0.0, CHAR_SPEECH_ONSET[s_num] - trim_offset) if not is_silent_clip else None

            if not is_silent_clip:
                assert char_start is not None
                speech_windows.append((t_cursor + char_start, t_cursor + eff_dur - 0.15))

            if is_ext and s_num not in room_tones:
                nat_af = (
                    f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,"
                    f"atrim=start_sample={SAMPLES_PER_FRAME},asetpts=PTS-STARTPTS"
                )
            else:
                nat_af = f"aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo"

            tail_af = f"alimiter=limit=0.89:attack=5:release=60:latency=1,apad,atrim=0:end_sample={target_samples}"

            if has_narr:
                delay_ms = 220
                delay_sec = delay_ms / 1000.0
                if is_silent_clip:
                    max_dur = eff_dur - delay_sec - 0.35
                else:
                    assert char_start is not None
                    max_dur = char_start - delay_sec - 0.35
                narr_wav, adj_dur, tempo = prepare_narrator(s_num, max_dur, work_dir)
                narr_end = delay_sec + adj_dur
                speech_windows.append((t_cursor + delay_sec, t_cursor + narr_end))

                gap_info = f"trail={eff_dur - narr_end:.2f}s" if is_silent_clip else f"gap_to_dlg={char_start - narr_end:.2f}s"
                print(
                    f"S{s_num:02d}: dur={eff_dur:.2f}s | narr={adj_dur:.2f}s ({tempo:.2f}x) [{delay_sec:.2f}->{narr_end:.2f}] | {gap_info}",
                    flush=True,
                )

                duck_db = SFX_DUCK_DB.get(s_num, 0.0)
                if duck_db < 0.0:
                    duck_end = min(eff_dur - 0.1, narr_end + 0.25)
                    nat_af += f",volume={duck_db}dB:enable='between(t,{delay_sec:.3f},{duck_end:.3f})':eval=frame"
                if s_num == 41:
                    nat_af += f",afade=t=out:st={eff_dur - 1.0:.3f}:d=1.000"

                nat_input = room_tones.get(s_num, src_mp4)
                extra_beat = EXTRA_NARRATOR_BEATS.get(s_num)
                if extra_beat is not None:
                    extra_stem, extra_delay_ms, extra_max_dur = extra_beat
                    extra_wav, extra_dur, extra_tempo = prepare_narrator(
                        s_num, extra_max_dur, work_dir, wav_stem=extra_stem
                    )
                    extra_start = extra_delay_ms / 1000.0
                    print(
                        f"  + S{s_num:02d}b: narr={extra_dur:.2f}s ({extra_tempo:.2f}x) [{extra_start:.2f}->{extra_start + extra_dur:.2f}]",
                        flush=True,
                    )
                    subprocess.run(
                        [
                            FFMPEG_BIN, "-y", "-v", "error",
                            "-i", str(nat_input),
                            "-i", str(narr_wav),
                            "-i", str(extra_wav),
                            "-filter_complex",
                            f"[0:a]{nat_af}[nat];"
                            f"[1:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={delay_ms}|{delay_ms},apad[narr];"
                            f"[2:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={extra_delay_ms}|{extra_delay_ms},apad[narr2];"
                            f"[nat][narr][narr2]amix=inputs=3:duration=first:normalize=0,{tail_af}[aout]",
                            "-map", "[aout]", "-vn", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(aseg),
                        ],
                        check=True,
                    )
                else:
                    subprocess.run(
                        [
                            FFMPEG_BIN, "-y", "-v", "error",
                            "-i", str(nat_input),
                            "-i", str(narr_wav),
                            "-filter_complex",
                            f"[0:a]{nat_af}[nat];"
                            f"[1:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,adelay={delay_ms}|{delay_ms},apad[narr];"
                            f"[nat][narr]amix=inputs=2:duration=first:normalize=0,{tail_af}[aout]",
                            "-map", "[aout]", "-vn", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(aseg),
                        ],
                        check=True,
                    )
            else:
                print(f"S{s_num:02d}: dur={eff_dur:.2f}s | [PURE DIALOGUE] char@{char_start:.2f}s", flush=True)
                subprocess.run(
                    [
                        FFMPEG_BIN, "-y", "-v", "error",
                        "-i", str(src_mp4),
                        "-vn", "-af", f"{nat_af},{tail_af}",
                        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(aseg),
                    ],
                    check=True,
                )

            with wave.open(str(aseg), "rb") as wf:
                if wf.getnframes() != target_samples:
                    raise RuntimeError(f"Scene {s_num:02d} audio samples {wf.getnframes()} != {target_samples}")

            scene_bounds[s_num] = (t_cursor, t_cursor + eff_dur)
            timecode_lines.append(
                f"S{s_num:02d} | {'Extend' if is_ext else 'Base':6s} | {t_cursor:7.3f}s -> {t_cursor + eff_dur:7.3f}s ({eff_dur:.3f}s)"
            )
            t_cursor += eff_dur
            vsegs.append(vseg)
            asegs.append(aseg)

        TIMECODES_TXT.write_text("\n".join(timecode_lines) + "\n", encoding="utf-8")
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

        # Normalize final dry master (-14 LUFS) once without AAC padding stacking
        dry_norm_wav = work_dir / "dry_norm.wav"
        subprocess.run(
            [
                FFMPEG_BIN, "-y", "-v", "error", "-i", str(dry_raw_concat_wav),
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(dry_norm_wav),
            ],
            check=True,
        )
        subprocess.run(
            [
                FFMPEG_BIN, "-y", "-v", "error", "-i", str(video_only_mp4), "-i", str(dry_norm_wav),
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-movflags", "+faststart", str(FINAL_DRY_MP4),
            ],
            check=True,
        )
        total_dur = total_video_frames / FPS
        print(f"Wrote {FINAL_DRY_MP4} ({total_dur:.2f}s, {FINAL_DRY_MP4.stat().st_size / (1024*1024):.2f} MB)", flush=True)

        mix_bgm_onto_video(video_only_mp4, dry_norm_wav, FINAL_BGM_MP4, scene_bounds, speech_windows, work_dir)
        print(f"Wrote {FINAL_BGM_MP4} ({FINAL_BGM_MP4.stat().st_size / (1024*1024):.2f} MB)", flush=True)


if __name__ == "__main__":
    main()
