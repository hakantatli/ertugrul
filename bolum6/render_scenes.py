"""Episode 6 scene-by-scene ComfyUI MiniMax H3 Ref2VA renderer with automatic Extend last-frame chaining."""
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

COMFY_LOCAL_WIN_URL = "http://127.0.0.1:8189"
COMFY_URL = "http://192.168.1.150:8189"
COMFY_ZEROTIER_URL = "http://10.12.196.153:8189"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REFS_DIR = os.path.join(BASE_DIR, "refs")
VOICES_DIR = os.path.join(REFS_DIR, "voices")
SCRIPT_MD = os.path.join(BASE_DIR, "ertugrul-bolum6-comfy-16x9-8.5dk.md")
MANIFEST_JSON = os.path.join(REFS_DIR, "refs_manifest.json")
VOICES_MANIFEST_JSON = os.path.join(VOICES_DIR, "voices_manifest.json")
SAHNE_DIR = os.path.join(BASE_DIR, "Sahne")
LAST_FRAME_DIR = os.path.join(SAHNE_DIR, "last_frames")
CHECK_FRAME_DIR = os.path.join(SAHNE_DIR, "check_frames")
BLENDER_BIN = "/Applications/Blender.app/Contents/MacOS/blender"


def resolve_local_path(raw_path: str, fallback_dir: str) -> str:
    if os.path.isfile(raw_path):
        return raw_path
    return os.path.join(fallback_dir, os.path.basename(raw_path.replace("\\", "/")))


def find_ffmpeg() -> str | None:
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg  # type: ignore[import-not-found]

        exe = imageio_ffmpeg.get_ffmpeg_exe()
        if exe and os.path.isfile(exe):
            return exe
    except Exception:
        pass
    if os.path.isfile("/opt/homebrew/bin/ffmpeg"):
        return "/opt/homebrew/bin/ffmpeg"
    return None


def find_ffprobe() -> str | None:
    found = shutil.which("ffprobe")
    if found:
        return found
    if os.path.isfile("/opt/homebrew/bin/ffprobe"):
        return "/opt/homebrew/bin/ffprobe"
    ff = find_ffmpeg()
    if ff:
        sibling = os.path.join(os.path.dirname(ff), "ffprobe.exe" if os.name == "nt" else "ffprobe")
        if os.path.isfile(sibling):
            return sibling
    return None


os.makedirs(SAHNE_DIR, exist_ok=True)
os.makedirs(LAST_FRAME_DIR, exist_ok=True)
os.makedirs(CHECK_FRAME_DIR, exist_ok=True)

