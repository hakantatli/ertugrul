from __future__ import annotations

import json
import subprocess
from pathlib import Path

FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

BASE = Path("/Users/hakantatli/Video/bolum7")
SAHNE = BASE / "Sahne"
AUDIO_TR = BASE / "audio_tr"
WORK = BASE / "ytsafe_work"
OUT_MP4 = BASE / "Bolum7_TR_Final_YTSafe.mp4"
TIMECODES_TXT = BASE / "bolum7_timecodes_ytsafe.txt"

TARGET_SR = 48000
TARGET_FPS = 24

COMBAT_SCENES = {0, 1, 2, 3, 4, 28, 29, 30, 31, 32, 41, 42, 44}
PG13_GRADE = "eq=saturation=0.45:contrast=1.06:brightness=0.00,colorbalance=rs=-0.05:rm=-0.04:gs=0.00:bs=0.02"

SKIP_SCENES = {15}
TRIM_SCENES = {
    16: (9.00, 14.38),  # Conspiratorial close-up whisper only; drop kissing/bed
}
VIDEO_FILTERS = {
    16: "crop=840:472:220:140,scale=1280:720",
    45: "crop=540:304:85:85,scale=1280:720,vignette=PI/4.5",
}

CLEAN_AMBIENCE_REPLACE = {
    12: (13, 0.2, 6.0, 0.6),
    14: (18, 0.3, 5.5, 0.7),
    17: (18, 0.5, 6.0, 0.6),
    21: (5, 0.2, 4.8, 0.9),
    37: (36, 1.5, 5.5, 0.8),
}


def probe_duration(path: Path) -> float:
    return float(
        subprocess.check_output(
            [FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            text=True,
        ).strip()
    )


def format_tc(sec: float) -> str:
    m = int(sec // 60)
    s = int(sec % 60)
    return f"{m:02d}:{s:02d}"


def build_scene_segment(idx: int, seg_mp4: Path, seg_wav: Path) -> float:
    src = SAHNE / f"{idx:02d}.mp4"
    trim = TRIM_SCENES.get(idx)
    vf = VIDEO_FILTERS.get(idx)
    if idx in COMBAT_SCENES:
        vf = PG13_GRADE if not vf else f"{vf},{PG13_GRADE}"

    cmd_v = [FFMPEG, "-y", "-v", "error"]
    if trim:
        cmd_v += ["-ss", f"{trim[0]:.3f}", "-to", f"{trim[1]:.3f}"]
    cmd_v += ["-i", str(src), "-an"]
    if vf:
        cmd_v += ["-vf", vf]
    cmd_v += [
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-r", str(TARGET_FPS), "-video_track_timescale", "12288", str(seg_mp4),
    ]
    subprocess.run(cmd_v, check=True)
    dur = probe_duration(seg_mp4)

    if idx in CLEAN_AMBIENCE_REPLACE:
        src_idx, t0, t1, vol = CLEAN_AMBIENCE_REPLACE[idx]
        amb_src = SAHNE / f"{src_idx:02d}.mp4"
        raw_seg = WORK / f"_amb_{idx:02d}.wav"
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{max(0.5, t1 - t0):.3f}",
                "-i", str(amb_src), "-vn", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(raw_seg),
            ],
            check=True,
        )
        af = f"volume={vol},afade=t=in:st=0:d=0.10,afade=t=out:st={max(0.0, dur - 0.10):.3f}:d=0.10"
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error", "-stream_loop", "-1", "-i", str(raw_seg),
                "-t", f"{dur:.6f}", "-af", af,
                "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(seg_wav),
            ],
            check=True,
        )
    else:
        cmd_a = [FFMPEG, "-y", "-v", "error"]
        if trim:
            cmd_a += ["-ss", f"{trim[0]:.3f}", "-to", f"{trim[1]:.3f}"]
        cmd_a += [
            "-i", str(src), "-vn", "-t", f"{dur:.6f}",
            "-af", f"afade=t=in:st=0:d=0.05,afade=t=out:st={max(0.0, dur - 0.05):.3f}:d=0.05",
            "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(seg_wav),
        ]
        subprocess.run(cmd_a, check=True)
    return dur


