"""Compile and validate Episode 9 MiniMax-H3 Ref2VA prompts, manifest, and narrator script."""
from __future__ import annotations

import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from scenes_part1 import SCENES_PART1  # noqa: E402
from scenes_part2 import SCENES_PART2  # noqa: E402

OUT_MD = os.path.join(BASE_DIR, "ertugrul-bolum9-comfy-16x9-9dk.md")
OUT_JSON = os.path.join(BASE_DIR, "bolum9_scenes.json")
OUT_NARR = os.path.join(BASE_DIR, "seslendirme-bolum9-TR.txt")

ACT_TITLES = {
    1: "Perde 1: Sarayda Halı Planı, Kaçırma ve Kara Haber",
    2: "Perde 2: Tapınak Kalesi'nde Turgut'un Direnişi ve İzadora",
    3: "Perde 3: Dağ Geçidinde Kara Haber ve Zindan Pazarlığı",
    4: "Perde 4: Esma Yüzleşmesi, Kumpas ve İbrahim Kıssası",
    5: "Perde 5: Ay Kutluk'un Fedakârlığı, Kaçış ve Nasır'ı Kıstırma",
    6: "Perde 6: Turgut'un Vasiyeti, Oba Gerilimi ve Süleyman Şah Resti",
    7: "Perde 7: Yeni Yurt, Gizli Buluşma ve Koçbaşı Finali",
}

INGREDIENT_META = {
    "Ertuğrul Bey": ("ertugrul", "the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber"),
    "Süleyman Şah": ("suleyman_sah", "the dignified 65-year-old Kayı chieftain with full white beard, tall black fur-trimmed bork hat, dark geometric embroidered kaftan, and three brass chest medallions"),
    "Hayme Ana": ("hayme_ana", "the dignified 55-year-old Kayı matriarch wearing a dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan"),
    "Gündoğdu Bey": ("gundogdu_bey", "the 32-year-old Turkic nobleman with neat dark beard wearing a thick wolf-fur collared dark brown embroidered leather coat"),
    "Selcan Hatun (Hamile)": ("selcan_hatun_pregnant", "the visibly pregnant late-20s Turkic noblewoman wearing an ornate silver beaded headdress, silver-turquoise belt, and deep navy-and-gold brocade gown"),
    "Gökçe Hatun": ("gokce_hatun", "the early-20s Turkic young woman with long braided dark hair under a fur-trimmed patterned cap and embroidered dark wool nomad coat"),
    "Turgut Alp": ("turgut_alp", "the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest"),
    "Bamsı Beyrek": ("bamsi_beyrek", "the broad-shouldered late-20s warrior with thick braided black beard, fur-shouldered plated brown leather armor, and twin curved swords"),
    "Doğan Alp": ("dogan_alp", "the alert mid-20s scout warrior with short beard, rugged brown fur-trimmed leather armor, and recurve bow and quiver"),
    "Deli Demir": ("deli_demir", "the stout weathered 60-year-old master blacksmith with thick grey beard and heavy brown leather blacksmith apron over dark wool tunic"),
    "İbn-i Arabi": ("ibni_arabi", "the serene 60s Sufi sage with white beard, white wrapped turban, and plain dark brown coarse wool cloak"),
    "Halime Hatun": ("halime_hatun", "the graceful early-20s Seljuk noblewoman wearing a high-necked embroidered burgundy and gold dress and dark burgundy headscarf"),
    "Şehzade Yiğit Alp": ("sehzade_yigit", "the teenage 14-year-old Seljuk prince with messy dark hair, spotless clean face, and weathered dark grey wool cloak over belted tunic"),
    "Şehzade Numan": ("sehzade_numan", "the gaunt late-50s Seljuk elder prince with grey-streaked beard wearing a worn dark blue-grey noble tunic"),
    "Titus": ("titus", "the vengeful 30s Templar commander with weathered scarred face wearing chainmail beneath a dirty white red-cross surcoat"),
    "Titus (Tüccar)": ("titus_tuccar", "the disguised 30s Templar commander wrapped in coarse earth-brown wool merchant robes and travel scarf"),
    "Üstad Petruccio": ("ustad_petruccio", "the cold calculating 50s Templar Grand Master wearing a deep crimson-and-black striped hooded robe and chainmail sleeves"),
    "Emir El-Aziz": ("emir_el_aziz", "the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan"),
    "Atabey Şahabettin": ("atabey_sahabettin", "the dignified 58-year-old Ayyubid vizier with salt-and-pepper beard wearing a dark navy-and-cream silk turban and dark indigo velvet kaftan"),
    "Nasır": ("nasir", "the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak"),
    "Leyla Hatun": ("leyla_hatun", "the graceful early-20s Ayyubid noblewoman wearing a modest deep emerald-green and antique-gold embroidered silk caftan and matching emerald silk headscarf"),
    "İzadora": ("izadora", "the striking late-20s Byzantine spy wearing a modest fitted deep-crimson and gold-embroidered court gown and matching crimson silk veil"),
    "Afşin Bey": ("afsin_bey", "the stern 40s Seljuk intelligence master with salt-and-pepper beard wearing brown quilted leather armor under a dark brown hooded wool cloak"),
    "Aykız": ("aykiz", "the early-20s Turkmen young woman wearing a traditional embroidered dark-teal nomad dress, patterned headscarf, and woven wool shawl"),
    "Esma": ("esma", "the mid-20s medieval palace maid wearing a modest muted-linen servant dress and light beige headscarf"),
}

