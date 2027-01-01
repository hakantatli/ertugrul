"""Episode 5 scene-by-scene ComfyUI MiniMax H3 Ref2VA renderer with automatic Extend last-frame chaining."""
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
SCRIPT_MD = os.path.join(BASE_DIR, "ertugrul-bolum5-comfy-16x9-8.5dk.md")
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
    "Claudius": ("char", "claudius", "Claudius (Omer): gaunt weary 48-year-old dungeon prisoner with untrimmed grey-streaked dark beard, shoulder-length unkempt dark hair, faded coarse linen prisoner tunic and rope belt"),
    "Elenora": ("char", "elenora", "Elenora: graceful 21-year-old European noblewoman with long wavy chestnut hair beneath a sheer ivory medieval veil, deep forest-green velvet gown and dark wool mantle"),
    "Kayı Obası (Mekan)": ("loc", "kayi_obasi", "the snow-covered 13th-century Kayi nomadic camp with wooden palisade gates, black felt yurts, and dark-blue IYI tribal banners"),
    "Toy Çadırı (Mekan)": ("loc", "toy_cadiri", "the grand octagonal council yurt (Toy Cadiri) interior with carved cedar wood lattice walls, heavy timber pillars, crimson-navy Anatolian kilim carpets, circular stone-rimmed hearth fire pit at center, and brass oil lamps"),
    "Dağ Geçidi Kampı (Mekan)": ("loc", "dag_gecidi_kampi", "the rugged snowy 13th-century stone ruin shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses"),
    "Halep Sokakları ve Saray Avlusu (Mekan)": ("loc", "halep_avlusu", "the sunlit 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with silk banners and sandstone domes"),
    "Karlı Orman (Mekan)": ("loc", "snowy_forest", "snow-laden Anatolian pine forest slopes and misty winter mountain gorge"),
    "Halep Sarayı Taht Salonu (Mekan)": ("loc", "halep_taht_salonu", "the grand 13th-century Ayyubid Aleppo palace throne hall interior with carved striped sandstone arches, polished marble floor, crimson woven carpets, ornate wooden throne dais, and golden afternoon sunbeams"),
    "Tapınak Kalesi Zindanı (Mekan)": ("loc", "tapinak_zindani", "the dark damp 13th-century Knights Templar fortress stone dungeon corridor and iron-barred cell chamber lit by flickering orange wall torches and cold moonlight"),
    "Tapınak Kalesi Zindanı Kapalı (Mekan)": ("loc", "tapinak_zindani_kapali", "the dark damp 13th-century Knights Templar fortress stone dungeon corridor with a completely closed, padlocked heavy vertical iron-barred prison cell gate separating the stone corridor from the dark cell interior, lit by flickering orange wall torches and cold moonlight"),
    "Halep İbn-i Arabi Dergâhı (Mekan)": ("loc", "ibni_arabi_dergahi", "the serene sunlit 13th-century Aleppo Sufi manuscript lodge and library interior with sandstone Islamic arches, cedar bookstands, leather-bound Arabic manuscripts, and kilim rugs"),
}

EXTRA_LOCATIONS: dict[int, str] = {}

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
    "Claudius": "Claudius",
    "Elenora": "Elenora",
}