INGREDIENT_MAP = {
    "Ertuğrul Bey": ("char", "ertugrul", "Ertugrul: resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, dark navy inner tunic, brown leather chest vest with heavy dark fur trim, studded leather bracers, curved sword"),
    "Süleyman Şah": ("char", "suleyman_sah", "Suleyman Sah: dignified 65-year-old Kayi chieftain with weathered face, full white beard, tall black fur-trimmed bork hat, dark geometric embroidered kaftan with fur shoulder trims, three brass IYI medallions on chest"),
    "Hayme Ana": ("char", "hayme_ana", "Hayme Ana: dignified 55-year-old Kayi matriarch in dark patterned headscarf and crimson-and-dark-green embroidered traditional wool kaftan, warm steady eyes"),
    "Gündoğdu Bey": ("char", "gundogdu_bey", "Gundogdu Bey: 32-year-old Turkic nobleman with neat dark beard, thick wolf-fur collared dark brown embroidered leather coat"),
    "Kurdoğlu": ("char", "kurdoglu", "Kurdoglu: scheming 55-year-old bearded tribal elder with weathered shrewd eyes, grey-streaked beard, heavy dark grey fur robe"),
    "Selcan Hatun": ("char", "selcan_hatun", "Selcan Hatun: proud late-20s Turkic noblewoman wearing ornate silver beaded headdress and dark blue-and-gold embroidered dress, intense watchful eyes"),
    "Selcan Hatun (Hamile)": ("char", "selcan_hatun_pregnant", "Selcan Hatun: visibly pregnant proud late-20s Turkic noblewoman wearing ornate silver beaded headdress and dark blue-and-gold embroidered dress over a pronounced pregnant belly, intense watchful eyes"),
    "Gökçe Hatun": ("char", "gokce_hatun", "Gokce Hatun: young early-20s Turkic woman with long dark braided hair under a fur-trimmed patterned cap, embroidered dark wool nomad coat"),
    "Turgut Alp": ("char", "turgut_alp", "Turgut Alp: tall muscular late-20s warrior with short trimmed beard, shaggy fur vest over dark tunic, gripping his asymmetric double-headed battle axe"),
    "Bamsı Beyrek": ("char", "bamsi_beyrek", "Bamsi Beyrek: broad-shouldered fiery late-20s warrior with thick braided black beard, fur-shouldered plated brown leather armor, twin curved swords"),
    "Doğan Alp": ("char", "dogan_alp", "Dogan Alp: alert mid-20s scout warrior with short beard, rugged brown fur-trimmed leather armor, bow and quiver across his back"),
    "Akçakoca": ("char", "akcakoca", "Akcakoca: gentle wise 68-year-old Anatolian Turkmen healer with full long white beard, fur-trimmed dark brown felt cap, coarse earth-brown wool cloak, leather herb satchel"),
    "İbn-i Arabi": ("char", "ibni_arabi", "Ibn-i Arabi: serene 60s Sufi sage with white beard, white wrapped turban, plain dark brown coarse wool cloak, luminous compassionate eyes"),
    "Halime Hatun": ("char", "halime_hatun", "Halime Hatun: graceful early-20s Seljuk noblewoman in embroidered burgundy and gold medieval Anatolian dress and dark burgundy headscarf"),
    "Şehzade Yiğit Alp": ("char", "sehzade_yigit", "Sehzade Yigit Alp: teenage Seljuk prince around 14 years old with messy dark hair, weathered dark grey wool cloak and tunic, wide alert eyes"),
    "Şehzade Numan": ("char", "sehzade_numan", "Sehzade Numan: gaunt late-50s Seljuk elder prince with grey-streaked beard, tired stoic eyes, worn dark blue-grey noble tunic"),
    "Titus": ("char", "titus", "Titus: vengeful 30s Knights Templar commander with weathered scarred face, chainmail under dirty white surcoat bearing a red cross"),
    "Üstad Petruccio": ("char", "ustad_petruccio", "Grand Master Ustad Petruccio: cold calculating 50s Templar Master in deep crimson and black hooded robe"),
    "Deli Demir": ("char", "deli_demir", "Deli Demir: stout weathered 60-year-old master blacksmith with thick grey beard, heavy brown leather blacksmith apron over dark wool tunic"),
    "Emir El-Aziz": ("char", "emir_el_aziz", "Emir El-Aziz: handsome regal 30-year-old Ayyubid emir of Aleppo with trimmed dark beard, ornate ivory-and-gold silk turban, deep emerald and gold-embroidered kaftan, proud observant eyes"),
    "Atabey Şahabettin": ("char", "atabey_sahabettin", "Atabey Sahabettin: dignified 58-year-old Ayyubid vizier with neatly trimmed salt-and-pepper beard, dark navy-and-cream silk turban, dark indigo velvet kaftan with subtle gold embroidery"),
    "Nasır": ("char", "nasir", "Nasir: stern 45-year-old Middle Eastern palace commander with clipped dark-grey beard, burnished bronze-and-leather lamellar armor, heavy dark crimson cloak, cold scheming eyes"),
    "İzadora": ("char", "izadora", "Isadora: striking late-20s Byzantine noblewoman spy in deep-crimson and gold-embroidered silk veil and fitted crimson-and-midnight brocade medieval gown, sharp alluring hazel eyes"),
    "Kayı Obası (Mekan)": ("loc", "kayi_obasi", "the snow-covered 13th-century Kayi nomadic camp with wooden palisade gates, black felt yurts, and dark-blue IYI tribal banners"),
    "Toy Çadırı (Mekan)": ("loc", "toy_cadiri", "the grand octagonal council yurt (Toy Cadiri) interior with carved cedar wood lattice walls, heavy timber pillars, crimson-navy Anatolian kilim carpets, circular stone-rimmed hearth fire pit at center, and brass oil lamps"),
    "Dağ Geçidi Kampı (Mekan)": ("loc", "dag_gecidi_kampi", "the rugged snowy 13th-century stone ruin shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses"),
    "Dağ Mağarası Sığınağı (Mekan)": ("loc", "dag_magarasi_siginagi", "the intimate dark 13th-century stone mountain cave shelter interior with crackling orange floor fire, thick brown sheepskin pelts, folded wool blankets, and snowy dusk cave mouth behind"),
    "Halep Yolu Kervan Geçidi (Mekan)": ("loc", "halep_yolu_kervan_gecidi", "the sunlit ochre and red sandstone Syrian border canyon caravan pass winding toward the distant limestone citadel of Aleppo under warm afternoon sky"),
    "Halep Sokakları ve Saray Avlusu (Mekan)": ("loc", "halep_avlusu", "the sunlit 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with silk banners and sandstone domes"),
    "Halep Hanı İçi (Mekan)": ("loc", "halep_hani_ici", "the authentic 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden stable doors and crimson woven kilims"),
    "Karlı Orman (Mekan)": ("loc", "snowy_forest", "snow-laden Anatolian pine forest slopes and misty winter mountain gorge"),
    "Halep Sarayı Taht Salonu (Mekan)": ("loc", "halep_taht_salonu", "the grand 13th-century Ayyubid Aleppo palace throne hall interior with carved striped sandstone arches, polished marble floor, crimson woven carpets, ornate wooden throne dais, and golden afternoon sunbeams"),
    "Tapınak Kalesi Zindanı (Mekan)": ("loc", "tapinak_zindani", "the dark damp 13th-century Knights Templar fortress stone chamber lit by flickering orange wall torches"),
    "Halep İbn-i Arabi Dergâhı (Mekan)": ("loc", "ibni_arabi_dergahi", "the serene sunlit 13th-century Aleppo Sufi manuscript lodge and library interior with sandstone Islamic arches, cedar bookstands, leather-bound Arabic manuscripts, and kilim rugs"),
}

SPEAKER_TO_INGREDIENT = {
    "Ertuğrul": "Ertuğrul Bey",
    "Emir El Aziz": "Emir El-Aziz",
    "Atabey Şahabettin": "Atabey Şahabettin",
    "Halime": "Halime Hatun",
    "Deli Demir": "Deli Demir",
    "Süleyman Şah": "Süleyman Şah",
    "Gündoğdu": "Gündoğdu Bey",
    "Selcan": "Selcan Hatun",
    "Gökçe": "Gökçe Hatun",
    "Şehzade Numan": "Şehzade Numan",
    "Kurdoğlu": "Kurdoğlu",
    "Hayme Ana": "Hayme Ana",
    "Turgut Alp": "Turgut Alp",
    "Bamsı": "Bamsı Beyrek",
    "Doğan Alp": "Doğan Alp",
    "Akçakoca": "Akçakoca",
    "Titus": "Titus",
    "Üstad Petruccio": "Üstad Petruccio",
    "İbn-i Arabi": "İbn-i Arabi",
    "Nasır": "Nasır",
    "İzadora": "İzadora",
}

