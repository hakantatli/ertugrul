"""Episode 9 ComfyUI MiniMax-H3 Ref2VA renderer with MiniMaxH3MotionContext raw latent chaining."""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

COMFY_USER_AGENT = "Bolum9-ComfyUI-Renderer/1.0"
COMFY_LOCAL_WIN_URL = "http://127.0.0.1:8189"
COMFY_URL = "http://192.168.1.150:8189"
COMFY_ZEROTIER_URL = "http://10.12.196.153:8189"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REFS_DIR = os.path.join(BASE_DIR, "refs")
VOICES_DIR = os.path.join(REFS_DIR, "voices")
DIALOGUE_VOICES_DIR = os.path.join(VOICES_DIR, "dialogue")
SCENES_JSON = os.path.join(BASE_DIR, "bolum9_scenes.json")
MANIFEST_JSON = os.path.join(REFS_DIR, "refs_manifest.json")
VOICES_MANIFEST_JSON = os.path.join(VOICES_DIR, "voices_manifest.json")
SAHNE_DIR = os.path.join(BASE_DIR, "Sahne")
CHECK_FRAME_DIR = os.path.join(SAHNE_DIR, "check_frames")

DEFAULT_UNET = "Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors"
DEFAULT_TURBO_LORA = "minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors"
DEFAULT_CLIP = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
DEFAULT_VIDEO_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
DEFAULT_AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"
DEFAULT_CINEMATIC_LORA = "Cinematic.safetensors"
DEFAULT_REALISM_LORA = "h3-realism-people-t2v-i2v-r2v.safetensors"
DEFAULT_COMBAT_LORA = "Bunny_weapon_combatV1.safetensors"


def slugify_key(name: str) -> str:
    repl = str.maketrans("ğĞüÜşŞıİöÖçÇ", "gGuUsSiIoOcC")
    cleaned = name.translate(repl).lower()
    cleaned = re.sub(r"[^a-z0-9]+", "_", cleaned)
    return cleaned.strip("_")


def snap_minimax_length(seconds: int) -> int:
    """Snap duration in seconds (at 24 fps) onto the MiniMax-H3 17k+5 frame grid."""
    target = int(round(seconds * 24))
    k = max(1, int(round((target - 5) / 17.0)))
    frames = 17 * k + 5
    while frames > 362:
        k -= 1
        frames = 17 * k + 5
    return frames


def find_ffmpeg() -> str | None:
    found = shutil.which("ffmpeg")
    if found:
        return found
    if os.path.isfile("/opt/homebrew/bin/ffmpeg"):
        return "/opt/homebrew/bin/ffmpeg"
    return None


def find_ffprobe() -> str | None:
    found = shutil.which("ffprobe")
    if found:
        return found
    if os.path.isfile("/opt/homebrew/bin/ffprobe"):
        return "/opt/homebrew/bin/ffprobe"
    return None


