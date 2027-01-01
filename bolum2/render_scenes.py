"""Episode 2 scene-by-scene ComfyUI MiniMax H3 Ref2VA renderer with 22-frame multi-frame Extend chaining."""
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

COMFY_USER_AGENT = "Bolum2-ComfyUI-Renderer/1.0"
COMFY_LOCAL_WIN_URL = "http://127.0.0.1:8189"
COMFY_URL = "http://192.168.1.150:8189"
COMFY_ZEROTIER_URL = "http://10.12.196.153:8189"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REFS_DIR = os.path.join(BASE_DIR, "..", "bolum8", "refs")
VOICES_DIR = os.path.join(REFS_DIR, "voices")
SCRIPT_MD = os.path.join(BASE_DIR, "ertugrul-bolum2-comfy-16x9-8.5dk.md")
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
    "Turgut Alp": ("char", "turgut_alp", "Turgut Alp: tall muscular late-20s warrior with long dark wavy hair tied back with a long braid over his right shoulder, sharp chiseled face, short trimmed beard, shaggy fur vest over dark tunic, gripping his asymmetric double-headed battle axe"),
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
    "Leyla Hatun": ("char", "leyla_hatun", "Leyla Hatun: graceful early-20s Ayyubid noblewoman with warm dark hazel eyes, wearing a modest deep emerald-green and antique-gold embroidered silk palace caftan and matching emerald silk headscarf"),
    "İzadora": ("char", "izadora", "Isadora: striking late-20s Byzantine noblewoman spy in deep-crimson and gold-embroidered silk veil and fitted crimson-and-midnight brocade medieval gown, sharp alluring hazel eyes"),
    "Afşin Bey": ("char", "afsin_bey", "Afsin Bey: stern 40s Seljuk intelligence commander with trimmed dark beard, dark leather-and-iron lamellar armor, calm calculating warrior eyes"),
    "Kara Toygar": ("char", "kara_toygar", "Kara Toygar: ruthless 45-year-old Seljuk warlord in heavy dark studded lamellar armor, dark fur cloak, sharp bearded jaw, cruel shrewd eyes"),
    "Titus (Tüccar)": ("char", "titus_tuccar", "Titus disguised as a merchant: weathered scarred 30s man wrapped in coarse earth-brown wool merchant robes and travel scarf, watchful hidden eyes"),
    "Kayı Obası (Mekan)": ("loc", "kayi_obasi", "the snow-covered 13th-century Kayi nomadic camp with wooden palisade gates, black felt yurts, and dark-blue IYI tribal banners"),
    "Toy Çadırı (Mekan)": ("loc", "toy_cadiri", "the grand octagonal council yurt (Toy Cadiri) interior with carved cedar wood lattice walls, heavy timber pillars, crimson-navy Anatolian kilim carpets, circular stone-rimmed hearth fire pit at center, and brass oil lamps"),
    "Dağ Geçidi Kampı (Mekan)": ("loc", "dag_gecidi_kampi", "the rugged snowy 13th-century stone ruin shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses"),
    "Dağ Mağarası Sığınağı (Mekan)": ("loc", "dag_magarasi_siginagi", "the intimate dark 13th-century stone mountain cave shelter interior with crackling orange floor fire, thick brown sheepskin pelts, folded wool blankets, and snowy dusk cave mouth behind"),
    "Halep Yolu Kervan Geçidi (Mekan)": ("loc", "halep_yolu_kervan_gecidi", "the sunlit ochre and red sandstone Syrian border canyon caravan pass winding toward the distant limestone citadel of Aleppo under warm afternoon sky"),
    "Halep Sokakları ve Saray Avlusu (Mekan)": ("loc", "halep_avlusu", "the sunlit 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with silk banners and sandstone domes"),
    "Halep Hanı İçi (Mekan)": ("loc", "halep_hani_ici", "the authentic 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden stable doors and crimson woven kilims"),
    "Karlı Orman (Mekan)": ("loc", "snowy_forest", "snow-laden Anatolian pine forest slopes and misty winter mountain gorge"),
    "Halep Sarayı Odası (Mekan)": ("loc", "halep_saray_odasi", "the sunlit 13th-century Ayyubid Aleppo palace guest chamber with carved honey-colored sandstone Islamic arches, tall geometric mashrabiya wooden lattice windows, crimson-and-gold silk divan cushions, and antique hanging brass lanterns"),
    "Halep Sarayı Taht Salonu (Mekan)": ("loc", "halep_taht_salonu", "the grand 13th-century Ayyubid Aleppo palace throne hall interior with carved striped sandstone arches, polished marble floor, crimson woven carpets, ornate wooden throne dais, and golden afternoon sunbeams"),
    "Halep Saray Zindanı (Mekan)": ("loc", "halep_saray_zindani", "the grand 13th-century Ayyubid Aleppo palace dungeon corridor with striped beige-and-ochre limestone Islamic arches, heavy rusted iron barred cells along both walls, hanging iron chains, flickering orange wall oil torches, and damp reflective flagstones"),
    "Tapınak Kalesi Zindanı (Mekan)": ("loc", "tapinak_zindani", "the dark damp 13th-century Knights Templar fortress stone chamber lit by flickering orange wall torches"),
    "Halep İbn-i Arabi Dergâhı (Mekan)": ("loc", "ibni_arabi_dergahi", "the serene sunlit 13th-century Aleppo Sufi manuscript lodge and library interior with sandstone Islamic arches, cedar bookstands, leather-bound Arabic manuscripts, and kilim rugs"),
    "Kara Toygar Karargahı (Mekan)": ("loc", "kara_toygar_karargah", "the dark rugged 13th-century timber-and-stone war courtyard and encampment lit by flickering iron braziers beneath slate-grey clouds"),
}

SPEAKER_TO_INGREDIENT = {
    "Ertuğrul": "Ertuğrul Bey",
    "Emir El Aziz": "Emir El-Aziz",
    "Emir El-Aziz": "Emir El-Aziz",
    "Leyla Hatun": "Leyla Hatun",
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
    "Afşin Bey": "Afşin Bey",
    "Kara Toygar": "Kara Toygar",
    "Titus": "Titus",
}