SPEECH_DELIVERY: dict[int, tuple[str, str, str]] = {
    1: (
        "speaks firmly with clear crisp battlefield urgency in Turkish",
        "S1 shuts his lips raising his curved sword ready to charge in silence.",
        "Crackling fire arrows, burning pitch, cold wind, and ringing steel sheaths.",
    ),
    4: (
        "shouts furiously with raw vengeful rage in Turkish after rising from the snow",
        "S1 closes his mouth glaring fiercely down the dark smoky pass in silence.",
        "Crackling embers, icy mountain wind, and distant fading horse hooves.",
    ),
    6: (
        "whispers tenderly with clear heartfelt resolve in Turkish",
        "S1 closes his lips lifting S2 carefully toward the waiting stallion in silence.",
        "Icy wind whistling around stone ruins and soft leather saddle creaks.",
    ),
    9: (
        "whispers weakly with trembling heartfelt devotion in Turkish",
        "S1 closes her eyes softly gazing up at S2 in tender breathless silence.",
        "Soft crackling cave embers and cold howling wind outside the rocky mouth.",
    ),
    12: (
        "declares clearly with steady hardened resolve in Turkish while fastening his belt",
        "S1 closes his mouth stepping toward the snowy dawn entrance in silence.",
        "Crisp dawn mountain breeze and metallic buckle clinks inside the stone cave.",
    ),
    15: (
        "speaks sharply with cold barbed political authority in Turkish",
        "S1 shuts his mouth holding S2's furious glare across the hearth in silence.",
        "Crackling central hearth embers inside a tense wooden yurt.",
    ),
    16: (
        "speaks fiercely with unyielding righteous authority in Turkish",
        "S1 closes his mouth keeping his fist pressed on the oak table while holding S2's glare across the firelit yurt in silence.",
        "Echoing wooden yurt stillness, crackling central hearth fire, and heavy leather creak.",
    ),
    17: (
        "whispers seductively with low manipulative intimacy in Turkish after kissing S2's neck",
        "S1 closes her lips pressing her cheek softly against S2's chest in silence.",
        "Quiet candlelit tent stillness, soft silk rustle, and distant winter wind.",
    ),
    18: (
        "speaks gravely with quiet determined authority in Turkish",
        "S1 closes his lips clasping S2's shoulder firmly in silence.",
        "Overcast winter morning breeze, creaking ox wagons, and horse hooves.",
    ),
    20: (
        "calls out clearly with fiery battle-ready grit in Turkish",
        "S1 closes his mouth grinning fiercely clutching twin curved blades in silence.",
        "Dry rocky canyon wind, snorting stallions, and ringing steel draws.",
    ),
    23: (
        "mutters icily with murderous cold certainty in Turkish",
        "S1 shuts his lips glaring toward the distant Aleppo citadel in silence.",
        "Dry canyon breeze, gravel footsteps, and parchment crinkle.",
    ),
    24: (
        "comforts softly with weary fatherly steadiness in Turkish",
        "S1 closes his lips resting a calm hand on S2's shoulder in silence.",
        "Quiet sunlit sandstone library stillness and soft distant street hum.",
    ),
    26: (
        "speaks lowly with razor-sharp watchful caution in Turkish",
        "S1 closes his lips glancing toward the shadowed arched courtyard gate in silence.",
        "Dusk stone caravanserai courtyard stillness and distant horse hooves.",
    ),
    27: (
        "warns urgently with hushed taut intensity in Turkish",
        "S1 shuts his mouth nocking an arrow quietly toward the archway in silence.",
        "Quiet evening caravanserai breeze and faint distant street clamor.",
    ),
    29: (
        "speaks immediately and clearly with serene unshakeable spiritual calm in Turkish",
        "S1 closes his lips bowing his head gently toward S2 in silence.",
        "Serene sunlit manuscript chamber stillness and soft cloth rustle.",
    ),
    32: (
        "orders coldly with sharp royal authority in Turkish",
        "S1 shuts his mouth watching S2 stiffly from the carved throne in silence.",
        "Echoing marble-and-sandstone palace throne hall acoustics.",
    ),
    33: (
        "whispers darkly with cold ruthless urgency in Turkish",
        "S1 closes his mouth stepping back behind the striped pillar in silence.",
        "Hushed echoing palace corridor stillness and armored cloth rustle.",
    ),
    34: (
        "speaks immediately and clearly with cold calculating vengeance in Turkish",
        "S1 closes his mouth resting a steady hand over the Aleppo map in silence.",
        "Damp echoing stone fortress chamber and flickering torch crackle.",
    ),
    36: (
        "murmurs smoothly with silky lethal poise in Turkish",
        "S1 closes her lips with a cold faint smile toward the lantern-lit door in silence.",
        "Quiet candlelit stone chamber and soft crimson silk rustle.",
    ),
    37: (
        "speaks warmly and clearly with relieved warrior brotherhood in Turkish",
        "S1 shuts his lips grinning firmly clasping S2's shoulder in quiet silence.",
        "Warm night lantern-lit caravanserai courtyard and resting horses.",
    ),
    39: (
        "pleads softly and clearly with trembling tender fear in Turkish",
        "S1 closes her lips keeping her trembling fingers against S2's chest in silence.",
        "Quiet candlelit stone chamber and faint distant night wind.",
    ),
    40: (
        "declares steadily with unbending noble resolve in Turkish",
        "S1 shuts his mouth stepping resolutely out into the shadowed hallway in silence.",
        "Quiet candlelit room stillness and heavy leather boots fading on stone.",
    ),
}