def http_json(method: str, path: str, payload: dict | None = None, timeout: int = 30, retries: int = 3) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"User-Agent": COMFY_USER_AGENT}
    if data is not None:
        headers["Content-Type"] = "application/json"
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(f"{COMFY_URL}{path}", data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(2 * attempt)
    raise last_exc  # type: ignore[misc]


def free_memory_if_idle() -> None:
    try:
        q = http_json("GET", "/queue", timeout=20, retries=2)
        if q.get("queue_running") or q.get("queue_pending"):
            print("ComfyUI is busy; skipping /free and queueing.", flush=True)
            return
        http_json("POST", "/free", {"unload_models": True, "free_memory": True}, timeout=20, retries=2)
        print("ComfyUI idle; freed VRAM/RAM cache.", flush=True)
    except Exception as exc:
        print(f"Warning: queue/free check failed ({exc})", flush=True)


def upload_file(local_path: str, remote_name: str, retries: int = 5) -> str:
    boundary = f"----ComfyBoundary{uuid.uuid4().hex}"
    mime = mimetypes.guess_type(local_path)[0] or "application/octet-stream"
    with open(local_path, "rb") as f:
        file_bytes = f.read()
    parts = [
        f'--{boundary}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'.encode("utf-8"),
        f'--{boundary}\r\nContent-Disposition: form-data; name="image"; filename="{remote_name}"\r\nContent-Type: {mime}\r\n\r\n'.encode("utf-8"),
        file_bytes,
        f"\r\n--{boundary}--\r\n".encode("utf-8"),
    ]
    body = b"".join(parts)
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(
            f"{COMFY_URL}/upload/image",
            data=body,
            headers={"Content-Type": f"multipart/form-data; boundary={boundary}", "User-Agent": COMFY_USER_AGENT},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read().decode("utf-8"))["name"]
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            print(f"  upload retry {attempt}/{retries} for {remote_name}: {exc}", flush=True)
            if attempt < retries:
                time.sleep(3 * attempt)
    raise last_exc  # type: ignore[misc]


def queue_and_wait(workflow: dict, poll_sec: float = 5.0, max_wait_sec: int = 2400) -> dict:
    client_id = f"b9_{uuid.uuid4().hex[:8]}"
    resp = http_json("POST", "/prompt", {"prompt": workflow, "client_id": client_id}, timeout=30)
    if "error" in resp:
        raise RuntimeError(f"ComfyUI prompt error: {resp}")
    prompt_id = resp["prompt_id"]
    print(f"Queued prompt_id={prompt_id}", flush=True)

    t0 = time.time()
    missing_streak = 0
    down_streak = 0
    while time.time() - t0 < max_wait_sec:
        time.sleep(poll_sec)
        try:
            hist = http_json("GET", f"/history/{prompt_id}", timeout=20)
            down_streak = 0
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            down_streak += 1
            print(f"  poll warning ({down_streak}/24): {exc}", flush=True)
            if down_streak >= 24:
                raise RuntimeError(f"ComfyUI unreachable while waiting for {prompt_id}") from exc
            continue
        if prompt_id in hist:
            entry = hist[prompt_id]
            st = entry.get("status", {})
            st_str = st.get("status_str")
            elapsed = time.time() - t0
            print(f"Finished prompt_id={prompt_id} status={st_str} in {elapsed:.1f}s", flush=True)
            if st_str != "success":
                raise RuntimeError(f"ComfyUI execution failed: {json.dumps(st, indent=2)}")
            return entry
        try:
            q = http_json("GET", "/queue", timeout=15, retries=1)
            active_ids = [item[1] for item in (q.get("queue_running") or []) + (q.get("queue_pending") or []) if len(item) > 1]
            if prompt_id in active_ids:
                missing_streak = 0
            else:
                missing_streak += 1
                if missing_streak >= 6:
                    raise RuntimeError(f"Prompt {prompt_id} vanished from /queue and /history")
        except RuntimeError:
            raise
        except Exception:
            pass
        elapsed = time.time() - t0
        if int(elapsed) % 60 < poll_sec:
            print(f"  still running... {elapsed:.0f}s elapsed", flush=True)
    raise TimeoutError(f"Timed out waiting for {prompt_id}")


def download_output(file_info: dict, local_path: str, retries: int = 5) -> str:
    params = urllib.parse.urlencode({
        "filename": file_info["filename"],
        "subfolder": file_info.get("subfolder", ""),
        "type": file_info.get("type", "output"),
    })
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(f"{COMFY_URL}/view?{params}", headers={"User-Agent": COMFY_USER_AGENT})
            with urllib.request.urlopen(req, timeout=240) as resp, open(local_path, "wb") as f:
                while True:
                    chunk = resp.read(1024 * 1024)
                    if not chunk:
                        break
                    f.write(chunk)
            mb = os.path.getsize(local_path) / (1024 * 1024)
            print(f"Downloaded {local_path} ({mb:.2f} MB)", flush=True)
            return local_path
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            print(f"  download retry {attempt}/{retries} for {file_info['filename']}: {exc}", flush=True)
            if attempt < retries:
                time.sleep(4 * attempt)
    raise last_exc  # type: ignore[misc]


def extract_check_frames(scene_num: int, out_suffix: str = "") -> str | None:
    vid = os.path.join(SAHNE_DIR, f"{scene_num:02d}{out_suffix}.mp4")
    if not os.path.exists(vid):
        return None
    os.makedirs(CHECK_FRAME_DIR, exist_ok=True)
    grid_path = os.path.join(CHECK_FRAME_DIR, f"s{scene_num:02d}{out_suffix}_grid.jpg")
    ff = find_ffmpeg()
    fp = find_ffprobe()
    if not ff:
        return None
    fps_rate = 0.65
    if fp:
        pr = subprocess.run(
            [fp, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", vid],
            capture_output=True, text=True,
        )
        try:
            dur_s = float(pr.stdout.strip())
            if dur_s > 0.5:
                fps_rate = 7.6 / dur_s
        except Exception:
            pass
    proc = subprocess.run(
        [
            ff, "-y", "-v", "error", "-i", vid,
            "-vf", f"fps={fps_rate:.4f},scale=320:180:flags=lanczos,tile=4x2",
            "-frames:v", "1", "-q:v", "3", grid_path,
        ],
        capture_output=True, text=True,
    )
    if proc.returncode == 0 and os.path.isfile(grid_path):
        print(f"CHECK_GRID {grid_path}", flush=True)
        return grid_path
    return None


def resolve_dialogue_wav(scene: dict) -> str | None:
    if scene.get("audio_mode") != "fully_copy" or not scene.get("speaker"):
        return None
    sid = scene["id"]
    key = f"s{sid:02d}_{slugify_key(scene['speaker'])}_line_clean.wav"
    wav_path = os.path.join(DIALOGUE_VOICES_DIR, key)
    if not os.path.isfile(wav_path):
        raise FileNotFoundError(f"Scene {sid:02d} missing fully_copy dialogue WAV: {wav_path}")
    return wav_path


def build_workflow(
    scene: dict,
    ref_uploads: list[tuple[str, str]],
    audio_remote: str | None,
    use_seed: int,
    steps: int = 8,
    width: int = 1024,
    height: int = 576,
    cinematic_strength: float = 0.40,
    realism_strength: float = 0.45,
    bunny_override: float | None = None,
    out_suffix: str = "",
    keep_untrimmed: bool = False,
    unet_name: str = DEFAULT_UNET,
    turbo_lora_name: str = DEFAULT_TURBO_LORA,
    cinematic_lora_name: str = DEFAULT_CINEMATIC_LORA,
    realism_lora_name: str = DEFAULT_REALISM_LORA,
    combat_lora_name: str = DEFAULT_COMBAT_LORA,
    clip_name: str = DEFAULT_CLIP,
    video_vae_name: str = DEFAULT_VIDEO_VAE,
    audio_vae_name: str = DEFAULT_AUDIO_VAE,
) -> tuple[dict[str, dict], dict]:
    sid = scene["id"]
    frames = snap_minimax_length(scene["duration"])
    bunny_strength = bunny_override if bunny_override is not None else float(scene["models"].get("bunny_lora", 0.0))
    mctx = scene.get("motion_context", {})
    use_mctx = bool(mctx.get("enabled"))
    chain_id = mctx.get("chain_id")
    clip_index = int(mctx.get("clip_index", 1))
    context_length = str(mctx.get("context_length", "22"))
    audio_context_length = int(mctx.get("audio_context_length", 18))
    geiru_drop = bool(mctx.get("geiru_drop", False))
    sound_release = int(mctx.get("sound_release", 12))
    latent_prefix = mctx.get("latent_prefix") or f"bolum9_ctx/{chain_id}"
    is_loc_f0 = bool(scene.get("loc_f0")) and (not use_mctx or clip_index == 1)

    workflow: dict[str, dict] = {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": unet_name, "weight_dtype": "default"}},
        "11": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": turbo_lora_name, "strength_model": 1.0}},
        "12": {"class_type": "CLIPLoader", "inputs": {"clip_name": clip_name, "type": "minimax", "device": "default"}},
        "13": {"class_type": "VAELoader", "inputs": {"vae_name": video_vae_name}},
        "14": {"class_type": "VAELoader", "inputs": {"vae_name": audio_vae_name}},
    }

    model_src = ["11", 0]
    if bunny_strength > 0.0:
        workflow["16"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": model_src, "lora_name": combat_lora_name, "strength_model": bunny_strength},
        }
        model_src = ["16", 0]
    if cinematic_strength > 0.0:
        workflow["17"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": model_src, "lora_name": cinematic_lora_name, "strength_model": cinematic_strength},
        }
        model_src = ["17", 0]
    if realism_strength > 0.0:
        workflow["18"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": model_src, "lora_name": realism_lora_name, "strength_model": realism_strength},
        }
        model_src = ["18", 0]

    workflow["15"] = {
        "class_type": "MiniMaxH3SigmaShift",
        "inputs": {"model": model_src, "shift_video": 12.0, "shift_audio": 3.0},
    }
    model_src = ["15", 0]

    ref_inputs: dict[str, object] = {
        "clip": ["12", 0],
        "vae": ["13", 0],
        "audio_vae": ["14", 0],
        "prompt": scene["prompt"],
        "width": width,
        "height": height,
        "length": frames,
        "ref_image_size": "match",
    }
    for idx, (rname, _role) in enumerate(ref_uploads):
        nid = str(20 + idx)
        workflow[nid] = {"class_type": "LoadImage", "inputs": {"image": rname}}
        ref_inputs[f"ref_images.ref_image_{idx}"] = [nid, 0]

    if audio_remote:
        workflow["29"] = {"class_type": "LoadAudio", "inputs": {"audio": audio_remote}}
        ref_inputs["ref_audios.ref_audio_0"] = ["29", 0]

    workflow["30"] = {"class_type": "MiniMaxH3ReferenceToVideo", "inputs": ref_inputs}

    cond_src = ["30", 0]
    latent_src = ["30", 1]

    if use_mctx:
        # Raw latent chaining via MiniMaxH3MotionContext (no H.264/VAE round-trip).
        mc_inputs: dict[str, object] = {
            "conditioning": ["30", 0],
            "latent": ["30", 1],
            "context_length": context_length,
            "audio_context_length": audio_context_length,
            "geiru_drop": geiru_drop,
            "sound_release": sound_release,
        }
        if clip_index > 1:
            # SaveLatent appends _00001.safetensors to filename_prefix; pass exact file path so chains never collide.
            prev_latent_file = f"{latent_prefix}_{clip_index - 1:05d}.safetensors"
            workflow["34"] = {
                "class_type": "MiniMaxH3MotionContextLoadLatent",
                "inputs": {
                    "latent_path": prev_latent_file,
                    "clip_index": clip_index - 1,
                    "stock_format": False,
                    "folder": "output",
                },
            }
            mc_inputs["context_latent"] = ["34", 0]
        workflow["35"] = {"class_type": "MiniMaxH3MotionContext", "inputs": mc_inputs}
        cond_src = ["35", 0]
        latent_src = ["35", 2]
    elif is_loc_f0:
        if not ref_uploads:
            raise RuntimeError(f"Scene {sid:02d}: loc_f0 requires a location reference image.")
        workflow["34"] = {"class_type": "LoadImage", "inputs": {"image": ref_uploads[0][0]}}
        workflow["37"] = {
            "class_type": "ImageScale",
            "inputs": {
                "image": ["34", 0],
                "upscale_method": "lanczos",
                "width": width,
                "height": height,
                "crop": "disabled",
            },
        }
        workflow["35"] = {
            "class_type": "MiniMaxH3AddGuide",
            "inputs": {
                "positive": ["30", 0],
                "latent": ["30", 1],
                "frame_idx": 0,
                "vae": ["13", 0],
                "image": ["37", 0],
            },
        }
        cond_src = ["35", 0]

    workflow.update({
        "40": {"class_type": "RandomNoise", "inputs": {"noise_seed": use_seed}},
        "41": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "42": {"class_type": "BasicScheduler", "inputs": {"model": model_src, "scheduler": "simple", "steps": steps, "denoise": 1.0}},
        "43": {"class_type": "BasicGuider", "inputs": {"model": model_src, "conditioning": cond_src}},
        "44": {
            "class_type": "SamplerCustomAdvanced",
            "inputs": {
                "noise": ["40", 0],
                "guider": ["43", 0],
                "sampler": ["41", 0],
                "sigmas": ["42", 0],
                "latent_image": latent_src,
            },
        },
        "50": {"class_type": "VAEDecode", "inputs": {"samples": ["44", 0], "vae": ["13", 0]}},
        "51": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["44", 0], "vae": ["14", 0]}},
    })

    if use_mctx:
        workflow["45"] = {
            "class_type": "MiniMaxH3MotionContextSaveLatent",
            "inputs": {
                "latent": ["44", 0],
                "filename_prefix": latent_prefix,
                "clip_index": clip_index,
                "pin_frames": ["35", 1],
                "geiru_drop": ["35", 3],
            },
        }

    img_out = ["50", 0]
    aud_out = ["51", 0]
    trimmed_in_comfy = False
    if use_mctx and clip_index > 1 and not keep_untrimmed:
        workflow["52"] = {
            "class_type": "MiniMaxH3MotionContextTrim",
            "inputs": {
                "images": ["50", 0],
                "audio": ["51", 0],
                "trim_frames": ["35", 1],
                "fps": 24.0,
                "match_tail": True,
                "geiru_drop": ["35", 3],
                "last_clip": False,
            },
        }
        img_out = ["52", 0]
        aud_out = ["52", 1]
        trimmed_in_comfy = True

    workflow.update({
        "60": {"class_type": "CreateVideo", "inputs": {"images": img_out, "audio": aud_out, "fps": 24.0}},
        "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b9_s{sid:02d}{out_suffix}", "format": "auto", "codec": "auto"}},
    })

    summary = {
        "scene": sid,
        "mode": scene["mode"],
        "frames": frames,
        "unet": unet_name,
        "turbo_lora": turbo_lora_name,
        "cinematic_lora": f"{cinematic_lora_name}@{cinematic_strength:.2f}" if cinematic_strength > 0 else "Off",
        "realism_lora": f"{realism_lora_name}@{realism_strength:.2f}" if realism_strength > 0 else "Off",
        "bunny_lora": f"{combat_lora_name}@{bunny_strength:.2f}" if bunny_strength > 0 else "Off",
        "resolution": f"{width}x{height} (native, --no-realesrgan)",
        "steps": steps,
        "sampler": "euler",
        "scheduler": "simple",
        "sigma_shift": "video=12.0, audio=3.0",
        "seed": use_seed,
        "guide": (
            f"MotionContext({latent_prefix}, clip={clip_index}, ctx={context_length}f, audio_ctx={audio_context_length}f, geiru={geiru_drop}, trim={trimmed_in_comfy})"
            if use_mctx
            else ("LocF0" if is_loc_f0 else "None")
        ),
        "refs": len(ref_uploads),
        "audio": "fully_copy" if audio_remote else "None",
    }
    return workflow, summary