def main() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    scenes = []
    cur = 0.0
    for idx in range(47):
        if idx in SKIP_SCENES:
            print(f"  [SKIP] S{idx:02d} (YouTube-safe cut)")
            continue
        seg_mp4 = WORK / f"seg_{idx:02d}.mp4"
        seg_wav = WORK / f"nat_{idx:02d}.wav"
        dur = build_scene_segment(idx, seg_mp4, seg_wav)
        scenes.append({"idx": idx, "mp4": seg_mp4, "wav": seg_wav, "dur": dur, "start": cur, "end": cur + dur})
        cur += dur

    total_dur = cur
    scene_map = {s["idx"]: s for s in scenes}
    print(f"\nYT-Safe Timeline: {len(scenes)} scenes | {total_dur:.2f}s ({total_dur/60:.2f} min)")

    # Concat clean natural audio
    nat_list = WORK / "nat_concat.txt"
    with nat_list.open("w", encoding="utf-8") as lf:
        for s in scenes:
            lf.write(f"file '{s['wav']}'\n")
    nat_master = WORK / "nat_master.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(nat_list),
            "-t", f"{total_dur:.6f}", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(nat_master),
        ],
        check=True,
    )

    # Schedule Orus narrator clips with zero overlap.
    # S14 VO (5.45s) fits cleanly with slight speed-up? No, keep 1.00x and place S14 VO starting at S14 start (4.46s)
    # and fading softly before S16 Izadora speaks (trim S14 VO cleanly to 4.35s? Better: atempo=1.22 on S14 only? No — keep crisp by trimming S14 tail only if needed, OR let S14 start at S13 end - 1.15s!).
    # S12 VO ends at 113.58s, S14 starts at 114.13s (0.55s gap!). Placing S14 VO at S14_start (4.46s) + subtle 1.18x? Better: S14 duration is 4.46s, so 1.24x is barely noticeable and prevents stepping over Izadora's whisper!
    vo_placements = []
    skip_vo = {20}
    default_vo_scenes = [0, 2, 3, 4, 5, 7, 8, 17, 21, 23, 27, 28, 30, 31, 34, 36, 40, 41, 43, 44, 46]

    for s_idx in default_vo_scenes:
        if s_idx in skip_vo:
            continue
        wav = AUDIO_TR / f"narrator_s{s_idx:02d}_doc.wav"
        ndur = probe_duration(wav)
        lead = 0.10 if s_idx in {5, 7, 21, 34} else 0.25
        start_t = scene_map[s_idx]["start"] + lead
        if s_idx == 8:
            prev_end = max(t0 + d for _, t0, _, d in vo_placements)
            start_t = max(start_t, prev_end + 0.35)
        vo_placements.append((s_idx, start_t, wav, ndur))

    # Special S11 + S12 placement across silent S12 + S13 window
    s11_wav = AUDIO_TR / "narrator_s11_doc.wav"
    s12_wav = AUDIO_TR / "narrator_s12_doc.wav"
    s11_dur = probe_duration(s11_wav)
    s12_dur = probe_duration(s12_wav)
    s11_t0 = scene_map[12]["start"] + 0.18
    s12_t0 = s11_t0 + s11_dur + 0.40
    vo_placements.append((11, s11_t0, s11_wav, s11_dur))
    vo_placements.append((12, s12_t0, s12_wav, s12_dur))

    # S14 VO fitted cleanly inside S14 (4.46s) using natural 1.24x so Izadora's whisper in S16 starts cleanly
    s14_src = AUDIO_TR / "narrator_s14_doc.wav"
    s14_fit = WORK / "narrator_s14_fit.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(s14_src),
            "-af", "atempo=1.24", "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(s14_fit),
        ],
        check=True,
    )
    s14_dur = probe_duration(s14_fit)
    vo_placements.append((14, scene_map[14]["start"] + 0.05, s14_fit, s14_dur))

    vo_placements.sort(key=lambda x: x[1])
    vo_inputs = ["-f", "lavfi", "-t", f"{total_dur:.6f}", "-i", f"anullsrc=r={TARGET_SR}:cl=stereo"]
    filter_parts = []
    amix_labels = ["[0:a]"]
    for i, (s_idx, t0, wav, ndur) in enumerate(vo_placements, start=1):
        vo_inputs.extend(["-i", str(wav)])
        delay_ms = int(round(t0 * 1000))
        lbl = f"[vo{i}]"
        filter_parts.append(
            f"[{i}:a]aformat=sample_rates={TARGET_SR}:channel_layouts=stereo,"
            f"highpass=f=70,volume=1.12,adelay={delay_ms}|{delay_ms}{lbl}"
        )
        amix_labels.append(lbl)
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

    # Sidechain ducking + 2-pass loudnorm (-14.0 LUFS)
    raw_mix = WORK / "dry_mix_raw.wav"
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
    p1 = subprocess.run(
        [
            FFMPEG, "-y", "-i", str(raw_mix),
            "-af", "loudnorm=I=-14.0:TP=-1.0:LRA=11:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    stats = json.loads(p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}") + 1])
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

    # Lossless video concat of uniform pre-encoded segments + AAC audio mux
    vid_list = WORK / "vid_concat.txt"
    with vid_list.open("w", encoding="utf-8") as lf:
        for s in scenes:
            lf.write(f"file '{s['mp4']}'\n")
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error",
            "-f", "concat", "-safe", "0", "-i", str(vid_list),
            "-i", str(dry_norm),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(TARGET_SR), "-ac", "2",
            "-movflags", "+faststart", "-shortest",
            str(OUT_MP4),
        ],
        check=True,
    )

    act_starts = [
        (0, "Halep Gecesi ve Pusu"),
        (7, "Tapinak Zindani ve Turgut'un Direnisi"),
        (14, "Kizil Perdeler ve Saray Ihaneti"),
        (21, "Kayi Obasinda Gerilim"),
        (27, "Halep Saray Zindani Baskini"),
        (36, "Sefkatli Kavusma"),
        (40, "Son Hesaplasma ve Can Pazari"),
    ]
    lines = ["Bolum 7 — Can Pazari (YouTube-Safe PG-13 Dry Master) Zaman Kodlari", ""]
    lines.append("Bolumler (YouTube Chapters):")
    for idx, title in act_starts:
        lines.append(f"{format_tc(scene_map[idx]['start'])} {title}")
    TIMECODES_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    size_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"DONE! {OUT_MP4} ({size_mb:.2f} MB, {probe_duration(OUT_MP4):.2f}s, measured_I={stats['input_i']} -> -14.0 LUFS)")
    print(f"Wrote {TIMECODES_TXT}")


if __name__ == "__main__":
    main()