SILENT_SOUNDSCAPE_OVERRIDE: dict[int, str] = {
    2: "Only visceral double-headed axe splitting wooden shield, ringing clashing curved steel blades, heavy armor impacts, wet flesh strike thuds, crackling burning arrows, crunching snow boots, and icy mountain wind. Strictly non-verbal foley throughout.",
    3: "Only rapid sharp steel sword clangs, ringing blade parries, wet slash impact thud, heavy forearm slam, heavy breathing through clenched teeth, crackling campfire embers, crunching snow boots, and cold mountain wind. Strictly non-verbal foley throughout.",
    5: "Only thundering galloping horse hooves kicking snow on the trail passing by, cold howling mountain wind, and tense quiet breathing behind boulders. Strictly non-verbal foley throughout.",
    11: "Only soft crackling cave campfire embers, gentle distant rain tapping outside the rocky entrance, quiet steady breathing, and subtle wool cloak rustle. Strictly non-verbal foley throughout.",
    21: "Only visceral ringing steel sword slashes, heavy parry sparks, armor impacts, wet flesh strike thuds, crunching canyon gravel, and swirling dust wind. Strictly non-verbal foley throughout.",
    22: "Only brutal double-headed axe splitting wood shield, heavy blade slash impact, falling armored body hitting canyon gravel, heavy panting breath, and dry canyon wind. Strictly non-verbal foley throughout.",
    28: "Only sharp dagger-and-steel parries, wet sword slash thuds, shattering wooden merchant table crash, lantern sway creak, and scuffling boots. Strictly non-verbal foley throughout.",
    30: "Only gentle twilight evening breeze rustling silk banners, faint distant city murmur, and quiet cloth movement beneath the sandstone arch. Strictly non-verbal foley throughout.",
    35: "Only soft crackling candle flames, rustling silk fabric and sheets, heavy breathing, and quiet night stillness inside the stone chamber. Strictly non-verbal foley throughout.",
    38: "Only quiet candlelit stone chamber stillness, soft linen and leather embrace rustle, gentle steady breathing, and faint distant night breeze. Strictly non-verbal foley throughout.",
}

WEAPON_COMBAT_LORA_DEFAULT = "Bunny_weapon_combatV1.safetensors"
COMBAT_LORA_SCENES: dict[int, tuple[float, str]] = {
    2: (0.70, "BUNNY"),
    3: (0.70, "BUNNY"),
    21: (0.70, "BUNNY"),
    22: (0.70, "BUNNY"),
    28: (0.70, "BUNNY"),
}

SCENE_VOICE_OVERRIDE: dict[int, tuple[str, str]] = {
    1: ("ertugrul_fierce", "voice_ertugrul_fierce.wav"),
    4: ("titus_vengeful", "voice_titus_vengeful.wav"),
    6: ("ertugrul_pleading", "voice_ertugrul_pleading.wav"),
    9: ("halime_tender", "voice_halime_tender.wav"),
    12: ("ertugrul_fierce", "voice_ertugrul_fierce.wav"),
    15: ("kurdoglu_commanding", "voice_kurdoglu_commanding.wav"),
    16: ("deli_demir_grave", "voice_deli_demir_grave.wav"),
    17: ("selcan_urgent", "voice_selcan_urgent.wav"),
    18: ("gundogdu_firm", "voice_gundogdu_firm.wav"),
    20: ("bamsi_jovial", "voice_bamsi_jovial.wav"),
    23: ("titus_vengeful", "voice_titus_vengeful.wav"),
    24: ("sehzade_numan_urgent", "voice_sehzade_numan_urgent.wav"),
    26: ("ertugrul_fierce", "voice_ertugrul_fierce.wav"),
    27: ("dogan_fierce", "voice_dogan_fierce.wav"),
    29: ("ibni_arabi_serene", "voice_ibni_arabi_serene.wav"),
    32: ("emir_commanding", "voice_emir_commanding.wav"),
    33: ("nasir_scheming", "voice_nasir_scheming.wav"),
    34: ("ustad_petruccio_sinister", "voice_ustad_petruccio_sinister.wav"),
    36: ("izadora_alluring", "voice_izadora_alluring.wav"),
    37: ("turgut_alp_warm", "voice_turgut_alp_warm.wav"),
    39: ("halime_sorrowful", "voice_halime_sorrowful.wav"),
    40: ("ertugrul_fierce", "voice_ertugrul_fierce.wav"),
}


def resolve_scene_voice(scene_num: int, speaker: str, voices_manifest: dict) -> tuple[str, str] | None:
    """Return (voice_key, local_wav_path) for a dialogue scene, respecting SCENE_VOICE_OVERRIDE."""
    override = SCENE_VOICE_OVERRIDE.get(scene_num)
    if override:
        key, fname = override
        return key, os.path.join(VOICES_DIR, fname)
    vinfo = voices_manifest["speakers"].get(speaker)
    if vinfo and vinfo.get("wav"):
        return vinfo["key"], resolve_local_path(vinfo["wav"], VOICES_DIR)
    return None


def order_ingredients_for_scene(sc: dict, scene_num: int) -> list[str]:
    """Place location first (<Picture 1>), then speaking character first as S1 (<Picture 2-3> + <Audio 1>)."""
    ingredients = list(sc["ingredients"])
    speaker_ing = None
    if sc.get("dialogue"):
        speaker_ing = SPEAKER_TO_INGREDIENT.get(sc["dialogue"][0])

    def sort_key(ing: str) -> tuple[int, int]:
        kind = INGREDIENT_MAP[ing][0]
        if kind == "loc":
            return (0, 0)
        if speaker_ing and (ing == speaker_ing or ing.startswith(speaker_ing)):
            return (1, 0)
        return (1, 1)

    ingredients.sort(key=sort_key)
    return ingredients