LOCATION_META = {
    "Kayı Obası (Mekan)": ("kayi_obasi", "the snow-covered 13th-century Kayı nomadic camp with wooden palisade gates, black felt yurts, and dark-blue IYI tribal banners"),
    "Dağ Geçidi Kampı (Mekan)": ("dag_gecidi_kampi", "the rugged snowy 13th-century stone ruin arch shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses"),
    "Halep Sokakları ve Saray Avlusu (Mekan)": ("halep_avlusu", "the 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with rounded domes"),
    "Halep Hanı İçi (Mekan)": ("halep_hani_ici", "the 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden doors and crimson woven kilims"),
    "Karlı Orman (Mekan)": ("snowy_forest", "the misty snow-laden Anatolian pine mountain gorge rising above winter yurt roofs"),
    "Halep Sarayı Odası (Mekan)": ("halep_saray_odasi", "the sunlit 13th-century Ayyubid Aleppo palace guest chamber with carved honey sandstone arches, geometric mashrabiya lattice windows, crimson silk divans, and antique brass lanterns"),
    "Halep Sarayı Odası Gece (Mekan)": ("halep_saray_odasi_night", "the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps"),
    "Halep Sarayı Taht Salonu (Mekan)": ("halep_taht_salonu", "the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers"),
    "Halep Saray Zindanı (Mekan)": ("halep_saray_zindani", "the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones"),
    "Tapınak Kalesi Zindanı (Mekan)": ("tapinak_zindani", "the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches"),
    "Tapınak Kalesi Zindanı Kapalı (Mekan)": ("tapinak_zindani_kapali", "the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor with padlocked iron barred cell doors shut tight and flickering orange wall torches"),
    "Halep İbn-i Arabi Dergâhı (Mekan)": ("ibni_arabi_dergahi", "the serene 13th-century Aleppo Sufi manuscript lodge and library interior with carved sandstone arches, cedar bookstands, Arabic manuscripts, and kilim rugs"),
}

VALID_SUMMARY_PREFIXES = {
    "keyframe completion",
    "reference generation",
    "video editing",
    "video continuation",
    "audio reuse",
    "audio reference",
}
VALID_VISUAL_MARKERS = {"fully_preserved", "partially_preserved", "attribute_transfer", "weak_reference"}
VALID_AUDIO_MARKERS = {"fully_copy", "partially_copy", "reference", "weak_reference"}
REQUIRED_NEW_REFS = {"aykiz", "esma"}

REF_WORD_COUNT_MIN = 150
REF_WORD_COUNT_MAX = 500