def print_params(summary: dict) -> None:
    print(
        f"PARAMS S{summary['scene']:02d}: "
        f"UNet={summary['unet']} | Turbo={summary['turbo_lora']} | "
        f"Cinematic={summary['cinematic_lora']} | Realism={summary['realism_lora']} | Combat={summary['bunny_lora']} | "
        f"Res={summary['resolution']} | Steps={summary['steps']} {summary['sampler']}/{summary['scheduler']} | "
        f"SigmaShift=({summary['sigma_shift']}) | Seed={summary['seed']} | "
        f"Mode={summary['mode']} | Guide={summary['guide']} | Refs={summary['refs']} | Audio={summary['audio']}",
        flush=True,
    )


def render_scene(
    scene: dict,
    manifest: dict,
    args: argparse.Namespace,
) -> str | None:
    sid = scene["id"]
    os.makedirs(SAHNE_DIR, exist_ok=True)
    out_mp4 = os.path.join(SAHNE_DIR, f"{sid:02d}{args.out_suffix}.mp4")
    if os.path.exists(out_mp4) and not args.force and not args.dry_run:
        print(f"SKIP S{sid:02d}: {out_mp4} already exists (use --force to overwrite).", flush=True)
        return out_mp4

    use_seed = args.seed if args.seed is not None else (203900 + sid * 17 + args.seed_offset)
    wav_local = resolve_dialogue_wav(scene)

    ref_plan: list[tuple[str, str]] = []
    loc_path = manifest["locations"][scene["location_key"]]
    if not os.path.isfile(loc_path):
        raise FileNotFoundError(f"Missing location ref: {loc_path}")
    ref_plan.append((loc_path, f"b9_loc_{scene['location_key']}.png"))

    for ck in scene["character_keys"]:
        cinfo = manifest["characters"][ck]
        p_port = cinfo["portrait"]
        p_body = cinfo["body"]
        if not os.path.isfile(p_port) or not os.path.isfile(p_body):
            raise FileNotFoundError(f"Missing char ref for {ck}: {p_port} / {p_body}")
        ref_plan.append((p_port, f"b9_char_{ck}_portrait.png"))
        ref_plan.append((p_body, f"b9_char_{ck}_body.png"))

    if args.dry_run:
        fake_uploads = [(rname, rname) for _lp, rname in ref_plan]
        fake_audio = os.path.basename(wav_local) if wav_local else None
        wf, summary = build_workflow(
            scene=scene,
            ref_uploads=fake_uploads,
            audio_remote=fake_audio,
            use_seed=use_seed,
            steps=args.steps,
            width=args.width,
            height=args.height,
            cinematic_strength=args.cinematic_strength,
            realism_strength=args.realism_strength,
            bunny_override=args.bunny_strength,
            out_suffix=args.out_suffix,
            keep_untrimmed=args.keep_untrimmed,
        )
        print_params(summary)
        print(f"  DRY_RUN nodes={sorted(wf.keys(), key=int)} mctx_save={'45' in wf} mctx_load={'34' in wf and wf['34']['class_type']=='MiniMaxH3MotionContextLoadLatent'} mctx_trim={'52' in wf}", flush=True)
        return None

    print(f"\n=== Rendering S{sid:02d} ({scene['mode']}, {scene['duration']}s) ===", flush=True)
    free_memory_if_idle()
    ref_uploads: list[tuple[str, str]] = []
    for lp, rname in ref_plan:
        uploaded = upload_file(lp, rname)
        ref_uploads.append((uploaded, rname))

    audio_remote = None
    if wav_local:
        audio_remote = upload_file(wav_local, f"b9_dlg_{os.path.basename(wav_local)}")

    wf, summary = build_workflow(
        scene=scene,
        ref_uploads=ref_uploads,
        audio_remote=audio_remote,
        use_seed=use_seed,
        steps=args.steps,
        width=args.width,
        height=args.height,
        cinematic_strength=args.cinematic_strength,
        realism_strength=args.realism_strength,
        bunny_override=args.bunny_strength,
        out_suffix=args.out_suffix,
        keep_untrimmed=args.keep_untrimmed,
    )
    print_params(summary)
    entry = queue_and_wait(wf, poll_sec=5.0, max_wait_sec=4200)
    outputs = entry["outputs"]["61"]
    files = outputs.get("images") or outputs.get("videos") or outputs.get("gifs")
    if not files:
        raise RuntimeError(f"Unexpected SaveVideo outputs: {outputs}")
    download_output(files[0], out_mp4)
    extract_check_frames(sid, out_suffix=args.out_suffix)
    return out_mp4


