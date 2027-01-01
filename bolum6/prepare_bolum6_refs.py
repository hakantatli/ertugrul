"""Prepare all characters (28 + Izadora) and locations (10 + 3 new) for Episode 6 in /Users/hakantatli/Video/bolum6/refs/."""
from __future__ import annotations

import json
import os
import shutil
import sys
import numpy as np

BOLUM5_DIR = "/Users/hakantatli/Video/bolum5"
if BOLUM5_DIR not in sys.path:
    sys.path.insert(0, BOLUM5_DIR)

import prepare_bolum5_refs as p5  # noqa: E402

BOLUM5_REF_DIR = "/Users/hakantatli/Video/bolum5/refs"
OUT_DIR = "/Users/hakantatli/Video/bolum6/refs"
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    with open(os.path.join(BOLUM5_REF_DIR, "refs_manifest.json"), "r", encoding="utf-8") as f:
        b5_manifest = json.load(f)

    manifest = {"characters": {}, "locations": {}}

    for key, info in b5_manifest["characters"].items():
        port_dst = os.path.join(OUT_DIR, os.path.basename(info["portrait"]))
        body_dst = os.path.join(OUT_DIR, os.path.basename(info["body"]))
        if not os.path.isfile(port_dst) and os.path.isfile(info["portrait"]):
            shutil.copy2(info["portrait"], port_dst)
        if not os.path.isfile(body_dst) and os.path.isfile(info["body"]):
            shutil.copy2(info["body"], body_dst)
        manifest["characters"][key] = {
            "portrait": port_dst,
            "body": body_dst,
            "src_portrait": info["src_portrait"],
            "src_body": info["src_body"],
        }

    for loc_key, src_path in b5_manifest["locations"].items():
        loc_dst = os.path.join(OUT_DIR, f"loc_{loc_key}.png")
        if os.path.isfile(src_path):
            shutil.copy2(src_path, loc_dst)
        manifest["locations"][loc_key] = loc_dst

    print(f"Copied {len(manifest['characters'])} characters and {len(manifest['locations'])} locations from bolum5/refs.")

    cdir = p5.find_char_dir("Izodora")
    p_name = "resim_20261215113530.jpg"
    b_name = "resim_20261215113556.jpg"
    port_arr = p5.load_rgba(os.path.join(cdir, p_name))
    ph, pw, _ = port_arr.shape
    sq = min(ph, pw)
    px0 = (pw - sq) // 2
    py0 = (ph - sq) // 2
    port_crop = p5.neutralize_array(
        port_arr[py0 : py0 + sq, px0 : px0 + sq],
        seed_lum=0.90,
        expand_lum=0.80,
        max_sat=0.08,
        halo_passes=3,
        halo_lum=0.72,
        defringe=0.5,
    )

    body_arr = p5.load_rgba(os.path.join(cdir, b_name))
    bh, bw, _ = body_arr.shape
    bx0 = int(bw * 0.34)
    bx1 = int(bw * 0.66)
    body_crop = p5.neutralize_array(
        body_arr[:, bx0:bx1],
        seed_lum=0.90,
        expand_lum=0.80,
        max_sat=0.08,
        halo_passes=3,
        halo_lum=0.72,
        defringe=0.5,
    )

    port_out = os.path.join(OUT_DIR, "izadora_portrait.png")
    body_out = os.path.join(OUT_DIR, "izadora_body.png")
    p5.save_rgba(port_crop, port_out, scale_to=(768, 768))
    p5.save_rgba(body_crop, body_out, scale_to=(452, 768))
    manifest["characters"]["izadora"] = {
        "portrait": port_out,
        "body": body_out,
        "src_portrait": p_name,
        "src_body": b_name,
    }
    print("OK new char izadora -> portrait=768x768, body=452x768", flush=True)

    new_locations = {
        "dag_magarasi_siginagi": "Dag_Magarasi_Siginagi",
        "halep_yolu_kervan_gecidi": "Halep_Yolu_Kervan_Gecidi",
        "halep_hani_ici": "Halep_Hani_Ici",
    }
    loc_tiles = []
    for loc_key, prefix in new_locations.items():
        src_path = p5.find_location_file(prefix)
        arr = p5.load_rgba(src_path, scale_to=(1280, 720))
        loc_out = os.path.join(OUT_DIR, f"loc_{loc_key}.png")
        p5.save_rgba(arr, loc_out)
        manifest["locations"][loc_key] = loc_out
        print(f"OK new loc  {loc_key:25s} -> {arr.shape[1]}x{arr.shape[0]} ({os.path.basename(src_path)})", flush=True)
        loc_tiles.append(p5.resize_nn(arr, 240, 426))

    port_saved = p5.load_rgba(port_out)
    body_saved = p5.load_rgba(body_out)
    t_port = p5.resize_nn(port_saved, 240, 240)
    t_body = p5.resize_nn(body_saved, 240, 141)
    pad = np.full((240, 12, 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
    top_row = np.concatenate([t_port, pad, t_body], axis=1)
    bot_row = np.concatenate([loc_tiles[0], pad, loc_tiles[1], pad, loc_tiles[2]], axis=1)
    target_w = max(top_row.shape[1], bot_row.shape[1])
    if top_row.shape[1] < target_w:
        extra = np.full((240, target_w - top_row.shape[1], 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
        top_row = np.concatenate([top_row, extra], axis=1)
    sep = np.full((12, target_w, 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
    grid = np.concatenate([bot_row, sep, top_row], axis=0)
    audit_path = os.path.join(OUT_DIR, "_audit_new_bolum6_refs.png")
    p5.save_rgba(grid, audit_path)
    print(f"Saved audit sheet: {audit_path}", flush=True)

    manifest["characters"] = dict(sorted(manifest["characters"].items()))
    manifest["locations"] = dict(sorted(manifest["locations"].items()))
    man_path = os.path.join(OUT_DIR, "refs_manifest.json")
    with open(man_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Saved manifest ({len(manifest['characters'])} chars, {len(manifest['locations'])} locs): {man_path}", flush=True)


if __name__ == "__main__":
    main()
