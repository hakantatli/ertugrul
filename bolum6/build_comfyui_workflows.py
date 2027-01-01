"""Build modular ComfyUI LiteGraph UI workflows for Episode 6 (7 blocks + 1 template)."""
from __future__ import annotations

import json
import sys
import uuid
from pathlib import Path

BOLUM6_DIR = Path(__file__).resolve().parent
if str(BOLUM6_DIR) not in sys.path:
    sys.path.insert(0, str(BOLUM6_DIR))

import render_scenes as rs  # noqa: E402

OUT_DIR = BOLUM6_DIR / "comfyui-workflows"

UNET_FILE = "minimax_h3_ref2va_pruned_int8_convrot.safetensors"
LORA_FILE = "minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors"
CLIP_FILE = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
VIDEO_VAE_FILE = "minimax_h3_video_vae_int8_convrot.safetensors"
AUDIO_VAE_FILE = "minimax_h3_audio_vae_fp32.safetensors"
UPSCALER_FILE = "RealESRGAN_x2.pth"

BLOCKS: list[tuple[str, str, list[int]]] = [
    ("bolum6_blok01_s00_s06.json", "Blok 1 (S00 - S06)", [0, 1, 2, 3, 4, 5, 6]),
    ("bolum6_blok02_s07_s12.json", "Blok 2 (S07 - S12)", [7, 8, 9, 10, 11, 12]),
    ("bolum6_blok03_s13_s18.json", "Blok 3 (S13 - S18)", [13, 14, 15, 16, 17, 18]),
    ("bolum6_blok04_s19_s24.json", "Blok 4 (S19 - S24)", [19, 20, 21, 22, 23, 24]),
    ("bolum6_blok05_s25_s30.json", "Blok 5 (S25 - S30)", [25, 26, 27, 28, 29, 30]),
    ("bolum6_blok06_s31_s36.json", "Blok 6 (S31 - S36)", [31, 32, 33, 34, 35, 36]),
    ("bolum6_blok07_s37_s41.json", "Blok 7 (S37 - S41)", [37, 38, 39, 40, 41]),
    ("bolum6_sahne_template.json", "Tek Sahne Sablonu (S01 Ornek)", [1]),
]

GROUP_COLORS = ("#3f789e", "#3a6b5c", "#6c5b7b", "#8a6042", "#4b6b88", "#5a7247", "#7c4d5b")


class GraphBuilder:
    """Builds valid ComfyUI v0.4 LiteGraph workflow dictionaries."""

    def __init__(self) -> None:
        self.nodes: list[dict] = []
        self.links: list[list] = []
        self.groups: list[dict] = []
        self._next_node_id = 1
        self._next_link_id = 1
        self._node_map: dict[int, dict] = {}

    def add_node(
        self,
        node_type: str,
        pos: tuple[int, int],
        size: tuple[int, int],
        outputs: list[tuple[str, str]],
        widgets_values: list | None = None,
        inputs_spec: list[dict] | None = None,
        title: str | None = None,
        properties: dict | None = None,
        color: str | None = None,
        bgcolor: str | None = None,
    ) -> int:
        nid = self._next_node_id
        self._next_node_id += 1
        node = {
            "id": nid,
            "type": node_type,
            "pos": [pos[0], pos[1]],
            "size": [size[0], size[1]],
            "flags": {},
            "order": len(self.nodes),
            "mode": 0,
            "inputs": inputs_spec if inputs_spec is not None else [],
            "outputs": [
                {"name": name, "type": typ, "links": [], "slot_index": idx}
                for idx, (name, typ) in enumerate(outputs)
            ],
            "properties": properties or {"cnr_id": "comfy-core", "ver": "0.33.0", "Node name for S&R": node_type},
        }
        if widgets_values is not None:
            node["widgets_values"] = widgets_values
        if title:
            node["title"] = title
        if color:
            node["color"] = color
        if bgcolor:
            node["bgcolor"] = bgcolor
        self.nodes.append(node)
        self._node_map[nid] = node
        return nid

    def connect(
        self,
        src_id: int,
        src_slot: int,
        dst_id: int,
        dst_name: str,
        typ: str,
        label: str | None = None,
        shape: int | None = None,
        widget_name: str | None = None,
    ) -> int:
        lid = self._next_link_id
        self._next_link_id += 1
        self.links.append([lid, src_id, src_slot, dst_id, len(self._node_map[dst_id]["inputs"]), typ])

        src_out = self._node_map[src_id]["outputs"][src_slot]
        src_out["links"].append(lid)

        inp: dict = {"name": dst_name, "type": typ, "link": lid}
        if label is not None:
            inp["label"] = label
        if shape is not None:
            inp["shape"] = shape
        if widget_name is not None:
            inp["widget"] = {"name": widget_name}
        self._node_map[dst_id]["inputs"].append(inp)
        return lid

    def add_group(self, title: str, bounding: list[int], color: str = "#3f789e") -> None:
        self.groups.append(
            {
                "id": len(self.groups) + 1,
                "title": title,
                "bounding": bounding,
                "color": color,
                "font_size": 24,
                "flags": {},
            }
        )

    def to_workflow(self) -> dict:
        return {
            "id": str(uuid.uuid4()),
            "revision": 0,
            "last_node_id": self._next_node_id - 1,
            "last_link_id": self._next_link_id - 1,
            "nodes": self.nodes,
            "links": self.links,
            "groups": self.groups,
            "config": {},
            "extra": {"ds": {"scale": 0.45, "offset": [80, 40]}},
            "version": 0.4,
        }


