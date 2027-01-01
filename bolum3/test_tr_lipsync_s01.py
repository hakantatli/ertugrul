"""One-off Scene 01 test for native Turkish dialogue & lip-sync on ComfyUI MiniMax H3 REF2VA."""
from __future__ import annotations
import json
import os
import sys
import time

sys.path.insert(0, "/Users/hakantatli/Video/bolum3")
import render_scenes as rs


def wait_until_idle(max_wait: int = 120) -> None:
    t0 = time.time()
    while time.time() - t0 < max_wait:
        q = rs.http_json("GET", "/queue", timeout=15, retries=2)
        if not q.get("queue_running") and not q.get("queue_pending"):
            return
        print("Waiting for ComfyUI interrupt/idle...", flush=True)
        rs.http_json("POST", "/interrupt", timeout=15, retries=1)
        time.sleep(3)


def main() -> None:
    rs.COMFY_URL = rs.resolve_comfy_url(None)
    wait_until_idle()
    rs.free_memory_if_idle()

    with open(rs.MANIFEST_JSON, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    r_loc = rs.upload_image(manifest["locations"]["halep_taht_salonu"], "b3_ref_loc_halep_taht_salonu.png")
    r_ert_p = rs.upload_image(manifest["characters"]["ertugrul"]["portrait"], "b3_ref_ertugrul_portrait.png")
    r_ert_b = rs.upload_image(manifest["characters"]["ertugrul"]["body"], "b3_ref_ertugrul_body.png")
    r_azi_p = rs.upload_image(manifest["characters"]["emir_el_aziz"]["portrait"], "b3_ref_emir_el_aziz_portrait.png")
    r_azi_b = rs.upload_image(manifest["characters"]["emir_el_aziz"]["body"], "b3_ref_emir_el_aziz_body.png")

    prompt = (
        "16:9 widescreen photorealistic 35mm historical cinema film sequence. "
        "<Picture 1> is the exact 16:9 filming environment setting: the grand 13th-century Ayyubid Aleppo palace throne hall interior "
        "with carved striped sandstone arches, polished marble floor, crimson woven carpets, ornate wooden throne dais, and golden afternoon sunbeams. "
        "<Picture 2> (face identity only, ignore its plain studio backdrop) and <Picture 3> (costume reference only, ignore its plain studio backdrop) show "
        "Ertugrul: resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, dark navy inner tunic, brown leather chest vest with dark fur trim. "
        "<Picture 4> (face identity only, ignore its plain studio backdrop) and <Picture 5> (costume reference only, ignore its plain studio backdrop) show "
        "Emir El-Aziz: handsome regal 30-year-old Ayyubid emir of Aleppo with trimmed dark beard, ornate ivory-and-gold silk turban, deep emerald and gold-embroidered kaftan. "
        "Every single frame from frame 1 through the final frame takes place fully inside the real 3D physical environment of <Picture 1>; "
        "strictly NO plain dark studio background, NO isolated portrait cutout shot, NO subtitles, NO on-screen text. "
        "14-second dialogue scene inside the sunlit Aleppo palace throne hall: camera holds a steady medium-two-shot framing Ertugrul standing firmly at center-left facing Emir El-Aziz seated upright on his throne dais at right. "
        "From seconds 0 to 8, Ertugrul looks steadily at Emir El-Aziz, presses his fist briefly over his heart, and speaks clearly in natural resonant Turkish with crisp accurate lip-sync: "
        "\"Emir El-Aziz, obam için yurt isterim. Karşılığında iki bin alp emrindedir.\" "
        "From seconds 9 to 13, camera holds as Emir El-Aziz tilts his chin proudly, narrows his observant dark eyes, and replies calmly in clear natural Turkish with exact lip-sync: "
        "\"Kayılar cesurdur, görelim bakalım.\" "
        "Preserve every character's exact facial identity, beard, headdress, and costume details throughout the entire clip. "
        "35mm film grain, rich natural contrast, clean unobstructed theatrical cinema frame. "
        "Audio: clear expressive spoken Turkish dialogue matching lip movements exactly, subtle marble hall acoustics, zero English speech, zero narrator, strictly no background music."
    )

    workflow = {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_ref2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
        "11": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": "minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors", "strength_model": 1.0}},
        "12": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
        "13": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"}},
        "14": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
        "20": {"class_type": "LoadImage", "inputs": {"image": r_loc}},
        "21": {"class_type": "LoadImage", "inputs": {"image": r_ert_p}},
        "22": {"class_type": "LoadImage", "inputs": {"image": r_ert_b}},
        "23": {"class_type": "LoadImage", "inputs": {"image": r_azi_p}},
        "24": {"class_type": "LoadImage", "inputs": {"image": r_azi_b}},
        "30": {
            "class_type": "MiniMaxH3ReferenceToVideo",
            "inputs": {
                "clip": ["12", 0],
                "vae": ["13", 0],
                "audio_vae": ["14", 0],
                "prompt": prompt,
                "width": 864,
                "height": 480,
                "length": 345,
                "ref_image_size": "match",
                "ref_images.ref_image_0": ["20", 0],
                "ref_images.ref_image_1": ["21", 0],
                "ref_images.ref_image_2": ["22", 0],
                "ref_images.ref_image_3": ["23", 0],
                "ref_images.ref_image_4": ["24", 0],
            },
        },
        "40": {"class_type": "RandomNoise", "inputs": {"noise_seed": 302901}},
        "41": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
        "42": {"class_type": "BasicScheduler", "inputs": {"model": ["11", 0], "scheduler": "beta", "steps": 6, "denoise": 1.0}},
        "43": {"class_type": "BasicGuider", "inputs": {"model": ["11", 0], "conditioning": ["30", 0]}},
        "44": {
            "class_type": "SamplerCustomAdvanced",
            "inputs": {"noise": ["40", 0], "guider": ["43", 0], "sampler": ["41", 0], "sigmas": ["42", 0], "latent_image": ["30", 1]},
        },
        "50": {"class_type": "VAEDecode", "inputs": {"samples": ["44", 0], "vae": ["13", 0]}},
        "51": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["44", 0], "vae": ["14", 0]}},
        "55": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x2.pth"}},
        "56": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["55", 0], "image": ["50", 0]}},
        "57": {"class_type": "ImageScale", "inputs": {"image": ["56", 0], "upscale_method": "lanczos", "width": 1280, "height": 720, "crop": "disabled"}},
        "60": {"class_type": "CreateVideo", "inputs": {"images": ["57", 0], "audio": ["51", 0], "fps": 24.0}},
        "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": "video/b3_test_s01_tr_lipsync", "format": "auto", "codec": "auto"}},
    }

    entry = rs.queue_and_wait(workflow, poll_sec=5.0, max_wait_sec=2400)
    outputs = entry["outputs"]["61"]
    files = outputs.get("images") or outputs.get("videos") or outputs.get("gifs")
    out_mp4 = os.path.join(rs.SAHNE_DIR, "test_s01_tr_lipsync.mp4")
    rs.download_output(files[0], out_mp4)
    print("DONE TEST:", out_mp4, flush=True)


if __name__ == "__main__":
    main()
