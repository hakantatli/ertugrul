from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

BASE = Path("/Users/hakantatli/Video/bolum8")
SAHNE = BASE / "Sahne"
AUDIO_TR = BASE / "audio_tr"

NUM_SCENES = 62
TARGET_SR = 48000
TARGET_FPS = 24

# 22-frame Extend rule: trim the overlapping first 22 frames (0.916667s @ 24fps) from Extend clips.
EXTEND_SCENES = {2, 5, 11, 16, 21, 27, 30, 35, 38, 40, 49, 54, 56, 60}
EXTEND_TRIM_FRAMES = 22
EXTEND_TRIM_SEC = EXTEND_TRIM_FRAMES / TARGET_FPS

DIALOGUE_SCENES = {
    5, 6, 7, 10, 11, 13, 15, 16, 17, 21, 23, 24, 26, 27, 29, 30,
    32, 34, 35, 38, 39, 40, 41, 42, 47, 48, 49, 53, 54, 59, 60,
}
VO_SCENES = [
    0, 1, 3, 4, 8, 9, 12, 14, 18, 19, 20, 22, 25, 28, 31,
    33, 36, 37, 43, 44, 45, 46, 50, 51, 52, 55, 57, 58, 61,
]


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


# Clean ambience replacements for silent scenes where MiniMax hallucinated gibberish speech (S12, S44).
CLEAN_AMBIENCE_SCENES: dict[int, int] = {
    12: 9,   # S09 crisp winter mountain pass ambience
    44: 19,  # S19 tranquil empty Aleppo palace chamber tone
}


def build_scene_audio(idx: int, src: Path, dur: float, is_extend: bool, out_wav: Path) -> None:
    if idx in CLEAN_AMBIENCE_SCENES:
        donor_idx = CLEAN_AMBIENCE_SCENES[idx]
        donor = SAHNE / f"{donor_idx:02d}.mp4"
        subprocess.run(
            [
                FFMPEG, "-y", "-v", "error", "-stream_loop", "-1", "-i", str(donor), "-vn",
                "-af", f"atrim=end={dur:.6f},lowpass=f=2200,volume=0.85,afade=t=in:st=0:d=0.10,afade=t=out:st={max(0.0, dur - 0.12):.3f}:d=0.12",
                "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(out_wav),
            ],
            check=True,
        )
        return
    parts: list[str] = []
    if is_extend:
        parts.append(f"atrim=start={EXTEND_TRIM_SEC:.6f}")
        parts.append("asetpts=PTS-STARTPTS")
    if idx == NUM_SCENES - 1:
        parts.append("apad=pad_dur=1.0")
    parts.append(f"atrim=end={dur:.6f}")
    parts.append("afade=t=in:st=0:d=0.03")
    fade_out = 0.80 if idx == NUM_SCENES - 1 else 0.04
    parts.append(f"afade=t=out:st={max(0.0, dur - fade_out):.3f}:d={fade_out:.2f}")
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(src), "-vn",
            "-af", ",".join(parts),
            "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(out_wav),
        ],
        check=True,
    )