def build_shared_loaders(g: GraphBuilder, title: str, scene_nums: list[int], scenes: dict[int, dict]) -> dict[str, int]:
    """Create shared model, LoRA, CLIP, VAE, upscaler, sampler, and guide note column."""
    x0 = 40
    unet_id = g.add_node("UNETLoader", (x0, 60), (360, 82), [("MODEL", "MODEL")], [UNET_FILE, "default"], title="MiniMax H3 Ref2VA UNET")
    lora_id = g.add_node("LoraLoaderModelOnly", (x0, 185), (360, 82), [("MODEL", "MODEL")], [LORA_FILE, 1.0], title="Turbo-Fusion 8-Step LoRA")
    g.connect(unet_id, 0, lora_id, "model", "MODEL")

    shift_id = g.add_node(
        "MiniMaxH3SigmaShift",
        (x0, 310),
        (360, 82),
        [("MODEL", "MODEL")],
        [12.0, 3.0],
        title="Sigma Shift (12.0 / 3.0)",
        properties={"Node name for S&R": "MiniMaxH3SigmaShift"},
    )
    g.connect(lora_id, 0, shift_id, "model", "MODEL")

    clip_id = g.add_node("CLIPLoader", (x0, 435), (360, 106), [("CLIP", "CLIP")], [CLIP_FILE, "minimax", "default"], title="Qwen3-VL CLIP")
    vvae_id = g.add_node("VAELoader", (x0, 585), (360, 58), [("VAE", "VAE")], [VIDEO_VAE_FILE], title="MiniMax H3 Video VAE")
    avae_id = g.add_node("VAELoader", (x0, 685), (360, 58), [("VAE", "VAE")], [AUDIO_VAE_FILE], title="MiniMax H3 Audio VAE")
    up_id = g.add_node("UpscaleModelLoader", (x0, 785), (360, 58), [("UPSCALE_MODEL", "UPSCALE_MODEL")], [UPSCALER_FILE], title="RealESRGAN x2")
    smp_id = g.add_node("KSamplerSelect", (x0, 885), (360, 58), [("SAMPLER", "SAMPLER")], ["euler"], title="Sampler (euler)")

    lines = [
        f"## Bolum 6 — {title}",
        "",
        "Model zinciri: `minimax_h3_ref2va_pruned_int8_convrot` + `Turbo-Fusion 8-step` + `SigmaShift(12, 3)` + `RealESRGAN_x2 (1280x720 @ 24fps)`.",
        "",
        "### Sahneler",
    ]
    for s in scene_nums:
        sc = scenes[s]
        dlg = sc.get("dialogue")
        spk = f" | {dlg[0]}" if dlg else " | (Sessiz/Aksiyon)"
        ext_note = " [Extend <- B5 S41]" if (sc["mode"] == "Extend" and s == 0) else (f" [Extend <- S{s - 1:02d}]" if sc["mode"] == "Extend" else "")
        lines.append(f"- **S{s:02d}** ({sc['duration']}s / {sc['frames']}f{ext_note}){spk}")

    lines.extend([
        "",
        "### Kullanim Notu",
        "- Tek bir sahneyi yeniden uretmek icin diger sahne gruplarini sag tik > **Bypass Group Nodes** yapabilirsiniz.",
        "- `Extend` sahneleri ebeveyn sahnenin son karesini `ImageFromBatch` ile (veya S00 icin `b6_s00_guide_from_b5_s41.png` ile) alir.",
        "- Tum karakter ve mekan referanslari (`b6_ref_*`, `b6_voice_*`) sunucuda hazirdir.",
    ])

    g.add_node("MarkdownNote", (x0, 990), (360, 440), [], ["\n".join(lines)], title="Blok Notu", properties={})
    g.add_group(f"Ortak Modeller — {title}", [x0 - 20, 10, 400, 1445], "#2f5d62")

    return {
        "model": shift_id,
        "clip": clip_id,
        "vvae": vvae_id,
        "avae": avae_id,
        "upscaler": up_id,
        "sampler": smp_id,
    }