def compile_ref2va_prompt(scene: dict) -> tuple[str, dict]:
    loc_name = scene["loc"]
    loc_key, loc_desc = LOCATION_META[loc_name]
    chars = scene["chars"]
    has_dialogue = "dialogue" in scene
    is_extend = scene["mode"] == "extend"
    is_loc_f0 = scene["loc_f0"]

    subj_lines: list[str] = []
    ret_lines: list[str] = []
    roles: list[str] = []

    if is_extend:
        roles.append("video continuation")
    if is_loc_f0:
        roles.append("keyframe completion")
    if chars or (not is_loc_f0):
        roles.append("reference generation")
    if has_dialogue:
        roles.append("audio reuse")

    # Picture 1 is always the 16:9 location reference.
    if is_loc_f0:
        subj_lines.append(f"<Picture 1> is the concrete opening frame of [Shot 1], showing {loc_desc}.")
        ret_lines.append("<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.")
    else:
        subj_lines.append(f"<Subject 1> is the location anchored by <Picture 1>, showing {loc_desc}.")
        ret_lines.append("<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.")

    next_pic = 2
    for idx, ch_name in enumerate(chars, start=2):
        _, ch_desc = INGREDIENT_META[ch_name]
        p_port = next_pic
        p_body = next_pic + 1
        next_pic += 2
        if has_dialogue and idx == 2:
            subj_lines.append(
                f"<Subject {idx}> (S1) is {ch_desc}, whose face comes from <Picture {p_port}> and whose costume and build come from <Picture {p_body}>."
            )
        else:
            subj_lines.append(
                f"<Subject {idx}> is {ch_desc}, whose face comes from <Picture {p_port}> and whose costume and build come from <Picture {p_body}>."
            )
        ret_lines.append(
            f"<Subject {idx}> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained."
        )

    if has_dialogue:
        subj_lines.append(
            f"<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with {scene['voice']}."
        )
        ret_lines.append(
            "<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization."
        )

    prefix = " + ".join(roles)
    if is_extend:
        summary_body = (
            f"Continuing seamlessly from the preceding raw latent motion context (clip {scene['clip_index']} of chain {scene['chain_id']}), "
            f"the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene."
        )
    elif is_loc_f0:
        summary_body = (
            f"Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound."
        )
    else:
        summary_body = (
            f"The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound."
        )

    summary_line = f"[{prefix}] {summary_body}"
    detailed = f"{scene['style']}\n{scene['shot_body']}"

    prompt = (
        f"subject_definitions:\n" + "\n".join(subj_lines) + "\n\n"
        f"summary:\n{summary_line}\n\n"
        f"retention_analysis:\n" + "\n".join(ret_lines) + "\n\n"
        f"detailed_description:\n{detailed}\n\n"
        f"overall_soundscape:\n{scene['soundscape']}\n\n"
        f"non_diegetic_music:\nN/A"
    )

    meta = {
        "loc_key": loc_key,
        "char_keys": [INGREDIENT_META[c][0] for c in chars],
        "missing_refs": sorted({INGREDIENT_META[c][0] for c in chars} & REQUIRED_NEW_REFS),
        "detailed_words": len(detailed.split()),
        "summary_roles": roles,
    }
    return prompt, meta


