from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path

FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

BASE = Path("/Users/hakantatli/Video/bolum7")
SAHNE = BASE / "Sahne"
AUDIO_TR = BASE / "audio_tr"
WORK = BASE / "mix_work"
OUT_MP4 = BASE / "Bolum7_TR_Final.mp4"
TIMECODES_TXT = BASE / "bolum7_timecodes.txt"

NUM_SCENES = 47
TARGET_SR = 48000
TARGET_FPS = 24

# Scenes where MiniMax baked in ambient music/drone pads (verified by ear).
# Replace their audio bed with clean sibling room/wind/hearth tone so the dry master is 100% music-free.
CLEAN_AMBIENCE_REPLACE = {
    12: (13, 0.2, 6.0, 0.6),   # Quiet lodge room tone
    14: (18, 0.3, 5.5, 0.7),   # Warm quiet interior crackle
    17: (18, 0.5, 6.0, 0.6),   # Quiet palace hall tone
    21: (5, 0.2, 4.8, 0.9),    # Soft outdoor smoke/wind ambience
    37: (36, 1.5, 5.5, 0.8),   # Quiet candlelit chamber breath/room tone
}

# Softly trim/high-pass S15 subtle pad beneath passionate breaths.
HIGHPASS_SCENES = {15: "highpass=f=220,volume=0.85"}


