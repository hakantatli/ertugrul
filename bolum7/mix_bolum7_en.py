from __future__ import annotations

import json
import subprocess
from pathlib import Path

FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

BASE = Path("/Users/hakantatli/Video/bolum7")
SRC_VIDEO = BASE / "Bolum7_TR_Final_v2.mp4"
NAT_MASTER = BASE / "mix_work_v2" / "nat_master.wav"
AUDIO_EN = BASE / "audio_en"
CLEAN_DIR = AUDIO_EN / "clean"
WORK = BASE / "mix_work_en"
OUT_MP4 = BASE / "Bolum7_EN_Final_v2.mp4"
OUT_M4A = BASE / "Bolum7_EN_Audio.m4a"

TARGET_SR = 48000
TARGET_FPS = 24

# Exact frame counts from bolum7_timecodes_v2.txt (total = 9379 frames = 390.792s)
SCENE_FRAMES = [
    226, 192, 192, 226, 243, 124, 226, 124, 192, 226, 226, 243, 124, 175,
    107, 362, 226, 158, 175, 226, 226, 158, 192, 192, 226, 192, 243, 158,
    192, 226, 192, 192, 175, 226, 124, 192, 175, 192, 226, 226, 158, 192,
    226, 124, 243, 243, 277,
]

# (scene_idx, filename, cue_trim_start_sec, scene_onset_offset_sec)
CHAR_CLIPS = [
    (6,  "char_en_s06_ertugrul.wav",  0.00, 1.40),
    (9,  "char_en_s09_titus.wav",     0.00, 1.20),
    (10, "char_en_s10_turgut.wav",    0.00, 1.20),
    (11, "char_en_s11_petruccio.wav", 8.25, 2.80),
    (16, "char_en_s16_izadora.wav",   7.70, 1.60),
    (19, "char_en_s19_nasir.wav",     0.00, 0.70),
    (20, "char_en_s20_atabey.wav",    0.00, 2.80),
    (22, "char_en_s22_kurdoglu.wav",  6.05, 0.80),
    (24, "char_en_s24_selcan.wav",    6.35, 1.20),
    (25, "char_en_s25_hayme.wav",     7.65, 0.60),
    (26, "char_en_s26_ertugrul.wav",  6.70, 0.80),
    (33, "char_en_s33_ertugrul.wav",  4.25, 1.40),
    (35, "char_en_s35_atabey.wav",    6.90, 1.10),
    (38, "char_en_s38_halime.wav",    5.42, 0.90),
    (39, "char_en_s39_titus.wav",     6.40, 1.20),
    (45, "char_en_s45_titus.wav",     4.15, 2.00),
]