def build_minimax_prompt(
    sc: dict,
    ordered_ingredients: list[str],
    has_audio: bool,
    is_extend: bool,
    combat_trigger: str | None = None,
) -> str:
    """Build official MiniMax H3 3-field structured prompt with S1/S2 bindings and <d>[Turkish] tags."""
    asset_clauses: list[str] = []
    pic_idx = 1
    char_idx = 1
    subject_tags: list[str] = []

    for ing in ordered_ingredients:
        kind, _key, desc = INGREDIENT_MAP[ing]
        if kind == "loc":
            asset_clauses.append(f"<Picture {pic_idx}> defines the 16:9 historical filming environment ({desc}).")
            pic_idx += 1
        else:
            s_tag = f"S{char_idx}"
            subject_tags.append(s_tag)
            if char_idx == 1 and has_audio:
                asset_clauses.append(
                    f"{s_tag} ({desc}) uses face identity from <Picture {pic_idx}>, "
                    f"costume from <Picture {pic_idx + 1}>, and voice timbre from <Audio 1>."
                )
            else:
                asset_clauses.append(
                    f"{s_tag} ({desc}) uses face identity from <Picture {pic_idx}> "
                    f"and costume from <Picture {pic_idx + 1}>."
                )
            pic_idx += 2
            char_idx += 1

    extend_lead = (
        "For the target video, at 0.00 seconds into the target video, the anchored opening guide frame continues seamlessly in one continuous shot. "
        if is_extend
        else ""
    )

    body = sc["prompt"].strip()
    if combat_trigger:
        body = f"{combat_trigger}, {body}"
    dlg = sc.get("dialogue")
    if dlg:
        _speaker, line = dlg
        observers = [tag for tag in subject_tags if tag != "S1"]
        if len(observers) == 1:
            obs_clause = f" {observers[0]} remains a calm, composed, and quiet observer throughout the shot."
        elif len(observers) > 1:
            obs_clause = f" {' and '.join(observers)} remain calm, composed, and quiet observers throughout the shot."
        else:
            obs_clause = ""
        delivery = SPEECH_DELIVERY.get(sc["num"])
        if delivery:
            verb, after_speech, soundscape = delivery
        else:
            verb = "says clearly in Turkish"
            after_speech = "S1 finishes speaking calmly."
            soundscape = "Clean quiet historical interior or outdoor environment tone matching the scene and crisp natural footsteps or fabric movement."
        speech_tag = (
            f" S1 {verb} using the voice timbre of <Audio 1>: <d>[Turkish] {line} </d>"
            if has_audio
            else f" S1 {verb}: <d>[Turkish] {line} </d>"
        )
        shot_block = (
            f"[Shot 1] {body}{speech_tag} {after_speech}{obs_clause} "
            "Photorealistic 35mm historical cinema film, natural lighting and true-to-life color balance, crisp skin and fabric textures."
        )
    else:
        shot_block = (
            f"[Shot 1] {body} "
            "Photorealistic 35mm historical cinema film, natural lighting and true-to-life color balance, crisp skin and fabric textures."
        )
        soundscape = SILENT_SOUNDSCAPE_OVERRIDE.get(
            sc["num"],
            "Authentic natural ambient sound effects and physical foley matching the scene.",
        )

    integrated = f"{extend_lead}{' '.join(asset_clauses)} {shot_block}".strip()
    return (
        f"integrated_multimodal_description: {integrated}\n"
        f"overall_soundscape: {soundscape}\n"
        f"non_diegetic_music: None."
    )


def snap_minimax_length(seconds: int) -> int:
    """Snap target seconds @ 24fps to MiniMax H3 17k+5 frame grid (capped at trained range 362 = ~15.08s)."""
    target = max(5, round(seconds * 24))
    rem = (target - 5) % 17
    snapped = target if rem == 0 else target + (17 - rem)
    return min(362, snapped)


def parse_scenes(md_path: str) -> dict[int, dict]:
    with open(md_path, "r", encoding="utf-8") as f:
        text = f.read()

    pattern = re.compile(
        r"#### Sahne (\d+) \(([^)]+)\) — \*Ingredients \(\d+\): ([^*]+)\*\s*\n"
        r"- \*\*ComfyUI Prompt:\*\*\s*\n\s*`([^`]+)`"
        r"(?:\s*\n- \*\*Diyalog \(TR\):\*\*\s*\n\s*([^\n]+))?",
        re.MULTILINE,
    )
    scenes = {}
    for m in pattern.finditer(text):
        num = int(m.group(1))
        meta = m.group(2)
        ing_raw = [x.strip() for x in m.group(3).split(",")]
        prompt = m.group(4).strip()
        dlg_raw = (m.group(5) or "").strip()

        dialogue = None
        if dlg_raw and not dlg_raw.startswith("(Sessiz"):
            dlg_m = re.match(r'^([^:]+):\s*"(.+)"$', dlg_raw)
            if not dlg_m:
                raise ValueError(f"Scene {num}: malformed Diyalog (TR) line: {dlg_raw}")
            dialogue = (dlg_m.group(1).strip(), dlg_m.group(2).strip())

        dur_m = re.search(r"\|\s*(\d+)s\s*\|", meta)
        mode_m = re.search(r"\|\s*(Base|Extend)\s*\|", meta)
        blk_m = re.search(r"Blok\s+([A-Z0-9]+)", meta)

        duration = int(dur_m.group(1)) if dur_m else 12
        mode = mode_m.group(1) if mode_m else "Base"
        block = blk_m.group(1) if blk_m else "?"

        for ing in ing_raw:
            if ing not in INGREDIENT_MAP:
                raise KeyError(f"Scene {num}: unmapped ingredient '{ing}'")

        scenes[num] = {
            "num": num,
            "duration": duration,
            "frames": snap_minimax_length(duration),
            "mode": mode,
            "block": block,
            "ingredients": ing_raw,
            "prompt": prompt,
            "dialogue": dialogue,
        }
    return scenes