def build_scene_video(idx: int, src: Path, is_extend: bool, out_mp4: Path, kept_frames: int) -> None:
    # Locked-in standard: 1024x576 native -> 1280x720 via Lanczos + CAS=0.22 (luma plane).
    vf_parts: list[str] = []
    if is_extend:
        vf_parts.append(f"trim=start_frame={EXTEND_TRIM_FRAMES}")
        vf_parts.append("setpts=PTS-STARTPTS")
    vf_parts.append("scale=1280:720:flags=lanczos+accurate_rnd")
    vf_parts.append("cas=strength=0.22:planes=1")
    if idx == NUM_SCENES - 1:
        base_dur = (kept_frames - 24) / TARGET_FPS
        vf_parts.append("tpad=stop_mode=clone:stop_duration=1.0")
        vf_parts.append(f"fade=t=out:st={base_dur:.3f}:d=1.0")
    vf_parts.append("setsar=1")
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(src), "-an",
            "-vf", ",".join(vf_parts),
            "-frames:v", str(kept_frames),
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-r", str(TARGET_FPS),
            str(out_mp4),
        ],
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suffix", default="", help="Optional output suffix")
    parser.add_argument("--reuse-video", action="store_true", help="Reuse existing mix_work/vid_XX.mp4 clips")
    args = parser.parse_args()
    suffix = args.suffix

    work = BASE / f"mix_work{suffix}"
    out_mp4 = BASE / f"Bolum8_TR_Final{suffix}.mp4"
    timecodes_txt = BASE / f"bolum8_timecodes{suffix}.txt"
    work.mkdir(parents=True, exist_ok=True)

    scenes = []
    cur = 0.0
    for idx in range(NUM_SCENES):
        mp4 = SAHNE / f"{idx:02d}.mp4"
        if not mp4.exists():
            raise FileNotFoundError(f"Missing scene clip: {mp4}")
        raw_frames = probe_frames(mp4)
        is_extend = idx in EXTEND_SCENES
        kept_frames = raw_frames - EXTEND_TRIM_FRAMES if is_extend else raw_frames
        if idx == NUM_SCENES - 1:
            kept_frames += 24  # 1.0s cinematic fade-to-black tail
        dur = kept_frames / TARGET_FPS
        scenes.append({
            "idx": idx,
            "mp4": mp4,
            "raw_frames": raw_frames,
            "frames": kept_frames,
            "is_extend": is_extend,
            "dur": dur,
            "start": cur,
            "end": cur + dur,
        })
        cur += dur

    total_dur = cur
    total_frames = sum(s["frames"] for s in scenes)
    print(f"Timeline: {NUM_SCENES} scenes ({len(EXTEND_SCENES)} Extend trimmed 22f) | {total_frames} frames | {total_dur:.3f}s ({total_dur/60:.2f} min)")

    nat_list = work / "nat_concat.txt"
    with nat_list.open("w", encoding="utf-8") as lf:
        for s in scenes:
            wav = work / f"nat_{s['idx']:02d}.wav"
            build_scene_audio(s["idx"], s["mp4"], s["dur"], s["is_extend"], wav)
            lf.write(f"file '{wav}'\n")

    nat_master = work / "nat_master.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(nat_list),
            "-t", f"{total_dur:.6f}", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(nat_master),
        ],
        check=True,
    )
    print(f"Natural SFX/dialogue master: {nat_master} ({probe_duration(nat_master):.3f}s)")

    vo_placements: list[tuple[int, float, Path, float, float]] = []
    print("\n=== Narrator VO Schedule (Orus, dry) ===")
    for s_idx in VO_SCENES:
        wav = AUDIO_TR / f"narrator_s{s_idx:02d}_doc.wav"
        if not wav.exists():
            raise FileNotFoundError(f"Missing narrator WAV: {wav}")
        raw_ndur = probe_duration(wav)
        sc = scenes[s_idx]
        next_is_dlg = (s_idx + 1) in DIALOGUE_SCENES
        max_window = (sc["dur"] + 0.20) if next_is_dlg else (sc["dur"] + 0.80)
        lead = 0.08 if raw_ndur > (sc["dur"] - 0.35) else 0.22
        tempo = 1.0
        eff_dur = raw_ndur
        if lead + raw_ndur > max_window:
            needed_tempo = raw_ndur / max(1.0, max_window - lead)
            tempo = min(1.12, needed_tempo)
            eff_dur = raw_ndur / tempo

        start_t = sc["start"] + lead
        if vo_placements:
            prev_end = vo_placements[-1][1] + vo_placements[-1][3]
            if start_t < prev_end + 0.25:
                start_t = prev_end + 0.25
        vo_placements.append((s_idx, start_t, wav, eff_dur, tempo))
        end_t = start_t + eff_dur
        note = f" [atempo={tempo:.3f}]" if tempo > 1.001 else ""
        dlg_gap = f" (next_dlg_gap={scenes[s_idx+1]['start'] + 0.60 - end_t:+.2f}s)" if next_is_dlg else ""
        print(f"  S{s_idx:02d} VO: {start_t:6.2f}s -> {end_t:6.2f}s ({eff_dur:4.2f}s){note}{dlg_gap} [scene {sc['start']:.2f}-{sc['end']:.2f}]")

    vo_inputs = ["-f", "lavfi", "-t", f"{total_dur:.6f}", "-i", f"anullsrc=r={TARGET_SR}:cl=stereo"]
    filter_parts = []
    amix_labels = ["[0:a]"]
    for i, (s_idx, t0, wav, eff_dur, tempo) in enumerate(vo_placements, start=1):
        vo_inputs.extend(["-i", str(wav)])
        delay_ms = int(round(t0 * 1000))
        lbl = f"[vo{i}]"
        tempo_str = f"atempo={tempo:.5f}," if tempo > 1.001 else ""
        filter_parts.append(
            f"[{i}:a]aformat=sample_rates={TARGET_SR}:channel_layouts=stereo,"
            f"{tempo_str}highpass=f=70,volume=1.12,adelay={delay_ms}|{delay_ms}{lbl}"
        )
        amix_labels.append(lbl)

    filter_parts.append(
        f"{''.join(amix_labels)}amix=inputs={len(amix_labels)}:duration=first:normalize=0[vo_stem]"
    )
    vo_stem = work / "vo_stem.wav"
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

    raw_mix = work / "dry_mix_raw.wav"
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
    j_start = p1.stderr.rfind("{")
    j_end = p1.stderr.rfind("}") + 1
    stats = json.loads(p1.stderr[j_start:j_end])
    ln_filter = (
        f"loudnorm=I=-14.0:TP=-1.0:LRA=11:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    dry_norm = work / "dry_mix_norm.wav"
    subprocess.run(
        [
            FFMPEG, "-y", "-v", "error", "-i", str(raw_mix), "-af", ln_filter,
            "-t", f"{total_dur:.6f}", "-ar", str(TARGET_SR), "-ac", "2", "-c:a", "pcm_s16le", str(dry_norm),
        ],
        check=True,
    )
    print(f"Normalized dry master audio -> {dry_norm} (measured_I={stats['input_i']} -> -14.0 LUFS)")

    vid_list = work / "vid_concat.txt"
    with vid_list.open("w", encoding="utf-8") as lf:
        for s in scenes:
            norm_mp4 = work / f"vid_{s['idx']:02d}.mp4"
            if not (args.reuse_video and norm_mp4.exists() and s["idx"] != NUM_SCENES - 1):
                build_scene_video(s["idx"], s["mp4"], s["is_extend"], norm_mp4, s["frames"])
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
            str(out_mp4),
        ],
        check=True,
    )
    size_mb = out_mp4.stat().st_size / (1024 * 1024)
    print(f"\nDONE! Music-free 720p master: {out_mp4} ({size_mb:.2f} MB, {probe_duration(out_mp4):.2f}s)")

    act_starts = [
        (0, "Tapınak Kapanı, Zindan Direnişi ve Yiğit'in Gururu"),
        (9, "Sınırda Bekleyiş, Hayber Ruhu ve Göç Yolu"),
        (19, "Halep Sarayı'nda Altın Kafes ve Ticaret Kumpası"),
        (28, "Dergâh Baskını, İbn-i Arabî'nin Dersi ve Saray Haberi"),
        (36, "Afşin Bey'in Sızması, Atabey'in Planı ve Sınırdan Elçi"),
        (45, "Susturulan Şahitler ve Gece Yarısı Saraya Sızma"),
        (53, "Kurt Tuzağı, Çelik Çarpışması ve Sarayda Hapis"),
    ]
    lines = ["Bölüm 8 — Yol Ayrımı (Müziksiz Dry Master) Zaman Kodları", ""]
    lines.append("Bölümler (YouTube Chapters):")
    for idx, title in act_starts:
        lines.append(f"{format_tc(scenes[idx]['start'])} {title}")
    lines.append("")
    lines.append("Detaylı Sahne Listesi:")
    for s in scenes:
        ext_tag = " [Extend -22f]" if s["is_extend"] else ""
        lines.append(f"S{s['idx']:02d}: {format_tc(s['start'])} - {format_tc(s['end'])} ({s['dur']:.2f}s, {s['frames']}f){ext_tag}")
    timecodes_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote timecodes: {timecodes_txt}")


if __name__ == "__main__":
    main()