def probe_duration(path: Path) -> float:
    return float(
        subprocess.check_output(
            [FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            text=True,
        ).strip()
    )


def probe_frames(path: Path) -> int:
    return int(
        subprocess.check_output(
            [
                FFPROBE, "-v", "error", "-select_streams", "v:0",
                "-show_entries", "stream=nb_frames", "-of", "default=nw=1:nk=1", str(path),
            ],
            text=True,
        ).strip()
    )


def format_tc(sec: float) -> str:
    m = int(sec // 60)
    s = int(sec % 60)
    return f"{m:02d}:{s:02d}"


def build_clean_scene_audio(idx: int, dur: float, out_wav: Path, suffix: str = "") -> None:
    if idx in CLEAN_AMBIENCE_REPLACE:
        src_idx, t0, t1, vol = CLEAN_AMBIENCE_REPLACE[idx]
        src = SAHNE / f"{src_idx:02d}{suffix}.mp4"
        seg_dur = max(0.5, t1 - t0)
        # Extract clean segment, loop smoothly if shorter than target scene duration.
        raw_seg = WORK / f"_amb_src_{idx:02d}.wav"
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{seg_dur:.3f}", "-i", str(src),
                "-vn", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(raw_seg),
            ],
            check=True,
        )
        af = (
            f"volume={vol},"
            f"afade=t=in:st=0:d=0.12,"
            f"afade=t=out:st={max(0.0, dur - 0.12):.3f}:d=0.12"
        )
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error", "-stream_loop", "-1", "-i", str(raw_seg),
                "-t", f"{dur:.6f}", "-af", af,
                "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(out_wav),
            ],
            check=True,
        )
        return

    src = SAHNE / f"{idx:02d}{suffix}.mp4"
    extra = HIGHPASS_SCENES.get(idx, "")
    base_af = (
        f"{extra + ',' if extra else ''}"
        f"afade=t=in:st=0:d=0.04,"
        f"afade=t=out:st={max(0.0, dur - 0.05):.3f}:d=0.05"
    )
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(src), "-vn",
            "-t", f"{dur:.6f}", "-af", base_af,
            "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(out_wav),
        ],
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suffix", default="", help="Scene filename suffix (e.g. _v2)")
    args = parser.parse_args()
    suffix = args.suffix

    work = BASE / f"mix_work{suffix}"
    out_mp4 = BASE / f"Bolum7_TR_Final{suffix}.mp4"
    timecodes_txt = BASE / f"bolum7_timecodes{suffix}.txt"
    work.mkdir(parents=True, exist_ok=True)
    global WORK, OUT_MP4, TIMECODES_TXT
    WORK = work
    OUT_MP4 = out_mp4
    TIMECODES_TXT = timecodes_txt

    scenes = []
    cur = 0.0
    for idx in range(NUM_SCENES):
        mp4 = SAHNE / f"{idx:02d}{suffix}.mp4"
        if not mp4.exists():
            raise FileNotFoundError(f"Missing scene clip: {mp4}")
        frames = probe_frames(mp4)
        dur = frames / TARGET_FPS
        scenes.append({"idx": idx, "mp4": mp4, "frames": frames, "dur": dur, "start": cur, "end": cur + dur})
        cur += dur

    total_dur = cur
    total_frames = sum(s["frames"] for s in scenes)
    print(f"Timeline: {NUM_SCENES} scenes | {total_frames} frames | {total_dur:.3f}s ({total_dur/60:.2f} min)")

    # 1. Build clean natural audio track (frame-exact concatenation)
    nat_list = WORK / "nat_concat.txt"
    with nat_list.open("w", encoding="utf-8") as lf:
        for s in scenes:
            wav = WORK / f"nat_{s['idx']:02d}.wav"
            build_clean_scene_audio(s["idx"], s["dur"], wav, suffix=suffix)
            lf.write(f"file '{wav}'\n")

    nat_master = WORK / "nat_master.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(nat_list),
            "-t", f"{total_dur:.6f}", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(nat_master),
        ],
        check=True,
    )
    print(f"Clean natural SFX/dialogue master: {nat_master} ({probe_duration(nat_master):.3f}s)")

    # 2. Schedule Orus narrator clips with zero dialogue overlap.
    # S11 (Petruccio speaks 3.3-9.5s) shifts cleanly into S12+S13 silent block right before S12 VO.
    # S20 (Atabey speaks 3.78-9.14s) is visually self-evident and followed immediately by S21 VO + S22 dialogue,
    # so S20 VO is intentionally omitted to avoid any speech collision.
    vo_placements: list[tuple[int, float, Path, float]] = []
    skip_vo = {20}
    default_vo_scenes = [0, 2, 3, 4, 5, 7, 8, 14, 17, 21, 23, 27, 28, 30, 31, 34, 36, 40, 41, 43, 44, 46]

    print("\n=== Narrator VO Schedule (Orus, 1.00x, dry) ===")
    for s_idx in default_vo_scenes:
        if s_idx in skip_vo:
            continue
        wav = AUDIO_TR / f"narrator_s{s_idx:02d}_doc.wav"
        ndur = probe_duration(wav)
        lead = 0.10 if s_idx in {5, 7, 14, 21, 34} else 0.25
        start_t = scenes[s_idx]["start"] + lead
        if s_idx == 8:
            # Ensure S07 L-cut VO finishes cleanly with breathing room before S08 VO begins.
            prev_end = max(t0 + d for _, t0, _, d in vo_placements)
            start_t = max(start_t, prev_end + 0.35)
        vo_placements.append((s_idx, start_t, wav, ndur))

    # Special zero-overlap placement for S11 + S12 across silent S12 (5.17s) + S13 (7.29s) = 12.46s window
    s11_wav = AUDIO_TR / "narrator_s11_doc.wav"
    s12_wav = AUDIO_TR / "narrator_s12_doc.wav"
    s11_dur = probe_duration(s11_wav)
    s12_dur = probe_duration(s12_wav)
    s11_t0 = scenes[12]["start"] + 0.18
    s12_t0 = s11_t0 + s11_dur + 0.45
    vo_placements.append((11, s11_t0, s11_wav, s11_dur))
    vo_placements.append((12, s12_t0, s12_wav, s12_dur))

    vo_placements.sort(key=lambda x: x[1])
    for s_idx, t0, wav, ndur in vo_placements:
        print(f"  S{s_idx:02d} VO: {t0:6.2f}s -> {t0+ndur:6.2f}s ({ndur:4.2f}s) [scene S{s_idx:02d} {scenes[s_idx]['start']:.2f}-{scenes[s_idx]['end']:.2f}]")

    # Build a single full-length narrator stem (48kHz stereo) + ducking volume expression for nat_master.
    vo_inputs = ["-f", "lavfi", "-t", f"{total_dur:.6f}", "-i", f"anullsrc=r={TARGET_SR}:cl=stereo"]
    filter_parts = []
    amix_labels = ["[0:a]"]
    duck_terms = []
    for i, (s_idx, t0, wav, ndur) in enumerate(vo_placements, start=1):
        vo_inputs.extend(["-i", str(wav)])
        delay_ms = int(round(t0 * 1000))
        lbl = f"[vo{i}]"
        filter_parts.append(
            f"[{i}:a]aformat=sample_rates={TARGET_SR}:channel_layouts=stereo,"
            f"highpass=f=70,volume=1.12,adelay={delay_ms}|{delay_ms}{lbl}"
        )
        amix_labels.append(lbl)
        d_start = max(0.0, t0 - 0.18)
        d_end = min(total_dur, t0 + ndur + 0.22)
        duck_terms.append(f"between(t,{d_start:.3f},{d_end:.3f})")

    filter_parts.append(
        f"{''.join(amix_labels)}amix=inputs={len(amix_labels)}:duration=first:normalize=0[vo_stem]"
    )
    vo_stem = WORK / "vo_stem.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", *vo_inputs,
            "-filter_complex", ";".join(filter_parts),
            "-map", "[vo_stem]", "-t", f"{total_dur:.6f}",
            "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(vo_stem),
        ],
        check=True,
    )
    print(f"Narrator VO stem built: {vo_stem} ({len(vo_placements)} clips, {probe_duration(vo_stem):.3f}s)")

    # 3. Sidechain-style ducking of nat_master beneath vo_stem + soft limiter
    raw_mix = WORK / "dry_mix_raw.wav"
    # Sidechaincompress gives smooth breathing duck under Orus VO without abrupt step artifacts.
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(nat_master), "-i", str(vo_stem),
            "-filter_complex",
            "[1:a]asplit=2[vo_sc][vo_out];"
            "[0:a][vo_sc]sidechaincompress=threshold=0.025:ratio=4.5:attack=120:release=450:makeup=1[nat_duck];"
            "[nat_duck][vo_out]amix=inputs=2:duration=first:normalize=0[mix]",
            "-map", "[mix]", "-t", f"{total_dur:.6f}",
            "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(raw_mix),
        ],
        check=True,
    )

    # 4. 2-pass loudnorm to -14.0 LUFS / -1.0 dBTP
    p1 = subprocess.run(
        [
            FFMPEG, "-y", "-i", str(raw_mix),
            "-af", "loudnorm=I=-14.0:TP=-1.0:LRA=11:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    j_start = p1.stderr.rfind("{")
    j_end = p1.stderr.rfind("}") + 1
    stats = json.loads(p1.stderr[j_start:j_end])
    ln_filter = (
        f"loudnorm=I=-14.0:TP=-1.0:LRA=11:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    dry_norm = WORK / "dry_mix_norm.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(raw_mix), "-af", ln_filter,
            "-t", f"{total_dur:.6f}", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(dry_norm),
        ],
        check=True,
    )
    print(f"Normalized dry master audio -> {dry_norm} (measured_I={stats['input_i']} -> -14.0 LUFS)")

    # 5. Normalize mixed 1280x704/1280x720 clips to exact 1280x720 before concatenating.
    vid_list = WORK / "vid_concat.txt"
    with vid_list.open("w", encoding="utf-8") as lf:
        for s in scenes:
            norm_mp4 = WORK / f"vid_{s['idx']:02d}.mp4"
            subprocess.run(
                [
                    FFMPEG, "-y", "-v", "error", "-i", str(s["mp4"]),
                    "-an",
                    "-vf", "scale=1280:720:force_original_aspect_ratio=increase:flags=lanczos,crop=1280:720,setsar=1",
                    "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-r", str(TARGET_FPS),
                    str(norm_mp4),
                ],
                check=True,
            )
            lf.write(f"file '{norm_mp4}'\n")

    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error",
            "-f", "concat", "-safe", "0", "-i", str(vid_list),
            "-i", str(dry_norm),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-r", str(TARGET_FPS),
            "-c:a", "aac", "-b:a", "192k", "-ar", str(TARGET_SR), "-ac", "2",
            "-movflags", "+faststart",
            "-shortest",
            str(OUT_MP4),
        ],
        check=True,
    )
    size_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"\nDONE! Music-free master: {OUT_MP4} ({size_mb:.2f} MB, {probe_duration(OUT_MP4):.2f}s)")

    # 6. Write scene/chapter timecodes file
    act_starts = [
        (0, "Halep Gecesi ve Pusu"),
        (7, "Tapinak Zindani ve Turgut'un Direnisi"),
        (14, "Kizil Perdeler ve Saray Ihaneti"),
        (21, "Kayi Obasinda Gerilim"),
        (27, "Halep Saray Zindani Baskini"),
        (36, "Sefkatli Kavusma"),
        (40, "Son Hesaplasma ve Can Pazari"),
    ]
    lines = ["Bolum 7 — Can Pazari (Muziksiz Dry Master) Zaman Kodlari", ""]
    lines.append("Bolumler (YouTube Chapters):")
    for idx, title in act_starts:
        lines.append(f"{format_tc(scenes[idx]['start'])} {title}")
    lines.append("")
    lines.append("Detayli Sahne Listesi:")
    for s in scenes:
        lines.append(f"S{s['idx']:02d}: {format_tc(s['start'])} - {format_tc(s['end'])} ({s['dur']:.2f}s, {s['frames']}f)")
    TIMECODES_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote timecodes: {TIMECODES_TXT}")


if __name__ == "__main__":
    main()