SPEECH_DELIVERY: dict[int, tuple[str, str, str]] = {
    1: (
        "commands calmly with unyielding tribal authority in Turkish",
        "S1 shuts his jaw keeping one steady palm resting on the timber table in silence.",
        "Crackling circular hearth fire inside a quiet carved cedar council yurt.",
    ),
    2: (
        "speaks sharply with wounded pride and restless ambition in Turkish",
        "S1 closes his mouth pressing clenched knuckles softly onto the wooden table in silence.",
        "Quiet hearth fire crackle and warm council yurt acoustics.",
    ),
    4: (
        "speaks warmly with solemn proud blessing in Turkish",
        "S1 closes his lips holding steady proud eye contact beside the camp gate in silence.",
        "Crisp winter morning wind, soft snow stillness, and quiet shifting horse hooves.",
    ),
    7: (
        "orders coldly with cruel scheming intensity in Turkish",
        "S1 shuts his jaw tapping the parchment map firmly in silence.",
        "Crackling iron war-camp braziers, drifting ash smoke, and leather armor creak.",
    ),
    11: (
        "warns gravely with sharp vigilant urgency in Turkish",
        "S1 closes his mouth holding up the recovered cloth badge steadily in silence.",
        "Quiet snowy night camp stillness, crackling iron brazier, and gentle wind.",
    ),
    15: (
        "remarks smoothly with veiled probing caution in Turkish",
        "S1 closes his lips holding his warm brass cup steadily in silence.",
        "Crackling mountain pass campfire, soft evening wind, and distant horses.",
    ),
    19: (
        "calls urgently with breathless scout alarm in Turkish",
        "S1 shuts his jaw holding his recurve bow taut beside the pine boulders in silence.",
        "Brisk mountain night wind, dying embers, and hurried boot steps on snow.",
    ),
    21: (
        "speaks serenely with warm timeless spiritual compassion in Turkish",
        "S1 closes his lips pressing the clean herbal compress gently onto S2's shoulder in silence.",
        "Peaceful sunlit Sufi lodge stillness and faint incense curl ambience.",
    ),
    24: (
        "snaps coldly with sharp resentful tension in Turkish",
        "S1 closes her lips lifting her chin sharply beside the weaving looms in silence.",
        "Cold overcast winter camp wind and faint fluttering wool cloth.",
    ),
    25: (
        "answers calmly with dignified unwavering pride in Turkish",
        "S1 closes her lips holding steady eye contact with quiet poise in silence.",
        "Quiet snowy winter camp breeze and soft wool cloak rustle.",
    ),
    26: (
        "whispers smoothly with calculating political venom in Turkish",
        "S1 closes his lips watching the amber hearth flames steadily in silence.",
        "Crackling circular hearth fire and hushed cedar council yurt stillness.",
    ),
    29: (
        "declares firmly with fearless noble dignity in Turkish",
        "S1 shuts his jaw standing tall before the carved wooden throne dais in silence.",
        "Echoing sunlit marble throne hall acoustics and calm grand chamber stillness.",
    ),
    30: (
        "responds smoothly with regal measured authority in Turkish",
        "S1 closes his lips resting calmly upon his carved throne armrest in silence.",
        "Quiet grand sandstone hall ambience and faint afternoon breeze.",
    ),
    36: (
        "warns serenely with urgent spiritual clarity in Turkish",
        "S1 closes his lips leaving the inverted bronze cup over the snuffed candle in silence.",
        "Soft hiss of snuffed candle smoke, quiet palace room tone, and faint night breeze.",
    ),
    38: (
        "commands coldly with ruthless quiet menace in Turkish",
        "S1 shuts his mouth folding pale hands calmly inside crimson sleeves in silence.",
        "Damp echoing vaulted stone dungeon stillness and crackling wall torches.",
    ),
    39: (
        "murmurs softly with wistful longing in Turkish",
        "S1 closes her lips looking quietly down the empty snowy road in silence.",
        "Gentle cold sunrise breeze and quiet snow-covered camp stillness.",
    ),
    40: (
        "declares firmly with fierce loyal brotherhood in Turkish",
        "S1 shuts his jaw gripping his double-headed battle axe steadily in silence.",
        "Sunlit sandstone courtyard breeze, shifting horse hooves, and leather saddle creak.",
    ),
}