def collect_scene_refs(scene_num: int, sc: dict, manifest: dict, voices_manifest: dict) -> tuple[list[tuple[str, str]], tuple[str, str] | None]:
    """Return ordered remote (image_name, label) tuples and optional remote (audio_name, speaker)."""
    ingredients = rs.order_ingredients_for_scene(sc, scene_num)
    ref_images: list[tuple[str, str]] = []
    for ing in ingredients:
        kind, key, _desc = rs.INGREDIENT_MAP[ing]
        if kind == "loc":
            _ = manifest["locations"][key]
            ref_images.append((f"b6_ref_loc_{key}.png", f"Mekan: {ing}"))
        else:
            _ = manifest["characters"][key]
            ref_images.append((f"b6_ref_{key}_portrait.png", f"Yuz: {ing}"))
            ref_images.append((f"b6_ref_{key}_body.png", f"Govde: {ing}"))

    dlg = sc.get("dialogue")
    ref_audio = None
    if dlg:
        speaker, _line = dlg
        resolved = rs.resolve_scene_voice(scene_num, speaker, voices_manifest)
        if resolved:
            vkey, _wav = resolved
            ref_audio = (f"b6_voice_{vkey}.wav", speaker)
    return ref_images, ref_audio


def add_scene_row(
    g: GraphBuilder,
    scene_num: int,
    row_idx: int,
    scenes: dict[int, dict],
    manifest: dict,
    voices_manifest: dict,
    shared: dict[str, int],
    decoded_video_nodes: dict[int, tuple[int, int]],
) -> None:
    """Build one complete horizontal MiniMax H3 scene pipeline row inside its own group."""
    sc = scenes[scene_num]
    is_cross_extend = sc["mode"] == "Extend" and scene_num == 0
    is_local_extend = sc["mode"] == "Extend" and (scene_num - 1) in decoded_video_nodes
    is_extend = is_cross_extend or is_local_extend
    ref_images, ref_audio = collect_scene_refs(scene_num, sc, manifest, voices_manifest)
    full_prompt = rs.build_minimax_prompt(
        sc,
        rs.order_ingredients_for_scene(sc, scene_num),
        has_audio=bool(ref_audio),
        is_extend=is_extend,
    )
    seed = 602600 + scene_num * 17

    y0 = 60 + row_idx * 800
    x_refs = 500
    x_r2v = 830
    x_guide = 1350
    x_samp = 1660 if is_extend else 1350
    x_dec = x_samp + 330
    x_up = x_dec + 270
    x_out = x_up + 310

    img_nodes: list[int] = []
    for idx, (fname, label) in enumerate(ref_images):
        col = idx // 2
        row = idx % 2
        ix = x_refs + (col * 155 if len(ref_images) > 4 else 0)
        iy = y0 + (row * 165 if len(ref_images) > 4 else idx * 145)
        w = 145 if len(ref_images) > 4 else 280
        h = 145 if len(ref_images) > 4 else 130
        nid = g.add_node("LoadImage", (ix, iy), (w, h), [("IMAGE", "IMAGE"), ("MASK", "MASK")], [fname, "image"], title=label)
        img_nodes.append(nid)

    audio_nid = None
    if ref_audio:
        audio_file, speaker = ref_audio
        ay = y0 + 520
        audio_nid = g.add_node("LoadAudio", (x_refs, ay), (280, 96), [("AUDIO", "AUDIO")], [audio_file], title=f"Ses: {speaker}")

    r2v_id = g.add_node(
        "MiniMaxH3ReferenceToVideo",
        (x_r2v, y0),
        (480, 470),
        [("positive", "CONDITIONING"), ("LATENT", "LATENT")],
        [full_prompt, 864, 480, sc["frames"], "match"],
        title=f"S{scene_num:02d} Ref2Video ({sc['frames']}f)",
    )
    g.connect(shared["clip"], 0, r2v_id, "clip", "CLIP")
    g.connect(shared["vvae"], 0, r2v_id, "vae", "VAE", shape=7)
    g.connect(shared["avae"], 0, r2v_id, "audio_vae", "VAE", shape=7)
    for idx, img_id in enumerate(img_nodes):
        g.connect(img_id, 0, r2v_id, f"ref_images.ref_image_{idx}", "IMAGE", label=f"ref_image_{idx}", shape=7)
    if audio_nid is not None:
        g.connect(audio_nid, 0, r2v_id, "ref_audios.ref_audio_0", "AUDIO", label="ref_audio_0", shape=7)

    cond_src_id = r2v_id
    if is_cross_extend:
        img_guide_id = g.add_node("LoadImage", (x_guide, y0), (260, 120), [("IMAGE", "IMAGE"), ("MASK", "MASK")], ["b6_s00_guide_from_b5_s41.png", "image"], title="B5 S41 Son Kare")
        guide_id = g.add_node(
            "MiniMaxH3AddGuide",
            (x_guide, y0 + 150),
            (260, 150),
            [("positive", "CONDITIONING")],
            [0],
            title="Add Guide (B5 S41 -> B6 S00)",
            properties={"Node name for S&R": "MiniMaxH3AddGuide"},
        )
        g.connect(r2v_id, 0, guide_id, "positive", "CONDITIONING")
        g.connect(r2v_id, 1, guide_id, "latent", "LATENT")
        g.connect(shared["vvae"], 0, guide_id, "vae", "VAE", shape=7)
        g.connect(img_guide_id, 0, guide_id, "image", "IMAGE", shape=7)
        cond_src_id = guide_id
    elif is_local_extend:
        parent_num = scene_num - 1
        parent_vae_id, parent_frames = decoded_video_nodes[parent_num]
        batch_id = g.add_node(
            "ImageFromBatch",
            (x_guide, y0),
            (260, 106),
            [("IMAGE", "IMAGE")],
            [parent_frames - 1, 1],
            title=f"S{parent_num:02d} Son Kare ({parent_frames - 1})",
        )
        g.connect(parent_vae_id, 0, batch_id, "image", "IMAGE")

        guide_id = g.add_node(
            "MiniMaxH3AddGuide",
            (x_guide, y0 + 150),
            (260, 150),
            [("positive", "CONDITIONING")],
            [0],
            title=f"Add Guide (S{parent_num:02d} -> S{scene_num:02d})",
            properties={"Node name for S&R": "MiniMaxH3AddGuide"},
        )
        g.connect(r2v_id, 0, guide_id, "positive", "CONDITIONING")
        g.connect(r2v_id, 1, guide_id, "latent", "LATENT")
        g.connect(shared["vvae"], 0, guide_id, "vae", "VAE", shape=7)
        g.connect(batch_id, 0, guide_id, "image", "IMAGE", shape=7)
        cond_src_id = guide_id

    noise_id = g.add_node("RandomNoise", (x_samp, y0), (280, 82), [("NOISE", "NOISE")], [seed, "fixed"], title=f"Seed {seed}")
    sched_id = g.add_node("BasicScheduler", (x_samp, y0 + 125), (280, 106), [("SIGMAS", "SIGMAS")], ["simple", 8, 1.0], title="Scheduler (8 step)")
    g.connect(shared["model"], 0, sched_id, "model", "MODEL")

    guider_id = g.add_node("BasicGuider", (x_samp, y0 + 275), (280, 66), [("GUIDER", "GUIDER")], title="Basic Guider")
    g.connect(shared["model"], 0, guider_id, "model", "MODEL")
    g.connect(cond_src_id, 0, guider_id, "conditioning", "CONDITIONING")

    adv_id = g.add_node("SamplerCustomAdvanced", (x_samp, y0 + 385), (280, 130), [("output", "LATENT"), ("denoised_output", "LATENT")], title="Sampler")
    g.connect(noise_id, 0, adv_id, "noise", "NOISE")
    g.connect(guider_id, 0, adv_id, "guider", "GUIDER")
    g.connect(shared["sampler"], 0, adv_id, "sampler", "SAMPLER")
    g.connect(sched_id, 0, adv_id, "sigmas", "SIGMAS")
    g.connect(r2v_id, 1, adv_id, "latent_image", "LATENT")

    vdec_id = g.add_node("VAEDecode", (x_dec, y0), (220, 66), [("IMAGE", "IMAGE")], title="Video VAE Decode")
    g.connect(adv_id, 0, vdec_id, "samples", "LATENT")
    g.connect(shared["vvae"], 0, vdec_id, "vae", "VAE")
    decoded_video_nodes[scene_num] = (vdec_id, sc["frames"])

    adec_id = g.add_node("VAEDecodeAudio", (x_dec, y0 + 120), (220, 66), [("AUDIO", "AUDIO")], title="Audio VAE Decode")
    g.connect(adv_id, 0, adec_id, "samples", "LATENT")
    g.connect(shared["avae"], 0, adec_id, "vae", "VAE")

    up_id = g.add_node("ImageUpscaleWithModel", (x_up, y0), (260, 66), [("IMAGE", "IMAGE")], title="RealESRGAN x2")
    g.connect(shared["upscaler"], 0, up_id, "upscale_model", "UPSCALE_MODEL")
    g.connect(vdec_id, 0, up_id, "image", "IMAGE")

    scale_id = g.add_node("ImageScale", (x_up, y0 + 115), (260, 150), [("IMAGE", "IMAGE")], ["lanczos", 1280, 720, "disabled"], title="1280x720 Lanczos")
    g.connect(up_id, 0, scale_id, "image", "IMAGE")

    cv_id = g.add_node("CreateVideo", (x_out, y0), (300, 170), [("VIDEO", "VIDEO")], [24, "auto", "sRGB", "auto", "none"], title="CreateVideo (24fps)")
    g.connect(scale_id, 0, cv_id, "images", "IMAGE")
    g.connect(adec_id, 0, cv_id, "audio", "AUDIO", shape=7)

    sv_id = g.add_node(
        "SaveVideo",
        (x_out, y0 + 215),
        (320, 260),
        [("video", "VIDEO")],
        [f"video/b6_s{scene_num:02d}", "auto", "auto"],
        title=f"Save b6_s{scene_num:02d}",
        properties={"cnr_id": "comfy-core", "ver": "0.33.0"},
    )
    g.connect(cv_id, 0, sv_id, "video", "VIDEO")

    dlg = sc.get("dialogue")
    spk_txt = f" | {dlg[0]}" if dlg else ""
    group_title = f"S{scene_num:02d} | {sc['mode']} | {sc['duration']}s ({sc['frames']}f){spk_txt}"
    group_w = (x_out + 340) - (x_refs - 20)
    g.add_group(group_title, [x_refs - 20, y0 - 45, group_w, 720], GROUP_COLORS[row_idx % len(GROUP_COLORS)])


