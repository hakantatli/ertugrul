"""Render and assemble a 5-clip 9:16 vertical teaser Short for Episode 7 via ComfyUI."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

BOLUM7_DIR = Path(__file__).resolve().parent
if str(BOLUM7_DIR) not in sys.path:
    sys.path.insert(0, str(BOLUM7_DIR))

import render_scenes as rs  # noqa: E402

COMFY_URL = "https://potter-tank-kingdom-physics.trycloudflare.com"
OUT_DIR = BOLUM7_DIR / "shorts"
OUT_DIR.mkdir(parents=True, exist_ok=True)
FINAL_MP4 = OUT_DIR / "Bolum7_Shorts_Teaser_9x16.mp4"

UNET = "Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors"
CLIP = "qwen3vl_32b_minimax_h3_int8_convrot.safetensors"
VIDEO_VAE = "minimax_h3_video_vae_fp16.safetensors"
AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"
TURBO_LORA = "minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors"
BUNNY_LORA = "Bunny_weapon_combatV1.safetensors"

# 9:16 vertical clips (480x864 base -> RealESRGAN_x2 -> 1080x1920 @ 24fps).
CLIPS = [
    {
        "num": 1,
        "frames": 175,
        "seed": 707101,
        "bunny": 0.70,
        "ingredients": ["Halep Sokakları ve Saray Avlusu (Mekan)", "Ertuğrul Bey", "Titus"],
        "voice": None,
        "prompt": (
            "[Shot 1] BUNNY, 9:16 vertical widescreen-free tall cinema composition, 7-second intense midnight courtyard sword duel at the shut iron palace gate framed vertically low-angle beneath soaring striped stone arches and flickering orange wall torches: "
            "unhelmeted Turkic warrior S1 (long dark wavy shoulder-length hair, brown fur-trimmed leather chest vest, curved Turkish saber) drives forward from lower-left clashing steel-on-steel against unhelmeted scarred Templar commander S2 (dirty white red-cross surcoat, chainmail, heavy broadsword) on the right; "
            "bright golden spark showers explode vertically between their blades as S1 deflects an overhead chop and locks hilts face-to-face in dramatic torchlight leaving a faint dark-red streak on S2's sleeve, realistic PG-13 medieval swordplay."
        ),
        "soundscape": "Only sharp ringing steel sword clangs, blazing wall torch crackle, heavy armored footsteps on stone, and fierce breathing. Strictly non-verbal foley throughout.",
    },
    {
        "num": 2,
        "frames": 192,
        "seed": 707102,
        "bunny": None,
        "ingredients": ["Tapınak Kalesi Zindanı (Mekan)", "Turgut Alp", "Titus"],
        "voice": ("Turgut Alp", "voice_turgut_alp_fierce.wav", "turgut_alp_fierce"),
        "prompt": (
            "[Shot 1] 9:16 vertical tall cinema medium closeup inside the damp torchlit Templar fortress dungeon framed between tall arched stone vaults and hanging rusted iron chains: "
            "chained high overhead in the center-left, battered warrior S1 (long dark wavy hair tied back with a braid over his right shoulder, sleeveless torn dark olive-brown wool vest, bare muscular arms, bare chest with thin dark-red whip mark, zero sheepskin fur vest) lifts his proud defiant face from shadow toward scarred white-surcoated commander S2 standing on the right; "
            "S1 locks blazing unyielding eyes straight into S2 as warm orange torchlight flickers across glistening sweat and dust. "
            'S1 roars defiantly with raw unbroken warrior grit in Turkish using the voice timbre of <Audio 1>: <d>[Turkish] Canımı alabilirsin haçlı. Ama imanımı ve sırrımı asla! </d> '
            "S1 closes his jaw holding S2's glare without flinching in silence. S2 remains a calm, composed, and quiet observer throughout the shot."
        ),
        "soundscape": "Echoing damp stone dungeon stillness, subtle iron chain tension, and crackling wall torches.",
    },
    {
        "num": 3,
        "frames": 175,
        "seed": 707103,
        "bunny": 0.70,
        "ingredients": ["Halep Sokakları ve Saray Avlusu (Mekan)", "Bamsı Beyrek"],
        "voice": None,
        "prompt": (
            "[Shot 1] BUNNY, 9:16 vertical tall cinema composition, 7-second intense moonlit narrow Aleppo alley sword ambush on an empty bare stone floor with no crates or falling objects: "
            "broad-shouldered warrior S1 wielding twin curved forged-steel sabers stands centered in lower-mid frame facing exactly two dark-cloaked Templar soldiers charging straight at him down the torchlit limestone stairs; "
            "S1 cross-blocks the first soldier's overhead axe strike sending bright orange sparks shooting up toward the high stone archway, shoves him backward, then whips a sharp strike across the second soldier's leather-armored side leaving a subtle dark-red mark on his sleeve, realistic PG-13 medieval swordplay."
        ),
        "soundscape": "Only twin curved saber clang sparks, heavy leather-armor impact thud, echoing footsteps on bare stone, and torch crackle. Strictly non-verbal foley throughout.",
    },
    {
        "num": 4,
        "frames": 192,
        "seed": 707104,
        "bunny": 0.70,
        "ingredients": ["Halep Saray Zindanı (Mekan)", "Ertuğrul Bey"],
        "voice": None,
        "prompt": (
            "[Shot 1] BUNNY, 9:16 vertical tall cinema tracking shot sweeping down the soaring striped beige-and-ochre Aleppo palace dungeon corridor lined with rusted iron cell bars and flickering orange wall torches: "
            "unhelmeted warrior S1 (long dark wavy hair, brown fur-trimmed leather vest) stays firmly upright charging straight ahead into a bronze-armored palace spear guard blocking the vaulted cell passage; "
            "S1 deflects the thrusting spear sharply aside showering bright golden sparks across the tall wet arches, lands a forceful curved-saber slash across the guard's armored shoulder knocking him staggering against the iron bars, and storms onward deeper into the smoky corridor, realistic PG-13 medieval swordplay."
        ),
        "soundscape": "Only ringing curved saber deflecting spear shaft, heavy breastplate thud, iron cell bar clang, urgent boots on wet stone, and torch crackle. Strictly non-verbal foley throughout.",
    },
    {
        "num": 5,
        "frames": 192,
        "seed": 707105,
        "bunny": None,
        "ingredients": ["Tapınak Kalesi Zindanı (Mekan)", "Titus", "Şehzade Yiğit Alp"],
        "voice": ("Titus", "voice_titus_vengeful.wav", "titus_vengeful"),
        "prompt": (
            "[Shot 1] 9:16 vertical tall cinema dramatic cliffhanger closeup inside the smoky torchlit Templar stone dungeon framed by towering iron cell bars and flickering orange flames: "
            "backing against the locked iron bars, exhausted dust-stained Templar commander S1 firmly grasps teenage prince S2 by both shoulders in front of him, keeping both hands clearly visible on S2's shoulders while S1's blade stays sheathed down at his waist out of view; "
            "S2 stands with spotless clean skin across his face, jaw, and collar, keeping his eyes WIDE OPEN with a single tear gleaming on his cheek staring straight ahead. "
            'S1 barks sharply with manic desperate menace in Turkish using the voice timbre of <Audio 1>: <d>[Turkish] Bırak kılıcını Ertuğrul. Tek bir adım daha atarsan şehzade ölür! </d> '
            "S1 closes his jaw gripping S2's shoulders tightly in tense silence. S2 remains a calm, composed, and quiet observer throughout the shot."
        ),
        "soundscape": "Heavy echoing dungeon stillness, crackling iron wall torches, and tense ragged breathing.",
    },
]


def build_prompt_text(clip: dict, has_audio: bool) -> str:
    parts: list[str] = []
    pic_idx = 1
    char_idx = 1
    for ing in clip["ingredients"]:
        kind, _key, desc = rs.INGREDIENT_MAP[ing]
        if kind == "loc":
            parts.append(f"<Picture {pic_idx}> defines the 9:16 vertical historical filming environment ({desc}).")
            pic_idx += 1
        else:
            if has_audio and char_idx == 1:
                parts.append(f"S{char_idx} ({desc}) uses face identity from <Picture {pic_idx}>, costume from <Picture {pic_idx + 1}>, and voice timbre from <Audio 1>.")
            else:
                parts.append(f"S{char_idx} ({desc}) uses face identity from <Picture {pic_idx}> and costume from <Picture {pic_idx + 1}>.")
            pic_idx += 2
            char_idx += 1
    parts.append(clip["prompt"])
    parts.append("Photorealistic 35mm historical cinema film, natural lighting and true-to-life color balance, crisp skin and fabric textures.")
    return (
        "integrated_multimodal_description: " + " ".join(parts) + "\n"
        f"overall_soundscape: {clip['soundscape']}\n"
        "non_diegetic_music: None."
    )


def render_clip(clip: dict, manifest: dict) -> Path:
    out_mp4 = OUT_DIR / f"b7_short_{clip['num']:02d}.mp4"
    if out_mp4.exists() and out_mp4.stat().st_size > 100_000:
        print(f"SKIP existing clip: {out_mp4.name}", flush=True)
        return out_mp4

    print(f"\n=== Short Clip {clip['num']:02d} ({clip['frames']}f, bunny={clip['bunny']}) ===", flush=True)
    rs.free_memory_if_idle()

    ref_uploads: list[str] = []
    for ing in clip["ingredients"]:
        kind, key, _desc = rs.INGREDIENT_MAP[ing]
        if kind == "loc":
            lpath = rs.resolve_local_path(manifest["locations"][key], rs.REFS_DIR)
            ref_uploads.append(rs.upload_image(lpath, f"b7s_loc_{key}.png"))
        else:
            cinfo = manifest["characters"][key]
            p_port = rs.resolve_local_path(cinfo["portrait"], rs.REFS_DIR)
            p_body = rs.resolve_local_path(cinfo["body"], rs.REFS_DIR)
            ref_uploads.append(rs.upload_image(p_port, f"b7s_{key}_portrait.png"))
            ref_uploads.append(rs.upload_image(p_body, f"b7s_{key}_body.png"))

    audio_remote = None
    if clip["voice"]:
        _spk, wav_name, vkey = clip["voice"]
        wav_local = os.path.join(rs.VOICES_DIR, wav_name)
        audio_remote = rs.upload_image(wav_local, f"b7s_voice_{vkey}.wav")

    full_prompt = build_prompt_text(clip, has_audio=bool(audio_remote))

    wf: dict[str, dict] = {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": UNET, "weight_dtype": "default"}},
        "11": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": TURBO_LORA, "strength_model": 1.0}},
        "12": {"class_type": "CLIPLoader", "inputs": {"clip_name": CLIP, "type": "minimax", "device": "default"}},
        "13": {"class_type": "VAELoader", "inputs": {"vae_name": VIDEO_VAE}},
        "14": {"class_type": "VAELoader", "inputs": {"vae_name": AUDIO_VAE}},
    }
    model_src = ["11", 0]
    if clip["bunny"] is not None:
        wf["16"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": model_src, "lora_name": BUNNY_LORA, "strength_model": clip["bunny"]}}
        model_src = ["16", 0]
    wf["15"] = {"class_type": "MiniMaxH3SigmaShift", "inputs": {"model": model_src, "shift_video": 12.0, "shift_audio": 3.0}}
    model_src = ["15", 0]

    ref_inputs: dict[str, object] = {
        "clip": ["12", 0],
        "vae": ["13", 0],
        "audio_vae": ["14", 0],
        "prompt": full_prompt,
        "width": 480,
        "height": 864,
        "length": clip["frames"],
        "ref_image_size": "match",
    }
    for idx, rname in enumerate(ref_uploads):
        nid = str(20 + idx)
        wf[nid] = {"class_type": "LoadImage", "inputs": {"image": rname}}
        ref_inputs[f"ref_images.ref_image_{idx}"] = [nid, 0]
    if audio_remote:
        wf["29"] = {"class_type": "LoadAudio", "inputs": {"audio": audio_remote}}
        ref_inputs["ref_audios.ref_audio_0"] = ["29", 0]

    wf.update({
        "30": {"class_type": "MiniMaxH3ReferenceToVideo", "inputs": ref_inputs},
        "40": {"class_type": "RandomNoise", "inputs": {"noise_seed": clip["seed"]}},
        "41": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "42": {"class_type": "BasicScheduler", "inputs": {"model": model_src, "scheduler": "simple", "steps": 8, "denoise": 1.0}},
        "43": {"class_type": "BasicGuider", "inputs": {"model": model_src, "conditioning": ["30", 0]}},
        "44": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["40", 0], "guider": ["43", 0], "sampler": ["41", 0], "sigmas": ["42", 0], "latent_image": ["30", 1]}},
        "50": {"class_type": "VAEDecode", "inputs": {"samples": ["44", 0], "vae": ["13", 0]}},
        "51": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["44", 0], "vae": ["14", 0]}},
        "55": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x2.pth"}},
        "56": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["55", 0], "image": ["50", 0]}},
        "57": {"class_type": "ImageScale", "inputs": {"image": ["56", 0], "upscale_method": "lanczos", "width": 1080, "height": 1920, "crop": "disabled"}},
        "60": {"class_type": "CreateVideo", "inputs": {"images": ["57", 0], "audio": ["51", 0], "fps": 24.0}},
        "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b7_short_{clip['num']:02d}", "format": "auto", "codec": "auto"}},
    })

    entry = rs.queue_and_wait(wf, poll_sec=5.0, max_wait_sec=2400)
    files = entry["outputs"]["61"].get("images") or entry["outputs"]["61"].get("videos") or entry["outputs"]["61"].get("gifs")
    if not files:
        raise RuntimeError(f"Unexpected SaveVideo outputs: {entry['outputs']['61']}")
    rs.download_output(files[0], str(out_mp4))
    return out_mp4


def assemble_teaser(clips: list[Path]) -> None:
    ff = rs.find_ffmpeg() or "/opt/homebrew/bin/ffmpeg"
    concat_txt = OUT_DIR / "concat.txt"
    with concat_txt.open("w", encoding="utf-8") as f:
        for p in clips:
            f.write(f"file '{p}'\n")

    raw_mp4 = OUT_DIR / "_raw_teaser.mp4"
    subprocess.run(
        [
            ff, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "24",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            str(raw_mp4),
        ],
        check=True,
    )
    p1 = subprocess.run(
        [ff, "-y", "-i", str(raw_mp4), "-af", "loudnorm=I=-14.0:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    stats = json.loads(p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}") + 1])
    ln = (
        f"loudnorm=I=-14.0:TP=-1.0:LRA=11:measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:offset={stats['target_offset']}:linear=true"
    )
    subprocess.run(
        [
            ff, "-y", "-v", "error", "-i", str(raw_mp4),
            "-c:v", "copy", "-af", ln,
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            str(FINAL_MP4),
        ],
        check=True,
    )
    raw_mp4.unlink(missing_ok=True)
    size_mb = FINAL_MP4.stat().st_size / (1024 * 1024)
    print(f"\nDONE! Teaser Short: {FINAL_MP4} ({size_mb:.2f} MB)", flush=True)


def main() -> None:
    rs.COMFY_URL = COMFY_URL
    with open(rs.MANIFEST_JSON, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    rendered = [render_clip(c, manifest) for c in CLIPS]
    assemble_teaser(rendered)


if __name__ == "__main__":
    main()
