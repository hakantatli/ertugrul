"""Prepare and neutralize all 23 character refs + 7 location refs for Episode 3 in /Users/hakantatli/Video/bolum3/refs/."""
from collections import deque
import glob
import json
import os
import shutil
import unicodedata
import bpy
import numpy as np

BOLUM2_REF_DIR = "/Users/hakantatli/Video/bolum2/refs"
CHAR_ROOT = "/Users/hakantatli/Video/osmanli/Karakterler"
MEKAN_ROOT = "/Users/hakantatli/Video/osmanli/Mekan"
OUT_DIR = "/Users/hakantatli/Video/bolum3/refs"
os.makedirs(OUT_DIR, exist_ok=True)

TARGET_BG = np.array([0.13, 0.15, 0.17], dtype=np.float32)  # #22262C dark neutral charcoal

NEW_CHARACTER_SOURCES = {
    "emir_el_aziz": {
        "portrait": os.path.join(CHAR_ROOT, "Emir El-Aziz", "resim_20261206190035.jpg"),
        "body": os.path.join(CHAR_ROOT, "Emir El-Aziz", "resim_20261206190049.jpg"),
    },
    "nasir": {
        "portrait": os.path.join(CHAR_ROOT, "Nasır", "resim_20261206190128.jpg"),
        "body": os.path.join(CHAR_ROOT, "Nasır", "resim_20261206190138.jpg"),
    },
    "rachelle": {
        "portrait": os.path.join(CHAR_ROOT, "Rachelle", "resim_20261206185916.jpg"),
        "body": os.path.join(CHAR_ROOT, "Rachelle", "resim_20261206190025.jpg"),
    },
}

NEW_LOCATIONS = {
    "halep_taht_salonu": "Halep_Saray",
    "kara_toygar_karargah": "Kara_Toygar_Kararg",
}


def find_location_file(prefix: str) -> str:
    """Resolve macOS NFD/NFC filenames robustly inside MEKAN_ROOT."""
    target_nfc = unicodedata.normalize("NFC", prefix).lower()
    for path in sorted(glob.glob(os.path.join(MEKAN_ROOT, "*"))):
        name_nfc = unicodedata.normalize("NFC", os.path.basename(path)).lower()
        if name_nfc.startswith(target_nfc):
            return path
    raise FileNotFoundError(f"Location matching prefix '{prefix}' not found in {MEKAN_ROOT}")


def load_rgba(path: str, scale_to: tuple[int, int] | None = None) -> np.ndarray:
    img = bpy.data.images.load(path, check_existing=False)
    if scale_to is not None:
        img.scale(scale_to[0], scale_to[1])
    w, h = img.size
    arr = np.array(img.pixels[:], dtype=np.float32).reshape((h, w, 4))
    bpy.data.images.remove(img)
    return arr


def save_rgba(arr: np.ndarray, path: str) -> None:
    h, w, _ = arr.shape
    img = bpy.data.images.new(os.path.basename(path), width=w, height=h, alpha=True)
    img.pixels[:] = np.clip(arr, 0.0, 1.0).ravel()
    img.filepath_raw = path
    img.file_format = "PNG"
    img.save()
    bpy.data.images.remove(img)


def resize_nn(arr: np.ndarray, out_h: int, out_w: int) -> np.ndarray:
    h, w, _ = arr.shape
    ys = np.linspace(0, h - 1, out_h).astype(np.int32)
    xs = np.linspace(0, w - 1, out_w).astype(np.int32)
    return arr[ys[:, None], xs[None, :]]


def neutralize_array(arr: np.ndarray) -> np.ndarray:
    """Flood-fill white studio backdrop from borders and replace with #22262C + radial vignette."""
    h, w, _ = arr.shape
    rgb = arr[:, :, :3]
    lum = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]
    sat = rgb.max(axis=2) - rgb.min(axis=2)

    border_lum = np.concatenate([lum[0, :], lum[-1, :], lum[:, 0], lum[:, -1]])
    border_sat = np.concatenate([sat[0, :], sat[-1, :], sat[:, 0], sat[:, -1]])
    white_border_ratio = float(((border_lum > 0.85) & (border_sat < 0.08)).mean())
    if white_border_ratio < 0.35:
        return arr

    seed_mask = (lum > 0.88) & (sat < 0.08)
    expand_mask = (lum > 0.78) & (sat < 0.10)

    visited = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w):
        for y in (0, h - 1):
            if seed_mask[y, x] and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if seed_mask[y, x] and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and expand_mask[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))

    bg = visited.astype(np.float32)
    fg = ~visited
    bg_dil = visited.copy()
    for _ in range(2):
        p = np.pad(bg_dil, 1, mode="edge")
        bg_dil = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:] | bg_dil
    edge = fg & bg_dil

    edge_bg = np.clip((lum - 0.58) / 0.36, 0.0, 1.0) * np.clip(1.0 - sat * 4.0, 0.0, 1.0)
    bg_weight = np.where(edge, edge_bg, bg)

    bp = np.pad(bg_weight, 1, mode="edge")
    bg_smooth = bp[1:-1, 1:-1] * 0.5 + (bp[:-2, 1:-1] + bp[2:, 1:-1] + bp[1:-1, :-2] + bp[1:-1, 2:]) * 0.125
    bg_weight = np.where(edge | visited, np.maximum(bg_weight * 0.7, bg_smooth), 0.0)

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r2 = ((xx / w - 0.5) * 2.0) ** 2 + ((yy / h - 0.5) * 2.0) ** 2
    vig = np.clip(1.12 - 0.25 * r2, 0.75, 1.12)[:, :, None]
    bg_col = TARGET_BG[None, None, :] * vig

    out_rgb = rgb * (1.0 - bg_weight[:, :, None]) + bg_col * bg_weight[:, :, None]
    return np.concatenate([np.clip(out_rgb, 0.0, 1.0), np.ones((h, w, 1), dtype=np.float32)], axis=2)