def build_block_workflow(title: str, scene_nums: list[int], scenes: dict[int, dict], manifest: dict, voices_manifest: dict) -> dict:
    """Build one complete ComfyUI LiteGraph workflow for the given list of scene numbers."""
    g = GraphBuilder()
    shared = build_shared_loaders(g, title, scene_nums, scenes)
    decoded_video_nodes: dict[int, tuple[int, int]] = {}
    for row_idx, s_num in enumerate(scene_nums):
        add_scene_row(g, s_num, row_idx, scenes, manifest, voices_manifest, shared, decoded_video_nodes)
    return g.to_workflow()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    scenes = rs.parse_scenes(rs.SCRIPT_MD)
    manifest = json.loads(Path(rs.MANIFEST_JSON).read_text(encoding="utf-8"))
    voices_manifest = json.loads(Path(rs.VOICES_MANIFEST_JSON).read_text(encoding="utf-8"))

    for fname, title, scene_nums in BLOCKS:
        wf = build_block_workflow(title, scene_nums, scenes, manifest, voices_manifest)
        out_path = OUT_DIR / fname
        out_path.write_text(json.dumps(wf, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {out_path} ({len(wf['nodes'])} nodes, {len(wf['links'])} links, scenes={scene_nums})")


if __name__ == "__main__":
    main()