SILENT_SOUNDSCAPE_OVERRIDE: dict[int, str] = {
    0: "Only crisp winter morning wind, faint fluttering tribal banners, and quiet wooden camp stillness. Strictly non-verbal foley throughout.",
    3: "Only soft crunching snow, gentle horse tack creak, and quiet winter camp breeze. Strictly non-verbal foley throughout.",
    5: "Only steady trotting bay horse hooves on rocky canyon trail, light leather creak, and warm breeze. Strictly non-verbal foley throughout.",
    6: "Only ominous dusk wind, crackling iron wall braziers, and faint banner snap. Strictly non-verbal foley throughout.",
    8: "Only sharp steel saber clash in sparks, heavy shoulder shove thud, crunching snow boots, and crackling braziers. Strictly non-verbal foley throughout.",
    9: "Only ringing blade parry sparks, stumbling footsteps against wooden palisade, and heavy panting. Strictly non-verbal foley throughout.",
    10: "Only swift steel deflection clang, rushing footsteps into snowy pine mist, and crisp night wind. Strictly non-verbal foley throughout.",
    12: "Only soft wool fabric rustle, quiet yurt interior tone, and gentle hearth fire crackle. Strictly non-verbal foley throughout.",
    13: "Only crackling twilight campfire, soft mountain wind, and distant shifting horses. Strictly non-verbal foley throughout.",
    14: "Only gentle campfire crackle, soft cup clink, and faint whetstone scrape. Strictly non-verbal foley throughout.",
    16: "Only twin curved saber cross-block clang, bursting golden sparks, heavy shoulder shove into snow, and crackling fire. Strictly non-verbal foley throughout.",
    17: "Only ringing sword deflection sparks, stumbling boot steps across snowy boulders, and swirling woodsmoke. Strictly non-verbal foley throughout.",
    18: "Only sharp whistling arrow flight and heavy impact thud, staggered kneel in snow, hurried leather armor rush, and crackling embers. Strictly non-verbal foley throughout.",
    20: "Only peaceful golden morning breeze, soft incense stillness, and tranquil stone lodge ambience. Strictly non-verbal foley throughout.",
    22: "Only quiet deep exhale, soft linen rustle, and serene sunlit Sufi hall stillness. Strictly non-verbal foley throughout.",
    23: "Only crisp winter camp wind snapping banners and distant creaking wooden carts. Strictly non-verbal foley throughout.",
    27: "Only gentle sunlit sandstone courtyard breeze and distant quiet medieval city ambience. Strictly non-verbal foley throughout.",
    28: "Only steady echoing boots striding across marble tiles and calm grand stone hall acoustics. Strictly non-verbal foley throughout.",
    31: "Only quiet echoing marble colonnade acoustics and faint rustling velvet cloak. Strictly non-verbal foley throughout.",
    32: "Only swaying brass caravanserai lamps, soft bowstring adjust, and quiet predawn breeze. Strictly non-verbal foley throughout.",
    33: "Only quiet moonlit palace chamber stillness and gentle night breeze past wooden lattice. Strictly non-verbal foley throughout.",
    34: "Only quiet stealthy boots on stone, soft brass candle placement clink, and faint wisps of smoke. Strictly non-verbal foley throughout.",
    35: "Only soft leather belt buckle unfasten, abrupt halted breath, and quiet flickering candle wick. Strictly non-verbal foley throughout.",
    37: "Only fading smoke hiss, taut quiet breath, and distant moonlit courtyard stillness. Strictly non-verbal foley throughout.",
    41: "Only crisp leather reins tighten, shifting bay horse hooves on warm flagstones, and morning cloak snap. Strictly non-verbal foley throughout.",
}

WEAPON_COMBAT_LORA_DEFAULT = "Bunny_weapon_combatV1.safetensors"
# Bunny disabled by user decision after S01/S02 A/B test; Singularity V3 + Cinematic@0.70 yields cleaner grounded combat.
COMBAT_LORA_SCENES: dict[int, tuple[float, str]] = {
    8: (0.30, "BUNNY"),
}

# Single-location establishing scenes whose reference PNG (or per-scene override) matches lighting and composition.
ANCHOR_LOCATION_FRAME0_SCENES: set[int] = {20, 23, 27, 33}
ANCHOR_LOCATION_OVERRIDE_PATHS: dict[int, str] = {
    33: os.path.join(BASE_DIR, "refs", "loc_halep_saray_odasi_night.png"),
}

SCENE_VOICE_OVERRIDE: dict[int, tuple[str, str]] = {
    1: ("suleyman_sah_commanding", "voice_suleyman_sah_commanding.wav"),
    2: ("gundogdu_bitter", "voice_gundogdu_bitter.wav"),
    4: ("suleyman_sah_warm", "voice_suleyman_sah_warm.wav"),
    7: ("kara_toygar_angry", "voice_kara_toygar_angry.wav"),
    11: ("afsin_bey_resolute", "voice_afsin_bey_resolute.wav"),
    15: ("titus_vengeful", "voice_titus_vengeful.wav"),
    19: ("dogan_fierce", "voice_dogan_fierce.wav"),
    21: ("ibni_arabi_serene", "voice_ibni_arabi_serene.wav"),
    24: ("selcan_urgent", "voice_selcan_urgent.wav"),
    25: ("halime_tender", "voice_halime_tender.wav"),
    26: ("kurdoglu_scheming", "voice_kurdoglu_scheming.wav"),
    29: ("ertugrul_fierce", "voice_ertugrul_fierce.wav"),
    30: ("emir_commanding", "voice_emir_commanding.wav"),
    36: ("ibni_arabi_serene", "voice_ibni_arabi_serene.wav"),
    38: ("ustad_petruccio_sinister", "voice_ustad_petruccio_sinister.wav"),
    39: ("halime_sorrowful", "voice_halime_sorrowful.wav"),
    40: ("turgut_alp_fierce", "voice_turgut_alp_fierce.wav"),
}


FULLY_COPY_AUDIO_SCENES: dict[int, tuple[str, str]] = {
    1: ("s01_suleyman_sah_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s01_suleyman_sah_line_clean.wav")),
    2: ("s02_gundogdu_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s02_gundogdu_line_clean.wav")),
    4: ("s04_suleyman_sah_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s04_suleyman_sah_line_clean.wav")),
    7: ("s07_kara_toygar_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s07_kara_toygar_line_clean.wav")),
    11: ("s11_afsin_bey_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s11_afsin_bey_line_clean.wav")),
    15: ("s15_titus_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s15_titus_line_clean.wav")),
    19: ("s19_dogan_alp_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s19_dogan_alp_line_clean.wav")),
    21: ("s21_ibni_arabi_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s21_ibni_arabi_line_clean.wav")),
    24: ("s24_selcan_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s24_selcan_line_clean.wav")),
    25: ("s25_halime_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s25_halime_line_clean.wav")),
    26: ("s26_kurdoglu_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s26_kurdoglu_line_clean.wav")),
    29: ("s29_ertugrul_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s29_ertugrul_line_clean.wav")),
    30: ("s30_emir_el_aziz_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s30_emir_el_aziz_line_clean.wav")),
    36: ("s36_ibni_arabi_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s36_ibni_arabi_line_clean.wav")),
    38: ("s38_ustad_petruccio_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s38_ustad_petruccio_line_clean.wav")),
    39: ("s39_halime_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s39_halime_line_clean.wav")),
    40: ("s40_turgut_alp_line_clean", os.path.join(BASE_DIR, "refs", "voices", "s40_turgut_alp_line_clean.wav")),
}


