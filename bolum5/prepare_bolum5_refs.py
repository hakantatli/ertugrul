"""Prepare and neutralize all 27 character refs + 9 location refs for Episode 5 in /Users/hakantatli/Video/bolum5/refs/."""
from collections import deque
import glob
import json
import os
import shutil
import unicodedata
import bpy
import numpy as np

BOLUM4_REF_DIR = "/Users/hakantatli/Video/bolum4/refs"
CHAR_ROOT = "/Users/hakantatli/Video/osmanli/Karakterler"
MEKAN_ROOT = "/Users/hakantatli/Video/osmanli/Mekan"
OUT_DIR = "/Users/hakantatli/Video/bolum5/refs"
os.makedirs(OUT_DIR, exist_ok=True)

TARGET_BG = np.array([0.13, 0.15, 0.17], dtype=np.float32)  # #22262C dark neutral charcoal


def find_char_dir(prefix: str) -> str:
    """Resolve macOS NFD/NFC character folder names cleanly."""
    target_nfc = unicodedata.normalize("NFC", prefix).lower()
    for entry in sorted(os.listdir(CHAR_ROOT)):
        path = os.path.join(CHAR_ROOT, entry)
        if not os.path.isdir(path):
            continue
        name_nfc = unicodedata.normalize("NFC", entry).lower()
        if name_nfc.startswith(target_nfc):
            return path
    raise FileNotFoundError(f"Character folder matching '{prefix}' not found in {CHAR_ROOT}")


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


def save_rgba(arr: np.ndarray, path: str, scale_to: tuple[int, int] | None = None) -> None:
    h, w, _ = arr.shape
    img = bpy.data.images.new(os.path.basename(path), width=w, height=h, alpha=True)
    img.pixels[:] = np.clip(arr, 0.0, 1.0).ravel()
    if scale_to is not None and (w, h) != scale_to:
        img.scale(scale_to[0], scale_to[1])
    img.filepath_raw = path
    img.file_format = "PNG"
    img.save()
    bpy.data.images.remove(img)


def resize_nn(arr: np.ndarray, out_h: int, out_w: int) -> np.ndarray:
    h, w, _ = arr.shape
    ys = np.linspace(0, h - 1, out_h).astype(np.int32)
    xs = np.linspace(0, w - 1, out_w).astype(np.int32)
    return arr[ys[:, None], xs[None, :]]