def validate_scene(scene: dict, prompt: str, meta: dict) -> list[str]:
    errs: list[str] = []
    sid = scene["id"]

    # 1. Exact 6 sections in exact order
    expected = [
        "subject_definitions:",
        "summary:",
        "retention_analysis:",
        "detailed_description:",
        "overall_soundscape:",
        "non_diegetic_music:",
    ]
    positions = [prompt.find(h) for h in expected]
    if any(p == -1 for p in positions) or positions != sorted(positions):
        errs.append(f"S{sid:02d}: missing or misordered 6 Ref2VA sections")

    # 2. Summary prefix check
    for r in meta["summary_roles"]:
        if r not in VALID_SUMMARY_PREFIXES:
            errs.append(f"S{sid:02d}: invalid summary role '{r}'")

    # 3. retention_analysis: zero (Sx), valid fixed markers only
    ret_block = prompt.split("retention_analysis:\n", 1)[1].split("\n\ndetailed_description:", 1)[0]
    if re.search(r"\(S\d", ret_block):
        errs.append(f"S{sid:02d}: retention_analysis contains forbidden (Sx) speaker ID")
    for line in ret_block.strip().splitlines():
        if "<Audio" in line:
            if not any(f": {m} -" in line for m in VALID_AUDIO_MARKERS):
                errs.append(f"S{sid:02d}: invalid audio retention marker in '{line}'")
        else:
            if not any(f": {m} -" in line for m in VALID_VISUAL_MARKERS):
                errs.append(f"S{sid:02d}: invalid visual retention marker in '{line}'")

    # 4. Dialogue rules
    d_matches = re.findall(r"<d>(.*?)</d>", prompt, flags=re.DOTALL)
    if "dialogue" in scene:
        if len(d_matches) != 1:
            errs.append(f"S{sid:02d}: expected exactly 1 <d> tag, got {len(d_matches)}")
        else:
            d_txt = d_matches[0]
            if not d_txt.startswith("[Turkish] "):
                errs.append(f"S{sid:02d}: <d> missing [Turkish] prefix")
            body = d_txt[len("[Turkish] "):]
            if body.endswith(" ") or body.startswith(" "):
                errs.append(f"S{sid:02d}: <d> has stray leading/trailing whitespace")
            if ";" in body:
                errs.append(f"S{sid:02d}: semicolon found in dialogue")
            if body[-1:] not in {".", "?", "!"}:
                errs.append(f"S{sid:02d}: dialogue missing terminal punctuation")
            if "lakin" in body.lower():
                errs.append(f"S{sid:02d}: 'lakin' found in dialogue")
    elif d_matches:
        errs.append(f"S{sid:02d}: unexpected <d> tag on non-dialogue scene")

    # 5. Narrator rules
    if "dialogue" in scene and "narrator" in scene:
        errs.append(f"S{sid:02d}: overlap between dialogue and narrator")
    if "narrator" in scene and ";" in scene["narrator"]:
        errs.append(f"S{sid:02d}: semicolon found in narrator text")

    # 6. non_diegetic_music strictly N/A
    if not prompt.endswith("non_diegetic_music:\nN/A"):
        errs.append(f"S{sid:02d}: non_diegetic_music is not literally N/A")

    # 7. Combat rule: max 1 referenced ally on Bunny scenes
    if scene["bunny"] > 0 and len(scene["chars"]) > 1:
        errs.append(f"S{sid:02d}: Bunny combat scene has >1 referenced character ({scene['chars']})")

    # 8. detailed_description word count check
    wc = meta["detailed_words"]
    if wc < REF_WORD_COUNT_MIN or wc > REF_WORD_COUNT_MAX:
        errs.append(f"S{sid:02d}: detailed_description word count {wc} outside [{REF_WORD_COUNT_MIN}, {REF_WORD_COUNT_MAX}]")

    # 9. Extend metadata check
    if scene["mode"] == "extend":
        if not scene.get("chain_id") or scene.get("clip_index", 0) < 2:
            errs.append(f"S{sid:02d}: Extend scene missing valid chain_id or clip_index >= 2")

    return errs


def format_mmss(sec: int) -> str:
    m, s = divmod(sec, 60)
    return f"{m:02d}:{s:02d}"