def resolve_scene_voice(scene_num: int, speaker: str, voices_manifest: dict) -> tuple[str, str] | None:
    """Return (voice_key, local_wav_path) for a dialogue scene, respecting FULLY_COPY and SCENE_VOICE_OVERRIDE."""
    regenerated_dir = os.path.join(BASE_DIR, "refs", "voices", "regenerated")
    if os.path.isdir(regenerated_dir):
        prefix = f"s{scene_num:02d}_"
        matches = sorted(
            name for name in os.listdir(regenerated_dir)
            if name.startswith(prefix) and name.endswith("_line_clean.wav")
        )
        if len(matches) > 1:
            raise ValueError(f"Scene {scene_num}: multiple regenerated dialogue WAVs")
        if matches:
            name = matches[0]
            return f"regenerated_{os.path.splitext(name)[0]}", os.path.join(regenerated_dir, name)
    copy_override = FULLY_COPY_AUDIO_SCENES.get(scene_num)
    if copy_override:
        return copy_override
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


def _map_subject_tokens(text: str) -> str:
    """Map script shorthand S1/S2/S3 (characters) to Ref2VA <Subject 2>/<Subject 3>/<Subject 4>."""
    return re.sub(r"\bS([1-9])\b", lambda m: f"<Subject {int(m.group(1)) + 1}>", text)


def _sanitize_dialogue_line(line: str) -> str:
    cleaned = line.replace(";", ".").strip()
    if cleaned and cleaned[-1] not in ".?!":
        cleaned += "."
    return cleaned


def build_minimax_prompt(
    sc: dict,
    ordered_ingredients: list[str],
    has_audio: bool,
    is_extend: bool,
    combat_trigger: str | None = None,
    audio_copy: bool = False,
    anchor_loc_frame0: bool = False,
) -> str:
    """Build official MiniMax-H3 6-section Ref2VA prompt per minimax-h3-prompting skill."""
    def_lines: list[str] = []
    retention_lines: list[str] = []
    pic_idx = 1
    char_idx = 1
    char_subjects: list[tuple[int, int]] = []  # (subject_num, first_pic_num)

    for ing in ordered_ingredients:
        kind, _key, desc = INGREDIENT_MAP[ing]
        if kind == "loc":
            def_lines.append(
                f"<Subject 1> is the 16:9 historical filming environment from <Picture {pic_idx}> ({desc})."
            )
            retention_lines.append(
                f"<Subject 1> (appears in [Shot 1]): fully_preserved - the 16:9 historical environment architecture, lighting atmosphere, and set textures from <Picture {pic_idx}> are retained."
            )
            pic_idx += 1
        else:
            subj_idx = char_idx + 1
            char_subjects.append((subj_idx, pic_idx))
            def_lines.append(
                f"<Subject {subj_idx}> is {desc}, whose face comes from <Picture {pic_idx}> and whose costume comes from <Picture {pic_idx + 1}>."
            )
            retention_lines.append(
                f"<Subject {subj_idx}> (appears in [Shot 1]): fully_preserved - face identity from <Picture {pic_idx}> and period costume from <Picture {pic_idx + 1}> are retained."
            )
            pic_idx += 2
            char_idx += 1

    if anchor_loc_frame0 and not is_extend:
        def_lines.append(
            "<Picture 1> is the first frame of [Shot 1], anchoring the opening architectural composition of <Subject 1> at 0.00 seconds."
        )
        retention_lines.append(
            "<Picture 1>: fully_preserved - anchors the exact opening composition, architecture, lighting, and stillness of [Shot 1] at 0.00 seconds."
        )

    if has_audio:
        if audio_copy:
            def_lines.append(
                "<Audio 1> is the exact spoken Turkish dialogue audio track for <Subject 2> (S1), to be copied verbatim with lip synchronization."
            )
            retention_lines.append(
                "<Audio 1>: fully_copy - the exact spoken Turkish dialogue signal is copied verbatim for <Subject 2> with matched timing and lip synchronization."
            )
        else:
            def_lines.append(
                "<Audio 1> is the voice-timbre reference for <Subject 2> (S1), containing a spoken Turkish vocal layer."
            )
            retention_lines.append(
                "<Audio 1>: reference - its vocal timbre guides the Turkish dialogue delivery of <Subject 2> without copying source words."
            )

    roles: list[str] = []
    if is_extend or anchor_loc_frame0:
        roles.append("keyframe completion")
    roles.append("reference generation")
    if has_audio:
        roles.append("audio reuse" if audio_copy else "audio reference")
    task_prefix = "[" + " + ".join(roles) + "]"

    char_tags = [f"<Subject {s_idx}>" for s_idx, _ in char_subjects]
    if len(char_tags) == 0:
        subj_phrase = "an atmospheric establishing view of <Subject 1>"
    elif len(char_tags) == 1:
        subj_phrase = f"{char_tags[0]} inside <Subject 1>"
    elif len(char_tags) == 2:
        subj_phrase = f"{char_tags[0]} and {char_tags[1]} inside <Subject 1>"
    else:
        subj_phrase = f"{', '.join(char_tags[:-1])}, and {char_tags[-1]} inside <Subject 1>"

    dlg = sc.get("dialogue")
    if is_extend:
        summary_action = f"The target video continues seamlessly from the anchored opening frame showing {subj_phrase}"
    elif anchor_loc_frame0:
        summary_action = f"The target video begins from the anchored opening frame <Picture 1> showing {subj_phrase}"
    else:
        summary_action = f"The target video shows {subj_phrase}"

    if dlg and has_audio:
        if audio_copy:
            summary_sentence = (
                f"{summary_action}, where <Subject 2> speaks a Turkish line lip-synced verbatim to <Audio 1>."
            )
        else:
            summary_sentence = (
                f"{summary_action}, where <Subject 2> delivers a spoken Turkish line guided by the vocal timbre of <Audio 1>."
            )
    elif dlg:
        summary_sentence = f"{summary_action}, where <Subject 2> delivers a spoken Turkish line."
    elif combat_trigger:
        summary_sentence = f"{summary_action} in a fast-paced medieval combat sequence focused on steel sparks and impact."
    else:
        summary_sentence = f"{summary_action} in a silent dramatic moment driven solely by physical action and natural ambience."

    style_core = (
        "Live-action, photorealistic 35mm historical cinema film in 16:9 widescreen, rendered with natural period lighting, "
        "deep atmospheric shadows, true-to-life color balance, and crisp skin, steel, and fabric textures."
    )
    style_lead = f"{combat_trigger}, {style_core}" if combat_trigger else style_core

    body = _map_subject_tokens(sc["prompt"].strip())
    if is_extend:
        shot_line = (
            "[Shot 1] The shot continues seamlessly from the anchored opening frame at 0.00 seconds "
            f"in one continuous shot within <Subject 1>. {body}"
        )
    elif anchor_loc_frame0:
        shot_line = f"[Shot 1] The shot begins from <Picture 1> at 0.00 seconds within <Subject 1>. {body}"
    else:
        body_lc = body[0].lower() + body[1:] if body and body[0].isupper() else body
        shot_line = f"[Shot 1] Set within <Subject 1>, {body_lc}"

    if dlg:
        _speaker, raw_line = dlg
        line = _sanitize_dialogue_line(raw_line)
        observers = [f"<Subject {s_idx}>" for s_idx, _ in char_subjects if s_idx > 2]
        if len(observers) == 1:
            obs_clause = f" {observers[0]} remains a calm, composed, quiet observer throughout the shot."
        elif len(observers) > 1:
            obs_clause = f" {' and '.join(observers)} remain calm, composed, quiet observers throughout the shot."
        else:
            obs_clause = ""

        delivery = SPEECH_DELIVERY.get(sc["num"])
        if delivery:
            verb, raw_after, soundscape = delivery
            after_speech = _map_subject_tokens(raw_after)
        else:
            verb = "says clearly in Turkish"
            after_speech = "<Subject 2> finishes speaking calmly."
            soundscape = "Clean quiet historical environment tone matching the scene and crisp natural footsteps or fabric movement."

        if has_audio:
            if audio_copy:
                speech_clause = (
                    f" <Subject 2> (S1) {verb} synchronized verbatim with <Audio 1>: "
                    f"<d>[Turkish] {line}</d> {after_speech}{obs_clause}"
                )
            else:
                speech_clause = (
                    f" <Subject 2> (S1) {verb} using the voice timbre referenced from <Audio 1>: "
                    f"<d>[Turkish] {line}</d> {after_speech}{obs_clause}"
                )
        else:
            speech_clause = f" <Subject 2> (S1) {verb}: <d>[Turkish] {line}</d> {after_speech}{obs_clause}"

        shot_line = (
            f"{shot_line}{speech_clause} "
            "Finish the entire spoken line at least one full second before the end of the clip. "
            "During the final 1.0 second, all characters keep their mouths closed. "
            "No speech, vocalization, breath noise, music or sound effects during that second. "
            "The final 1.0 second is silent."
        )
    else:
        soundscape = SILENT_SOUNDSCAPE_OVERRIDE.get(
            sc["num"],
            "Authentic natural ambient sound effects and physical foley matching the scene.",
        )

    return (
        "subject_definitions:\n"
        + "\n".join(def_lines)
        + "\n\nsummary:\n"
        + f"{task_prefix} {summary_sentence}"
        + "\n\nretention_analysis:\n"
        + "\n".join(retention_lines)
        + "\n\ndetailed_description:\n"
        + f"{style_lead}\n{shot_line}"
        + "\n\noverall_soundscape:\n"
            + (soundscape + " Fade all sound to silence before the final 1.0 second; keep that entire second silent." if dlg else soundscape)
        + "\n\nnon_diegetic_music:\n"
        + "N/A"
    )