def neutralize_array(
    arr: np.ndarray,
    seed_lum: float = 0.88,
    expand_lum: float = 0.78,
    max_sat: float = 0.10,
    halo_passes: int = 2,
    halo_lum: float = 0.72,
    defringe: float = 0.0,
) -> np.ndarray:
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

    seed_mask = (lum > seed_lum) & (sat < min(max_sat, 0.08))
    expand_mask = (lum > expand_lum) & (sat < max_sat)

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
    for _ in range(halo_passes):
        p = np.pad(bg_dil, 1, mode="edge")
        cand = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:] | bg_dil
        if halo_passes > 2:
            # Restrict deeper halo peeling to bright low-saturation pixels only
            cand = visited | (cand & (lum > halo_lum) & (sat < max_sat * 1.4))
        bg_dil = cand
    visited_ext = bg_dil
    fg = ~visited_ext
    bg = visited_ext.astype(np.float32)

    p = np.pad(visited_ext, 1, mode="edge")
    edge = fg & (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:] | visited_ext)

    edge_bg = np.clip((lum - 0.58) / 0.36, 0.0, 1.0) * np.clip(1.0 - sat * 4.0, 0.0, 1.0)
    bg_weight = np.where(edge, edge_bg, bg)

    bp = np.pad(bg_weight, 1, mode="edge")
    bg_smooth = bp[1:-1, 1:-1] * 0.5 + (bp[:-2, 1:-1] + bp[2:, 1:-1] + bp[1:-1, :-2] + bp[1:-1, 2:]) * 0.125
    bg_weight = np.where(edge | visited_ext, np.maximum(bg_weight * 0.7, bg_smooth), 0.0)

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r2 = ((xx / w - 0.5) * 2.0) ** 2 + ((yy / h - 0.5) * 2.0) ** 2
    vig = np.clip(1.12 - 0.25 * r2, 0.75, 1.12)[:, :, None]
    bg_col = TARGET_BG[None, None, :] * vig

    if defringe > 0.0:
        # Remove isolated enclosed white-studio pockets between hair strands & shoulders
        interior_white = fg & (lum > max(0.76, halo_lum + 0.06)) & (sat < max_sat * 1.1)
        p_iw = np.pad(interior_white, 1, mode="edge")
        # Include 1px border around enclosed white hair pockets for clean defringing
        near_pocket = (
            p_iw[:-2, 1:-1] | p_iw[2:, 1:-1] | p_iw[1:-1, :-2] | p_iw[1:-1, 2:] | interior_white
        ) & (lum > 0.50) & (sat < 0.16)
        # Only touch bright grey/white hair-pocket halo outside center oval face region
        face_y = (yy / h - 0.45) ** 2 / (0.28 ** 2)
        face_x = (xx / w - 0.50) ** 2 / (0.14 ** 2)
        outside_face = (face_x + face_y) > 1.0
        pocket_blend = np.where(
            near_pocket & outside_face,
            np.clip((lum - 0.52) / 0.35, 0.0, 1.0) * np.clip(1.0 - sat * 5.0, 0.0, 1.0),
            0.0,
        )
        bg_weight = np.maximum(bg_weight, pocket_blend)
        fringe = (edge | visited_ext | (near_pocket & outside_face)) & (lum > 0.50) & (sat < 0.16)
        rgb = np.where(fringe[:, :, None], rgb * (1.0 - defringe) + bg_col * defringe, rgb)

    out_rgb = rgb * (1.0 - bg_weight[:, :, None]) + bg_col * bg_weight[:, :, None]
    return np.concatenate([np.clip(out_rgb, 0.0, 1.0), np.ones((h, w, 1), dtype=np.float32)], axis=2)