def main() -> int:
    scenes = SCENES_PART1 + SCENES_PART2
    expected_ids = list(range(len(scenes)))
    actual_ids = [s["id"] for s in scenes]
    if actual_ids != expected_ids:
        print(f"ID mismatch: {actual_ids}", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    manifest_scenes: list[dict] = []
    md_parts: list[str] = []
    narrator_entries: list[tuple[int, str]] = []
    chain_loras: dict[str, tuple[float, float, float]] = {}

    raw_total = 0
    ext_count = 0
    loc_f0_count = 0
    dlg_count = 0
    nar_count = 0
    pure_action_count = 0
    word_counts: list[int] = []

    md_parts.append(
        "# The Founding Cut — Ertuğrul Efsanesi (9. Bölüm) — ComfyUI MiniMax-H3 Ref2VA Prompt Paketi\n\n"
        "- **Kaynak:** [Diriliş Ertuğrul 9. Bölüm (`vVrzxFPMi3g`)](https://www.youtube.com/watch?v=vVrzxFPMi3g)\n"
        "- **Model / UNet:** `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors`\n"
        "- **Turbo LoRA:** `minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors` (`8 step`, `euler` / `simple`, `MiniMaxH3SigmaShift(shift_video=12.0, shift_audio=3.0)`)\n"
        "- **Varsayılan LoRA Stack:** `Cinematic.safetensors@0.40` + `h3-realism-people-t2v-i2v-r2v.safetensors@0.45` (+ çatışma sahnelerinde `Bunny_weapon_combatV1.safetensors@0.30`)\n"
        "- **Çözünürlük & Upscale:** `1024x576` native (`--no-realesrgan`) + FFmpeg `scale=1280:720:flags=lanczos+accurate_rnd,cas=strength=0.22:planes=1,setsar=1`\n"
        "- **Extend Geçiş Mimarisi:** `MiniMaxH3MotionContext` (`NikoDemon80/ComfyUI-H3-Motion-Context`) ham latent zincirleme (`context_length=\"22\"`, `audio_context_length=18`, `geiru_drop=False`, `sound_release=12`, `MiniMaxH3MotionContextTrim(trim_frames=22, fps=24.0, match_tail=True)`)\n"
        "- **Format:** Resmi `minimax-h3-prompting` 6 bölümlü `Ref2VA` şeması (`non_diegetic_music: N/A`)\n"
    )

    cur_t = 0
    cur_act = 0
    for sc in scenes:
        prompt, meta = compile_ref2va_prompt(sc)
        errs = validate_scene(sc, prompt, meta)
        all_errors.extend(errs)

        dur = sc["duration"]
        t0, t1 = cur_t, cur_t + dur
        cur_t = t1
        raw_total += dur
        word_counts.append(meta["detailed_words"])

        lora_tuple = (0.40, 0.45, sc["bunny"])
        cid = sc.get("chain_id")
        if cid:
            if cid in chain_loras and chain_loras[cid] != lora_tuple:
                all_errors.append(f"S{sc['id']:02d}: LoRA mismatch inside MotionContext chain {cid}: {chain_loras[cid]} vs {lora_tuple}")
            chain_loras[cid] = lora_tuple

        if sc["mode"] == "extend":
            ext_count += 1
        if sc["loc_f0"]:
            loc_f0_count += 1
        if "dialogue" in sc:
            dlg_count += 1
            audio_mode = "fully_copy"
        elif "narrator" in sc:
            nar_count += 1
            narrator_entries.append((sc["id"], sc["narrator"]))
            audio_mode = "narrator"
        else:
            pure_action_count += 1
            audio_mode = "sfx_only"

        motion_ctx = {
            "enabled": bool(cid),
            "chain_id": cid,
            "clip_index": sc.get("clip_index", 1 if cid else 0),
            "context_length": "22",
            "audio_context_length": 18,
            "geiru_drop": False,
            "sound_release": 12,
            "trim_frames": 22 if sc["mode"] == "extend" else 0,
            "match_tail": True,
            "latent_prefix": f"bolum9_ctx/{cid}" if cid else None,
        }

        manifest_scenes.append({
            "id": sc["id"],
            "act": sc["act"],
            "start_sec": t0,
            "end_sec": t1,
            "duration": dur,
            "mode": sc["mode"],
            "loc_f0": sc["loc_f0"],
            "location": sc["loc"],
            "location_key": meta["loc_key"],
            "characters": sc["chars"],
            "character_keys": meta["char_keys"],
            "missing_refs": meta["missing_refs"],
            "audio_mode": audio_mode,
            "speaker": sc.get("speaker"),
            "voice": sc.get("voice"),
            "dialogue": sc.get("dialogue"),
            "narrator": sc.get("narrator"),
            "models": {
                "unet": "Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors",
                "turbo_lora": "minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors",
                "steps": 8,
                "sampler": "euler",
                "scheduler": "simple",
                "sigma_shift_video": 12.0,
                "sigma_shift_audio": 3.0,
                "cinematic_lora": 0.40,
                "realism_lora": 0.45,
                "bunny_lora": sc["bunny"],
                "width": 1024,
                "height": 576,
            },
            "motion_context": motion_ctx,
            "detailed_words": meta["detailed_words"],
            "prompt": prompt,
        })

        if sc["act"] != cur_act:
            cur_act = sc["act"]
            md_parts.append(f"\n---\n\n## {ACT_TITLES[cur_act]}\n")

        ing_list = [sc["loc"]] + sc["chars"]
        chain_badge = f" | MotionContext `{cid}` clip {sc['clip_index']}" if cid else ""
        loc_badge = " | LocF0" if sc["loc_f0"] else ""
        bunny_badge = f" | Bunny@{sc['bunny']:.2f}" if sc["bunny"] > 0 else ""
        missing_badge = f" | NEW_REF: {','.join(meta['missing_refs'])}" if meta["missing_refs"] else ""

        md_parts.append(
            f"\n### Sahne {sc['id']:02d} ({format_mmss(t0)} – {format_mmss(t1)} | {dur}s | {sc['mode'].capitalize()}{chain_badge}{loc_badge}{bunny_badge}{missing_badge})\n"
            f"- **Ingredients ({len(ing_list)}):** {', '.join(ing_list)}\n"
            f"- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@{sc['bunny']:.2f}` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`\n"
            f"- **Diyalog (TR):** "
            + (f'{sc["speaker"]} ({sc["voice"]}): "{sc["dialogue"]}"' if "dialogue" in sc else "(Sessiz — yalnızca SFX ve Dış Ses)" if "narrator" in sc else "(Sessiz — saf aksiyon)")
            + "\n"
            f"- **Dış Ses (TR — Orus):** "
            + (f'"{sc["narrator"]}"' if "narrator" in sc else "(Yok)")
            + f"\n- **ComfyUI MiniMax-H3 Ref2VA Prompt (`{meta['detailed_words']}` kelime `detailed_description`):**\n\n"
            f"```text\n{prompt}\n```\n"
        )

    trimmed_est = raw_total - (ext_count * 22 / 24.0)
    summary_header = (
        f"\n- **Toplam Sahne:** `{len(scenes)}` (`{len(scenes)-ext_count}` Base + `{ext_count}` Extend [`22f` `MiniMaxH3MotionContext`])\n"
        f"- **Süre:** `{raw_total}s` (`{format_mmss(raw_total)}`) ham | `~{trimmed_est:.1f}s` (`{format_mmss(int(round(trimmed_est)))}`) kırpım sonrası final hedef\n"
        f"- **Dağılım:** `{dlg_count}` `fully_copy` Diyalog | `{nar_count}` `Orus` Dış Ses | `{pure_action_count}` Saf Aksiyon | `{loc_f0_count}` `LocF0` | `{len(chain_loras)}` `MotionContext` Zinciri\n"
        f"- **`detailed_description` Kelime Aralığı:** min `{min(word_counts)}` / ort `{sum(word_counts)/len(word_counts):.1f}` / maks `{max(word_counts)}`\n"
    )
    md_parts.insert(1, summary_header)

    if all_errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in all_errors:
            print("  -", e, file=sys.stderr)
        return 1

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("".join(md_parts))

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(
            {
                "episode": 9,
                "source_url": "https://www.youtube.com/watch?v=vVrzxFPMi3g",
                "total_scenes": len(scenes),
                "base_scenes": len(scenes) - ext_count,
                "extend_scenes": ext_count,
                "loc_f0_scenes": loc_f0_count,
                "dialogue_scenes": dlg_count,
                "narrator_scenes": nar_count,
                "pure_action_scenes": pure_action_count,
                "raw_duration_sec": raw_total,
                "trimmed_duration_est_sec": round(trimmed_est, 2),
                "chains": sorted(chain_loras.keys()),
                "new_refs_required": sorted(REQUIRED_NEW_REFS),
                "scenes": manifest_scenes,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    # Split 26 narrator entries into 4 balanced documentary TTS blocks (7+6+6+7)
    block_sizes = [7, 6, 6, 7]
    narr_lines: list[str] = [
        "# The Founding Cut — 9. Bölüm Orus Belgesel Dış Ses Metni (4 Blok: 7+6+6+7)\n",
        '# DOC_CUE_PREFIX = "Speak in a deep, warm, calm, authoritative Turkish historical documentary narrator tone, with measured gravitas, rich baritone resonance, and deliberate cinematic documentary pacing: "\n',
    ]
    idx = 0
    for bi, bsize in enumerate(block_sizes, start=1):
        narr_lines.append(f"\n## Blok {bi}\n")
        for sid, text in narrator_entries[idx : idx + bsize]:
            narr_lines.append(f"[S{sid:02d}] {text}\n")
        idx += bsize

    with open(OUT_NARR, "w", encoding="utf-8") as f:
        f.write("".join(narr_lines))

    print(
        f"OK: {len(scenes)} scenes ({len(scenes)-ext_count} base + {ext_count} extend), "
        f"{raw_total}s raw / ~{trimmed_est:.1f}s trimmed, "
        f"{dlg_count} dlg / {nar_count} nar / {pure_action_count} act, "
        f"{len(chain_loras)} MotionContext chains, "
        f"words min={min(word_counts)} avg={sum(word_counts)/len(word_counts):.1f} max={max(word_counts)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