def http_json(method: str, path: str, payload: dict | None = None, timeout: int = 30, retries: int = 3) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if data is not None else {}
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(f"{COMFY_URL}{path}", data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw.strip() else {}
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(2 * attempt)
    raise last_exc  # type: ignore[misc]


def free_memory_if_idle() -> None:
    try:
        q = http_json("GET", "/queue", timeout=25, retries=2)
        if q.get("queue_running") or q.get("queue_pending"):
            print("ComfyUI is busy; skipping /free and appending cleanly to queue.", flush=True)
            return
        http_json("POST", "/free", {"unload_models": True, "free_memory": True}, timeout=25, retries=2)
        print("ComfyUI idle; freed VRAM/RAM cache.", flush=True)
    except Exception as exc:
        print(f"Warning: queue/free check failed ({exc})", flush=True)


def upload_image(local_path: str, remote_name: str, retries: int = 5) -> str:
    boundary = f"----ComfyBoundary{uuid.uuid4().hex}"
    mime = mimetypes.guess_type(local_path)[0] or "image/png"
    with open(local_path, "rb") as f:
        file_bytes = f.read()

    parts = [
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n".encode("utf-8"),
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{remote_name}\"\r\nContent-Type: {mime}\r\n\r\n".encode("utf-8"),
        file_bytes,
        f"\r\n--{boundary}--\r\n".encode("utf-8"),
    ]
    body = b"".join(parts)
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(
            f"{COMFY_URL}/upload/image",
            data=body,
            headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                return res["name"]
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            print(f"  upload retry {attempt}/{retries} for {remote_name}: {exc}", flush=True)
            if attempt < retries:
                time.sleep(3 * attempt)
    raise last_exc  # type: ignore[misc]


def extract_last_frame(video_path: str, out_png: str) -> str:
    """Extract the exact last frame of a rendered MP4 via ffmpeg (fallback PyAV/OpenCV/Blender)."""
    ff = find_ffmpeg()
    if ff:
        proc = subprocess.run(
            [ff, "-y", "-v", "error", "-sseof", "-0.5", "-i", video_path, "-update", "1", out_png],
            capture_output=True, text=True,
        )
        if proc.returncode == 0 and os.path.isfile(out_png) and os.path.getsize(out_png) > 0:
            print(f"Extracted last frame (ffmpeg) -> {out_png}", flush=True)
            return out_png

    try:
        import av  # type: ignore[import-not-found]

        with av.open(video_path) as container:
            last_img = None
            for frame in container.decode(video=0):
                last_img = frame
            if last_img is not None:
                last_img.to_image().save(out_png)
                print(f"Extracted last frame (PyAV) -> {out_png}", flush=True)
                return out_png
    except Exception:
        pass

    try:
        import cv2  # type: ignore[import-not-found]

        cap = cv2.VideoCapture(video_path)
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total > 0:
            cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, total - 1))
        ok, img = cap.read()
        cap.release()
        if ok and img is not None:
            cv2.imwrite(out_png, img)
            print(f"Extracted last frame (OpenCV) -> {out_png}", flush=True)
            return out_png
    except Exception:
        pass

    raise RuntimeError(f"Could not extract last frame from {video_path}")


def extract_check_frames(scene_num: int) -> list[str]:
    vid = os.path.join(SAHNE_DIR, f"{scene_num:02d}.mp4")
    if not os.path.exists(vid):
        return []
    grid_path = os.path.join(CHECK_FRAME_DIR, f"s{scene_num:02d}_grid.jpg")
    ff = find_ffmpeg()
    fp = find_ffprobe()
    if ff:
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
            return [grid_path]
    return []


def queue_and_wait(workflow: dict, poll_sec: float = 5.0, max_wait_sec: int = 2400) -> dict:
    client_id = f"b6_{uuid.uuid4().hex[:8]}"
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
            print(f"  poll warning (retrying {down_streak}/24): {exc}", flush=True)
            if down_streak >= 24:
                raise RuntimeError(f"ComfyUI unreachable for {down_streak * poll_sec:.0f}s while waiting for {prompt_id}") from exc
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
                    raise RuntimeError(f"Prompt {prompt_id} vanished from both /queue and /history (ComfyUI restarted or dropped job)")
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
            with urllib.request.urlopen(f"{COMFY_URL}/view?{params}", timeout=240) as resp, open(local_path, "wb") as f:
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