def validate_minimax_prompt(scene_num: int, prompt_text: str, has_dialogue: bool) -> list[str]:
    """Validate prompt text against the minimax-h3-prompting Ref2VA pre-flight checklist."""
    errors: list[str] = []
    headers = [
        "subject_definitions:",
        "summary:",
        "retention_analysis:",
        "detailed_description:",
        "overall_soundscape:",
        "non_diegetic_music:",
    ]
    positions: list[int] = []
    for h in headers:
        pos = prompt_text.find(h)
        if pos == -1:
            errors.append(f"S{scene_num:02d}: missing section '{h}'")
        else:
            positions.append(pos)
    if len(positions) == len(headers) and positions != sorted(positions):
        errors.append(f"S{scene_num:02d}: sections are out of order")

    music_part = prompt_text.split("non_diegetic_music:")[-1].strip() if "non_diegetic_music:" in prompt_text else ""
    if music_part != "N/A":
        errors.append(f"S{scene_num:02d}: non_diegetic_music must be literally 'N/A', got {music_part!r}")

    if "retention_analysis:" in prompt_text and "detailed_description:" in prompt_text:
        ret_block = prompt_text.split("retention_analysis:", 1)[1].split("detailed_description:", 1)[0]
        if re.search(r"\(S\d+\)", ret_block):
            errors.append(f"S{scene_num:02d}: retention_analysis must not contain (Sx) speaker IDs")

    # Reject stray unmapped S1..S9 shorthand outside parenthetical speaker IDs like (S1).
    leftover = re.findall(r"(?<!\()\bS[1-9]\b(?!\))", prompt_text)
    if leftover:
        errors.append(f"S{scene_num:02d}: unmapped shorthand subject tokens found: {leftover}")

    if re.search(r"\[Shot 1\]\s+At\s+\d", prompt_text):
        errors.append(f"S{scene_num:02d}: [Shot 1] must not carry a timestamp")

    if has_dialogue:
        if "<Subject 2> (S1)" not in prompt_text:
            errors.append(f"S{scene_num:02d}: dialogue scene missing '<Subject 2> (S1)'")
        dm = re.search(r"<d>\[Turkish\] (.*?)</d>", prompt_text)
        if not dm:
            errors.append(f"S{scene_num:02d}: dialogue scene missing '<d>[Turkish] ...</d>'")
        else:
            inner = dm.group(1)
            if ";" in inner:
                errors.append(f"S{scene_num:02d}: dialogue contains semicolon ';'")
            if inner != inner.strip():
                errors.append(f"S{scene_num:02d}: dialogue has leading/trailing whitespace inside <d>")
            if not inner or inner[-1] not in ".?!":
                errors.append(f"S{scene_num:02d}: dialogue must end with '.', '?', or '!'")
    else:
        if re.search(r"\(S\d+\)", prompt_text):
            errors.append(f"S{scene_num:02d}: silent scene must not contain any (Sx) speaker IDs")

    return errors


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
    headers = {"User-Agent": COMFY_USER_AGENT}
    if data is not None:
        headers["Content-Type"] = "application/json"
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
            headers={"Content-Type": f"multipart/form-data; boundary={boundary}", "User-Agent": COMFY_USER_AGENT},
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