def resolve_comfy_url(explicit_url: str | None) -> str:
    if explicit_url:
        return explicit_url.rstrip("/")
    candidates = (COMFY_LOCAL_WIN_URL, COMFY_URL, COMFY_ZEROTIER_URL) if os.name == "nt" else (COMFY_URL, COMFY_ZEROTIER_URL)
    for cand in candidates:
        try:
            with urllib.request.urlopen(f"{cand}/queue", timeout=3) as resp:
                if resp.status == 200:
                    return cand
        except Exception:
            continue
    return COMFY_URL


def main() -> int:
    global COMFY_URL
    ap = argparse.ArgumentParser(description="Episode 9 ComfyUI MiniMax-H3 Ref2VA + MotionContext renderer")
    ap.add_argument("--scenes", required=True, help="Comma-separated scene IDs or ranges, e.g. 2,3 or 0-62")
    ap.add_argument("--url", default=None, help="Explicit ComfyUI URL")
    ap.add_argument("--steps", type=int, default=8)
    ap.add_argument("--width", type=int, default=1024)
    ap.add_argument("--height", type=int, default=576)
    ap.add_argument("--cinematic-strength", type=float, default=0.40)
    ap.add_argument("--realism-strength", type=float, default=0.45)
    ap.add_argument("--bunny-strength", type=float, default=None, help="Override per-scene Bunny strength")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--out-suffix", default="")
    ap.add_argument("--keep-untrimmed", action="store_true", help="Do not apply MiniMaxH3MotionContextTrim in ComfyUI")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="Validate workflow graphs and asset paths without calling ComfyUI")
    args = ap.parse_args()

    target_ids: list[int] = []
    for part in args.scenes.split(","):
        p = part.strip()
        if not p:
            continue
        if "-" in p:
            a, b = p.split("-", 1)
            target_ids.extend(range(int(a), int(b) + 1))
        else:
            target_ids.append(int(p))

    scenes_data = json.load(open(SCENES_JSON, encoding="utf-8"))
    by_id = {sc["id"]: sc for sc in scenes_data["scenes"]}
    manifest = json.load(open(MANIFEST_JSON, encoding="utf-8"))

    if not args.dry_run:
        COMFY_URL = resolve_comfy_url(args.url)
        print(f"Using ComfyUI URL: {COMFY_URL}", flush=True)

    for sid in target_ids:
        if sid not in by_id:
            raise KeyError(f"Unknown scene ID: {sid}")
        render_scene(by_id[sid], manifest, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