def main() -> None:
    with open(os.path.join(BOLUM4_REF_DIR, "refs_manifest.json"), "r", encoding="utf-8") as f:
        b4_manifest = json.load(f)

    manifest = {"characters": {}, "locations": {}}

    for key, info in b4_manifest["characters"].items():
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

    for loc_key, src_path in b4_manifest["locations"].items():
        loc_dst = os.path.join(OUT_DIR, f"loc_{loc_key}.png")
        shutil.copy2(src_path, loc_dst)
        manifest["locations"][loc_key] = loc_dst

    print(f"Copied {len(manifest['characters'])} characters and {len(manifest['locations'])} locations from bolum4/refs.")

    new_chars = {
        "akcakoca": {
            "dir_prefix": "Akçakoca",
            "portrait": "resim_20261210182938.jpg",
            "body": "resim_20261210183007.jpg",
            "seed_lum": 0.90,
            "expand_lum": 0.84,
            "max_sat": 0.06,
            "halo_passes": 2,
            "halo_lum": 0.78,
            "defringe": 0.0,
            "body_crop": (0.34, 0.66),
        },
        "atabey_sahabettin": {
            "dir_prefix": "Atabey Şahabettin",
            "portrait": "resim_20261210182820.jpg",
            "body": "resim_20261210182736.jpg",
            "seed_lum": 0.87,
            "expand_lum": 0.72,
            "max_sat": 0.12,
            "halo_passes": 5,
            "halo_lum": 0.68,
            "defringe": 0.0,
            "body_crop": (0.35, 0.66),
        },
        "claudius": {
            "dir_prefix": "Claudius",
            "portrait": "resim_20261210183256.jpg",
            "body": "resim_20261210183306.jpg",
            "seed_lum": 0.87,
            "expand_lum": 0.70,
            "max_sat": 0.14,
            "halo_passes": 8,
            "halo_lum": 0.58,
            "defringe": 0.65,
            "body_crop": (0.34, 0.66),
        },
        "elenora": {
            "dir_prefix": "Elenora",
            "portrait": "resim_20261210183121.jpg",
            "body": "resim_20261210183133.jpg",
            "seed_lum": 0.93,
            "expand_lum": 0.89,
            "max_sat": 0.035,
            "halo_passes": 2,
            "halo_lum": 0.85,
            "defringe": 0.0,
            "body_crop": (0.34, 0.66),
        },
    }

    char_tiles = []
    for key, cfg in new_chars.items():
        cdir = find_char_dir(cfg["dir_prefix"])
        p_path = os.path.join(cdir, cfg["portrait"])
        b_path = os.path.join(cdir, cfg["body"])

        port_arr = load_rgba(p_path)
        ph, pw, _ = port_arr.shape
        sq = min(ph, pw)
        px0 = (pw - sq) // 2
        py0 = (ph - sq) // 2
        port_crop = neutralize_array(
            port_arr[py0:py0 + sq, px0:px0 + sq],
            seed_lum=cfg["seed_lum"],
            expand_lum=cfg["expand_lum"],
            max_sat=cfg["max_sat"],
            halo_passes=cfg["halo_passes"],
            halo_lum=cfg["halo_lum"],
            defringe=cfg["defringe"],
        )

        body_arr = load_rgba(b_path)
        bh, bw, _ = body_arr.shape
        bx0 = int(bw * cfg["body_crop"][0])
        bx1 = int(bw * cfg["body_crop"][1])
        body_crop = neutralize_array(
            body_arr[:, bx0:bx1],
            seed_lum=cfg["seed_lum"],
            expand_lum=cfg["expand_lum"],
            max_sat=cfg["max_sat"],
            halo_passes=cfg["halo_passes"],
            halo_lum=cfg["halo_lum"],
            defringe=cfg["defringe"],
        )

        port_out = os.path.join(OUT_DIR, f"{key}_portrait.png")
        body_out = os.path.join(OUT_DIR, f"{key}_body.png")
        save_rgba(port_crop, port_out, scale_to=(768, 768))
        save_rgba(body_crop, body_out, scale_to=(452, 768))

        manifest["characters"][key] = {
            "portrait": port_out,
            "body": body_out,
            "src_portrait": cfg["portrait"],
            "src_body": cfg["body"],
        }
        print(f"OK new char {key:20s} -> portrait=768x768, body=452x768", flush=True)

        port_saved = load_rgba(port_out)
        body_saved = load_rgba(body_out)
        t_port = resize_nn(port_saved, 240, 240)
        t_body = resize_nn(body_saved, 240, 141)
        pad = np.full((240, 10, 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
        char_tiles.append(np.concatenate([t_port, pad, t_body, pad], axis=1))

    new_locations = {
        "tapinak_zindani": "Tapinak_Kalesi_Zindani",
        "ibni_arabi_dergahi": "Halep_Ibni_Arabi_Dergahi",
    }
    loc_tiles = []
    for loc_key, prefix in new_locations.items():
        src_path = find_location_file(prefix)
        arr = load_rgba(src_path, scale_to=(1280, 720))
        loc_out = os.path.join(OUT_DIR, f"loc_{loc_key}.png")
        save_rgba(arr, loc_out)
        manifest["locations"][loc_key] = loc_out
        print(f"OK new loc  {loc_key:20s} -> {arr.shape[1]}x{arr.shape[0]} ({os.path.basename(src_path)})", flush=True)
        loc_tiles.append(resize_nn(arr, 240, 426))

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
    audit_path = os.path.join(OUT_DIR, "_audit_new_bolum5_refs.png")
    save_rgba(grid, audit_path)
    print(f"Saved audit sheet: {audit_path}", flush=True)

    manifest["characters"] = dict(sorted(manifest["characters"].items()))
    manifest["locations"] = dict(sorted(manifest["locations"].items()))
    man_path = os.path.join(OUT_DIR, "refs_manifest.json")
    with open(man_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Saved manifest ({len(manifest['characters'])} chars, {len(manifest['locations'])} locs): {man_path}", flush=True)


if __name__ == "__main__":
    main()