def main() -> None:
    with open(os.path.join(BOLUM2_REF_DIR, "refs_manifest.json"), "r", encoding="utf-8") as f:
        b2_manifest = json.load(f)

    manifest = {"characters": {}, "locations": {}}

    # 1. Copy all 20 existing characters and 5 locations from bolum2/refs
    for key, info in b2_manifest["characters"].items():
        port_dst = os.path.join(OUT_DIR, f"{key}_portrait.png")
        body_dst = os.path.join(OUT_DIR, f"{key}_body.png")
        shutil.copy2(info["portrait"], port_dst)
        shutil.copy2(info["body"], body_dst)
        manifest["characters"][key] = {
            "portrait": port_dst,
            "body": body_dst,
            "src_portrait": info["src_portrait"],
            "src_body": info["src_body"],
        }

    for loc_key, src_path in b2_manifest["locations"].items():
        loc_dst = os.path.join(OUT_DIR, f"loc_{loc_key}.png")
        shutil.copy2(src_path, loc_dst)
        manifest["locations"][loc_key] = loc_dst

    print(f"Copied {len(manifest['characters'])} characters and {len(manifest['locations'])} locations from bolum2/refs.")

    # 2. Process 3 new characters (crop + white backdrop neutralization)
    char_tiles = []
    for key, paths in NEW_CHARACTER_SOURCES.items():
        port_arr = load_rgba(paths["portrait"])
        ph, pw, _ = port_arr.shape
        sq = min(ph, pw)
        px0 = (pw - sq) // 2
        py0 = (ph - sq) // 2
        port_crop = neutralize_array(port_arr[py0:py0 + sq, px0:px0 + sq])

        body_arr = load_rgba(paths["body"])
        bh, bw, _ = body_arr.shape
        bx0 = int(bw * 0.34)
        bx1 = int(bw * 0.66)
        body_crop = neutralize_array(body_arr[:, bx0:bx1])

        port_out = os.path.join(OUT_DIR, f"{key}_portrait.png")
        body_out = os.path.join(OUT_DIR, f"{key}_body.png")
        save_rgba(port_crop, port_out)
        save_rgba(body_crop, body_out)

        manifest["characters"][key] = {
            "portrait": port_out,
            "body": body_out,
            "src_portrait": os.path.basename(paths["portrait"]),
            "src_body": os.path.basename(paths["body"]),
        }
        print(f"OK new char {key:15s} -> portrait={port_crop.shape[1]}x{port_crop.shape[0]}, body={body_crop.shape[1]}x{body_crop.shape[0]}")

        t_port = resize_nn(port_crop, 240, 240)
        t_body = resize_nn(body_crop, 240, 144)
        pad = np.full((240, 12, 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
        char_tiles.append(np.concatenate([t_port, pad, t_body, pad], axis=1))

    # 3. Process 2 new locations -> 1280x720 PNG
    loc_tiles = []
    for loc_key, prefix in NEW_LOCATIONS.items():
        src_path = find_location_file(prefix)
        arr = load_rgba(src_path, scale_to=(1280, 720))
        loc_out = os.path.join(OUT_DIR, f"loc_{loc_key}.png")
        save_rgba(arr, loc_out)
        manifest["locations"][loc_key] = loc_out
        print(f"OK new loc  {loc_key:20s} -> {arr.shape[1]}x{arr.shape[0]} ({os.path.basename(src_path)})")
        loc_tiles.append(resize_nn(arr, 240, 426))

    # 4. Save visual audit contact sheet for the 3 new characters + 2 new locations
    # Top row (placed last in Blender bottom-up array): 3 chars; Bottom row: 2 locations
    top_row = np.concatenate(char_tiles, axis=1)
    bot_pad = np.full((240, 16, 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
    bot_row = np.concatenate([loc_tiles[0], bot_pad, loc_tiles[1]], axis=1)
    target_w = max(top_row.shape[1], bot_row.shape[1])
    if top_row.shape[1] < target_w:
        extra = np.full((240, target_w - top_row.shape[1], 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
        top_row = np.concatenate([top_row, extra], axis=1)
    if bot_row.shape[1] < target_w:
        extra = np.full((240, target_w - bot_row.shape[1], 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
        bot_row = np.concatenate([bot_row, extra], axis=1)
    sep = np.full((12, target_w, 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
    grid = np.concatenate([bot_row, sep, top_row], axis=0)
    audit_path = os.path.join(OUT_DIR, "_audit_new_bolum3_refs.png")
    save_rgba(grid, audit_path)
    print(f"Saved audit sheet: {audit_path}")

    # 5. Write sorted manifest
    manifest["characters"] = dict(sorted(manifest["characters"].items()))
    man_path = os.path.join(OUT_DIR, "refs_manifest.json")
    with open(man_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Saved manifest ({len(manifest['characters'])} chars, {len(manifest['locations'])} locs): {man_path}")


if __name__ == "__main__":
    main()