def render_scene(
    scene_num: int,
    scenes: dict[int, dict],
    manifest: dict,
    voices_manifest: dict,
    steps: int = 8,
    seed: int | None = None,
    force: bool = False,
    seed_offset: int = 0,
    turbo_fusion: bool = True,
    latent_upscale: bool = False,
    combat_lora: bool = True,
    combat_lora_name: str = WEAPON_COMBAT_LORA_DEFAULT,
    combat_strength: float | None = None,
) -> str:
    sc = scenes[scene_num]
    suffix = "_latent_upscale" if latent_upscale else ""
    out_mp4 = os.path.join(SAHNE_DIR, f"{scene_num:02d}{suffix}.mp4")
    if os.path.exists(out_mp4) and not force:
        print(f"Scene {scene_num:02d} already exists at {out_mp4}; use --force to overwrite.", flush=True)
        return out_mp4

    print(f"\n=== Scene {scene_num:02d} | {sc['mode']} | Blok {sc['block']} | {sc['duration']}s ({sc['frames']}f) ===", flush=True)
    free_memory_if_idle()

    ref_uploads: list[tuple[str, str]] = []
    scene_ingredients = order_ingredients_for_scene(sc, scene_num)

    for ing in scene_ingredients:
        kind, key, _desc = INGREDIENT_MAP[ing]
        if kind == "char":
            cinfo = manifest["characters"][key]
            p_port = resolve_local_path(cinfo["portrait"], REFS_DIR)
            p_body = resolve_local_path(cinfo["body"], REFS_DIR)
            r_port = upload_image(p_port, f"b6_ref_{key}_portrait.png")
            r_body = upload_image(p_body, f"b6_ref_{key}_body.png")
            ref_uploads.append((r_port, f"{key}_portrait"))
            ref_uploads.append((r_body, f"{key}_body"))
        else:
            lpath = resolve_local_path(manifest["locations"][key], REFS_DIR)
            r_loc = upload_image(lpath, f"b6_ref_loc_{key}.png")
            ref_uploads.append((r_loc, f"loc_{key}"))

    guide_remote = None
    if sc["mode"] == "Extend":
        if scene_num == 0:
            last_png = os.path.join(LAST_FRAME_DIR, "b5_s41_last.png")
            prev_b5 = os.path.join(BASE_DIR, "..", "bolum5", "Sahne", "41.mp4")
            if not os.path.isfile(last_png):
                if os.path.isfile(prev_b5):
                    extract_last_frame(prev_b5, last_png)
                else:
                    raise FileNotFoundError(f"Scene 00 Extend missing {last_png} or {prev_b5}")
            guide_remote = upload_image(last_png, "b6_s00_guide_from_b5_s41.png")
            print(f"Cross-episode Extend guide locked: {last_png} -> {guide_remote}", flush=True)
        else:
            prev_num = scene_num - 1
            candidates = (
                [os.path.join(SAHNE_DIR, f"{prev_num:02d}{suffix}.mp4"), os.path.join(SAHNE_DIR, f"{prev_num:02d}.mp4")]
                if suffix
                else [os.path.join(SAHNE_DIR, f"{prev_num:02d}.mp4")]
            )
            prev_mp4 = next((p for p in candidates if os.path.exists(p)), None)
            if prev_mp4 is None:
                raise FileNotFoundError(f"Scene {scene_num:02d} is Extend, but previous scene video is missing: {candidates[0]}")
            last_png = os.path.join(LAST_FRAME_DIR, f"scene_{prev_num:02d}{suffix}_last.png")
            extract_last_frame(prev_mp4, last_png)
            guide_remote = upload_image(last_png, f"b6_s{scene_num:02d}_guide_from_s{prev_num:02d}.png")
            print(f"Extend last-frame guide locked: {prev_mp4} -> {last_png} -> {guide_remote}", flush=True)

    dlg = sc.get("dialogue")
    audio_remote = None
    if dlg:
        speaker, _line = dlg
        resolved_voice = resolve_scene_voice(scene_num, speaker, voices_manifest)
        if resolved_voice:
            vkey, wav_local = resolved_voice
            audio_remote = upload_image(wav_local, f"b6_voice_{vkey}.wav")

    combat_cfg = COMBAT_LORA_SCENES.get(scene_num) if combat_lora else None
    use_combat_strength = (
        combat_strength if (combat_cfg and combat_strength is not None) else (combat_cfg[0] if combat_cfg else None)
    )
    combat_trigger = combat_cfg[1] if combat_cfg else None

    full_prompt = build_minimax_prompt(
        sc,
        scene_ingredients,
        has_audio=bool(audio_remote),
        is_extend=bool(guide_remote),
        combat_trigger=combat_trigger,
    )

    use_seed = seed if seed is not None else (602600 + scene_num * 17 + seed_offset)

    lora_name = (
        "minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors"
        if turbo_fusion
        else "minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors"
    )
    workflow: dict[str, dict] = {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_ref2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
        "11": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": lora_name, "strength_model": 1.0}},
        "12": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
        "13": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"}},
        "14": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
    }
    model_source = ["11", 0]
    if combat_cfg and use_combat_strength is not None:
        workflow["16"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": model_source, "lora_name": combat_lora_name, "strength_model": use_combat_strength},
        }
        model_source = ["16", 0]
    if turbo_fusion:
        workflow["15"] = {
            "class_type": "MiniMaxH3SigmaShift",
            "inputs": {"model": model_source, "shift_video": 12.0, "shift_audio": 3.0},
        }
        model_source = ["15", 0]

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

    if audio_remote:
        workflow["29"] = {"class_type": "LoadAudio", "inputs": {"audio": audio_remote}}
        ref_inputs["ref_audios.ref_audio_0"] = ["29", 0]

    workflow["30"] = {"class_type": "MiniMaxH3ReferenceToVideo", "inputs": ref_inputs}

    cond_source = ["30", 0]
    if guide_remote:
        workflow["34"] = {"class_type": "LoadImage", "inputs": {"image": guide_remote}}
        workflow["35"] = {
            "class_type": "MiniMaxH3AddGuide",
            "inputs": {
                "positive": ["30", 0],
                "latent": ["30", 1],
                "frame_idx": 0,
                "vae": ["13", 0],
                "image": ["34", 0],
            },
        }
        cond_source = ["35", 0]

    sampler_name = "euler" if turbo_fusion else "res_multistep"
    scheduler_name = "simple" if turbo_fusion else "beta"
    workflow.update({
        "40": {"class_type": "RandomNoise", "inputs": {"noise_seed": use_seed}},
        "41": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": sampler_name}},
        "42": {"class_type": "BasicScheduler", "inputs": {"model": model_source, "scheduler": scheduler_name, "steps": steps, "denoise": 1.0}},
        "43": {"class_type": "BasicGuider", "inputs": {"model": model_source, "conditioning": cond_source}},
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
        "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b6_s{scene_num:02d}{suffix}", "format": "auto", "codec": "auto"}},
    })

    print(
        f"Refs={len(ref_uploads)}, ExtendGuide={bool(guide_remote)}, Steps={steps}, Seed={use_seed}, "
        f"TurboFusion={turbo_fusion}, CombatLoRA={f'{combat_lora_name}@{use_combat_strength}({combat_trigger})' if combat_cfg else 'Off'}",
        flush=True,
    )
    entry = queue_and_wait(workflow, poll_sec=5.0, max_wait_sec=2400)
    outputs = entry["outputs"]["61"]
    files = outputs.get("images") or outputs.get("videos") or outputs.get("gifs")
    if not files:
        raise RuntimeError(f"Unexpected SaveVideo outputs: {outputs}")
    download_output(files[0], out_mp4)
    extract_check_frames(scene_num)
    return out_mp4