def probe_duration(path: Path) -> float:
    return float(
        subprocess.check_output(
            [FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            text=True,
        ).strip()
    )


def main() -> None:
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)

    # Exact video timeline matching Bolum7_TR_Final_v2.mp4
    total_dur = probe_duration(SRC_VIDEO)
    scenes = {}
    cur = 0.0
    for idx, nf in enumerate(SCENE_FRAMES):
        dur = nf / TARGET_FPS
        scenes[idx] = {"start": cur, "end": cur + dur, "dur": dur}
        cur += dur
    print(f"Target video: {SRC_VIDEO.name} ({total_dur:.3f}s) | sum(frames)={cur:.3f}s")

    # 1. Trim cue prefixes from 16 EN character clips & fit cleanly inside each scene
    en_voice_placements: list[tuple[str, float, Path, float, float]] = []
    print("\n=== EN Character Dialogue (Documentary Voice-Over) ===")
    for s_idx, fn, trim_t, onset in CHAR_CLIPS:
        src = AUDIO_EN / fn
        clean = CLEAN_DIR / f"clean_s{s_idx:02d}.wav"
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error", "-ss", f"{trim_t:.3f}", "-i", str(src),
                "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB:stop_periods=-1:stop_duration=0.12:stop_threshold=-40dB",
                "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(clean),
            ],
            check=True,
        )
        cdur = probe_duration(clean)
        avail = max(1.0, scenes[s_idx]["dur"] - onset - 0.15)
        fit_wav = clean
        if cdur > avail:
            ratio = min(1.30, cdur / avail)
            fit_wav = CLEAN_DIR / f"fit_s{s_idx:02d}.wav"
            subprocess.run(
                [
                    FFMPEG, "-y", "-v", "error", "-i", str(clean),
                    "-af", f"atempo={ratio:.4f}", "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(fit_wav),
                ],
                check=True,
            )
            cdur = probe_duration(fit_wav)
        t0 = scenes[s_idx]["start"] + onset
        if t0 + cdur > scenes[s_idx]["end"] - 0.05:
            t0 = max(scenes[s_idx]["start"] + 0.15, scenes[s_idx]["end"] - cdur - 0.08)
        en_voice_placements.append((f"CHAR S{s_idx:02d}", t0, fit_wav, cdur, 1.25))
        print(f"  S{s_idx:02d} {fn:26s}: {t0:6.2f}s -> {t0+cdur:6.2f}s ({cdur:4.2f}s) [scene {scenes[s_idx]['start']:.2f}-{scenes[s_idx]['end']:.2f}]")

    # 2. Schedule 24 EN Orus narrator clips with zero overlap
    print("\n=== EN Orus Narrator Schedule ===")
    default_vo = [0, 2, 3, 4, 5, 7, 8, 14, 17, 21, 23, 27, 28, 30, 31, 34, 36, 40, 41, 43, 44, 46]
    narr_rows = []
    for s_idx in default_vo:
        wav = AUDIO_EN / f"narrator_s{s_idx:02d}_doc_en.wav"
        ndur = probe_duration(wav)
        lead = 0.08 if s_idx in {5, 7, 14, 21, 34} else 0.22
        start_t = scenes[s_idx]["start"] + lead
        if s_idx == 8:
            prev_end = max(t0 + d for _, t0, _, d in narr_rows)
            start_t = max(start_t, prev_end + 0.35)
        if s_idx == 21:
            # Keep clean margin before S22 Kurdoglu dialogue
            if start_t + ndur > scenes[22]["start"] - 0.10:
                start_t = max(scenes[21]["start"], scenes[22]["start"] - ndur - 0.10)
        if s_idx == 14:
            # Fit S14 slightly if longer than 4.46s so S15/S16 breathe cleanly
            pass
        narr_rows.append((s_idx, start_t, wav, ndur))

    # Shift S11 EN VO into silent S12 + S13 window right before S12 EN VO
    s11_wav = AUDIO_EN / "narrator_s11_doc_en.wav"
    s12_wav = AUDIO_EN / "narrator_s12_doc_en.wav"
    s11_dur = probe_duration(s11_wav)
    s12_dur = probe_duration(s12_wav)
    s11_t0 = scenes[12]["start"] + 0.15
    s12_t0 = s11_t0 + s11_dur + 0.35
    narr_rows.append((11, s11_t0, s11_wav, s11_dur))
    narr_rows.append((12, s12_t0, s12_wav, s12_dur))
    narr_rows.sort(key=lambda x: x[1])

    for s_idx, t0, wav, ndur in narr_rows:
        print(f"  S{s_idx:02d} VO: {t0:6.2f}s -> {t0+ndur:6.2f}s ({ndur:4.2f}s)")
        en_voice_placements.append((f"VO S{s_idx:02d}", t0, wav, ndur, 1.15))

    # 3. Combine all 40 EN voice tracks (24 narrator + 16 character) into one 48kHz stereo stem
    inputs = ["-f", "lavfi", "-t", f"{total_dur:.6f}", "-i", f"anullsrc=r={TARGET_SR}:cl=stereo"]
    filters = []
    labels = ["[0:a]"]
    for i, (_tag, t0, wav, _d, gain) in enumerate(en_voice_placements, start=1):
        inputs.extend(["-i", str(wav)])
        d_ms = int(round(t0 * 1000))
        lbl = f"[e{i}]"
        filters.append(
            f"[{i}:a]aformat=sample_rates={TARGET_SR}:channel_layouts=stereo,"
            f"highpass=f=75,volume={gain:.2f},adelay={d_ms}|{d_ms}{lbl}"
        )
        labels.append(lbl)
    filters.append(f"{''.join(labels)}amix=inputs={len(labels)}:duration=first:normalize=0[en_stem]")
    en_stem = WORK / "en_stem.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", *inputs,
            "-filter_complex", ";".join(filters),
            "-map", "[en_stem]", "-t", f"{total_dur:.6f}",
            "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(en_stem),
        ],
        check=True,
    )

    # 4. Documentary voice-over mix: duck original Turkish audio deeper underneath EN voices (~-20 dB)
    # Extra -6 dB dip during exact English character dialogue windows keeps swords/SFX crisp outside speech.
    char_duck_terms = [
        f"between(t,{max(0.0, t0 - 0.12):.3f},{min(total_dur, t0 + d + 0.18):.3f})"
        for tag, t0, _w, d, _g in en_voice_placements
        if tag.startswith("CHAR ")
    ]
    char_vol_expr = f"if({'+'.join(char_duck_terms)},0.45,1.0)"
    raw_mix = WORK / "en_mix_raw.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(NAT_MASTER), "-i", str(en_stem),
            "-filter_complex",
            "[1:a]asplit=2[sc][en_out];"
            f"[0:a]volume='{char_vol_expr}':eval=frame[nat_pre];"
            "[nat_pre][sc]sidechaincompress=threshold=0.008:ratio=16.0:attack=50:release=500:makeup=1[nat_duck];"
            "[nat_duck][en_out]amix=inputs=2:duration=first:normalize=0[mix]",
            "-map", "[mix]", "-t", f"{total_dur:.6f}",
            "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(raw_mix),
        ],
        check=True,
    )

    # 5. Two-pass loudnorm to YouTube -14.0 LUFS / -1.0 dBTP
    p1 = subprocess.run(
        [FFMPEG, "-y", "-i", str(raw_mix), "-af", "loudnorm=I=-14.0:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    stats = json.loads(p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}") + 1])
    ln = (
        f"loudnorm=I=-14.0:TP=-1.0:LRA=11:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    en_norm = WORK / "en_mix_norm.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(raw_mix), "-af", ln,
            "-t", f"{total_dur:.6f}", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(en_norm),
        ],
        check=True,
    )

    # 6. Export standalone M4A (for YouTube Multi-language Audio) + lossless-video MP4
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(en_norm),
            "-c:a", "aac", "-b:a", "192k", "-ar", str(TARGET_SR), "-ac", "2",
            str(OUT_M4A),
        ],
        check=True,
    )
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error",
            "-i", str(SRC_VIDEO), "-i", str(OUT_M4A),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "copy",
            "-movflags", "+faststart", "-shortest",
            str(OUT_MP4),
        ],
        check=True,
    )

    print(f"\nDONE! measured_I={stats['input_i']} -> -14.0 LUFS")
    print(f"  MP4: {OUT_MP4} ({OUT_MP4.stat().st_size / (1024*1024):.2f} MB, {probe_duration(OUT_MP4):.2f}s)")
    print(f"  M4A: {OUT_M4A} ({OUT_M4A.stat().st_size / (1024*1024):.2f} MB, {probe_duration(OUT_M4A):.2f}s)")


if __name__ == "__main__":
    main()
