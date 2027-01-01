"""Render Sahne 8 (Kara Toygar) emotion test variants (Alt A vs Alt B2) on ComfyUI."""
from __future__ import annotations
import json
import os
import sys

BOLUM4_DIR = "/Users/hakantatli/Video/bolum4"
TEST_DIR = os.path.join(BOLUM4_DIR, "emotion_tests")
sys.path.insert(0, BOLUM4_DIR)

import render_scenes as r4  # noqa: E402


def render_s08_variant(label: str, wav_path: str, out_mp4: str, seed: int = 402836) -> None:
    if not os.path.isfile(wav_path):
        raise FileNotFoundError(wav_path)

    r4.COMFY_URL = r4.resolve_comfy_url(None)
    scenes = r4.parse_scenes(r4.SCRIPT_MD)
    with open(r4.MANIFEST_JSON, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    sc = scenes[8]
    scene_ingredients = r4.order_ingredients_for_scene(sc, 8)
    print(f"\n=== S08 Emotion Test [{label}] | Seed={seed} | Audio={os.path.basename(wav_path)} ===", flush=True)
    r4.free_memory_if_idle()

    ref_uploads: list[tuple[str, str]] = []
    for ing in scene_ingredients:
        kind, key, _desc = r4.INGREDIENT_MAP[ing]
        if kind == "char":
            cinfo = manifest["characters"][key]
            p_port = r4.resolve_local_path(cinfo["portrait"], r4.REFS_DIR)
            p_body = r4.resolve_local_path(cinfo["body"], r4.REFS_DIR)
            ref_uploads.append((r4.upload_image(p_port, f"b4_ref_{key}_portrait.png"), f"{key}_portrait"))
            ref_uploads.append((r4.upload_image(p_body, f"b4_ref_{key}_body.png"), f"{key}_body"))
        else:
            lpath = r4.resolve_local_path(manifest["locations"][key], r4.REFS_DIR)
            ref_uploads.append((r4.upload_image(lpath, f"b4_ref_loc_{key}.png"), f"loc_{key}"))

    audio_remote = r4.upload_image(wav_path, f"b4_test_s08_{label}.wav")
    full_prompt = r4.build_minimax_prompt(sc, scene_ingredients, has_audio=True, is_extend=False)

    workflow: dict[str, dict] = {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_ref2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
        "11": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": "minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors", "strength_model": 1.0}},
        "12": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
        "13": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"}},
        "14": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
        "15": {"class_type": "MiniMaxH3SigmaShift", "inputs": {"model": ["11", 0], "shift_video": 12.0, "shift_audio": 3.0}},
    }

    ref_inputs: dict[str, object] = {
        "clip": ["12", 0],
        "vae": ["13", 0],
        "audio_vae": ["14", 0],
        "prompt": full_prompt,
        "width": 864,
        "height": 480,
        "length": sc["frames"],
        "ref_image_size": "match",
    }

    for idx, (rname, _role) in enumerate(ref_uploads):
        nid = str(20 + idx)
        workflow[nid] = {"class_type": "LoadImage", "inputs": {"image": rname}}
        ref_inputs[f"ref_images.ref_image_{idx}"] = [nid, 0]

    workflow["29"] = {"class_type": "LoadAudio", "inputs": {"audio": audio_remote}}
    ref_inputs["ref_audios.ref_audio_0"] = ["29", 0]
    workflow["30"] = {"class_type": "MiniMaxH3ReferenceToVideo", "inputs": ref_inputs}

    workflow.update({
        "40": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "41": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "42": {"class_type": "BasicScheduler", "inputs": {"model": ["15", 0], "scheduler": "simple", "steps": 8, "denoise": 1.0}},
        "43": {"class_type": "BasicGuider", "inputs": {"model": ["15", 0], "conditioning": ["30", 0]}},
        "44": {
            "class_type": "SamplerCustomAdvanced",
            "inputs": {
                "noise": ["40", 0],
                "guider": ["43", 0],
                "sampler": ["41", 0],
                "sigmas": ["42", 0],
                "latent_image": ["30", 1],
            },
        },
        "50": {"class_type": "VAEDecode", "inputs": {"samples": ["44", 0], "vae": ["13", 0]}},
        "51": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["44", 0], "vae": ["14", 0]}},
        "55": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x2.pth"}},
        "56": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["55", 0], "image": ["50", 0]}},
        "57": {"class_type": "ImageScale", "inputs": {"image": ["56", 0], "upscale_method": "lanczos", "width": 1280, "height": 720, "crop": "disabled"}},
        "60": {"class_type": "CreateVideo", "inputs": {"images": ["57", 0], "audio": ["51", 0], "fps": 24.0}},
        "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b4_test_s08_{label}", "format": "auto", "codec": "auto"}},
    })

    entry = r4.queue_and_wait(workflow, poll_sec=5.0, max_wait_sec=28800)
    files = entry["outputs"]["61"].get("images") or entry["outputs"]["61"].get("videos") or entry["outputs"]["61"].get("gifs")
    r4.download_output(files[0], out_mp4)


def main() -> None:
    render_s08_variant(
        "altA",
        os.path.join(TEST_DIR, "voice_s08_altA_el_angry.wav"),
        os.path.join(TEST_DIR, "s08_altA_minimax_angry_el_ref.mp4"),
    )
    render_s08_variant(
        "altB2",
        os.path.join(TEST_DIR, "voice_s08_altB2_gemini_acting.wav"),
        os.path.join(TEST_DIR, "s08_altB2_minimax_gemini_acting_ref.mp4"),
    )


if __name__ == "__main__":
    main()