def resolve_comfy_url(explicit_url: str | None) -> str:
    if explicit_url:
        url = explicit_url.rstrip("/")
        print(f"Using explicit ComfyUI URL: {url}", flush=True)
        return url
    candidates = (COMFY_LOCAL_WIN_URL, COMFY_URL, COMFY_ZEROTIER_URL) if os.name == "nt" else (COMFY_URL, COMFY_ZEROTIER_URL)
    for candidate in candidates:
        try:
            with urllib.request.urlopen(f"{candidate}/queue", timeout=3) as resp:
                if resp.status == 200:
                    print(f"Connected to ComfyUI at {candidate}", flush=True)
                    return candidate
        except Exception:
            continue
    print(f"Warning: neither LAN nor ZeroTier responded on probe; defaulting to {COMFY_URL}", flush=True)
    return COMFY_URL


def main() -> None:
    global COMFY_URL
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--scenes", nargs="+", type=int, help="Specific scene numbers to render")
    parser.add_argument("--from", dest="start", type=int, help="Start scene number")
    parser.add_argument("--to", dest="end", type=int, help="End scene number (inclusive)")
    parser.add_argument("--steps", type=int, default=None)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--seed-offset", type=int, default=0)
    parser.add_argument("--url", default=None, help="Override ComfyUI base URL")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--legacy-4step", action="store_true")
    parser.add_argument("--no-combat-lora", action="store_true")
    parser.add_argument("--combat-lora-name", default=WEAPON_COMBAT_LORA_DEFAULT)
    parser.add_argument("--combat-strength", type=float, default=None)
    parser.add_argument("--check", type=int, help="Extract check frames for an already rendered scene")
    parser.add_argument("--dump-prompt", type=int, help="Print full MiniMax 3-field prompt for a scene and exit")
    args = parser.parse_args()
    turbo_fusion = not args.legacy_4step
    if args.steps is None:
        args.steps = 4 if args.legacy_4step else 8

    scenes = parse_scenes(SCRIPT_MD)
    with open(MANIFEST_JSON, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    with open(VOICES_MANIFEST_JSON, "r", encoding="utf-8") as f:
        voices_manifest = json.load(f)

    if args.dump_prompt is not None:
        sc = scenes[args.dump_prompt]
        ordered = order_ingredients_for_scene(sc, args.dump_prompt)
        has_audio = bool(
            sc.get("dialogue") and resolve_scene_voice(args.dump_prompt, sc["dialogue"][0], voices_manifest)
        )
        combat_cfg = COMBAT_LORA_SCENES.get(args.dump_prompt) if not args.no_combat_lora else None
        print(f"=== S{args.dump_prompt:02d} ORDERED INGREDIENTS: {ordered} | COMBAT_LORA={combat_cfg} ===")
        print(
            build_minimax_prompt(
                sc,
                ordered,
                has_audio=has_audio,
                is_extend=(sc["mode"] == "Extend"),
                combat_trigger=(combat_cfg[1] if combat_cfg else None),
            )
        )
        return

    if args.check is not None:
        extract_check_frames(args.check)
        return

    if args.dry_run:
        print(f"Parsed {len(scenes)} scenes cleanly:")
        for num in sorted(scenes):
            sc = scenes[num]
            ordered = order_ingredients_for_scene(sc, num)
            n_refs = sum(2 if INGREDIENT_MAP[i][0] == "char" else 1 for i in ordered)
            chain = " <- bolum5 S41 last_frame" if (sc["mode"] == "Extend" and num == 0) else (f" <- S{num - 1:02d} last_frame" if sc["mode"] == "Extend" else "")
            if sc["dialogue"]:
                spk = sc["dialogue"][0]
                resolved_voice = resolve_scene_voice(num, spk, voices_manifest)
                if resolved_voice:
                    vkey, wav_local = resolved_voice
                    if not os.path.isfile(wav_local):
                        raise FileNotFoundError(f"Scene {num}: missing voice WAV {wav_local}")
                    speech = f"[S1={spk} + <Audio 1: {vkey}>]"
                else:
                    speech = f"[S1={spk}]"
            else:
                speech = "[SILENT]"
            done = "[DONE]" if os.path.exists(os.path.join(SAHNE_DIR, f"{num:02d}.mp4")) else "[    ]"
            print(f"  {done} S{num:02d} | Blok {sc['block']:2s} | {sc['mode']:6s} | {sc['duration']:2d}s ({sc['frames']:3d}f) | refs={n_refs} | {speech:38s} | {', '.join(ordered)}{chain}")
        return

    COMFY_URL = resolve_comfy_url(args.url)

    targets = []
    if args.scenes:
        targets = args.scenes
    elif args.start is not None:
        end = args.end if args.end is not None else args.start
        targets = list(range(args.start, end + 1))
    else:
        parser.print_help()
        sys.exit(1)

    for num in targets:
        render_scene(
            num,
            scenes,
            manifest,
            voices_manifest,
            steps=args.steps,
            seed=args.seed,
            force=args.force,
            seed_offset=args.seed_offset,
            turbo_fusion=turbo_fusion,
            combat_lora=not args.no_combat_lora,
            combat_lora_name=args.combat_lora_name,
            combat_strength=args.combat_strength,
        )


if __name__ == "__main__":
    main()