SPEECH_DELIVERY: dict[int, tuple[str, str, str]] = {
    1: (
        "asks sharply with icy biting sarcasm in Turkish",
        "S1 closes his lips firmly and holds a cold watchful stare in silence.",
        "Faint crackling hearth embers inside a quiet dim yurt.",
    ),
    2: (
        "snaps sharply with defensive shrewd defiance in Turkish",
        "S1 shuts his mouth firmly and glares across the dim yurt in silence.",
        "Quiet dim wooden council yurt interior tone.",
    ),
    3: (
        "speaks clearly with firm brotherly trust in Turkish",
        "S1 closes his lips steadily gripping S2's forearm in silence.",
        "Crisp winter dawn wind and faint horse snort at camp gate.",
    ),
    4: (
        "pleads intensely with tear-glistening manipulative urgency in Turkish",
        "S1 closes her lips firmly holding S2's gaze in tense silence.",
        "Warm crackling hearth embers inside a quiet wooden yurt.",
    ),
    5: (
        "commands harshly with cold ruthless urgency in Turkish",
        "S1 shuts his mouth tightly pointing toward the snowy mountain trail in silence.",
        "Cold winter wind whistling past timber palisade walls.",
    ),
    6: (
        "speaks serenely with luminous spiritual depth in Turkish",
        "S1 closes his lips gently and gazes peacefully at S2 in silence.",
        "Quiet sunlit stone Sufi library stillness and faint page rustle.",
    ),
    7: (
        "whispers hoarsely in stunned awed disbelief in Turkish",
        "S1 shuts his mouth tightly staring at S2 in shocked silence.",
        "Quiet resonant sandstone library acoustics.",
    ),
    8: (
        "shouts fiercely with sharp protective outrage in Turkish right after the arrow misses S2",
        "S1 closes his lips tightly resting his hand on his dagger hilt in silence.",
        "Sharp whistling arrow whoosh and thud into snow, crisp pine forest wind, and creaking tree branches.",
    ),
    9: (
        "declares heroically with ringing unyielding authority in Turkish",
        "S1 closes his mouth firmly holding an unblinking gaze in silence.",
        "Misty winter mountain forest breeze and faint harness leather creak.",
    ),
    11: (
        "speaks softly with anxious heartfelt worry in Turkish",
        "S1 closes her lips gently glancing worriedly back along the snowy trail in silence.",
        "Soft winter forest wind and gentle horse breathing.",
    ),
    12: (
        "barks fiercely with cold vengeful fury in Turkish",
        "S1 shuts his mouth tightly wiping his steel blade clean in silence.",
        "Cold winter pine breeze and heavy steel sheath slide.",
    ),
    13: (
        "warns gravely with grim weathered alarm in Turkish",
        "S1 closes his lips firmly gripping S2's sleeve in silence.",
        "Cold morning winter camp stillness and distant anvil clink.",
    ),
    14: (
        "charges fiercely with ringing righteous accusation in Turkish",
        "S1 closes his mouth firmly keeping his finger pointed at S2 in silence.",
        "Crackling central stone hearth fire inside a tense wooden yurt.",
    ),
    15: (
        "speaks boldly with sharp clear commanding accusation in Turkish",
        "S1 shuts his lips firmly glaring around the council yurt in silence.",
        "Tense firelit wooden yurt interior acoustics.",
    ),
    16: (
        "roars fiercely with indignant loyal fury in Turkish",
        "S1 closes his mouth firmly standing shoulder to shoulder with S2 in silence.",
        "Echoing wooden council yurt stillness and hearth crackle.",
    ),
    17: (
        "mutters darkly with cold calculating realization in Turkish",
        "S1 shuts his lips tightly turning the iron bolt slowly in silence.",
        "Quiet oil-lamp lit dark tent acoustics.",
    ),
    18: (
        "speaks clearly with calm motherly resolve in Turkish",
        "S1 closes her lips gently resting a cool cloth on S2's brow in silence.",
        "Quiet warm hearth crackle inside a still wooden yurt.",
    ),
    19: (
        "speaks warmly with proud gruff loyalty in Turkish",
        "S1 closes his mouth warmly patting S2's shoulder in silence.",
        "Soft winter afternoon wind and creaking wooden wagon wheels.",
    ),
    20: (
        "comforts warmly with gentle big-brother reassurance in Turkish",
        "S1 closes his lips warmly keeping a steady hand on S2's shoulder in silence.",
        "Crackling campfire embers and distant snowy mountain wind.",
    ),
    21: (
        "jokes heartily with jovial playful teasing in Turkish",
        "S1 closes his mouth with a rugged grin slapping S2's arm in silence.",
        "Warm campfire crackle and light wind along mountain stones.",
    ),
    22: (
        "speaks solemnly with deep prophetic gravity in Turkish",
        "S1 closes his lips calmly holding S2's attentive gaze in silence.",
        "Quiet dusk campfire crackle against mountain cliffs.",
    ),
    23: (
        "questions painfully in stunned wounded disbelief in Turkish",
        "S1 shuts his mouth tightly staring incredulously at S2 in silence.",
        "Echoing marble-and-sandstone palace throne hall stillness.",
    ),
    24: (
        "counsels gently with unshakeable luminous hope in Turkish",
        "S1 closes his lips serenely with a reassuring nod toward S2 in silence.",
        "Quiet afternoon Aleppo library stillness.",
    ),
    25: (
        "warns icily with fierce scheming urgency in Turkish",
        "S1 shuts his lips tightly gripping S2's armored shoulder in silence.",
        "Quiet shaded sandstone courtyard wind and distant city murmur.",
    ),
    26: (
        "vows darkly with cold obsessive vengeance in Turkish",
        "S1 closes his mouth firmly kissing his iron blade hilt in silence.",
        "Cold twilight forest wind through pine branches.",
    ),
    27: (
        "warns urgently with hushed fearful gravity in Turkish",
        "S1 closes his lips firmly staring gravely at S2 in silence.",
        "Overcast winter camp wind and faint distant sheep bleating.",
    ),
    28: (
        "confides softly with aching quiet heartbreak in Turkish",
        "S1 closes her lips gently lowering her tear-filled gaze in silence.",
        "Quiet winter afternoon camp breeze.",
    ),
    30: (
        "whispers venomously with cold murderous determination in Turkish",
        "S1 shuts her lips firmly exchanging a dark look with S2 in silence.",
        "Cold twilight camp stillness and faint snow crunch.",
    ),
    31: (
        "threatens coldly with silky ruthless leverage in Turkish",
        "S1 closes his lips calmly stepping back from the iron bars in silence.",
        "Damp echoing stone dungeon corridor and flickering torch crackle.",
    ),
    32: (
        "cries out fiercely with broken agonized defiance in Turkish",
        "S1 shuts his mouth breathing heavily against the cold iron bars in silence.",
        "Cold echoing stone dungeon cell acoustics.",
    ),
    33: (
        "screams frantically in feigned sharp pain in Turkish",
        "S1 closes her mouth gasping tightly while clutching S2's sleeve in silence.",
        "Quiet midnight candlelit felt yurt interior.",
    ),
    35: (
        "orders sharply with alarmed fierce authority in Turkish",
        "S1 shuts his mouth firmly holding the lantern toward the sliced wall in silence.",
        "Night winter wind filtering through a cut yurt wall.",
    ),
    36: (
        "sobs joyfully with trembling tearful relief in Turkish",
        "S1 closes her lips gently, leans once toward the side of S2's face to press a single brief tender kiss onto his cheek, and remains resting her forehead peacefully on his shoulder in silence.",
        "Flickering wall torch crackle inside a quiet stone dungeon cell.",
    ),
    37: (
        "screams in shattering heartbroken agony in Turkish",
        "S1 closes his lips trembling while cradling S2 in stunned grief.",
        "Heavy echoing stone dungeon silence after a sharp blade strike.",
    ),
    38: (
        "pleads softly with deep tender vulnerability in Turkish",
        "S1 closes his lips gently waiting in breathless hope beside S2 in silence.",
        "Soft mountain campfire crackle and quiet night wind.",
    ),
    39: (
        "refuses softly with trembling sorrowful resolve in Turkish",
        "S1 closes her lips gently stepping back into the shadows in silence.",
        "Gentle night campfire embers and cold mountain pass breeze.",
    ),
    40: (
        "calls out desperately with aching heartfelt plea in Turkish",
        "S1 closes his mouth, gently cups S2's cheek, and S1 and S2 lean in slowly to share a tender passionate kiss on the lips.",
        "Cold mountain wind and faint taut bowstring creak.",
    ),
}

