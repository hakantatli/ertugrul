"""Prepare all characters (29 + Leyla Hatun) and locations (14 + Halep Sarayi Odasi) for Episode 8 in /Users/hakantatli/Video/bolum8/refs/."""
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

BOLUM7_REF_DIR = "/Users/hakantatli/Video/bolum7/refs"
OUT_DIR = "/Users/hakantatli/Video/bolum8/refs"
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    with open(os.path.join(BOLUM7_REF_DIR, "refs_manifest.json"), "r", encoding="utf-8") as f:
        b7_manifest = json.load(f)

    manifest = {"characters": {}, "locations": {}}

    for key, info in b7_manifest["characters"].items():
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

    for loc_key, src_path in b7_manifest["locations"].items():
        loc_dst = os.path.join(OUT_DIR, f"loc_{loc_key}.png")
        if os.path.isfile(src_path):
            shutil.copy2(src_path, loc_dst)
        manifest["locations"][loc_key] = loc_dst

    print(f"Copied {len(manifest['characters'])} characters and {len(manifest['locations'])} locations from bolum7/refs.")

    # Process new character: Leyla Hatun
    cdir = p5.find_char_dir("Leyla Hatun")
    p_name = "portre.jpg"
    b_name = "resim_20261226152853.jpg"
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

    port_out = os.path.join(OUT_DIR, "leyla_hatun_portrait.png")
    body_out = os.path.join(OUT_DIR, "leyla_hatun_body.png")
    p5.save_rgba(port_crop, port_out, scale_to=(768, 768))
    p5.save_rgba(body_crop, body_out, scale_to=(452, 768))
    manifest["characters"]["leyla_hatun"] = {
        "portrait": port_out,
        "body": body_out,
        "src_portrait": p_name,
        "src_body": b_name,
    }
    print("OK new char leyla_hatun -> portrait=768x768, body=452x768", flush=True)

    # Process new location: Halep Sarayi Odasi
    loc_src = "/Users/hakantatli/Video/osmanli/Mekan/loc_halep_saray_odasi.jpg"
    loc_arr = p5.load_rgba(loc_src, scale_to=(1280, 720))
    loc_out = os.path.join(OUT_DIR, "loc_halep_saray_odasi.png")
    p5.save_rgba(loc_arr, loc_out)
    manifest["locations"]["halep_saray_odasi"] = loc_out
    print(f"OK new loc  halep_saray_odasi -> {loc_arr.shape[1]}x{loc_arr.shape[0]} ({os.path.basename(loc_src)})", flush=True)

    # Audit collage
    port_saved = p5.load_rgba(port_out)
    body_saved = p5.load_rgba(body_out)
    t_port = p5.resize_nn(port_saved, 360, 360)
    t_body = p5.resize_nn(body_saved, 360, 212)
    t_loc = p5.resize_nn(loc_arr, 360, 640)
    pad = np.full((360, 12, 4), [0.08, 0.08, 0.08, 1.0], dtype=np.float32)
    grid = np.concatenate([t_port, pad, t_body, pad, t_loc], axis=1)
    audit_path = os.path.join(OUT_DIR, "_audit_new_bolum8_refs.png")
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