def extract_last_clip(
    video_path: str,
    out_mp4: str,
    frames: int = 22,
    width: int = 864,
    height: int = 480,
) -> str:
    """Extract the exact last `frames` (17k+5 valid MiniMaxH3AddGuide clip length) at 24fps with matching audio."""
    ff = find_ffmpeg()
    fp = find_ffprobe()
    if not ff:
        raise RuntimeError("ffmpeg is required for multi-frame Extend clip extraction.")
    duration_s = None
    if fp:
        pr = subprocess.run(
            [fp, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", video_path],
            capture_output=True, text=True,
        )
        try:
            duration_s = float(pr.stdout.strip())
        except Exception:
            pass
    clip_sec = frames / 24.0
    start_args = (
        ["-ss", f"{max(0.0, duration_s - clip_sec):.4f}"]
        if duration_s and duration_s > clip_sec
        else ["-sseof", f"-{clip_sec + 0.04:.4f}"]
    )
    cmd = [
        ff, "-y", "-v", "error",
        *start_args,
        "-i", video_path,
        "-vf", f"fps=24,scale={width}:{height}:flags=lanczos",
        "-frames:v", str(frames),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
        "-c:a", "aac", "-ar", "32000", "-ac", "2", "-b:a", "192k",
        "-shortest",
        out_mp4,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0 or not os.path.isfile(out_mp4) or os.path.getsize(out_mp4) == 0:
        raise RuntimeError(f"extract_last_clip failed for {video_path}: {proc.stderr.strip()}")
    print(f"Extracted last {frames}-frame guide clip (ffmpeg) -> {out_mp4}", flush=True)
    return out_mp4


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
    client_id = f"b7_{uuid.uuid4().hex[:8]}"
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
            request = urllib.request.Request(f"{COMFY_URL}/view?{params}", headers={"User-Agent": COMFY_USER_AGENT})
            with urllib.request.urlopen(request, timeout=240) as resp, open(local_path, "wb") as f:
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
    extra_lora: str | None = "Cinematic.safetensors",
    extra_lora_strength: float = 0.70,
    unet_name: str = "Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors",
    clip_name: str = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
    video_vae_name: str = "minimax_h3_video_vae_int8_convrot.safetensors",
    width: int = 1024,
    height: int = 576,
    no_realesrgan: bool = True,
    save_latent: bool = False,
    refine_steps: int = 4,
    refine_denoise: float = 0.4,
    refine_width: int = 1280,
    refine_height: int = 704,
    out_suffix: str = "",
) -> str:
    sc = scenes[scene_num]
    suffix = out_suffix if out_suffix else ("_latent_upscale" if latent_upscale else "")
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
            r_port = upload_image(p_port, f"b2_ref_{key}_portrait.png")
            r_body = upload_image(p_body, f"b2_ref_{key}_body.png")
            ref_uploads.append((r_port, f"{key}_portrait"))
            ref_uploads.append((r_body, f"{key}_body"))
        else:
            override_loc = ANCHOR_LOCATION_OVERRIDE_PATHS.get(scene_num)
            if override_loc and os.path.isfile(override_loc):
                lpath = override_loc
                r_loc = upload_image(lpath, f"b2_ref_loc_s{scene_num:02d}_{os.path.basename(override_loc)}")
            else:
                lpath = resolve_local_path(manifest["locations"][key], REFS_DIR)
                r_loc = upload_image(lpath, f"b2_ref_loc_{key}.png")
            ref_uploads.append((r_loc, f"loc_{key}"))

    guide_remote = None
    guide_is_video = False
    if sc["mode"] == "Extend":
        prev_num = scene_num - 1
        candidates = (
            [os.path.join(SAHNE_DIR, f"{prev_num:02d}{suffix}.mp4"), os.path.join(SAHNE_DIR, f"{prev_num:02d}.mp4")]
            if suffix
            else [os.path.join(SAHNE_DIR, f"{prev_num:02d}.mp4")]
        )
        prev_mp4 = next((p for p in candidates if os.path.exists(p)), None)
        if prev_mp4 is None:
            raise FileNotFoundError(f"Scene {scene_num:02d} is Extend, but previous scene video is missing: {candidates[0]}")
        guide_clip = os.path.join(LAST_FRAME_DIR, f"scene_{prev_num:02d}{suffix}_tail22f.mp4")
        extract_last_clip(prev_mp4, guide_clip, frames=22, width=width, height=height)
        guide_remote = upload_image(guide_clip, f"b2_s{scene_num:02d}_guide22f_from_s{prev_num:02d}.mp4")
        guide_is_video = True
        print(f"Extend 22-frame video guide locked: {prev_mp4} -> {guide_clip} -> {guide_remote}", flush=True)

    anchor_loc_frame0 = (scene_num in ANCHOR_LOCATION_FRAME0_SCENES) and (sc["mode"] != "Extend")
    if anchor_loc_frame0:
        if not ref_uploads:
            raise RuntimeError(f"Scene {scene_num:02d}: ANCHOR_LOCATION_FRAME0_SCENES requires a location reference image.")
        guide_remote = ref_uploads[0][0]
        guide_is_video = False
        print(f"Location frame-0 guide locked: {guide_remote}", flush=True)

    dlg = sc.get("dialogue")
    audio_remote = None
    if dlg:
        speaker, _line = dlg
        resolved_voice = resolve_scene_voice(scene_num, speaker, voices_manifest)
        if resolved_voice:
            vkey, wav_local = resolved_voice
            audio_remote = upload_image(wav_local, f"b2_voice_{vkey}.wav")

    combat_cfg = COMBAT_LORA_SCENES.get(scene_num) if combat_lora else None
    use_combat_strength = (
        combat_strength if (combat_cfg and combat_strength is not None) else (combat_cfg[0] if combat_cfg else None)
    )
    combat_trigger = combat_cfg[1] if combat_cfg else None

    full_prompt = build_minimax_prompt(
        sc,
        scene_ingredients,
        has_audio=bool(audio_remote),
        is_extend=(sc["mode"] == "Extend"),
        combat_trigger=combat_trigger,
        audio_copy=bool(audio_remote) and (
            scene_num in FULLY_COPY_AUDIO_SCENES or vkey.startswith("regenerated_")
        ),
        anchor_loc_frame0=anchor_loc_frame0,
    )

    use_seed = seed if seed is not None else (202600 + scene_num * 17 + seed_offset)

    lora_name = (
        "minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors"
        if turbo_fusion
        else "minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors"
    )
    workflow: dict[str, dict] = {
        "10": {"class_type": "UNETLoader", "inputs": {"unet_name": unet_name, "weight_dtype": "default"}},
        "11": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": lora_name, "strength_model": 1.0}},
        "12": {"class_type": "CLIPLoader", "inputs": {"clip_name": clip_name, "type": "minimax", "device": "default"}},
        "13": {"class_type": "VAELoader", "inputs": {"vae_name": video_vae_name}},
        "14": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_audio_vae_fp32.safetensors"}},
    }
    model_source = ["11", 0]
    if combat_cfg and use_combat_strength is not None:
        workflow["16"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": model_source, "lora_name": combat_lora_name, "strength_model": use_combat_strength},
        }
        model_source = ["16", 0]
    if extra_lora:
        workflow["17"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": model_source, "lora_name": extra_lora, "strength_model": extra_lora_strength},
        }
        model_source = ["17", 0]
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
        "width": width,
        "height": height,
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
        if guide_is_video:
            workflow["34"] = {"class_type": "LoadVideo", "inputs": {"file": guide_remote}}
            workflow["36"] = {"class_type": "GetVideoComponents", "inputs": {"video": ["34", 0]}}
            workflow["35"] = {
                "class_type": "MiniMaxH3AddGuide",
                "inputs": {
                    "positive": ["30", 0],
                    "latent": ["30", 1],
                    "frame_idx": 0,
                    "vae": ["13", 0],
                    "audio_vae": ["14", 0],
                    "image": ["36", 0],
                    "audio": ["36", 1],
                },
            }
        else:
            workflow["34"] = {"class_type": "LoadImage", "inputs": {"image": guide_remote}}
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
    })

    if save_latent:
        workflow["62"] = {
            "class_type": "SaveLatent",
            "inputs": {"samples": ["44", 0], "filename_prefix": f"latents/b7_s{scene_num:02d}{suffix}"},
        }

    if latent_upscale:
        # Second-stage 3D latent upscale matching bolum5's tested MiniMax H3 refiner graph.
        workflow.update({
            "70": {"class_type": "LatentUpscaleModelLoader", "inputs": {"model_name": "minimax_h3_latent_upscaler_3d_conv_v1_fp16.safetensors"}},
            "71": {"class_type": "MiniMaxH3LatentUpscaleWithModel", "inputs": {"model": ["70", 0], "samples": ["44", 0], "width": refine_width, "height": refine_height}},
            "72": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": "h3_upscale_refiner_int8.safetensors", "strength_model": 1.0}},
            "73": {"class_type": "BasicScheduler", "inputs": {"model": ["72", 0], "scheduler": "simple", "steps": refine_steps, "denoise": refine_denoise}},
            "74": {"class_type": "BasicGuider", "inputs": {"model": ["72", 0], "conditioning": ["30", 0]}},
            "75": {"class_type": "RandomNoise", "inputs": {"noise_seed": use_seed + 1}},
            "76": {
                "class_type": "SamplerCustomAdvanced",
                "inputs": {
                    "noise": ["75", 0],
                    "guider": ["74", 0],
                    "sampler": ["41", 0],
                    "sigmas": ["73", 0],
                    "latent_image": ["71", 0],
                },
            },
            "50": {"class_type": "VAEDecode", "inputs": {"samples": ["76", 0], "vae": ["13", 0]}},
            "51": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["76", 0], "vae": ["14", 0]}},
            "60": {"class_type": "CreateVideo", "inputs": {"images": ["50", 0], "audio": ["51", 0], "fps": 24.0}},
            "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b7_s{scene_num:02d}{suffix}", "format": "auto", "codec": "auto"}},
        })
    else:
        workflow.update({
            "50": {"class_type": "VAEDecode", "inputs": {"samples": ["44", 0], "vae": ["13", 0]}},
            "51": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["44", 0], "vae": ["14", 0]}},
            "60": {"class_type": "CreateVideo", "inputs": {"images": ["50", 0] if no_realesrgan else ["57", 0], "audio": ["51", 0], "fps": 24.0}},
            "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b7_s{scene_num:02d}{suffix}", "format": "auto", "codec": "auto"}},
        })
        if not no_realesrgan:
            workflow.update({
                "55": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x2.pth"}},
                "56": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["55", 0], "image": ["50", 0]}},
                "57": {"class_type": "ImageScale", "inputs": {"image": ["56", 0], "upscale_method": "lanczos", "width": 1280, "height": 720, "crop": "disabled"}},
            })

    print(
        f"Res={width}x{height}({'latent->' + f'{refine_width}x{refine_height}' if latent_upscale else ('native' if no_realesrgan else 'realesrgan->1280x720')}), "
        f"CLIP={clip_name}, VideoVAE={video_vae_name}, SaveLatent={save_latent}, "
        f"Refs={len(ref_uploads)}, Guide={'Extend22f' if guide_is_video else ('LocF0' if guide_remote else 'None')}, Steps={steps}, Seed={use_seed}, "
        f"TurboFusion={turbo_fusion}, CombatLoRA={f'{combat_lora_name}@{use_combat_strength}({combat_trigger})' if combat_cfg else 'Off'}, "
        f"ExtraLoRA={f'{extra_lora}@{extra_lora_strength}' if extra_lora else 'Off'}",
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
    parser.add_argument("--unet", default="Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors", help="Override diffusion UNet filename")
    parser.add_argument("--clip", default="qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", help="Override CLIP text encoder filename")
    parser.add_argument("--video-vae", dest="video_vae", default="minimax_h3_video_vae_int8_convrot.safetensors", help="Override Video VAE filename")
    parser.add_argument("--width", type=int, default=1024, help="Base generation width")
    parser.add_argument("--height", type=int, default=576, help="Base generation height")
    parser.add_argument("--no-realesrgan", action="store_true", default=True, help="Skip RealESRGAN pixel-space upscale (default: native 1024x576 + FFmpeg lanczos+cas)")
    parser.add_argument("--save-latent", action="store_true", help="Save Stage-1 packed AV latent via SaveLatent for later refine")
    parser.add_argument("--latent-upscale", action="store_true", help="Use MiniMaxH3LatentUpscaleWithModel + h3_upscale_refiner_int8 instead of RealESRGAN")
    parser.add_argument("--refine-steps", type=int, default=4, help="Steps for second-stage latent refine")
    parser.add_argument("--refine-denoise", type=float, default=0.4, help="Denoise for second-stage latent refine")
    parser.add_argument("--refine-width", type=int, default=1280, help="Target width for latent upscale")
    parser.add_argument("--refine-height", type=int, default=704, help="Target height for latent upscale (multiple of 32)")
    parser.add_argument("--out-suffix", default="", help="Optional output filename suffix for A/B tests")
    parser.add_argument("--extra-lora", default="Cinematic.safetensors", help="Optional extra LoRA filename (default: Cinematic.safetensors)")
    parser.add_argument("--extra-lora-strength", type=float, default=0.70, help="Strength for --extra-lora")
    parser.add_argument("--no-cinematic-lora", action="store_true", help="Disable default Cinematic.safetensors extra LoRA")
    parser.add_argument("--check", type=int, help="Extract check frames for an already rendered scene")
    parser.add_argument("--dump-prompt", type=int, help="Print full MiniMax 6-section Ref2VA prompt for a scene and exit")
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
                anchor_loc_frame0=(args.dump_prompt in ANCHOR_LOCATION_FRAME0_SCENES and sc["mode"] != "Extend"),
            )
        )
        return

    if args.check is not None:
        extract_check_frames(args.check)
        return

    if args.dry_run:
        print(f"Parsed {len(scenes)} scenes cleanly:")
        all_errors: list[str] = []
        for num in sorted(scenes):
            sc = scenes[num]
            ordered = order_ingredients_for_scene(sc, num)
            n_refs = sum(2 if INGREDIENT_MAP[i][0] == "char" else 1 for i in ordered)
            chain = " <- bolum5 S41 last_frame" if (sc["mode"] == "Extend" and num == 0) else (f" <- S{num - 1:02d} last_frame" if sc["mode"] == "Extend" else "")
            has_audio = False
            if sc["dialogue"]:
                spk = sc["dialogue"][0]
                resolved_voice = resolve_scene_voice(num, spk, voices_manifest)
                if resolved_voice:
                    vkey, wav_local = resolved_voice
                    if not os.path.isfile(wav_local):
                        raise FileNotFoundError(f"Scene {num}: missing voice WAV {wav_local}")
                    has_audio = True
                    speech = f"[S1={spk} + <Audio 1: {vkey}>]"
                else:
                    speech = f"[S1={spk}]"
            else:
                speech = "[SILENT]"
            combat_cfg = COMBAT_LORA_SCENES.get(num) if not args.no_combat_lora else None
            is_anchor_loc = (num in ANCHOR_LOCATION_FRAME0_SCENES) and (sc["mode"] != "Extend")
            built = build_minimax_prompt(
                sc,
                ordered,
                has_audio=has_audio,
                is_extend=(sc["mode"] == "Extend"),
                combat_trigger=(combat_cfg[1] if combat_cfg else None),
                anchor_loc_frame0=is_anchor_loc,
            )
            all_errors.extend(validate_minimax_prompt(num, built, has_dialogue=bool(sc["dialogue"])))
            done = "[DONE]" if os.path.exists(os.path.join(SAHNE_DIR, f"{num:02d}.mp4")) else "[    ]"
            loc_tag = " [LocF0]" if is_anchor_loc else ""
            print(f"  {done} S{num:02d} | Blok {sc['block']:2s} | {sc['mode']:6s} | {sc['duration']:2d}s ({sc['frames']:3d}f) | refs={n_refs} | {speech:38s} | {', '.join(ordered)}{chain}{loc_tag}")
        if all_errors:
            print(f"\nVALIDATION FAILED ({len(all_errors)} errors):")
            for err in all_errors:
                print(f"  - {err}")
            sys.exit(1)
        print(f"\nVALIDATION PASSED: {len(scenes)}/{len(scenes)} prompts comply with minimax-h3-prompting Ref2VA spec.")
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
            latent_upscale=args.latent_upscale,
            combat_lora=not args.no_combat_lora,
            combat_lora_name=args.combat_lora_name,
            combat_strength=args.combat_strength,
            extra_lora=(None if args.no_cinematic_lora else args.extra_lora),
            extra_lora_strength=args.extra_lora_strength,
            unet_name=args.unet,
            clip_name=args.clip,
            video_vae_name=args.video_vae,
            width=args.width,
            height=args.height,
            no_realesrgan=args.no_realesrgan,
            save_latent=args.save_latent,
            refine_steps=args.refine_steps,
            refine_denoise=args.refine_denoise,
            refine_width=args.refine_width,
            refine_height=args.refine_height,
            out_suffix=args.out_suffix,
        )


if __name__ == "__main__":
    main()