SCENE_VOICE_OVERRIDE: dict[int, tuple[str, str]] = {
    1: ("gundogdu_bitter", "voice_gundogdu_bitter.wav"),
    2: ("kurdoglu_commanding", "voice_kurdoglu_commanding.wav"),
    3: ("gundogdu_firm", "voice_gundogdu_firm.wav"),
    4: ("selcan_urgent", "voice_selcan_urgent.wav"),
    5: ("kurdoglu_commanding", "voice_kurdoglu_commanding.wav"),
    6: ("ibni_arabi_serene", "voice_ibni_arabi_serene.wav"),
    7: ("ustad_petruccio_sinister", "voice_ustad_petruccio_sinister.wav"),
    8: ("dogan_fierce", "voice_dogan_fierce.wav"),
    9: ("ertugrul_fierce", "voice_ertugrul_fierce.wav"),
    11: ("halime_tender", "voice_halime_tender.wav"),
    12: ("titus_vengeful", "voice_titus_vengeful.wav"),
    13: ("deli_demir_grave", "voice_deli_demir_grave.wav"),
    14: ("gundogdu_bitter", "voice_gundogdu_bitter.wav"),
    15: ("kurdoglu_commanding", "voice_kurdoglu_commanding.wav"),
    16: ("deli_demir_grave", "voice_deli_demir_grave.wav"),
    17: ("kurdoglu_scheming", "voice_kurdoglu_scheming.wav"),
    18: ("hayme_ana_warm", "voice_hayme_ana_warm.wav"),
    19: ("deli_demir_warm", "voice_deli_demir_warm.wav"),
    20: ("turgut_alp_warm", "voice_turgut_alp_warm.wav"),
    21: ("bamsi_jovial", "voice_bamsi_jovial.wav"),
    22: ("sehzade_numan_urgent", "voice_sehzade_numan_urgent.wav"),
    23: ("emir_commanding", "voice_emir_commanding.wav"),
    24: ("ibni_arabi_serene", "voice_ibni_arabi_serene.wav"),
    25: ("ustad_petruccio_sinister", "voice_ustad_petruccio_sinister.wav"),
    26: ("titus_vengeful", "voice_titus_vengeful.wav"),
    27: ("akcakoca_grave", "voice_akcakoca_grave.wav"),
    28: ("gokce_sorrowful", "voice_gokce_sorrowful.wav"),
    30: ("selcan_urgent", "voice_selcan_urgent.wav"),
    31: ("ustad_petruccio_sinister", "voice_ustad_petruccio_sinister.wav"),
    32: ("claudius_anguished", "voice_claudius_anguished.wav"),
    33: ("selcan_distressed", "voice_selcan_distressed.wav"),
    35: ("gundogdu_bitter", "voice_gundogdu_bitter.wav"),
    36: ("elenora_tearful", "voice_elenora_tearful.wav"),
    37: ("claudius_anguished", "voice_claudius_anguished.wav"),
    38: ("ertugrul_pleading", "voice_ertugrul_pleading.wav"),
    39: ("halime_sorrowful", "voice_halime_sorrowful.wav"),
    40: ("ertugrul_pleading", "voice_ertugrul_pleading.wav"),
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
    extra_loc = EXTRA_LOCATIONS.get(scene_num)
    if extra_loc and extra_loc not in ingredients:
        ingredients.append(extra_loc)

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


def build_minimax_prompt(sc: dict, ordered_ingredients: list[str], has_audio: bool, is_extend: bool) -> str:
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
    body = re.sub(r"\s*no background music\.?\s*$", "", body, flags=re.IGNORECASE).strip()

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
        soundscape = "Authentic natural ambient sound effects and physical foley matching the scene."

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

    if os.path.isfile(BLENDER_BIN):
        py_expr = f"""
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.use_sequencer = True
s.render.use_compositing = False
s.view_settings.view_transform = 'Standard'
s.view_settings.look = 'None'
s.sequence_editor_create()
s.sequence_editor.strips.new_movie(name='M', filepath={video_path!r}, channel=1, frame_start=1)
mc = bpy.data.movieclips.load({video_path!r})
last_f = max(1, mc.frame_duration)
s.render.resolution_x = mc.size[0]
s.render.resolution_y = mc.size[1]
s.render.resolution_percentage = 100
s.render.image_settings.media_type = 'IMAGE'
s.render.image_settings.file_format = 'PNG'
s.frame_set(last_f)
s.render.filepath = {out_png!r}
bpy.ops.render.render(write_still=True)
"""
        proc = subprocess.run([BLENDER_BIN, "--background", "--python-expr", py_expr], capture_output=True, text=True)
        if proc.returncode == 0 and os.path.exists(out_png):
            print(f"Extracted last frame (Blender) -> {out_png}", flush=True)
            return out_png

    raise RuntimeError(f"Failed to extract last frame from {video_path}: install ffmpeg or opencv-python/av.")


def extract_check_frames(scene_num: int) -> list[str]:
    vid = os.path.join(SAHNE_DIR, f"{scene_num:02d}.mp4")
    if not os.path.exists(vid):
        raise FileNotFoundError(vid)
    out_prefix = os.path.join(CHECK_FRAME_DIR, f"s{scene_num:02d}")
    grid_path = f"{out_prefix}_grid.jpg"

    ff = find_ffmpeg()
    if ff:
        fps_rate = 0.72
        fp = find_ffprobe()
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
    client_id = f"b5_{uuid.uuid4().hex[:8]}"
    resp = http_json("POST", "/prompt", {"prompt": workflow, "client_id": client_id}, timeout=30)
    if "error" in resp:
        raise RuntimeError(f"ComfyUI prompt error: {resp}")
    prompt_id = resp["prompt_id"]
    print(f"Queued prompt_id={prompt_id}", flush=True)

    t0 = time.time()
    while time.time() - t0 < max_wait_sec:
        time.sleep(poll_sec)
        try:
            hist = http_json("GET", f"/history/{prompt_id}", timeout=20)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            print(f"  poll warning (retrying): {exc}", flush=True)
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
            r_port = upload_image(p_port, f"b5_ref_{key}_portrait.png")
            r_body = upload_image(p_body, f"b5_ref_{key}_body.png")
            ref_uploads.append((r_port, f"{key}_portrait"))
            ref_uploads.append((r_body, f"{key}_body"))
        else:
            lpath = resolve_local_path(manifest["locations"][key], REFS_DIR)
            r_loc = upload_image(lpath, f"b5_ref_loc_{key}.png")
            ref_uploads.append((r_loc, f"loc_{key}"))

    guide_remote = None
    if sc["mode"] == "Extend":
        prev_num = scene_num - 1
        candidates = (
            [os.path.join(SAHNE_DIR, f"{prev_num:02d}{suffix}.mp4"), os.path.join(SAHNE_DIR, f"{prev_num:02d}.mp4")]
            if suffix
            else [os.path.join(SAHNE_DIR, f"{prev_num:02d}.mp4")]
        )
        prev_mp4 = next((p for p in candidates if os.path.exists(p)), None)
        if prev_mp4 is None:
            raise FileNotFoundError(
                f"Scene {scene_num:02d} is Extend, but previous scene video is missing: {candidates[0]}"
            )
        last_png = os.path.join(LAST_FRAME_DIR, f"scene_{prev_num:02d}{suffix}_last.png")
        extract_last_frame(prev_mp4, last_png)
        guide_remote = upload_image(last_png, f"b5_s{scene_num:02d}_guide_from_s{prev_num:02d}.png")
        print(f"Extend last-frame guide locked: {prev_mp4} -> {last_png} -> {guide_remote}", flush=True)

    dlg = sc.get("dialogue")
    audio_remote = None
    if dlg:
        speaker, _line = dlg
        resolved_voice = resolve_scene_voice(scene_num, speaker, voices_manifest)
        if resolved_voice:
            vkey, wav_local = resolved_voice
            audio_remote = upload_image(wav_local, f"b5_voice_{vkey}.wav")

    full_prompt = build_minimax_prompt(
        sc,
        scene_ingredients,
        has_audio=bool(audio_remote),
        is_extend=bool(guide_remote),
    )

    use_seed = seed if seed is not None else (502600 + scene_num * 17 + seed_offset)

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
    if turbo_fusion:
        workflow["15"] = {
            "class_type": "MiniMaxH3SigmaShift",
            "inputs": {"model": ["11", 0], "shift_video": 12.0, "shift_audio": 3.0},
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
    })

    if latent_upscale:
        workflow.update({
            "70": {"class_type": "LatentUpscaleModelLoader", "inputs": {"model_name": "minimax_h3_latent_upscaler_3d_conv_v1_fp16.safetensors"}},
            "71": {"class_type": "MiniMaxH3LatentUpscaleWithModel", "inputs": {"model": ["70", 0], "samples": ["44", 0], "width": 1280, "height": 720}},
            "72": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["10", 0], "lora_name": "h3_upscale_refiner_int8.safetensors", "strength_model": 1.0}},
            "73": {"class_type": "BasicScheduler", "inputs": {"model": ["72", 0], "scheduler": "simple", "steps": 4, "denoise": 0.4}},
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
            "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b5_s{scene_num:02d}{suffix}", "format": "auto", "codec": "auto"}},
        })
    else:
        workflow.update({
            "50": {"class_type": "VAEDecode", "inputs": {"samples": ["44", 0], "vae": ["13", 0]}},
            "51": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["44", 0], "vae": ["14", 0]}},
            "55": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x2.pth"}},
            "56": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["55", 0], "image": ["50", 0]}},
            "57": {"class_type": "ImageScale", "inputs": {"image": ["56", 0], "upscale_method": "lanczos", "width": 1280, "height": 720, "crop": "disabled"}},
            "60": {"class_type": "CreateVideo", "inputs": {"images": ["57", 0], "audio": ["51", 0], "fps": 24.0}},
            "61": {"class_type": "SaveVideo", "inputs": {"video": ["60", 0], "filename_prefix": f"video/b5_s{scene_num:02d}{suffix}", "format": "auto", "codec": "auto"}},
        })

    print(f"Refs={len(ref_uploads)}, ExtendGuide={bool(guide_remote)}, Steps={steps}, Seed={use_seed}, TurboFusion={turbo_fusion}, LatentUpscale={latent_upscale}", flush=True)
    entry = queue_and_wait(workflow, poll_sec=5.0, max_wait_sec=28800)
    outputs = entry["outputs"]["61"]
    files = outputs.get("images") or outputs.get("videos") or outputs.get("gifs")
    if not files:
        raise RuntimeError(f"Unexpected SaveVideo outputs: {outputs}")
    download_output(files[0], out_mp4)
    if not latent_upscale:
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
    parser.add_argument("--scenes", nargs="+", type=int, help="Specific scene numbers to render (e.g. 2 3)")
    parser.add_argument("--from", dest="start", type=int, help="Start scene number")
    parser.add_argument("--to", dest="end", type=int, help="End scene number (inclusive)")
    parser.add_argument("--steps", type=int, default=None)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--seed-offset", type=int, default=0)
    parser.add_argument("--url", default=None, help="Override ComfyUI base URL (e.g. http://127.0.0.1:8189)")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--legacy-4step", action="store_true")
    parser.add_argument("--latent-upscale", action="store_true")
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
        print(f"=== S{args.dump_prompt:02d} ORDERED INGREDIENTS: {ordered} ===")
        print(build_minimax_prompt(sc, ordered, has_audio=has_audio, is_extend=(sc["mode"] == "Extend")))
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
            chain = f" <- S{num - 1:02d} last_frame" if sc["mode"] == "Extend" else ""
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
            latent_upscale=args.latent_upscale,
        )


if __name__ == "__main__":
    main()
