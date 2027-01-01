# The Founding Cut — Ertuğrul Efsanesi (9. Bölüm) — ComfyUI MiniMax-H3 Ref2VA Prompt Paketi

- **Kaynak:** [Diriliş Ertuğrul 9. Bölüm (`vVrzxFPMi3g`)](https://www.youtube.com/watch?v=vVrzxFPMi3g)
- **Model / UNet:** `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors`
- **Turbo LoRA:** `minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors` (`8 step`, `euler` / `simple`, `MiniMaxH3SigmaShift(shift_video=12.0, shift_audio=3.0)`)
- **Varsayılan LoRA Stack:** `Cinematic.safetensors@0.40` + `h3-realism-people-t2v-i2v-r2v.safetensors@0.45` (+ çatışma sahnelerinde `Bunny_weapon_combatV1.safetensors@0.30`)
- **Çözünürlük & Upscale:** `1024x576` native (`--no-realesrgan`) + FFmpeg `scale=1280:720:flags=lanczos+accurate_rnd,cas=strength=0.22:planes=1,setsar=1`
- **Extend Geçiş Mimarisi:** `MiniMaxH3MotionContext` (`NikoDemon80/ComfyUI-H3-Motion-Context`) ham latent zincirleme (`context_length="22"`, `audio_context_length=18`, `geiru_drop=False`, `sound_release=12`, `MiniMaxH3MotionContextTrim(trim_frames=22, fps=24.0, match_tail=True)`)
- **Format:** Resmi `minimax-h3-prompting` 6 bölümlü `Ref2VA` şeması (`non_diegetic_music: N/A`)

- **Toplam Sahne:** `63` (`46` Base + `17` Extend [`22f` `MiniMaxH3MotionContext`])
- **Süre:** `554s` (`09:14`) ham | `~538.4s` (`08:58`) kırpım sonrası final hedef
- **Dağılım:** `35` `fully_copy` Diyalog | `26` `Orus` Dış Ses | `2` Saf Aksiyon | `9` `LocF0` | `16` `MotionContext` Zinciri
- **`detailed_description` Kelime Aralığı:** min `159` / ort `247.0` / maks `317`

---

## Perde 1: Sarayda Halı Planı, Kaçırma ve Kara Haber

### Sahne 00 (00:00 – 00:07 | 7s | Base)
- **Ingredients (3):** Halep Sarayı Taht Salonu (Mekan), Ertuğrul Bey, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Halep Sarayı'nda demir çember kapanmıştı. Ama Ertuğrul'un aklında bambaşka bir oyun vardı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`317` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.
<Subject 2> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, deep chiaroscuro torchlight contrasting warm amber brazier fire against cool slate-blue sandstone arch shadows and polished dark marble reflections.
[Shot 1] Inside the grand vaulted Aleppo palace throne hall anchored by <Picture 1>, the camera pushes in with small amplitude at slow speed across gleaming firelit marble tiles toward a taut standoff framed by blazing floor braziers. Positioned center-right in soot-dusted dark brown fur-trimmed leather armor and studded bracers, <Subject 2> stands tall and motionless while keeping his curved Turkish saber lowered beside his thigh, framed inside a disciplined ring of unreferenced bronze-armored Aleppo palace guards whose gleaming spear tips slant inward at respectful distance. Thick woodsmoke curls gently past the towering carved striped sandstone arches as orange embers lift upward between the ranks. Standing foreground left in partial three-quarter profile, wearing burnished bronze lamellar armor beneath a heavy dark crimson cloak, <Subject 3> watches him sternly with one gloved hand settled on his sword pommel, his brow tight with premature triumph. Across the opening seconds <Subject 2> draws a calm steady breath, shoulders square and expression composed as a quiet observer, letting his gaze sweep smoothly from the nearest spearhead strictly left onto <Subject 3>'s watchful face. Through the middle beat the two rivals hold unblinking eye contact across drifting golden sparks while faint shadows ripple over the crimson woven carpets and draped rear arches behind the single central wooden throne dais. By the closing frame a subtle knowing steadiness settles in <Subject 2>'s dark eyes, hinting that capture was only the opening move of a deeper plan, while <Subject 3>'s jaw tightens slightly beneath the restless torch glow. Every steel spear shaft holds steady around the center circle, and the warm amber reflections flicker continuously along the damp marble floor tiles as drifting dust specks fade softly into the cavernous vaulted ceiling.

overall_soundscape:
Deep echoing Aleppo marble hall ambience fills the space as iron floor braziers crackle steadily and sparks hiss softly upward. Subtle shifts of bronze lamellar armor and boots against polished stone punctuate the tense stillness.

non_diegetic_music:
N/A
```

### Sahne 01 (00:07 – 00:14 | 7s | Base | LocF0)
- **Ingredients (1):** Halep Sokakları ve Saray Avlusu (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Gün doğarken Halep sokakları sessizdi. Ertuğrul bilerek Nasır'ın kapanına yürümüştü."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`239` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with rounded domes.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, soft pearly dawn sunlight washing over warm honey-and-ochre carved sandstone domes, cool recessed alley shadows, and pale morning mist.
[Shot 1] The shot begins from <Picture 1>, looking down the empty curved medieval Aleppo limestone courtyard and arched sandstone lane at first light as the camera pushes in with small amplitude at slow speed along the worn stone cobblestones. Pale golden sunbeams break obliquely across crenellated upper parapets and rounded sandstone domes in the distance while long cool blue shadows stretch across carved market doorways, wooden shutters, and recessed stone alcoves along both sides of the quiet lane. A faint early morning breeze sweeps thin ribbons of ochre dust lazily across smooth worn paving slabs and stirs a hanging canvas awning slightly beneath a scalloped stone arch. In the middle distance tall arched palace gateways stand firmly closed in serene stillness, warming gradually from slate grey toward honey gold as morning light climbs down the carved geometric masonry. Tiny wisps of pale woodsmoke drift upward from distant chimneys far beyond the courtyard walls, catching the crisp backlit dawn haze across soft layered rooftops. Toward the final seconds the camera settles softly facing the shadowed arched passage leading deeper into the citadel, conveying quiet architectural majesty, historical scale, and the silent calm hanging over Aleppo right before a covert palace operation unfolds beneath the city's sleeping walls.

overall_soundscape:
Gentle dawn wind slips quietly through empty limestone arches and brushed canvas awnings. Distant muffled morning echoes of Aleppo rooftops and soft fluttering pigeon wings carry far across the silent stone courtyard.

non_diegetic_music:
N/A
```

### Sahne 02 (00:14 – 00:23 | 9s | Base | MotionContext `s02_s03` clip 1)
- **Ingredients (3):** Halep Hanı İçi (Mekan), Ertuğrul Bey, Doğan Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Ertuğrul (Schedar): "Nasır beni ararken saray boşalacak. Siz de o kadını dışarı çıkaracaksınız."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`296` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden doors and crimson woven kilims.
<Subject 2> (S1) is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the alert mid-20s scout warrior with short beard, rugged brown fur-trimmed leather armor, and recurve bow and quiver, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Schedar.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, warm swaying brass oil-lantern light casting amber edges against deep indigo twilight arches and crimson woven Anatolian kilims.
[Shot 1] Inside the quiet lantern-lit Aleppo striped-limestone caravanserai hideout anchored by <Picture 1>, the camera holds a calm medium two-shot and pushes in with small amplitude at slow speed toward two warriors conferring beside a scarred wooden table. Positioned foreground left in dark brown fur-trimmed leather armor and studded bracers with dust lightly along his shoulders, <Subject 2> rests one sturdy gloved palm flat upon the dark cedar tabletop, leaning slightly forward with intense tactical clarity while keeping his dark eyes locked strictly right onto <Subject 3>. Standing directly opposite on the right in rugged fur-trimmed brown leather armor with a wooden recurve bow and feathered quiver slung cleanly across his back, <Subject 3> listens intently as a quiet observer, brows drawn tightly together in loyal worry as warm lantern light catches his short beard. Behind them alternating ochre and grey limestone arches recede into cool evening shadow draped with deep crimson kilims while hanging hammered brass oil lamps sway softly, throwing slow shifting pools of golden light across the rough stone walls. After a brief poised silent beat at the opening, <Subject 2> (S1) speaks firmly with calm strategic conviction in Turkish: <d>[Turkish] Nasır beni ararken saray boşalacak. Siz de o kadını dışarı çıkaracaksınız.</d> Throughout the line his right hand lifts subtly toward his chest once to emphasize his own sacrifice before settling solidly back onto the timber surface. As the sentence finishes, <Subject 2> closes his jaw holding unwavering eye contact with <Subject 3> across the dim stone room in silence while faint oil-lamp soot curls calmly into the shadowed vault overhead.

overall_soundscape:
Hushed Aleppo caravanserai stone room acoustics blend with the gentle creak of hanging brass lantern chains and a faint oil-wick hiss. Leather armor shifts softly as muffled night air drifts through the distant archway.

non_diegetic_music:
N/A
```

### Sahne 03 (00:23 – 00:31 | 8s | Extend | MotionContext `s02_s03` clip 2)
- **Ingredients (3):** Halep Hanı İçi (Mekan), Doğan Alp, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Doğan Alp (Algenib): "Kendi ayağınla kapana girme beyim. Bu oyunun sonu çok karanlık."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`298` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden doors and crimson woven kilims.
<Subject 2> (S1) is the alert mid-20s scout warrior with short beard, rugged brown fur-trimmed leather armor, and recurve bow and quiver, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Algenib.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s02_s03), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless warm swaying brass oil-lantern glow against deep charcoal stone arches and crimson woven kilims carried forward from the preceding motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same lantern-lit striped-limestone Aleppo caravanserai hideout anchored by <Picture 1>, the camera holds the matched medium two-shot and holds a static shot so the motion, lighting, and character placements flow continuously without jump. Standing on the right in rugged fur-trimmed brown leather armor with his bow and quiver slung behind his shoulders, <Subject 2> exhales heavily through his nose, leaning slightly forward across the scarred cedar table with genuine anxiety tightening the corners of his eyes as he fixes his stare strictly left onto <Subject 3>. Seated foreground left in dark brown fur-trimmed leather armor and studded leather bracers, <Subject 3> remains steady and resolute as a quiet observer, resting one calm hand against his belt while absorbing his loyal alp's warning with quiet dignity. Warm amber rays from the slowly swaying brass oil lantern keep identical color temperature across the ochre-and-grey limestone blocks behind them, with deep crimson kilims hanging flat along the rear stone ledge. Shortly after the opening continuation beat, <Subject 2> (S1) pleads earnestly with deep loyal concern in Turkish: <d>[Turkish] Kendi ayağınla kapana girme beyim. Bu oyunun sonu çok karanlık.</d> As he speaks he brings one gloved hand briefly upward in an earnest restrained gesture before lowering it flat against the wood beside his commander's forearm. Once the final word trails off, <Subject 2> closes his lips tightening his jaw as his worried eyes stay fixed firmly left onto <Subject 3> in silence while both men hold unbroken somber stillness through the closing frames.

overall_soundscape:
Soft caravanserai stone room reverberation continues smoothly beneath gentle oil-lamp crackle and subtle brass chain motion. Faint creaks of leather armor and quiet night wind linger softly around the vaulted doorway.

non_diegetic_music:
N/A
```

### Sahne 04 (00:31 – 00:39 | 8s | Base | NEW_REF: esma)
- **Ingredients (3):** Halep Sarayı Odası (Mekan), Bamsı Beyrek, Esma
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Bamsı ile Doğan, yalancı şahit Esma'yı kilim içine saklayıp saraydan çıkarmaya hazırlandı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`276` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the sunlit 13th-century Ayyubid Aleppo palace guest chamber with carved honey sandstone arches, geometric mashrabiya lattice windows, crimson silk divans, and antique brass lanterns.
<Subject 2> is the broad-shouldered late-20s warrior with thick braided black beard, fur-shouldered plated brown leather armor, and twin curved swords, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the mid-20s medieval palace maid wearing a modest muted-linen servant dress and light beige headscarf, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, slanted warm morning sunbeams streaming through geometric wooden mashrabiya latticework onto rich crimson-and-gold woven carpets and honey sandstone arches.
[Shot 1] Inside the sunlit carved-sandstone Aleppo palace chamber anchored by <Picture 1>, the camera tracks right with small amplitude at slow speed across vibrant Anatolian-Syrian woven rugs toward a hurried covert extraction. Kneeling briskly foreground center-left wearing fur-shouldered plated brown leather armor with twin curved sword hilts resting at his belt and thick braided black beard catching slanted sunlight, <Subject 2> works with focused urgent precision to wrap a heavy rolled crimson-and-ochre palace kilim carpet securely around <Subject 3> on the marble floor. Resting subdued and quiet inside the open half-rolled carpet edge on the right wearing her modest muted-linen medieval palace servant dress and light beige headscarf, <Subject 3> lies still with wide startled eyes glancing briefly toward the closed carved wooden door as faint sunlit dust motes float overhead. Through the middle seconds <Subject 2> tucks the final wool fringe firmly around her shoulders, cinching a stout braided hemp cord around the middle of the rolled bundle before pausing abruptly, ears perked, head snapping sharply right toward the heavy cedar doorway at the distant muffled thud of approaching boots. Warm amber light from hanging brass lanterns glows cleanly beside crisp window shafts along the carved Islamic arches behind him while the room holds crisp historical detail. By the final frames <Subject 2> shifts smoothly up onto one knee, gripping the base of his right curved sword hilt calmly with fierce silent readiness, watching the wooden door frame carefully across breathless suspense.

overall_soundscape:
Heavy woven wool carpet drags and folds tightly across polished limestone tiles while rough hemp rope tightens with crisp friction. Faint distant armored footsteps echo outside the thick cedar chamber door over soft dust-filled room air.

non_diegetic_music:
N/A
```

### Sahne 05 (00:39 – 00:47 | 8s | Base | Bunny@0.30)
- **Ingredients (2):** Halep Sarayı Odası (Mekan), Bamsı Beyrek
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.30` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — saf aksiyon)
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`281` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the sunlit 13th-century Ayyubid Aleppo palace guest chamber with carved honey sandstone arches, geometric mashrabiya lattice windows, crimson silk divans, and antique brass lanterns.
<Subject 2> is the broad-shouldered late-20s warrior with thick braided black beard, fur-shouldered plated brown leather armor, and twin curved swords, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, high-shutter kinetic daylight slicing through geometric lattice screens across carved honey sandstone walls, crimson silk rugs, and drifting sunlit dust.
[Shot 1] Inside the sunlit Aleppo palace guest chamber anchored by <Picture 1> with the thick rolled crimson kilim carpet resting along the far left wall, the camera shakes slightly while performing a tracking shot with small amplitude across brisk grounded 1v1 PG-13 medieval combat. At the opening beat the heavy wooden chamber door on the right bursts open as a single lone unreferenced Aleppo palace guard wearing burnished bronze lamellar armor, rounded steel helmet, and curved scimitar lunges forward across the carpets. Standing center-left in broad-shouldered fur-trimmed plated brown leather armor with thick braided black beard flying cleanly, <Subject 2> stays strictly on the left side facing that sole helmeted guard on the right side with crisp visual separation and minimal air haze. Drawing both curved Turkish swords smoothly with ferocious speed, <Subject 2> intercepts the guard's diagonal slash in a crisp burst of bright golden steel sparks, kicks the wooden stool out behind the intruder's heels, and deflects a second low thrust sharply sideways. Through the middle beat <Subject 2> steps powerfully inside the lone guard's reach, driving a solid flat-palm and shoulder shove square into the guard's bronze breastplate that knocks him hard backward onto the patterned rug beside the wooden side table. By the closing seconds the sole fallen guard groans clutching his ribs on the carpet while <Subject 2> breathes steadily, flicking twin blades smoothly back downward beside his knees and glancing back swiftly toward the doorway to check the silent sunlit hallway.

overall_soundscape:
Splintering wooden latch slam triggers rapid heavy boot stomps over rugs, crisp ringing clangs of curved steel blades, and bright metallic spark snaps. A heavy armored thud shakes the floor tiles followed by sharp steady warrior breathing.

non_diegetic_music:
N/A
```

### Sahne 06 (00:47 – 00:55 | 8s | Base)
- **Ingredients (2):** Halep Sokakları ve Saray Avlusu (Mekan), Doğan Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Doğan Alp (Algenib): "Eski halıları fakirlere dağıtıyoruz. Dadı Hanım'ın kesin emridir."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`271` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with rounded domes.
<Subject 2> (S1) is the alert mid-20s scout warrior with short beard, rugged brown fur-trimmed leather armor, and recurve bow and quiver, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Algenib.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, bright morning sunlight illuminating warm ochre sandstone gate arches, sharp shadows across cobblestone pavement, and dusty limestone courtyard walls.
[Shot 1] Outside the sunlit arched courtyard gateway of medieval Aleppo anchored by <Picture 1>, the camera trucks left with small amplitude at slow speed following a tense checkpoint inspection beneath towering honey-sandstone walls. Stepping steadily from right toward left wearing rugged brown wool laborer's cloak pulled modestly over his brown fur-trimmed leather shoulders, <Subject 2> carries a heavy thick rolled crimson palace kilim carpet securely balanced across his right shoulder, masking his warrior posture behind calm humble poise. Standing foreground left beside the iron-studded wooden gate arch, two unreferenced bronze-armored Aleppo palace sentries holding upright wooden spears step inward briefly to bar his path, eyes narrowing over the rolled carpet bundle. At the opening beat <Subject 2> pauses smoothly without flinching, lowering his free left palm gently open in respectful merchant courtesy while locking steady unafraid eyes strictly left toward the nearest sentry. After a concise silent pause, <Subject 2> (S1) answers smoothly with calm confident street poise in Turkish: <d>[Turkish] Eski halıları fakirlere dağıtıyoruz. Dadı Hanım'ın kesin emridir.</d> Through the end of the line the closest sentry hesitates briefly, studies the worn wool fringe of the carpet with waning suspicion, then slowly raises his vertical spear shaft back beside his shoulder signaling clear passage. As silence returns, <Subject 2> closes his lips nodding once politely before hefting the heavy rolled carpet smoothly forward in silence past the warm sunlit stone archway toward the crowded lower bazaar street.

overall_soundscape:
Warm outdoor Aleppo courtyard ambience carries faint distant bazaar murmurs, crisp sandal footsteps over dry cobblestones, and subtle creak of upright spear shafts shifting. Heavy woven wool rustles slightly against coarse cloak fabric as breeze brushes the stone gate.

non_diegetic_music:
N/A
```

### Sahne 07 (00:55 – 01:02 | 7s | Base | LocF0)
- **Ingredients (1):** Halep İbn-i Arabi Dergâhı (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Aynı saatlerde Deli Demir, Aykız ile Gökçe'yi güvenle dergaha ulaştırdı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`220` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the serene 13th-century Aleppo Sufi manuscript lodge and library interior with carved sandstone arches, cedar bookstands, Arabic manuscripts, and kilim rugs.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, peaceful golden morning light filtering through carved sandstone Islamic arches onto dark cedar bookstands, leather-bound manuscripts, and crimson-navy kilim rugs.
[Shot 1] The shot begins from <Picture 1>, framing the serene empty interior of the Aleppo Sufi manuscript lodge and library as the camera pushes in with small amplitude at slow speed along the symmetrical central kilim carpet. Slanted golden morning sunbeams stream cleanly across finely carved ochre sandstone arches, waking thousands of tiny drifting sunlit dust motes above carved cedar bookstands holding open calligraphic leather-bound Arabic manuscripts and dark clay inkwells. Hanging hammered brass oil lamps gleam softly overhead beside neat recessed wall niches packed densely with aged parchment scrolls and stitched vellum volumes. Along the polished stone floor edge, subtle cool shadow layers contrast warmly against rich terracotta and indigo woven carpet motifs illuminated by steady window rays. In the middle beat faint pale curls of aromatic wood incense float calmly sideways through the brightest central beam of sunlight, lending sacred stillness and timeless scholarly shelter to the quiet stone hall. By the closing seconds the camera glides peacefully closer to the arched wooden doorway framing the sunlit inner courtyard beyond, establishing a sacred refuge in Aleppo shielded briefly from the swirling palace conspiracies outside.

overall_soundscape:
Quiet serene stone sanctuary ambience gently absorbs faint distant rooftop breeze and delicate wind rustling courtyard leaves. Soft whispering drafts graze open parchment pages and delicate brass hanging chains inside the hushed vaulted room.

non_diegetic_music:
N/A
```

### Sahne 08 (01:02 – 01:11 | 9s | Base | MotionContext `s08_s09` clip 1 | NEW_REF: aykiz)
- **Ingredients (4):** Halep İbn-i Arabi Dergâhı (Mekan), Deli Demir, Aykız, Gökçe Hatun
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Deli Demir (Umbriel): "Yiğit ile Turgut Halep'e varamadı. Tapınakçıların eline esir düşmüşler."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`286` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the serene 13th-century Aleppo Sufi manuscript lodge and library interior with carved sandstone arches, cedar bookstands, Arabic manuscripts, and kilim rugs.
<Subject 2> (S1) is the stout weathered 60-year-old master blacksmith with thick grey beard and heavy brown leather blacksmith apron over dark wool tunic, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the early-20s Turkmen young woman wearing a traditional embroidered dark-teal nomad dress, patterned headscarf, and woven wool shawl, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the early-20s Turkic young woman with long braided dark hair under a fur-trimmed patterned cap and embroidered dark wool nomad coat, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Umbriel.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, soft amber morning sunbeams cutting across warm ochre sandstone arches, cedar bookstands, and deep crimson kilim carpets.
[Shot 1] Inside the quiet sunlit Aleppo Sufi manuscript lodge anchored by <Picture 1>, the camera holds a poised medium-wide three-shot and pushes in with small amplitude at slow speed across woven carpets and drifting dust motes. Standing foreground left wearing his heavy weathered brown leather blacksmith apron over dark wool tunic with travel dust across his thick grey beard, <Subject 2> squares both weathered shoulders tenderly, eyes heavy with painful truth fixed strictly right onto <Subject 3>. Standing right-of-center in her traditional embroidered dark-teal nomad dress, patterned dark headscarf, and woven wool shawl, <Subject 3> freezes mid-breath as a quiet observer, pale hands tightening anxiously around her shawl folds while watching her father's grim expression. Just beside <Subject 3> on the far right wearing her fur-trimmed patterned cap and embroidered dark wool nomad coat, <Subject 4> stands attentively as a quiet observer, keeping a reassuring gentle hand rested warmly near <Subject 3>'s elbow. Behind them carved sandstone arches glow warmly beside neat stacks of leather-bound manuscripts illuminated by slanted golden light. After a heavy somber opening beat, <Subject 2> (S1) breaks gently with heavy sorrowful veteran gravity in Turkish: <d>[Turkish] Yiğit ile Turgut Halep'e varamadı. Tapınakçıların eline esir düşmüşler.</d> As the devastating news lands, <Subject 3>'s brows draw sharply inward and her bright eyes shine instantaneously with sudden speechless heartbreak while <Subject 4>'s jaw tightens in alarm. At the end of the line, <Subject 2> shuts his jaw lowering his aching eyes slightly while holding steady paternal pain in silence across the hushed library hall.

overall_soundscape:
Hushed vaulted Sufi lodge acoustics surround the room beneath faint whispering courtyard breeze and distant fluttering cloth. Soft rustling wool shawls and heavy quiet exhales underscore the painful silence settling between the three travelers.

non_diegetic_music:
N/A
```

### Sahne 09 (01:11 – 01:19 | 8s | Extend | MotionContext `s08_s09` clip 2 | NEW_REF: aykiz)
- **Ingredients (4):** Halep İbn-i Arabi Dergâhı (Mekan), Aykız, Gökçe Hatun, Deli Demir
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Acı haber dergahın taş duvarlarında yankılandı. Aykız sessizce gözyaşlarına boğuldu."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`260` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the serene 13th-century Aleppo Sufi manuscript lodge and library interior with carved sandstone arches, cedar bookstands, Arabic manuscripts, and kilim rugs.
<Subject 2> is the early-20s Turkmen young woman wearing a traditional embroidered dark-teal nomad dress, patterned headscarf, and woven wool shawl, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the early-20s Turkic young woman with long braided dark hair under a fur-trimmed patterned cap and embroidered dark wool nomad coat, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the stout weathered 60-year-old master blacksmith with thick grey beard and heavy brown leather blacksmith apron over dark wool tunic, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.

summary:
[video continuation + reference generation] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s08_s09), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless warm morning sunbeams through carved sandstone arches carried forward cleanly from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same sunlit Aleppo Sufi manuscript lodge anchored by <Picture 1>, the camera holds the exact matched three-shot framing and pushes in with small amplitude at slow speed without jarring cuts. Standing right-of-center in her traditional dark-teal embroidered nomad dress and patterned headscarf, <Subject 2> bows her head sharply as grief overtakes her, bringing one trembling hand softly up toward her damp cheek while her shoulders heave silently in quiet devastation. Beside her on the far right wearing her fur-trimmed patterned cap and dark wool nomad coat, <Subject 3> steps snugly closer and wraps both comforting arms firmly around <Subject 2>'s shaking shoulders, resting her cheek softly near her friend's headscarf with glistening sorrowful eyes. Foreground left in his heavy weathered brown leather blacksmith apron over dark wool tunic, <Subject 4> watches his heartbroken daughter with glistening steady eyes, stepping one pace closer and placing his calloused comforting palm gently onto <Subject 2>'s forearm in quiet steadfast protection. Golden morning rays drift consistently across the carved cedar bookstands, stitched leather Arabic volumes, and rich crimson-navy carpets matching the preceding clip's color balance seamlessly. Through the closing seconds faint particles of golden dust swim quietly through the slanted window shaft while the three Kayı travelers remain tightly united inside quiet dignified grief beneath the sheltering stone arches.

overall_soundscape:
Soft hushed stone library stillness frames gentle stifled sobs, rustling wool cloaks and headscarves, and slow heavy breaths. Delicate distant breeze whispers silently beyond the sunlit sandstone archway.

non_diegetic_music:
N/A
```

---

## Perde 2: Tapınak Kalesi'nde Turgut'un Direnişi ve İzadora

### Sahne 10 (01:19 – 01:26 | 7s | Base | LocF0)
- **Ingredients (1):** Tapınak Kalesi Zindanı Kapalı (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Amanos dağlarındaki Tapınak kalesinde ise Afşin Bey gölge gibi dolaşıyordu."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`190` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor with padlocked iron barred cell doors shut tight and flickering orange wall torches.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, stark chiaroscuro orange wall-torch fire reflecting across damp blue-grey limestone flagstones and deep vaulted iron shadows.
[Shot 1] The shot begins from <Picture 1>, framing the completely empty damp vaulted medieval Templar stone dungeon corridor as the camera pushes in with small amplitude at slow speed along the slick central stone aisle. Heavy rusted iron barred cell doors stand tightly padlocked along the right masonry arches while tall iron wall torches flicker warmly, casting dancing amber streaks across wet black stone pavers and moss-dusted limestone ribs. High along the upper left wall, pale cold mountain moonlight filters faintly down through narrow barred slits onto dangling rusted iron shackles and dark weathered timber supply barrels. Thin pale curls of acrid torch smoke twist calmly under the damp stone vault ceiling as tiny glowing embers float silently down toward the puddles. Toward the closing beat the camera drifts closer toward the deepest shadowed archway at the far end of the corridor, evoking crushing medieval stone fortress confinement, biting highland chill, and silent hidden danger lurking behind locked iron bars.

overall_soundscape:
Cold echoing stone dungeon ambience carries slow rhythmic water drops splashing into damp puddles and crackling oil-soaked wall torches. Faint chilly mountain drafts rattle hanging rusted iron chains gently against damp masonry.

non_diegetic_music:
N/A
```

### Sahne 11 (01:26 – 01:34 | 8s | Base)
- **Ingredients (3):** Tapınak Kalesi Zindanı (Mekan), Afşin Bey, Turgut Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Afşin Bey (Iapetus): "Sabret Turgut. Yiğit'i de seni de bu kaleden çıkaracağım."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`277` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> (S1) is the stern 40s Seljuk intelligence master with salt-and-pepper beard wearing brown quilted leather armor under a dark brown hooded wool cloak, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Iapetus.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, stark flickering orange wall torches lighting damp limestone walls, rusted vertical iron cell bars, and deep moody blue-black vault shadows.
[Shot 1] Inside the damp torchlit vaulted Templar fortress dungeon anchored by <Picture 1>, the camera holds a tense tight medium two-shot across the rusted vertical iron cell bars and trucks left with small amplitude at slow speed. Standing outside the bars on the left wrapped in his heavy dark brown hooded wool cloak over quilted brown leather armor, disguised intelligence master <Subject 2> leans carefully close to the iron grate, keeping one watchful ear cocked toward the silent hallway while fixing piercing salt-and-pepper-framed eyes strictly right onto <Subject 3>. Kneeling inside the shadowed cell on the right wearing his worn shaggy sheepskin fur vest over dark olive-brown tunic with dark wavy hair tied back and rusted iron wrist chains resting loosely across his lap, bruised warrior <Subject 3> lifts his determined head steadily as a quiet observer meeting <Subject 2>'s gaze straight left. Warm amber torch flames behind <Subject 2>'s hood paint crisp orange rims along the cold rusted iron bars and wet rough stone masonry while drifting soot curls calmly upward. After a quick hushed opening glance toward the far vault, <Subject 2> (S1) whispers fiercely with calm disciplined assurance in Turkish: <d>[Turkish] Sabret Turgut. Yiğit'i de seni de bu kaleden çıkaracağım.</d> Hearing the quiet promise, <Subject 3> gives one faint resolute nod keeping his jaw set in unbroken faith. As the whisper settles, <Subject 2> closes his lips casting a quick cautious glance back down the empty torchlit corridor in silence.

overall_soundscape:
Low echoing stone vault stillness blends with soft flickering wall torch crackle and occasional damp water drips. Rusted iron chain links clink delicately as rough wool cloak cloth brushes quietly past cold iron bars.

non_diegetic_music:
N/A
```

### Sahne 12 (01:34 – 01:44 | 10s | Base)
- **Ingredients (3):** Tapınak Kalesi Zindanı (Mekan), Turgut Alp, Üstad Petruccio
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Turgut Alp (Fenrir): "Göklerdeki masalları bana anlatma. Benim Rabbim tektir. Elhamdülillah."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`274` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> (S1) is the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the cold calculating 50s Templar Grand Master wearing a deep crimson-and-black striped hooded robe and chainmail sleeves, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Fenrir.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, dramatic chiaroscuro amber torchlight carving deep relief across damp limestone walls, rusted iron shackles, and dark crimson robes.
[Shot 1] Inside the cold torchlit stone cell of the Templar fortress anchored by <Picture 1>, the camera pushes in with small amplitude at slow speed framing a charged medium two-shot across flickering shadows and hanging wall chains. Kneeling upright on the right in his worn shaggy sheepskin fur vest over dark olive-brown tunic with dust streaking his chiseled jaw and wrists bound in heavy rusted iron chains resting calmly forward, unbroken warrior <Subject 2> lifts his proud chin high, locking dark defiant eyes strictly left onto <Subject 3>. Standing tall on the left wearing his deep crimson-and-black striped hooded Templar robe with chainmail sleeves catching dull orange flame highlights, cold elder <Subject 3> holds both composed hands clasped lightly before his leather belt, watching as a quiet observer with calculating narrowed eyes. Wall torches along the damp vaulted arches cast warm amber reflections across wet dark flagstones while thin wisps of charcoal woodsmoke swirl calmly between both rivals. After a brief tense silent breath at the start, <Subject 2> (S1) declares hoarsely with unbroken fierce faith in Turkish: <d>[Turkish] Göklerdeki masalları bana anlatma. Benim Rabbim tektir. Elhamdülillah.</d> Through the forceful sentence his shoulders square firmly and the iron links shift slightly taut over his forearms without any sign of surrender or panic. Finishing with quiet dignity, <Subject 2> shuts his jaw holding blazing unyielding defiance straight left onto <Subject 3> in silence while orange embers rise smoothly across the cold dark stonework.

overall_soundscape:
Heavy damp stone cell silence surrounds steady crackling wall torches and faint subterranean water drips. Iron wrist chain links clink firmly against wool fabric above low resolute breaths inside the cool vault.

non_diegetic_music:
N/A
```

### Sahne 13 (01:44 – 01:53 | 9s | Base)
- **Ingredients (3):** Tapınak Kalesi Zindanı (Mekan), Üstad Petruccio, Şehzade Yiğit Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Üstad Petruccio (Sadaltager): "Bize güvenirsen büyük güç senin olur şehzade. Geleceğini iyi düşün."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`275` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> (S1) is the cold calculating 50s Templar Grand Master wearing a deep crimson-and-black striped hooded robe and chainmail sleeves, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the teenage 14-year-old Seljuk prince with messy dark hair, spotless clean face, and weathered dark grey wool cloak over belted tunic, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Sadaltager.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, warm amber candle-and-torch glow softening rough limestone fortress arches against quiet cool blue upper gallery shadows.
[Shot 1] Inside a quiet warm-torchlit stone arched upper gallery of the Templar fortress anchored by <Picture 1>, the camera holds a calm static shot framing a safe respectful medium two-shot across rough limestone masonry. Standing smoothly on the left dressed in his deep crimson-and-black striped hooded Templar robe with open gentle empty hands resting modestly before his leather belt, poised elder <Subject 2> leans very slightly forward with measured courtly warmth, keeping watchful dark eyes strictly right onto <Subject 3>. Standing upright at generous respectful distance on the right wearing his clean weathered dark grey wool cloak over belted grey-brown tunic with spotless clean face and messy dark hair, proud teenage prince <Subject 3> keeps both shoulders squared firmly and empty hands resting neatly at his belt as a quiet observer, returning an unblinking guarded gaze straight left. The stone alcove behind them stays completely empty and peaceful, lit warmly by tall flickering wall sconces casting smooth amber shadows across dark timber rafters and weathered limestone blocks while faint dust particles glow quietly in the dry air. After a calm silent pause, <Subject 2> (S1) speaks smoothly with soft sinister persuasion in Turkish: <d>[Turkish] Bize güvenirsen büyük güç senin olur şehzade. Geleceğini iyi düşün.</d> Throughout the line <Subject 3> holds his chin high without flinching, silently resisting the temptation with quiet royal dignity. When the final word fades, <Subject 2> closes his lips tilting his hooded head gently forward with patient calculating poise in silence.

overall_soundscape:
Quiet upper stone fortress gallery acoustics blend with delicate wax sconce crackle and faint mountain wind brushing high stone arrow slits. Subtle rustles of striped wool robe and calm measured breaths linger softly across the archway.

non_diegetic_music:
N/A
```

### Sahne 14 (01:53 – 02:01 | 8s | Base)
- **Ingredients (4):** Tapınak Kalesi Zindanı (Mekan), İzadora, Turgut Alp, Şehzade Yiğit Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Küçük şehzade Yiğit gururla direnirken, İzadora Turgut'un hücresine indi."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`267` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> is the striking late-20s Byzantine spy wearing a modest fitted deep-crimson and gold-embroidered court gown and matching crimson silk veil, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the teenage 14-year-old Seljuk prince with messy dark hair, spotless clean face, and weathered dark grey wool cloak over belted tunic, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, moody amber torchlight contrasting deep crimson velvet sheen against cold grey-blue dungeon stone arches and vertical iron bars.
[Shot 1] Inside the damp torchlit vaulted Templar fortress dungeon corridor anchored by <Picture 1>, the camera trucks right with small amplitude at slow speed following an approaching arrival outside the barred cell. Walking steadily left-to-right across wet dark flagstones dressed completely modestly in her fitted deep-crimson and gold-embroidered court gown and matching crimson silk veil covering her hair and shoulders, sharp-eyed noblewoman <Subject 2> glides smoothly up toward the rusted vertical iron cell bars holding her chin upright with cool bitter poise. Standing calmly farther back along the lit left stone archway in safe respectful distance wearing his weathered dark grey wool cloak over belted tunic with clean spotless face, teenage prince <Subject 3> watches intently after her, brows knitted defensively as he stays near the stone pillar. Seated inside the dim barred cell on the right wearing his worn shaggy sheepskin fur vest over dark olive-brown tunic with iron wrist chains resting quietly on his knees, proud warrior <Subject 4> raises his eyes coolly to meet <Subject 2>'s gaze straight across the iron grate. Flickering orange wall torches reflect brightly along <Subject 2>'s gold embroidery and wet floor pavers while thin curls of cool dungeon smoke lift toward the dark stone ribs. By the closing seconds <Subject 2> halts squarely outside the rusted iron bars, eyes sharpening with unspoken old grief as she stares straight into <Subject 4>'s calm stoic face across tense silence.

overall_soundscape:
Soft measured footsteps tap gently across damp stone flagstones while silk gown fabric whispers softly over iron echoes. Distant torch flame crackle and faint slow dungeon water drops complete the moody subterranean atmosphere.

non_diegetic_music:
N/A
```

### Sahne 15 (02:01 – 02:11 | 10s | Base | MotionContext `s15_s16` clip 1)
- **Ingredients (3):** Tapınak Kalesi Zindanı (Mekan), İzadora, Turgut Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** İzadora (Despina): "Babamın katillerinin soyundan geliyorsun. Yiğit'in hatırına hâlâ yaşıyorsun."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`272` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> (S1) is the striking late-20s Byzantine spy wearing a modest fitted deep-crimson and gold-embroidered court gown and matching crimson silk veil, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Despina.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, chiaroscuro orange wall-torchlight framing rusted vertical iron cell bars against cool damp limestone shadows and deep crimson silk.
[Shot 1] Outside and across the rusted iron barred cell doorway inside the vaulted Templar dungeon anchored by <Picture 1>, the camera holds an intense medium two-shot and pushes in with small amplitude at slow speed between the two figures. Standing foreground left dressed completely modestly in her fitted deep-crimson and gold-embroidered court gown and matching silk veil covering her hair and shoulders, <Subject 2> wraps one pale slender hand tightly around a cold iron bar, staring strictly right with sharp glistening hazel eyes heavy with old vengeance. Seated upright inside the shadowed stone cell on the right wearing his worn shaggy sheepskin fur vest over dark olive-brown tunic with wrist chains draped calmly in front of him, weary warrior <Subject 3> stays completely steady as a quiet observer, holding her gaze directly left with unbroken composure. Orange torch flames mounted along the wet stone pillar left paint flickering warm stripes across the iron grille and dust-moted stone floor, illuminating faint traces of pale charcoal smoke rising calmly beside them. After a brief icy opening silence, <Subject 2> (S1) speaks coldly with bitter restrained accusation in Turkish: <d>[Turkish] Babamın katillerinin soyundan geliyorsun. Yiğit'in hatırına hâlâ yaşıyorsun.</d> Her voice cuts tautly through the cool air while <Subject 3>'s dark brows soften very faintly in quiet unexpected pity rather than anger. When the words end, <Subject 2> closes her lips gripping one cold rusted iron bar firmly with trembling bitter restraint in silence.

overall_soundscape:
Taut damp stone dungeon reverberation absorbs gentle crackling wall torches and faint cool drafts past rusted iron bars. Silk sleeves brush stone quietly beneath slow measured breathing inside the echoing chamber.

non_diegetic_music:
N/A
```

### Sahne 16 (02:11 – 02:22 | 11s | Extend | MotionContext `s15_s16` clip 2)
- **Ingredients (3):** Tapınak Kalesi Zindanı (Mekan), Turgut Alp, İzadora
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Turgut Alp (Fenrir): "Hak etmeyeni öldürmek bizde yazmaz. Katili kendi dinine saygısızlarda ara."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`275` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> (S1) is the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the striking late-20s Byzantine spy wearing a modest fitted deep-crimson and gold-embroidered court gown and matching crimson silk veil, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Fenrir.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s15_s16), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless warm torchlight across cold rusted iron bars and deep crimson silk carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context across the exact same rusted iron cell grate inside the vaulted Templar dungeon anchored by <Picture 1>, the camera holds the exact matched medium two-shot in a static shot so color, lighting, and posture carry seamlessly over the join. Seated squarely inside the stone cell on the right wearing his worn shaggy sheepskin fur vest over dark olive-brown tunic with dark wavy hair tied back and rusted iron chains across his knees, steady warrior <Subject 2> shifts very slightly forward without rattling his links, fixing calm penetrating eyes straight left onto <Subject 3>. Standing outside the bars on the left in her modest fitted deep-crimson and gold-embroidered court gown and matching silk veil, <Subject 3> keeps her slender hand poised against the cold iron bar as a quiet observer, her bitter armor cracking slightly as genuine doubt flickers across her hazel eyes. Warm amber torchlight matches identically across rough limestone walls, damp dark flagstones, and floating soot particles overhead. Following a brief grounded breath, <Subject 2> (S1) answers gravely with calm piercing moral clarity in Turkish: <d>[Turkish] Hak etmeyeni öldürmek bizde yazmaz. Katili kendi dinine saygısızlarda ara.</d> During the second sentence <Subject 3>'s fingers loosen noticeably along the iron bar, her head drawing back a fraction in startled silent reflection. Once the echoes calm, <Subject 2> closes his jaw holding steady honest eyes straight left onto <Subject 3> in silence.

overall_soundscape:
Soft vaulted dungeon acoustics remain seamless across steady orange wall-torch crackle and a distant hollow water drip. Faint shifts of rusted chain links and calm quiet breaths linger through the cold stone stillness.

non_diegetic_music:
N/A
```

---

## Perde 3: Dağ Geçidinde Kara Haber ve Zindan Pazarlığı

### Sahne 17 (02:22 – 02:29 | 7s | Base | LocF0)
- **Ingredients (1):** Dağ Geçidi Kampı (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Karlı dağ geçidinde Süleyman Şah, Halep'ten gelecek tek bir haberi bekliyordu."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`174` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the rugged snowy 13th-century stone ruin arch shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, cool overcast slate-blue winter daylight contrasting sharply against bright crackling amber campfire embers beneath snow-crusted medieval stone arches.
[Shot 1] The shot begins from <Picture 1>, framing the rugged snow-covered medieval stone ruin arch camp along the steep Anatolian mountain pass as the camera pushes in with small amplitude at slow speed across frosted gravel toward the flickering hearth. Thick white winter snow blankets jagged cliff ledges and weathered stone masonry arches draped with translucent hanging icicles. Inside the sheltered stone bay foreground center, a bright stone-ringed campfire crackles briskly, sending luminous orange sparks and pale woodsmoke swirling upward into chilly grey mountain air. Tethered saddled horses stand calmly beside timber supply crates along the snowy track in the mid-background, breath puffing softly white into the winter fog while dark evergreen pines cling to steep distant slopes. Light powdery snow drifts obliquely through the overcast afternoon light across leather saddlebags and wool blankets, capturing bitter highland waiting and quiet nomadic endurance.

overall_soundscape:
Crisp cold mountain pass wind whistles gently through stone ruin arches as dry firewood pops and crackles steadily inside the glowing campfire. Soft distant snorts and shifting hooves of tethered horses echo softly through muffled winter snow.

non_diegetic_music:
N/A
```

### Sahne 18 (02:29 – 02:38 | 9s | Base | MotionContext `s18_s19` clip 1)
- **Ingredients (3):** Dağ Geçidi Kampı (Mekan), Hayme Ana, Süleyman Şah
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Hayme Ana (Gacrux): "Önce Sungur Tekin'i yitirdik. Şimdi de Ertuğrul'a bir hal olursa dayanamam beyim."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`259` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the rugged snowy 13th-century stone ruin arch shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses.
<Subject 2> (S1) is the dignified 55-year-old Kayı matriarch wearing a dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the dignified 65-year-old Kayı chieftain with full white beard, tall black fur-trimmed bork hat, dark geometric embroidered kaftan, and three brass chest medallions, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Gacrux.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, overcast slate-blue winter chill warmed gently by flickering amber campfire glow beneath snow-crusted stone arches.
[Shot 1] Beneath the snow-draped medieval stone ruin arch shelter anchored by <Picture 1>, the camera holds an intimate warm medium two-shot beside the crackling campfire and pushes in with small amplitude at slow speed. Standing protectively on the left wearing her dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, dignified matriarch <Subject 2> wraps both hands tightly around a dark wool shawl over her chest, eyes glistening brightly with suppressed maternal tears focused strictly right onto <Subject 3>. Seated squarely on a low carved wooden stool on the right wearing his tall black fur-trimmed bork hat, dark geometric embroidered kaftan with three brass medallions, and full white beard lit warmly by firelight, steady chieftain <Subject 3> listens deeply as a quiet observer, resting both weathered hands calmly upon his knees. Soft powdery snowflakes drift past icicle-hung stone ribs and tethered horses blurred softly in the winter road behind them as pale silver breath curls faintly off their collars. After a poignant silent pause, <Subject 2> (S1) speaks tearfully with trembling maternal sorrow in Turkish: <d>[Turkish] Önce Sungur Tekin'i yitirdik. Şimdi de Ertuğrul'a bir hal olursa dayanamam beyim.</d> Her chin quivers subtly as orange embers float gently past her shawl while <Subject 3>'s noble brow softens with tender shared grief. Finishing softly, <Subject 2> closes her lips gazing strictly right into <Subject 3>'s weathered eyes with glistening quiet ache in silence.

overall_soundscape:
Crackling campfire logs warm the cool muffled mountain pass stillness beneath gentle winter breeze brushing icicle edges. Soft wool shawl rustles and delicate quiet exhales blend with distant shifting horses.

non_diegetic_music:
N/A
```

### Sahne 19 (02:38 – 02:48 | 10s | Extend | MotionContext `s18_s19` clip 2)
- **Ingredients (3):** Dağ Geçidi Kampı (Mekan), Süleyman Şah, Hayme Ana
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Süleyman Şah (Charon): "Gönlünü ferah tut Hayme. Kayı yurtsuz da geleceksiz de kalmayacak."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`254` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the rugged snowy 13th-century stone ruin arch shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses.
<Subject 2> (S1) is the dignified 65-year-old Kayı chieftain with full white beard, tall black fur-trimmed bork hat, dark geometric embroidered kaftan, and three brass chest medallions, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the dignified 55-year-old Kayı matriarch wearing a dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Charon.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s18_s19), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless slate-blue winter chill and flickering amber hearthlight carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same snow-crusted stone-arch mountain camp anchored by <Picture 1>, the camera holds the exact matched medium two-shot in a static shot so firelight, drifting snowflakes, and posture remain completely unbroken. Seated squarely on the right in his tall black fur-trimmed bork hat, dark embroidered kaftan with three brass medallions, and full white beard glowing warmly from the fire, resolute chieftain <Subject 2> raises his right weathered palm slowly to clasp <Subject 3>'s trembling hand firmly, fixing deep steady compassionate eyes strictly left onto her face. Standing closely on the left in her dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, <Subject 3> exhales softly as a quiet observer, feeling quiet courage return across her damp eyes while leaning slightly toward her husband's steadfast warmth. Amber hearth sparks continue drifting upward through identical cool blue-grey overcast snowfall while tethered horses wait calmly behind the shadowed stone columns. Following a grounded paternal pause, <Subject 2> (S1) reassures gravely with deep unwavering chieftain strength in Turkish: <d>[Turkish] Gönlünü ferah tut Hayme. Kayı yurtsuz da geleceksiz de kalmayacak.</d> Through the closing words <Subject 3> nods once with gathering strength and steadies her trembling breath. After the vow lands, <Subject 2> closes his lips clasping <Subject 3>'s reassuring hand warmly beside the fire in silence.

overall_soundscape:
Steady crackling campfire embers and calm winter mountain breeze continue seamlessly across wool rustles and quiet dignified breathing. Faint distant snow wind brushes softly past the weathered stone arches.

non_diegetic_music:
N/A
```

### Sahne 20 (02:48 – 02:58 | 10s | Base)
- **Ingredients (4):** Dağ Geçidi Kampı (Mekan), Deli Demir, Süleyman Şah, Hayme Ana
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Deli Demir (Umbriel): "Gözlerimle gördüm beyim. Ertuğrul yaşıyor. Ama Halep zindanında hapistir."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`278` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the rugged snowy 13th-century stone ruin arch shelter along a steep Anatolian mountain pass with a crackling campfire and tethered horses.
<Subject 2> (S1) is the stout weathered 60-year-old master blacksmith with thick grey beard and heavy brown leather blacksmith apron over dark wool tunic, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the dignified 65-year-old Kayı chieftain with full white beard, tall black fur-trimmed bork hat, dark geometric embroidered kaftan, and three brass chest medallions, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the dignified 55-year-old Kayı matriarch wearing a dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Umbriel.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, crisp winter daylight against bright glowing amber campfire flames and swirling pale snow dust beneath weathered stone arches.
[Shot 1] Inside the snowy medieval stone-arch mountain pass shelter anchored by <Picture 1>, the camera pans right with small amplitude at slow speed framing an urgent medium-wide three-shot around the crackling orange campfire. Entering briskly from the left dusted with road snow across his heavy brown leather blacksmith apron over dark wool tunic and frosted thick grey beard, breathless veteran <Subject 2> halts sharply beside the fire pit, one calloused palm resting on his chest as he fixes pained honest eyes strictly right onto <Subject 3>. Seated upright center-right on his low camp stool wearing his tall black fur-trimmed bork hat and dark embroidered kaftan with three brass medallions, <Subject 3> leans stiffly forward as a quiet observer, gripping his knees tightly with sudden alarmed authority. Standing just behind <Subject 3> on the far right in her dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, <Subject 4> covers her parted mouth briefly with one trembling hand as a quiet observer, staring wide-eyed at <Subject 2>. Powdery snow drifts briskly across the stone threshold behind them while rising white breath puffs in the freezing dusk air. After one labored breath, <Subject 2> (S1) reports breathlessly with grave grim urgency in Turkish: <d>[Turkish] Gözlerimle gördüm beyim. Ertuğrul yaşıyor. Ama Halep zindanında hapistir.</d> The news hangs like thunder over the snow camp as <Subject 3>'s weathered face turns grimly to iron. Once finished, <Subject 2> shuts his jaw catching his frosted breath in heavy solemn silence beside the fire.

overall_soundscape:
Heavy hurried boots crunch snow gravel beside steadily crackling campfire logs and brisk winter canyon wind. Labored frosted exhales and faint leather apron creaks break sharply through the somber mountain silence.

non_diegetic_music:
N/A
```

### Sahne 21 (02:58 – 03:05 | 7s | Base | LocF0)
- **Ingredients (1):** Halep Saray Zindanı (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Halep Sarayı'nın soğuk zindanlarında ise Ertuğrul'u ağır bir pazarlık bekliyordu."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`174` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, deep moody chiaroscuro torchlight gleaming over alternating beige-and-ochre striped limestone walls and dark wet reflective flagstones.
[Shot 1] The shot begins from <Picture 1>, framing the completely empty subterranean lower Aleppo palace dungeon corridor as the camera pushes in with small amplitude at slow speed along the damp central stone pavers. Alternating striped beige-and-ochre Ayyubid limestone arches lead smoothly deeper into dark vaulted alcoves sealed behind heavy iron bars and bolted timber gates. Blazing wall-mounted oil torches cast shimmering flickering golden streaks across slick dark puddles on the stone floor while thin ribbons of charcoal smoke curl slowly across carved keystone crests overhead. Iron shackles dangle silently from rusted stone wall rings along both sides, catching pale amber specular glints from the dancing flames as faint dust hangs undisturbed in the chilly underground stillness. Toward the closing beat the camera eases steadily into the deeper shadows ahead, evoking ruthless political imprisonment, cold palace cruelty, and quiet foreboding beneath Aleppo's gilded halls.

overall_soundscape:
Hollow vaulted dungeon ambience resonates softly with crisp crackling oil wall torches and occasional echoing water droplets hitting damp stone. Faint metallic chain settles softly against cool limestone masonry.

non_diegetic_music:
N/A
```

### Sahne 22 (03:05 – 03:15 | 10s | Base | MotionContext `s22_s23` clip 1)
- **Ingredients (3):** Halep Saray Zindanı (Mekan), Nasır, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Nasır (Algenib): "Şahabettin'i bize teslim et Ertuğrul. Emir de yeni yurdunuzu hemen versin."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`264` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.
<Subject 2> (S1) is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Algenib.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, harsh flickering amber wall torchlight carving dramatic relief across striped beige-and-ochre Aleppo dungeon arches and iron chains.
[Shot 1] Inside the damp flickering torchlit Aleppo palace dungeon cell anchored by <Picture 1>, the camera holds a tight charged medium two-shot and pushes in with small amplitude at slow speed across warm orange flame shadows. Standing tall on the left wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, scheming commander <Subject 2> steps slightly closer, one gloved thumb tucked smoothly inside his leather belt while fixing cold calculating eyes strictly right onto <Subject 3>. Standing bound foreground right by heavy rusted iron wrist chains linked solidly to a rear stone wall ring, wearing his dusty torn-edge dark brown fur-trimmed leather vest with light dust and faint sweat across his brow, resolute warrior <Subject 3> keeps his back straight and head high as a quiet observer staring straight left with unbreakable scorn. Wet stone flagstones behind them catch bright orange torch streaks while pale curling smoke drifts slowly across alternating striped limestone masonry. After a calm menacing opening beat, <Subject 2> (S1) offers smoothly with cold venomous bargaining in Turkish: <d>[Turkish] Şahabettin'i bize teslim et Ertuğrul. Emir de yeni yurdunuzu hemen versin.</d> He gestures once smoothly outward with his free right palm as if laying out an easy gift while <Subject 3>'s jaw locks hard as forged iron. At the end of the line, <Subject 2> closes his lips studying <Subject 3>'s bruised defiant expression with smug expectant eyes in silence.

overall_soundscape:
Heavy echoing dungeon stone acoustics wrap tightly around crackling oil torches and faint subterranean dripping water. Subtle bronze lamellar armor creaks and soft iron chain tension underscore the cold silence between captor and captive.

non_diegetic_music:
N/A
```

### Sahne 23 (03:15 – 03:25 | 10s | Extend | MotionContext `s22_s23` clip 2)
- **Ingredients (3):** Halep Saray Zindanı (Mekan), Ertuğrul Bey, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Ertuğrul (Schedar): "İhanetle kazanılan toprak Kayılara yurt olmaz. Ancak cehennem olur."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`261` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.
<Subject 2> (S1) is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Schedar.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s22_s23), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless flickering amber torchlight over striped limestone arches and iron chains carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same torchlit Aleppo palace dungeon cell anchored by <Picture 1>, the camera holds the exact matched medium two-shot in a static shot so color balance, soot haze, and posture bridge cleanly with zero jump. Standing straight on the right bound by heavy rusted iron wrist chains against the damp limestone pillar, wearing his dusty dark brown fur-trimmed leather vest with calm fierce fire burning beneath his brows, <Subject 2> lifts his chin a fraction higher, stepping firmly forward until the iron chains draw straight and taut while staring directly left onto <Subject 3>. Standing on the left wearing burnished bronze lamellar armor and heavy dark crimson cloak, commander <Subject 3> stays rigid as a quiet observer, his smug half-smile fading swiftly into cold simmering rage across the warm flickering flame light. Alternating beige-and-ochre stone ribs, wet dark floor sheen, and rising embers remain completely consistent across the join. Following a single resolute breath, <Subject 2> (S1) answers coldly with thunderous fearless defiance in Turkish: <d>[Turkish] İhanetle kazanılan toprak Kayılara yurt olmaz. Ancak cehennem olur.</d> The sheer moral certainty of his tone holds the echoing stone cell completely captive. As the final syllable resonates down the dark vault, <Subject 2> shuts his jaw holding an unblinking razor-sharp stare straight left onto <Subject 3> in silence.

overall_soundscape:
Sharp iron chain pull rings briefly beneath steady crackling orange wall torches and hollow stone room reverberation. Slow echoing silence follows each spoken word over faint distant dripping water.

non_diegetic_music:
N/A
```

### Sahne 24 (03:25 – 03:33 | 8s | Base)
- **Ingredients (4):** Halep Sarayı Odası (Mekan), Emir El-Aziz, Halime Hatun, Leyla Hatun
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Sarayın üst odasında El-Aziz, Halime'ye müjde sandığı kara haberi getirdi."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`241` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the sunlit 13th-century Ayyubid Aleppo palace guest chamber with carved honey sandstone arches, geometric mashrabiya lattice windows, crimson silk divans, and antique brass lanterns.
<Subject 2> is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the graceful early-20s Seljuk noblewoman wearing a high-necked embroidered burgundy and gold dress and dark burgundy headscarf, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the graceful early-20s Ayyubid noblewoman wearing a modest deep emerald-green and antique-gold embroidered silk caftan and matching emerald silk headscarf, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, warm luminous afternoon sunlight slanting through geometric wooden mashrabiya lattice windows across carved honey sandstone arches and crimson silk cushions.
[Shot 1] Inside the sunlit carved-sandstone Aleppo palace guest chamber anchored by <Picture 1>, the camera trucks right with small amplitude at slow speed framing a graceful medium-wide three-shot across patterned Anatolian-Syrian carpets. Stepping warmly inside from the sunlit right archway wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, handsome young ruler <Subject 2> walks smoothly across the rug with a pleased relaxed smile focused admiringly left onto <Subject 3>. Seated modestly left-of-center propped gently against crimson-and-gold woven silk divan cushions dressed completely modestly in her high-necked embroidered burgundy dress and dark burgundy headscarf, recovering noblewoman <Subject 3> rests folded hands serenely in her lap offering polite guarded courtesy as she glances right. Standing gracefully center-right beside the carved cedar octagonal side table in her modest deep emerald-green and antique-gold embroidered silk caftan and matching emerald headscarf, attentive sister <Subject 4> watches her brother's beaming mood with quiet observant unease. Golden afternoon light rays pour past hanging antique brass lanterns illuminating drifting tiny dust motes in crisp peaceful splendor. By the final frames <Subject 2> halts politely a respectful pace before the divan, eager to impress <Subject 3> with news he mistakenly believes will please her, while <Subject 3>'s brows lift faintly in anxious curiosity.

overall_soundscape:
Tranquil sunlit Aleppo palace room acoustics mingle with faint soft footsteps across thick woven carpets and silk caftan rustles. Gentle afternoon breeze sighs faintly past carved wooden window latticework outside.

non_diegetic_music:
N/A
```

### Sahne 25 (03:33 – 03:43 | 10s | Base | MotionContext `s25_s26` clip 1)
- **Ingredients (3):** Halep Sarayı Odası (Mekan), Emir El-Aziz, Halime Hatun
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Emir El-Aziz (Achird): "Bugün keyfim çok yerinde. Kayı Beyi'nin oğlu Ertuğrul artık zindandadır!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`249` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the sunlit 13th-century Ayyubid Aleppo palace guest chamber with carved honey sandstone arches, geometric mashrabiya lattice windows, crimson silk divans, and antique brass lanterns.
<Subject 2> (S1) is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the graceful early-20s Seljuk noblewoman wearing a high-necked embroidered burgundy and gold dress and dark burgundy headscarf, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Achird.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, bright golden-hour palace sunbeams glowing over honey sandstone arches, crimson silk divan pillows, and rich emerald-gold embroidery.
[Shot 1] Inside the luminous golden-hour Aleppo palace guest chamber anchored by <Picture 1>, the camera holds a poised medium two-shot and pushes in with small amplitude at slow speed framing the sunlit divan and arched doorway. Standing gracefully on the right in his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan with hands clasped lightly before his gold-trimmed sash, confident young ruler <Subject 2> smiles warmly, fixing proud shining eyes strictly left onto <Subject 3>. Seated upright modestly on the left against crimson-and-gold silk divan cushions dressed in her high-necked embroidered burgundy dress and dark burgundy headscarf, serene noblewoman <Subject 3> waits politely as a quiet observer, calm fingers resting lightly over her folded burgundy sleeve. Slanted golden sunlight crosses the carved wooden lattice screen behind them, sparkling softly across brass hanging lanterns and crimson floor rugs filled with peaceful floating motes. After a brief gracious pause, <Subject 2> (S1) boasts warmly with proud delighted triumph in Turkish: <d>[Turkish] Bugün keyfim çok yerinde. Kayı Beyi'nin oğlu Ertuğrul artık zindandadır!</d> At the instant Ertuğrul's name leaves his lips, the color drains abruptly from <Subject 3>'s composed face and her dark eyes widen sharply in breathless silent horror. Oblivious to the shock, <Subject 2> closes his lips beaming warmly straight left toward <Subject 3> expecting admiring approval in silence.

overall_soundscape:
Warm calm sandstone chamber acoustics surround gentle silk robe rustles and subtle afternoon breeze slipping past wooden lattice windows. A sharp sudden intake of muffled breath hangs quietly across the sunlit room.

non_diegetic_music:
N/A
```

### Sahne 26 (03:43 – 03:51 | 8s | Extend | MotionContext `s25_s26` clip 2)
- **Ingredients (3):** Halep Sarayı Odası (Mekan), Halime Hatun, Emir El-Aziz
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Ertuğrul'un esir düştüğünü duyan Halime'nin yüreğine kor gibi bir ateş düştü."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`236` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the sunlit 13th-century Ayyubid Aleppo palace guest chamber with carved honey sandstone arches, geometric mashrabiya lattice windows, crimson silk divans, and antique brass lanterns.
<Subject 2> is the graceful early-20s Seljuk noblewoman wearing a high-necked embroidered burgundy and gold dress and dark burgundy headscarf, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[video continuation + reference generation] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s25_s26), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless golden-hour palace sunlight across honey sandstone arches and crimson silk divans carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same sunlit carved-sandstone Aleppo palace chamber anchored by <Picture 1>, the camera holds the matched medium two-shot and pushes in with small amplitude at slow speed gently toward the left side of the divan without jarring shifts. Seated on the left propped against crimson-and-gold silk cushions in her high-necked embroidered burgundy dress and dark burgundy headscarf, startled noblewoman <Subject 2> presses one trembling pale hand swiftly against her chest, shoulders drawing taut as a wave of sudden grief and dizzy panic fills her dark glistening eyes. Standing gracefully right in his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, <Subject 3>'s delighted smile fades quickly into puzzled concern, leaning a careful half-step forward toward her with open hands hesitant out of polite royal respect. Identical golden sunbeams continue slanting diagonally through the wooden mashrabiya screen lighting the antique hanging brass lanterns, crimson woven floor rugs, and pale drifting motes smoothly across the join. Through the closing beat <Subject 2> struggles visibly to steady her rapid breath and lowers her shaking dark gaze downward to conceal the depth of her heartbreak from the ruler standing just paces away.

overall_soundscape:
Hushed warm palace chamber stillness frames quick shallow breathing and the soft rustle of burgundy dress silk against crimson cushions. Faint distant courtyard wind whispers silently beyond the carved lattice window.

non_diegetic_music:
N/A
```

---

## Perde 4: Esma Yüzleşmesi, Kumpas ve İbrahim Kıssası

### Sahne 27 (03:51 – 03:59 | 8s | Base | NEW_REF: esma)
- **Ingredients (3):** Halep Hanı İçi (Mekan), Atabey Şahabettin, Esma
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Şehrin gizli hanında ise Atabey Şahabettin, yalancı şahit Esma'yı karşısına aldı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`222` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden doors and crimson woven kilims.
<Subject 2> is the dignified 58-year-old Ayyubid vizier with salt-and-pepper beard wearing a dark navy-and-cream silk turban and dark indigo velvet kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the mid-20s medieval palace maid wearing a modest muted-linen servant dress and light beige headscarf, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, tense warm amber oil-lantern glow illuminating dark indigo velvet, muted linen robes, and alternating limestone arches in deep night shadow.
[Shot 1] Inside the dim lantern-lit Aleppo striped-limestone caravanserai hideout anchored by <Picture 1>, the camera trucks left with small amplitude at slow speed framing an unfolding dramatic confrontation inside the shadowed stone vault. Seated upright on a low wooden stool foreground right wrapped in her modest muted-linen medieval palace servant dress and beige headscarf with wrists tied simply with loose hemp cord resting in her lap, nervous young spy <Subject 3> shifts anxiously upward as the footsteps approach, wide frightened eyes darting briefly left. Stepping steadily into the glowing pool of swaying brass lantern light from the left wearing his neatly trimmed salt-and-pepper beard, dark navy-and-cream silk turban, and dark indigo velvet kaftan with subtle gold embroidery, dignified elder vizier <Subject 2> halts squarely facing her with calm icy statesman composure. Behind both figures crimson woven kilims hang across rough limestone ledges while warm flickering flames sculpt sharp amber edges across stone ribs and weathered wooden doors. By the final seconds <Subject 2> folds both poised hands smoothly behind his back, looking squarely down at <Subject 3> with heartbreaking betrayed disappointment as silence tightens heavily across the room.

overall_soundscape:
Low quiet stone caravanserai ambience blends with slow deliberate footsteps over dusty pavers and gently swaying brass lantern chains. Soft rustling velvet robe cloth and nervous quiet shallow breathing fill the tense shadows.

non_diegetic_music:
N/A
```

### Sahne 28 (03:59 – 04:09 | 10s | Base | MotionContext `s28_s29` clip 1 | NEW_REF: esma)
- **Ingredients (3):** Halep Hanı İçi (Mekan), Esma, Atabey Şahabettin
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Esma (Callirrhoe): "Atabeyim. Ben size ihanet etmedim. Şüpheniz varsa burada öldürün beni."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`245` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden doors and crimson woven kilims.
<Subject 2> (S1) is the mid-20s medieval palace maid wearing a modest muted-linen servant dress and light beige headscarf, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the dignified 58-year-old Ayyubid vizier with salt-and-pepper beard wearing a dark navy-and-cream silk turban and dark indigo velvet kaftan, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Callirrhoe.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, moody amber brass oil-lantern glow casting deep contrasting shadows across striped limestone walls and dark indigo velvet.
[Shot 1] Inside the dim lantern-lit Aleppo striped-limestone hideout anchored by <Picture 1>, the camera holds a taut medium two-shot and pushes in with small amplitude at slow speed framing the captive servant and betrayed vizier. Seated upright foreground right on the low wooden stool wearing her modest muted-linen medieval palace servant dress and light beige headscarf with loosely bound hands lifted slightly together in pleading appeal, <Subject 2> leans eagerly forward fixing shiny tear-brimmed eyes strictly left onto <Subject 3>. Standing calmly opposite on the left in his dark navy-and-cream silk turban and dark indigo velvet kaftan with subtle gold embroidery, dignified vizier <Subject 3> stands entirely unmoved as a quiet observer, watching her calculated performance with stony disillusioned clarity. Swaying brass oil lamps overhead paint rich golden sheen across alternating ochre-and-grey limestone blocks and deep crimson woven kilims draped along the rear wall. After a trembling silent beat, <Subject 2> (S1) pleads desperately with theatrical tearful innocence in Turkish: <d>[Turkish] Atabeyim. Ben size ihanet etmedim. Şüpheniz varsa burada öldürün beni.</d> Her voice cracks carefully at the final phrase while <Subject 3> does not blink once, his salt-and-pepper brows drawing slightly lower in unfooled judgment. Finishing sharply, <Subject 2> closes her lips holding wide tear-brimmed pleading eyes strictly left onto <Subject 3> in silence.

overall_soundscape:
Hushed vaulted caravanserai room acoustics frame faint sputtering lamp wicks, subtle shifting hemp cord friction, and trembling quick breaths. Soft cloth folds rustle over the dry stone floor below the swaying lamps.

non_diegetic_music:
N/A
```

### Sahne 29 (04:09 – 04:19 | 10s | Extend | MotionContext `s28_s29` clip 2 | NEW_REF: esma)
- **Ingredients (3):** Halep Hanı İçi (Mekan), Atabey Şahabettin, Esma
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Atabey Şahabettin (Algieba): "Bırak yalanı Esma. Sarayda senden başka hangi Tapınakçılar var? Anlat."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`252` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden doors and crimson woven kilims.
<Subject 2> (S1) is the dignified 58-year-old Ayyubid vizier with salt-and-pepper beard wearing a dark navy-and-cream silk turban and dark indigo velvet kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the mid-20s medieval palace maid wearing a modest muted-linen servant dress and light beige headscarf, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Algieba.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s28_s29), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless swaying amber oil-lantern light over striped limestone walls and indigo velvet carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same dim Aleppo caravanserai chamber anchored by <Picture 1>, the camera holds the exact matched medium two-shot in a static shot so shadows, amber lamp glow, and seating remain completely consistent. Standing tall on the left in his dark navy-and-cream silk turban and dark indigo velvet kaftan with subtle gold embroidery, outraged vizier <Subject 2> steps one deliberate inch closer, unfolding his hands sharply forward in unyielding stern accusation while locking piercing furious eyes strictly right onto <Subject 3>. Seated upright on the right on the low wooden stool wearing her modest muted-linen medieval palace servant dress and beige headscarf, caught spy <Subject 3> flinches back slightly as a quiet observer, the theatrical innocence faltering briefly across her narrowed startled gaze. Warm amber lantern rays match smoothly across the crimson woven kilim, alternating stone masonry blocks, and curled oil soot overhead. Following one icy measured pause, <Subject 2> (S1) commands coldly with piercing unwavering statesman fury in Turkish: <d>[Turkish] Bırak yalanı Esma. Sarayda senden başka hangi Tapınakçılar var? Anlat.</d> His stern question strips away every ounce of pretense inside the hushed stone vault. Once silent again, <Subject 2> closes his lips towering rigidly in cold commanding stillness straight right onto <Subject 3> in silence.

overall_soundscape:
Steady muffled stone hideout tone continues smoothly over gentle oil-wick crackle and soft velvet sleeve motion. Heavy silent tension settles over faint shifting lantern chains and quiet shallow breathing.

non_diegetic_music:
N/A
```

### Sahne 30 (04:19 – 04:28 | 9s | Base)
- **Ingredients (3):** Halep Sarayı Taht Salonu (Mekan), Titus (Tüccar), Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Titus (Tüccar) (Rasalgethi): "Madenleri de tarlaları da alacağız Nasır. Ertuğrul'u yem yapıp Atabey'i yakalayacağız."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`254` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.
<Subject 2> (S1) is the disguised 30s Templar commander wrapped in coarse earth-brown wool merchant robes and travel scarf, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Rasalgethi.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, shadowed afternoon golden sunlight cutting sharply between carved striped sandstone colonnade pillars inside the grand Aleppo throne hall.
[Shot 1] Tucked softly within a shaded carved sandstone colonnade along the grand Aleppo palace throne hall anchored by <Picture 1>, the camera holds a conspiratorial medium two-shot and pushes in with small amplitude at slow speed across dramatic striped light shafts. Standing foreground left dressed in coarse earth-brown wool merchant robes and travel scarf concealing his scarred Templar commander identity, disguised agent <Subject 2> turns slightly inward toward his ally with sly patient amusement, fixing sharp cold eyes strictly right onto <Subject 3>. Standing rigidly beside the carved column on the right wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, palace commander <Subject 3> rests one gloved palm lightly atop his belt dagger as a quiet observer, watching strictly left in hushed conspiratorial accord. Beyond them in soft depth sunlit striped sandstone arches frame the distant crimson carpets and single central raised wooden throne dais across gleaming marble tiles completely empty of bystanders. After a quick watchful glance toward the distant doorway, <Subject 2> (S1) schemes smoothly with cold sinister satisfaction in Turkish: <d>[Turkish] Madenleri de tarlaları da alacağız Nasır. Ertuğrul'u yem yapıp Atabey'i yakalayacağız.</d> As the quiet plot concludes, <Subject 3> gives a single slow cold nod approving the ruthless trap. Finally <Subject 2> shuts his jaw sharing a ruthless knowing half-smile strictly right onto <Subject 3> in silence.

overall_soundscape:
Grand quiet palace marble acoustics dampen hushed conspiratorial tones beside faint distant courtyard breeze. Subtle coarse wool and bronze armor shifts ripple quietly through the shaded stone colonnade.

non_diegetic_music:
N/A
```

### Sahne 31 (04:28 – 04:38 | 10s | Base | MotionContext `s31_s32` clip 1 | NEW_REF: aykiz)
- **Ingredients (4):** Halep İbn-i Arabi Dergâhı (Mekan), İbn-i Arabi, Aykız, Gökçe Hatun
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** İbn-i Arabi (Zubenelgenubi): "Büyük düşler kuran er kişiler büyük kurbanlara razı olmalıdır evlatlarım."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`278` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the serene 13th-century Aleppo Sufi manuscript lodge and library interior with carved sandstone arches, cedar bookstands, Arabic manuscripts, and kilim rugs.
<Subject 2> (S1) is the serene 60s Sufi sage with white beard, white wrapped turban, and plain dark brown coarse wool cloak, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the early-20s Turkmen young woman wearing a traditional embroidered dark-teal nomad dress, patterned headscarf, and woven wool shawl, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the early-20s Turkic young woman with long braided dark hair under a fur-trimmed patterned cap and embroidered dark wool nomad coat, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Zubenelgenubi.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, luminous golden afternoon light pouring through sandstone arches across cedar bookstands, parchment scrolls, and warm indigo-crimson carpets.
[Shot 1] Inside the serene sunlit Aleppo Sufi manuscript lodge anchored by <Picture 1>, the camera holds a calm reverent medium-wide three-shot and pushes in with small amplitude at slow speed across warm woven carpets and floating golden dust motes. Seated calmly foreground left on a crimson woven cushion wearing his white wrapped turban, white beard, and plain dark brown coarse wool cloak, luminous sage <Subject 2> opens one steady comforting palm gently upward as he speaks directly right toward <Subject 3> and <Subject 4>. Seated attentively center-right on low carpet cushions wearing her traditional embroidered dark-teal nomad dress and patterned headscarf, grieving young woman <Subject 3> wipes one quiet tear gently away as a quiet observer, lifting hopeful aching eyes steadily left onto <Subject 2>. Seated snugly beside her on the far right wearing her fur-trimmed patterned cap and dark wool nomad coat, <Subject 4> keeps one protective gentle hand clasped over <Subject 3>'s wrist as a quiet observer, listening in hushed reverence. Warm slanted sunbeams illuminate open Arabic calligraphic manuscripts and antique hanging brass oil lamps across the carved ochre sandstone hall behind them. After a peaceful centered breath, <Subject 2> (S1) speaks serenely with warm timeless Sufi wisdom in Turkish: <d>[Turkish] Büyük düşler kuran er kişiler büyük kurbanlara razı olmalıdır evlatlarım.</d> As his rich voice fades gently, quiet solace softens the strained brows of both seated women. Finally <Subject 2> closes his lips bowing his compassionate gaze softly over both grieving young women in silence.

overall_soundscape:
Peaceful vaulted Sufi manuscript hall stillness frames delicate faint incense breeze drifting past open leather-bound pages. Soft quiet wool shifts and gentle comforted sighs linger warmly in the sunlit silence.

non_diegetic_music:
N/A
```

### Sahne 32 (04:38 – 04:46 | 8s | Extend | MotionContext `s31_s32` clip 2 | NEW_REF: aykiz)
- **Ingredients (4):** Halep İbn-i Arabi Dergâhı (Mekan), İbn-i Arabi, Aykız, Gökçe Hatun
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "İbn-i Arabi Hazreti İbrahim kıssasıyla acılı yüreklere yeniden sabır ve umut ekti."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`235` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the serene 13th-century Aleppo Sufi manuscript lodge and library interior with carved sandstone arches, cedar bookstands, Arabic manuscripts, and kilim rugs.
<Subject 2> is the serene 60s Sufi sage with white beard, white wrapped turban, and plain dark brown coarse wool cloak, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the early-20s Turkmen young woman wearing a traditional embroidered dark-teal nomad dress, patterned headscarf, and woven wool shawl, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the early-20s Turkic young woman with long braided dark hair under a fur-trimmed patterned cap and embroidered dark wool nomad coat, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.

summary:
[video continuation + reference generation] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s31_s32), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless luminous golden light across carved sandstone arches and woven carpets carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same sunlit Aleppo Sufi manuscript lodge anchored by <Picture 1>, the camera holds the matched calm medium-wide three-shot and pulls out very gently with small amplitude at slow speed framing peaceful spiritual resolve. Seated foreground left in his white wrapped turban and plain dark brown coarse wool cloak, <Subject 2> lowers his open blessing hand serenely onto his knee, watching both young women with gentle luminous stillness. Seated center-right wearing her dark-teal embroidered nomad dress and patterned headscarf, <Subject 3> draws a long steadying breath, wiping the last trace of dampness cleanly from her cheek and lifting her chin with quiet newly awakened endurance. Beside her far right in her fur-trimmed patterned cap and dark wool nomad coat, <Subject 4> nods tenderly squeezing <Subject 3>'s fingers firmly in unspoken sisterhood. Golden dust motes continue glowing identically inside the slanted window beams over leather-bound manuscripts, carved cedar bookstands, and deep crimson rugs with zero shift in lighting or palette. Through the final seconds soft curls of faint pale incense drift gracefully upward past the sage's shoulder, sealing a tranquil island of faith amid mounting danger outside the stone walls.

overall_soundscape:
Tranquil sunlit stone lodge reverberation remains unbroken beneath soft fluttering distant courtyard leaves and delicate faint cloth rustles. Quiet calm breathing settles peacefully across the shadowed manuscript arches.

non_diegetic_music:
N/A
```

### Sahne 33 (04:46 – 04:55 | 9s | Base)
- **Ingredients (3):** Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Emir El-Aziz (Achird): "Esma saraydan kaçırılmış! Bütün Halep'i kapı kapı arayın Nasır!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`254` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.
<Subject 2> (S1) is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Achird.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, bright late-afternoon sunlight slashing sharply across striped sandstone arches, gleaming marble tiles, and deep crimson palace carpets.
[Shot 1] Inside the grand Aleppo palace throne hall anchored by <Picture 1>, the camera pushes in with small amplitude at fast speed framing a stormy confrontation across the raised wooden throne dais and crimson carpets. Rising abruptly off the sole central carved wooden throne on the left wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, furious young ruler <Subject 2> strides down one dais step pointing sharply right with blazing eyes fixed squarely onto <Subject 3>. Standing tense foreground right wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, rattled commander <Subject 3> bows his head slightly in tight guarded deference as a quiet observer, gloved hands locked rigidly behind his belt concealing cold inner panic. Two unreferenced bronze-armored palace sentries stand silently upright far back beside the striped sandstone columns framing the grand empty marble space. Warm late-afternoon rays cut diagonally across suspended brass chandeliers lighting swirling specks of dust above the polished floor. Without hesitation, <Subject 2> (S1) commands furiously with explosive royal outrage in Turkish: <d>[Turkish] Esma saraydan kaçırılmış! Bütün Halep'i kapı kapı arayın Nasır!</d> His angry voice echoes loudly against the lofty stone arches while <Subject 3>'s jaw clenches tight beneath his bowed chin. Once quiet again, <Subject 2> shuts his jaw glaring fiercely down onto bowed <Subject 3> amidst breathless marble stillness in silence.

overall_soundscape:
Booming royal command echoes fiercely through towering sandstone arches over brisk footsteps down wooden dais steps. Subtle bronze armor clinks sharply as hushed palace tension settles abruptly over the polished marble floor.

non_diegetic_music:
N/A
```

### Sahne 34 (04:55 – 05:03 | 8s | Base | MotionContext `s34_s35` clip 1)
- **Ingredients (3):** Halep Saray Zindanı (Mekan), Titus, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Zindana inen Titus, Ertuğrul'un karşısında zaferini kutladığını sandı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`237` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.
<Subject 2> is the vengeful 30s Templar commander with weathered scarred face wearing chainmail beneath a dirty white red-cross surcoat, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, harsh flickering orange wall torches illuminating alternating striped Aleppo limestone arches, rusted iron chains, and damp floor reflections.
[Shot 1] Inside the damp torchlit Aleppo palace dungeon cell anchored by <Picture 1>, the camera trucks right with small amplitude at slow speed framing two bitter mortal enemies locked face-to-face across crackling orange firelight. Entering smugly foreground left wearing weathered chainmail beneath his dirty white red-cross Templar surcoat with scarred cheek glistening dimly in amber flame light, ruthless commander <Subject 2> stops two paces away crossing both gauntleted arms casually across his chest while smiling cruelly strictly right onto <Subject 3>. Standing tall on the right bound at both wrists by heavy rusted iron chains anchored into the damp striped stone wall, wearing his dust-smeared dark brown fur-trimmed leather vest with intense calm fury across his brow, <Subject 3> lifts his chin slowly locking razor-sharp unblinking dark eyes strictly left onto <Subject 2>. Glowing orange wall torches mounted beside the heavy barred alcove paint bright dancing streaks along wet dark flagstones while thin wisps of charcoal smoke drift quietly upward. Through the middle seconds <Subject 2> steps slightly closer savoring the sight of his rival chained, tilting his scarred head mockingly. By the closing frame <Subject 3>'s fingers curl quietly into iron-hard fists behind the taut chains, silent storm gathering fiercely in his unyielding stare.

overall_soundscape:
Heavy booted footsteps splash briefly through damp floor puddles beside sharp crackling wall torches and echoing stone vault stillness. Creaking chainmail and tense heavy iron link settling underscore the silent hatred between both warriors.

non_diegetic_music:
N/A
```

### Sahne 35 (05:03 – 05:12 | 9s | Extend | MotionContext `s34_s35` clip 2)
- **Ingredients (3):** Halep Saray Zindanı (Mekan), Ertuğrul Bey, Titus
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Ertuğrul (Schedar): "Bize yaptıklarını asla unutmayacağım Titus. Seni affetmeyeceğim!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`250` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.
<Subject 2> (S1) is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the vengeful 30s Templar commander with weathered scarred face wearing chainmail beneath a dirty white red-cross surcoat, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Schedar.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s34_s35), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless flickering amber torchlight over striped limestone arches and rusted iron chains carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same torchlit Aleppo palace dungeon cell anchored by <Picture 1>, the camera holds the matched tight medium two-shot and pushes in very gently with small amplitude at slow speed without cut or exposure shift. Standing straight on the right bound tightly by heavy rusted iron wrist chains against the damp striped stone arch, <Subject 2> thrusts his shoulders sharply forward pulling the rusted wall chains taut with explosive restrained strength, locking blazing unblinking dark eyes strictly left onto <Subject 3>. Standing opposite on the left in chainmail and dirty white red-cross Templar surcoat, scarred commander <Subject 3> drops his smug grin a fraction as a quiet observer, tense jaw stiffening slightly under the sheer force of <Subject 2>'s vow. Matching orange wall-torch reflections shimmer smoothly across wet flagstones, dust motes, and drifting pale smoke overhead. After a brief fierce pull on the iron links, <Subject 2> (S1) vows hoarsely with searing lethal fury in Turkish: <d>[Turkish] Bize yaptıklarını asla unutmayacağım Titus. Seni affetmeyeceğim!</d> Every syllable rings sharply down the cold stone vault as orange sparks rise beside his clenched brow. Once finished, <Subject 2> shuts his jaw glaring straight left with blazing unforgettable hatred while flames flicker across his brow in silence.

overall_soundscape:
Clangorous heavy iron chain rattle leads into searing stone-echoed vows over steadily crackling orange wall torches. Distant hollow water drops and deep tense breathing fade slowly into echoing subterranean stillness.

non_diegetic_music:
N/A
```

---

## Perde 5: Ay Kutluk'un Fedakârlığı, Kaçış ve Nasır'ı Kıstırma

### Sahne 36 (05:12 – 05:19 | 7s | Base | LocF0)
- **Ingredients (1):** Halep Hanı İçi (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Akşam çökerken Nasır'ın birlikleri hanın etrafındaki bütün sokakları kuşattı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`180` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the 13th-century medieval Aleppo striped-limestone caravanserai courtyard and lantern-lit arched stone chamber with wooden doors and crimson woven kilims.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, deep indigo twilight sky clashing dramatically against warm amber swaying brass oil lanterns inside alternating striped Aleppo limestone arches.
[Shot 1] The shot begins from <Picture 1>, framing the quiet empty lantern-lit Aleppo striped-limestone caravanserai courtyard at dusk as the camera pushes in with small amplitude at slow speed across shadowed stone flagstones toward the heavy iron-studded wooden street gate. Warm orange oil lanterns sway gently beneath carved ochre-and-grey limestone arches, throwing elongated flickering reflections over stacked wooden supply crates and crimson woven kilims draped along the rear bench. Above the courtyard walls, the deep indigo twilight sky dims steadily behind silhouetted stone battlements while a brisk evening breeze pushes stray wisps of straw and dry ochre dust across the threshold. Faint warm glows flicker softly along narrow upper corridor windows as long deep shadows stretch slowly across every corner alcove. Toward the final seconds the camera holds toward the barred wooden street doorway, conveying breathless dusk silence right before armed palace patrols breach the peaceful hideout.

overall_soundscape:
Cool twilight courtyard ambience carries gentle evening wind rustling dry straw and faint swaying brass lantern chains. Far beyond the thick timber gate, muffled rhythmic marching boots approach faintly down limestone alleys.

non_diegetic_music:
N/A
```

### Sahne 37 (05:19 – 05:28 | 9s | Base | Bunny@0.30)
- **Ingredients (2):** Halep Sokakları ve Saray Avlusu (Mekan), Bamsı Beyrek
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.30` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — saf aksiyon)
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`276` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with rounded domes.
<Subject 2> is the broad-shouldered late-20s warrior with thick braided black beard, fur-shouldered plated brown leather armor, and twin curved swords, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, fiery dusk torchlight flashing across warm ochre sandstone courtyard walls, dusty cobblestones, and leaping steel sparks.
[Shot 1] Inside the twilight sandstone alley courtyard of Aleppo anchored by <Picture 1> lit by glowing orange wall torches against cool indigo dusk shadows, the camera shakes slightly while performing a tracking shot with small amplitude across fast grounded PG-13 medieval combat. Positioned cleanly left-of-center wearing broad-shouldered fur-trimmed plated brown leather armor with thick braided black beard flying sharply, sole referenced warrior <Subject 2> charges forward swinging both gleaming curved Turkish swords to confront two unreferenced helmeted bronze-armored Aleppo palace guards standing directly opposite on the right side with crisp left-right separation and minimal air haze. At the opening beat <Subject 2> catches the nearest guard's curved blade overhead with his left sword in an erupting shower of bright golden sparks, pivots powerfully right, and drives a sharp flat-blade deflection that knocks the spear shaft clean aside from the second guard's hands. Through the middle seconds <Subject 2> steps dynamically inside both unreferenced guards' reach, landing a heavy solid shoulder check that sends the first armored soldier crashing sideways into stacked wooden crates while sweeping his second sword upward to parry the second guard's lunge in brilliant metallic sparks. Driving a forceful boot push against the second guard's bronze breastplate, <Subject 2> knocks him sprawling backward across the dusty stone pavers. By the closing beat both unreferenced guards struggle groaning on the cobblestones while <Subject 2> drops briefly into an alert combat stance breathing hard, glancing swiftly down the narrow limestone arch toward the escape route.

overall_soundscape:
Ringingly sharp curved-steel clashes and metallic spark snaps burst continuously over pounding boots and clattering bronze armor. Splintering wooden crates crash loudly beside fierce warrior exhales echoing down sandstone walls.

non_diegetic_music:
N/A
```

### Sahne 38 (05:28 – 05:36 | 8s | Base | Bunny@0.30)
- **Ingredients (2):** Halep Sokakları ve Saray Avlusu (Mekan), Doğan Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.30` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Doğan Atabey'i koruyup çıkarken, sadık yiğitler canı pahasına geçidi tuttu."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`231` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century medieval Aleppo limestone fortress courtyard and arched sandstone street with rounded domes.
<Subject 2> is the alert mid-20s scout warrior with short beard, rugged brown fur-trimmed leather armor, and recurve bow and quiver, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, high-contrast dusk torchlight cutting amber pools across warm ochre sandstone lane arches and deep cobalt evening shadows.
[Shot 1] Along the narrow dusk-lit arched Aleppo sandstone lane anchored by <Picture 1>, the camera tracks backward with small amplitude at medium speed keeping sole referenced scout <Subject 2> foreground left with crisp visibility and minimal air haze. Wearing rugged fur-trimmed brown leather armor and short trimmed beard glowing faintly with torchlight, <Subject 2> sprints smoothly three paces backward toward the shadowed exit arch while smoothly lifting his curved wooden recurve bow across his chest and drawing a feathered wooden arrow cleanly to his cheek. Directly down the opposite right end of the torchlit alley, two unreferenced helmeted bronze-armored Aleppo palace guards charge forward brandishing steel scimitars behind a single brave unreferenced bearded Turkic rear guard holding the narrow archway bottleneck with raised round shield. At the middle beat <Subject 2> looses his arrow cleanly straight past the doorway edge, shattering a wall-mounted clay lantern into golden flying sparks directly in front of the charging armored pursuers, stalling their advance in startled confusion. By the final frames <Subject 2> slips smoothly back around the carved stone corner gripping his bow tightly, glancing one brief fierce loyal moment back toward the glowing spark-strewn archway before disappearing cleanly into the dusk shadows.

overall_soundscape:
Crisp bowstring twang cuts through rushing dusk footsteps and clanging armor echoes along narrow stone arches. A shattering terracotta oil lantern bursts with fiery crackle over urgent muffled battle shouts.

non_diegetic_music:
N/A
```

### Sahne 39 (05:36 – 05:44 | 8s | Base)
- **Ingredients (2):** Halep Saray Zindanı (Mekan), Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Saray içindeki gizli bir dost kapıyı açınca, Ertuğrul gölge gibi karanlığa süzüldü."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`224` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.
<Subject 2> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, low-key flickering orange wall torches throwing sharp golden edges over alternating striped Aleppo limestone arches and deep charcoal shadows.
[Shot 1] Inside the damp shadowed Aleppo lower palace dungeon corridor anchored by <Picture 1>, the camera tracks forward with small amplitude at slow speed framing a hushed midnight escape beside rusted iron cell bars. At the opening beat the heavy iron-barred cell door on the left swings quietly inward as a lone unreferenced hooded loyal palace servant holds a large forged iron key ring steady inside the shadow, stepping gracefully aside to clear the exit. Stepping swiftly forward out of the dim cell wearing his dust-smeared dark brown fur-trimmed leather vest and studded leather bracers with unchained free wrists, focused warrior <Subject 2> accepts a salvaged curved Turkish saber passed discreetly by the silent servant in one smooth practiced grip. Pausing a sharp attentive beat beside the damp limestone pillar, <Subject 2> listens intently down the flickering torch-lined corridor ahead, eyes narrowing like a hunting hawk in warm amber flame glow. By the closing seconds <Subject 2> flashes one silent appreciative nod toward the retreating shadowed ally and moves smoothly along the right striped wall into the deep vault ahead, holding his curved blade close beside his thigh ready for ambush.

overall_soundscape:
Soft oiled iron hinge creak and tiny key ring jingle break quietly over hollow dungeon water drips and crackling wall torches. Swift quiet boots glide over wet stone flagstones beside subtle steel-hilt grip friction.

non_diegetic_music:
N/A
```

### Sahne 40 (05:44 – 05:53 | 9s | Base | Bunny@0.30)
- **Ingredients (2):** Halep Saray Zindanı (Mekan), Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.30` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Koridorda önünü kesen muhafızları yararak Nasır'ın odasına doğru ilerledi."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`246` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.
<Subject 2> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, kinetic flickering torchlight gleaming sharply off wet striped limestone floors, steel blades, and golden bursting sparks.
[Shot 1] Inside the torchlit vaulted striped-limestone Aleppo lower palace corridor anchored by <Picture 1>, the camera shakes slightly while performing a tracking shot with small amplitude directly ahead of sole referenced hero <Subject 2> in grounded PG-13 medieval swordplay with crisp left-right separation and minimal air haze. Advancing rapidly down the wet central flagstones from the left wearing dust-marked dark brown fur-trimmed leather armor and gripping his curved Turkish saber, <Subject 2> meets two unreferenced bronze-armored Aleppo palace guards rushing in cleanly from the opposite right archway holding spear and curved scimitar. At the opening clash <Subject 2> pivots swiftly left, deflecting the forward spear shaft sharply downward into a wall torch shower of orange embers and driving his shoulder hard against the spearman's ribs to spin him slamming into the striped stone pillar. Instantly turning cleanly back right, <Subject 2> locks his curved saber violently against the second guard's overhead scimitar strike in a sharp ring of bright golden sparks, then executes a solid boot kick into the guard's bronze breastplate knocking him sliding onto the wet flagstones. By the closing beat both unreferenced guards lie dazed along the damp stone floor while <Subject 2> clears the archway in unbroken stride, sprinting briskly up toward the dimly lit sandstone stairwell leading to Nasır's upper chamber.

overall_soundscape:
Sharp steel-on-steel blade clashes burst over wooden spear clatter, splashing wet boots, and heavy armored falls against stone pavers. Crackling oil wall torches echo tightly along steady hurried warrior breathing.

non_diegetic_music:
N/A
```

### Sahne 41 (05:53 – 06:03 | 10s | Base | MotionContext `s41_s42_s43` clip 1)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Ertuğrul Bey, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Ertuğrul (Schedar): "Kim olduğunu herkes bilecek Nasır. O dilinin mührünü kıracağım!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`262` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> (S1) is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Schedar.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, deep midnight blue moonlight filtering faintly through lattice screens against dramatic flickering amber oil-lamp shadows inside the carved sandstone chamber.
[Shot 1] Inside the shadowed midnight candlelit Aleppo palace chamber anchored by <Picture 1>, the camera holds a razor-taut medium two-shot and pushes in with small amplitude at slow speed framing an explosive surprise confrontation beside the carved cedar table. Standing commanding foreground left wearing dust-flecked dark brown fur-trimmed leather armor and studded bracers with fiery composure etched across his jaw, <Subject 2> holds the gleaming flat steel of his curved Turkish saber angled diagonally just inches from the collar edge of <Subject 3>'s bronze breastplate, locking ruthless dark eyes strictly right onto <Subject 3>. Backed squarely against the carved honey-sandstone arch pillar on the right wearing burnished bronze lamellar armor and heavy dark crimson cloak, startled commander <Subject 3> freezes rigidly as a quiet observer with pale tense cheeks and wide alarmed eyes caught completely off guard. Warm amber brass oil lamps flicker softly against cool indigo lattice shadows stretching across crimson rugs and carved wall niches overhead. After a breathless silent lock, <Subject 2> (S1) confronts coldly with razor-sharp blazing intensity in Turkish: <d>[Turkish] Kim olduğunu herkes bilecek Nasır. O dilinin mührünü kıracağım!</d> The steel blade catches one sharp gleam of lamp fire barely trembling a millimeter as <Subject 3>'s throat swallows tensely beneath the threat. Ending cleanly, <Subject 2> holds his curved blade gleaming steady beside <Subject 3>'s bronze collar with unblinking lethal resolve in silence.

overall_soundscape:
Taut quiet midnight stone palace room stillness wraps around soft flickering brass lamp wicks and crisp metallic steel hum. Tight nervous breaths and faint shifting bronze armor creaks echo sharply across the dim chamber.

non_diegetic_music:
N/A
```

### Sahne 42 (06:03 – 06:13 | 10s | Extend | MotionContext `s41_s42_s43` clip 2)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Nasır, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Nasır (Algenib): "Bana bir şey olursa Halime de Yiğit de Turgut da ölür Ertuğrul."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`261` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> (S1) is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Algenib.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s41_s42_s43), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless midnight indigo moonlight and amber brass lamp shadows carried forward cleanly from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same midnight candlelit Aleppo palace chamber anchored by <Picture 1>, the camera holds the matched tight medium two-shot in a static shot so color balance, flickering lamp glow, and blade alignment carry smoothly without seam or flicker. Backed squarely against the carved sandstone arch pillar on the right in burnished bronze lamellar armor and dark crimson cloak, cornered commander <Subject 2> slowly recovers his cold venomous arrogance, lifting his chin subtly despite the gleaming saber hovering near his collar and locking mocking dark eyes strictly left onto <Subject 3>. Standing commanding foreground left in dusty dark brown fur-trimmed leather armor gripping his curved saber firm and steady, <Subject 3> stays rigid as a quiet observer, his jaw clenching noticeably as the chilling threat lands squarely across his chest. Amber flame reflections hold steady along the curved steel blade edge and carved wooden lattice shadows across the crimson carpet. Following one slow calculated exhale, <Subject 2> (S1) retorts coldly with icy venomous composure in Turkish: <d>[Turkish] Bana bir şey olursa Halime de Yiğit de Turgut da ölür Ertuğrul.</d> Through the final name <Subject 3>'s knuckles whiten fiercely along his leather saber wrap as cold calculation overrides impulse. Finally <Subject 2> closes his lips curling a faint cruel confident smile strictly left toward <Subject 3> in silence.

overall_soundscape:
Hushed midnight chamber acoustics remain unbroken across gentle oil-wick flutter and cool distant palace night breeze. Soft leather hilt creak and slow measured breathing cut cleanly through the suffocating silence.

non_diegetic_music:
N/A
```

### Sahne 43 (06:13 – 06:23 | 10s | Extend | MotionContext `s41_s42_s43` clip 3)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Ertuğrul Bey, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Ertuğrul (Schedar): "Bunu yaptıranları teşhir edeceğim. Sonra seni kendi ellerimle öldüreceğim Nasır!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`248` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> (S1) is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Schedar.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 3 of chain s41_s42_s43), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless midnight indigo shadows and amber lamp glow carried cleanly across the third linked clip of the raw latent motion chain.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context as the third linked beat inside the exact same midnight candlelit Aleppo palace chamber anchored by <Picture 1>, the camera holds the exact matched medium two-shot and pushes in with small amplitude at slow speed tightening onto both rivals' eyes with unbroken lighting continuity. Standing commanding foreground left in dusty dark brown fur-trimmed leather armor, <Subject 2> absorbs the blackmail with iron self-control, drawing his fierce brow razor-low while fixing blazing unforgettable eyes strictly right onto <Subject 3>. Pinned against the sandstone arch pillar on the right in burnished bronze lamellar armor and dark crimson cloak, <Subject 3> watches warily as a quiet observer, his smug confidence chilling slightly beneath the sheer terrifying conviction radiating from <Subject 2>'s gaze. Warm brass lamp flames reflect continuously across the curved forged steel edge, crimson wool rug, and dark blue night window lattice. After a brief lethal silent pause, <Subject 2> (S1) swears hoarsely with thunderous icy vow in Turkish: <d>[Turkish] Bunu yaptıranları teşhir edeceğim. Sonra seni kendi ellerimle öldüreceğim Nasır!</d> As the vow finishes echoing softly off the carved masonry, <Subject 2> lowers his saber one sharp inch holding a burning unforgettable glare before stepping back in silence ready to vanish into the darkened corridor.

overall_soundscape:
Consistent midnight stone room tone underlines faint flickering brass lamps and subtle armor leather tension. Crisp measured steel lowering echoes softly ahead of quiet purposeful boot steps retreating onto carpet.

non_diegetic_music:
N/A
```

### Sahne 44 (06:23 – 06:32 | 9s | Base | MotionContext `s44_s45` clip 1)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Leyla Hatun, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Çanlar çalıp muhafızlar koşuşurken, prenses Leyla Ertuğrul'u gizli odasına çekti."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`214` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> is the graceful early-20s Ayyubid noblewoman wearing a modest deep emerald-green and antique-gold embroidered silk caftan and matching emerald silk headscarf, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, tense hushed midnight candlelight slicing warmly across deep emerald silk, dark leather armor, and blue-shadowed sandstone arches.
[Shot 1] Inside the darkened candlelit Aleppo palace side chamber anchored by <Picture 1>, the camera trucks left with small amplitude at slow speed framing a breathless midnight rescue just past the heavy arched cedar doorway. Dressed modestly in her deep emerald-green and antique-gold embroidered silk palace caftan and matching emerald silk headscarf, courageous young princess <Subject 2> pulls the wooden door briskly inward from the right as distant flickering corridor alarm shadows sweep past outside, gently guiding <Subject 3> across the thick woven rug into the quiet alcove. Slipping smoothly inside wearing battle-dusted dark brown fur-trimmed leather armor gripping his sheathed curved saber hilt, alert warrior <Subject 3> turns sharply beside the sandstone arch listening tensely as hurried muffled footsteps rush past down the far outer hallway. Warm amber glow from a single brass oil lamp highlights <Subject 2>'s earnest steady eyes while cool indigo moonlight filters faintly through carved latticework behind the crimson divan. Once the exterior footsteps fade faintly away, <Subject 2> slides the quiet brass door latch softly home and turns back calmly toward <Subject 3> in hushed shared stillness.

overall_soundscape:
Soft rapid footsteps enter onto thick carpets followed by a hushed wooden door closure and subtle brass latch click. Faint distant armored palace guards rush far beyond the thick carved sandstone wall over gentle flickering lamp crackle.

non_diegetic_music:
N/A
```

### Sahne 45 (06:32 – 06:41 | 9s | Extend | MotionContext `s44_s45` clip 2)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Leyla Hatun, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Leyla Hatun (Erinome): "Burada güvendesin. Dayım Şahabettin'in dostu benim de dostumdur."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`236` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> (S1) is the graceful early-20s Ayyubid noblewoman wearing a modest deep emerald-green and antique-gold embroidered silk caftan and matching emerald silk headscarf, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Erinome.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s44_s45), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless midnight candlelight across emerald silk and blue-shadowed sandstone arches carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same quiet candlelit Aleppo palace side chamber anchored by <Picture 1>, the camera holds the matched medium two-shot in a static shot so candlelight color, shadow contrast, and posture bridge cleanly. Standing gracefully foreground left dressed completely modestly in her deep emerald-green and antique-gold embroidered silk caftan and matching emerald silk headscarf, poised princess <Subject 2> folds both calm hands serenely before her waist while keeping clear honest hazel eyes fixed strictly right onto <Subject 3>. Standing opposite on the right in dust-streaked dark brown fur-trimmed leather armor, watchful warrior <Subject 3> relaxes his tensed shoulders a fraction as a quiet observer, studying her sincere composure with guarded growing respect. Warm amber lamp glow shimmers smoothly across carved honey-sandstone walls, crimson silk cushions, and dark blue lattice moonlight matching the preceding clip identically. Following one hushed listening breath, <Subject 2> (S1) whispers steadily with calm noble courage in Turkish: <d>[Turkish] Burada güvendesin. Dayım Şahabettin'in dostu benim de dostumdur.</d> Her steady loyalty surprises <Subject 3>, softening the harsh tension lining his brow. Once silent, <Subject 2> closes her lips holding sincere trustworthy hazel eyes strictly right onto <Subject 3> in silence.

overall_soundscape:
Hushed midnight room reverberation continues smoothly beneath gentle lamp-wick hiss and faint distant palace echoes outside the latched door. Soft silk caftan rustles and calm steady breathing settle into quiet sanctuary stillness.

non_diegetic_music:
N/A
```

---

## Perde 6: Turgut'un Vasiyeti, Oba Gerilimi ve Süleyman Şah Resti

### Sahne 46 (06:41 – 06:48 | 7s | Base | LocF0)
- **Ingredients (1):** Halep Saray Zindanı (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Nasır bütün saray kapılarını kilitledi. Ertuğrul'un kaçışını El-Aziz'den gizledi."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`165` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the 13th-century Ayyubid Aleppo striped beige-and-ochre limestone lower palace dungeon corridor with iron-barred alcoves, hanging chains, orange wall torches, and wet reflective flagstones.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, deep midnight orange wall torches shining sharply over wet reflective dark stone flagstones and iron-barred striped sandstone arches.
[Shot 1] The shot begins from <Picture 1>, framing the completely empty midnight Aleppo striped-limestone lower palace corridor as the camera pushes in with small amplitude at slow speed past locked iron-barred cell alcoves and shadowed arches. An empty cell gate stands ajar on the right with loose iron chains draped quietly across slick black floor stones glowing amber in flickering torchlight. Farther down the striped beige-and-ochre sandstone vault, tall heavy wooden exit doors remain tightly barred with thick oak beams, sealing every escape inside hushed midnight dread. Thin drifting wisps of charred lamp smoke curl slowly toward carved keystones while tiny orange sparks dance briefly above wet stone reflections. Through the final frames the camera rests quietly on the empty opened chains, capturing the secret alarm rippling silently behind Aleppo's gilded palace walls.

overall_soundscape:
Hollow midnight dungeon corridor tone surrounds crackling wall torches and faint rhythmic water drops into dark puddles. Distant heavy oak door bolts thud softly far down the stone vault before fading into tense quiet.

non_diegetic_music:
N/A
```

### Sahne 47 (06:48 – 06:58 | 10s | Base | MotionContext `s47_s48` clip 1)
- **Ingredients (3):** Tapınak Kalesi Zindanı (Mekan), Turgut Alp, Afşin Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Turgut Alp (Fenrir): "Aykız'ı bul Afşin Bey. Onu çok sevdiğimi söyle."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`250` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> (S1) is the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 40s Seljuk intelligence master with salt-and-pepper beard wearing brown quilted leather armor under a dark brown hooded wool cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Fenrir.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, poignant stark orange torchlight edging wet stone arches, rusted vertical iron bars, and deep indigo-black fortress shadows.
[Shot 1] Inside the damp torchlit vaulted Templar fortress dungeon anchored by <Picture 1>, the camera holds an aching close-medium two-shot through the rusted vertical iron cell bars and pushes in with small amplitude at slow speed. Kneeling heavily inside the cell on the right wearing his worn shaggy sheepskin fur vest over dark olive-brown tunic with dark wavy hair tied back, light dust across his tired face, and iron wrist chains resting loosely against his knees, weary warrior <Subject 2> looks deeply left with glistening heartfelt devotion fixed squarely onto <Subject 3>. Crouched carefully outside the iron bars on the left wrapped in his heavy dark brown hooded wool cloak over quilted brown leather armor, disguised intelligence master <Subject 3> cradles a small wooden water cup quietly near the grate as a quiet observer, eyes shining with grim brotherly compassion. Warm amber wall torch glow outlines both men cleanly against cold wet limestone masonry and pale rising wisps of dungeon smoke. After one labored tender breath, <Subject 2> (S1) whispers tenderly with heartbreaking exhausted devotion in Turkish: <d>[Turkish] Aykız'ı bul Afşin Bey. Onu çok sevdiğimi söyle.</d> Every word carries quiet dignity and fierce unyielding love through physical exhaustion. As silence settles, <Subject 2> closes his lips bowing his weary dust-streaked head slightly against the cold iron grate in silence.

overall_soundscape:
Soft hushed stone dungeon reverberation frames steady crackling orange wall torches and slow subterranean water drips. Faint rusted iron links clink softly against wool fabric over tender tired breathing.

non_diegetic_music:
N/A
```

### Sahne 48 (06:58 – 07:07 | 9s | Extend | MotionContext `s47_s48` clip 2)
- **Ingredients (3):** Tapınak Kalesi Zindanı (Mekan), Afşin Bey, Turgut Alp
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Afşin Bey (Iapetus): "Bunları Aykız'a sen söyleyeceksin. Söz veriyorum. Çıkacaksın buradan."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`256` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the damp 13th-century Knights Templar fortress vaulted stone dungeon corridor lit by flickering orange wall torches.
<Subject 2> (S1) is the stern 40s Seljuk intelligence master with salt-and-pepper beard wearing brown quilted leather armor under a dark brown hooded wool cloak, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the tall muscular late-20s warrior with tied-back dark wavy hair, short trimmed beard, dark olive-brown tunic, and worn shaggy sheepskin fur vest, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Iapetus.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s47_s48), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless flickering torchlight over rusted vertical iron bars and wet stone vaults carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context across the exact same rusted vertical iron cell bars inside the vaulted Templar dungeon anchored by <Picture 1>, the camera holds the exact matched close-medium two-shot in a static shot so warm flame light and shadow depth flow uninterrupted. Crouched firmly outside the iron grate on the left wrapped in his heavy dark brown hooded wool cloak over quilted brown leather armor, fierce intelligence master <Subject 2> reaches one steady calloused palm cleanly through the gap to grip <Subject 3>'s tired forearm firmly, locking blazing determined eyes strictly right onto his brother-in-arms. Kneeling inside the shadowed cell on the right wearing his shaggy sheepskin fur vest over dark olive-brown tunic, weary warrior <Subject 3> raises his glistening chin steadily as a quiet observer, quiet hope stirring faintly inside his exhausted eyes. Warm orange torch rays and floating soot stay perfectly consistent over damp limestone ribs and iron wall rings across the join. Following a resolute silent breath, <Subject 2> (S1) swears fiercely in a hushed unwavering vow in Turkish: <d>[Turkish] Bunları Aykız'a sen söyleyeceksin. Söz veriyorum. Çıkacaksın buradan.</d> Through the closing word <Subject 3> nods once subtly taking strength from the oath. Finally <Subject 2> closes his jaw clasping <Subject 3>'s wrist briefly through the bars with fierce brotherhood in silence.

overall_soundscape:
Echoing vaulted dungeon stillness flows seamlessly beneath crackling wall torches and gentle wet stone drips. Subtle wool cloak rustles and light iron link taps underscore the firm brotherly grip across the bars.

non_diegetic_music:
N/A
```

### Sahne 49 (07:07 – 07:17 | 10s | Base | MotionContext `s49_s50` clip 1)
- **Ingredients (3):** Karlı Orman (Mekan), Selcan Hatun (Hamile), Gündoğdu Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Selcan (Kore): "Ertuğrul her şeyi batırdı. Obamızı ateşin içine attı Gündoğdu."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`256` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the misty snow-laden Anatolian pine mountain gorge rising above winter yurt roofs.
<Subject 2> (S1) is the visibly pregnant late-20s Turkic noblewoman wearing an ornate silver beaded headdress, silver-turquoise belt, and deep navy-and-gold brocade gown, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the 32-year-old Turkic nobleman with neat dark beard wearing a thick wolf-fur collared dark brown embroidered leather coat, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Kore.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, bleak overcast slate-grey winter daylight washing across frost-laden pine boughs, dark felt yurt silhouettes, and pale drifting snow.
[Shot 1] Along the misty snow-covered Anatolian pine trail above winter yurt roofs anchored by <Picture 1>, the camera holds a sharp tense medium two-shot and pushes in with small amplitude at slow speed across pale swirling snowflakes. Standing gracefully foreground left wearing her ornate silver beaded headdress, silver-turquoise belt, and deep navy-and-gold brocade gown over her pronounced pregnant belly with one steady palm resting protectively over her cloak fold, sharp-eyed noblewoman <Subject 2> leans slightly forward, eyebrows arched angrily while fixing bitter resentful eyes strictly right onto <Subject 3>. Standing tall opposite on the right in his thick wolf-fur collared dark brown embroidered leather coat with neat dark beard flecked with frost, tired elder brother <Subject 3> stands tense as a quiet observer, fists drawn taut along his leather belt absorbing the sharp accusation against his brother. Frosted evergreen branches frame pale mist and thin grey yurt chimney plumes winding downward behind them as white breath curls into the freezing air. After a sharp chilly opening silence, <Subject 2> (S1) hisses bitterly with sharp venomous resentment in Turkish: <d>[Turkish] Ertuğrul her şeyi batırdı. Obamızı ateşin içine attı Gündoğdu.</d> Her cutting words strike raw nerves in the freezing quiet as <Subject 3>'s brows draw sternly together. Ending sharply, <Subject 2> closes her lips glaring fiercely right toward <Subject 3> amidst swirling winter snow in silence.

overall_soundscape:
Crisp wintry mountain wind sighs through snow-heavy pine boughs across dry crunchy snow underfoot and faint fluttering felt tent cloth far below. Soft silk brocade rustles above strained cold exhales inside the misty silence.

non_diegetic_music:
N/A
```

### Sahne 50 (07:17 – 07:25 | 8s | Extend | MotionContext `s49_s50` clip 2)
- **Ingredients (3):** Karlı Orman (Mekan), Gündoğdu Bey, Selcan Hatun (Hamile)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Gündoğdu öfkeyle Selcan'ı susturdu. Oba hem kışı hem de ihaneti göğüslüyordu."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`219` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the misty snow-laden Anatolian pine mountain gorge rising above winter yurt roofs.
<Subject 2> is the 32-year-old Turkic nobleman with neat dark beard wearing a thick wolf-fur collared dark brown embroidered leather coat, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the visibly pregnant late-20s Turkic noblewoman wearing an ornate silver beaded headdress, silver-turquoise belt, and deep navy-and-gold brocade gown, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[video continuation + reference generation] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s49_s50), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless slate-grey overcast snowfall over dark pine boughs and brocade wool carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context along the exact same misty snow-covered Anatolian pine trail anchored by <Picture 1>, the camera holds the exact matched medium two-shot in a static shot so pale winter light and drifting snowflakes stay seamlessly consistent. Standing tall on the right wearing his thick wolf-fur collared dark brown embroidered leather coat, angered nobleman <Subject 2> raises one firm warning palm sharply silencing any further remark, leaning steadily left with stern exhausted authority shining across his weathered face. Standing opposite on the left in her ornate silver beaded headdress and deep navy-and-gold brocade gown over her pronounced pregnant belly, startled noblewoman <Subject 3> pulls her shoulders back sharply, lowering her sharp eyes slightly in bruised resentful silence as pale white breath swirls briefly past her veil. Frosted evergreen branches, misty grey pine slopes, and drifting powdery snow match identically across the raw latent join. By the closing beat <Subject 2> turns his face slowly away toward the distant snow-choked pass below, carrying the crushing double burden of winter famine and family division alone across quiet cold stillness.

overall_soundscape:
Brisk mountain snow breeze continues seamlessly whistling through frosted pine needles over faint leather coat shifts and quiet heavy exhales. Muffled distant camp sounds drift faintly up through the misty winter valley.

non_diegetic_music:
N/A
```

### Sahne 51 (07:25 – 07:32 | 7s | Base | LocF0)
- **Ingredients (1):** Halep Sarayı Taht Salonu (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Ertesi gün Süleyman Şah, eğilmeyen başıyla doğruca Halep taht salonuna yürüdü."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`159` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, stately golden midday sunbeams slicing grandly across carved striped sandstone arches, crimson carpets, and gleaming polished marble tiles.
[Shot 1] The shot begins from <Picture 1>, presenting the completely empty monumental Aleppo palace throne hall at high noon as the camera pushes in with large amplitude at slow speed straight along the symmetrical crimson woven carpet runner toward the raised central wooden throne dais. Towering carved striped sandstone Islamic arches frame gleaming marble floor slabs reflecting warm shafts of golden sunlight pouring down from lofty arched clerestory windows. Antique hammered brass chandeliers hang serenely overhead inside sparkling diagonal dust shafts while richly draped deep-crimson rear curtains frame the lone carved wooden throne resting atop its three-step dais. Clear sunlit majesty fills every corner of the empty echoing stone hall, setting an unforgettable grand stage before the fearless Kayı chieftain walks straight into the ruler's court unbowed.

overall_soundscape:
Vast serene marble hall acoustics resonate quietly beneath high vaulted sandstone arches and delicate swaying brass chandelier chains. Soft distant sunlit courtyard air carries faintly inside the majestic empty chamber.

non_diegetic_music:
N/A
```

### Sahne 52 (07:32 – 07:43 | 11s | Base | MotionContext `s52_s53` clip 1)
- **Ingredients (4):** Halep Sarayı Taht Salonu (Mekan), Süleyman Şah, Emir El-Aziz, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Süleyman Şah (Charon): "Oğlum bırakılmazsa burada bir şehir yıkılır. Halep'e yazık olur!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`277` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.
<Subject 2> (S1) is the dignified 65-year-old Kayı chieftain with full white beard, tall black fur-trimmed bork hat, dark geometric embroidered kaftan, and three brass chest medallions, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Charon.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, blazing golden midday sunlight cutting dramatically across striped sandstone arches, gleaming marble tiles, and deep emerald-gold robes.
[Shot 1] Inside the monumental sunlit Aleppo palace throne hall anchored by <Picture 1>, the camera holds an iconic grand medium-wide three-shot and pushes in with small amplitude at slow speed across crimson woven carpets and slanted sunlit shafts. Standing tall and unbowed foreground right at clear diplomatic distance wearing his tall black fur-trimmed bork hat, dark geometric embroidered kaftan with three brass medallions, and full white beard glowing cleanly in golden daylight, legendary chieftain <Subject 2> squares his broad aged shoulders fixing fearless thunderous eyes strictly left toward <Subject 3>. Seated upright atop the sole central carved wooden throne on the left dais wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, stunned young ruler <Subject 3> grips both carved armrests tighter as a quiet observer staring straight right in startled outrage. Standing rigidly beside the left dais step wearing burnished bronze lamellar armor and dark crimson cloak, scowling commander <Subject 4> tenses one gloved palm fiercely near his sword hilt as a quiet observer. Golden dust drifts slowly through diagonal sunbeams hanging across gleaming marble reflections and brass chandeliers overhead. After a monumental pause, <Subject 2> (S1) thunders gravely with monumental fearless chieftain authority in Turkish: <d>[Turkish] Oğlum bırakılmazsa burada bir şehir yıkılır. Halep'e yazık olur!</d> His roaring dignified warning vibrates cleanly across every carved sandstone rib inside the vast silent hall. Ending like carved granite, <Subject 2> shuts his jaw towering unbowed straight left toward the throne dais in resonant marble silence.

overall_soundscape:
Thunderous chieftain voice reverberates powerfully through towering marble and sandstone arches before tapering into shocked absolute stillness. Subtle creaks of wooden throne armrests and bronze armor plates break faintly across sunlit echoing silence.

non_diegetic_music:
N/A
```

### Sahne 53 (07:43 – 07:53 | 10s | Extend | MotionContext `s52_s53` clip 2)
- **Ingredients (4):** Halep Sarayı Taht Salonu (Mekan), Süleyman Şah, Emir El-Aziz, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Süleyman Şah (Charon): "Senin ordun Allah'tan büyükse çık gel. Obamızda bekliyor olacağız!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`272` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.
<Subject 2> (S1) is the dignified 65-year-old Kayı chieftain with full white beard, tall black fur-trimmed bork hat, dark geometric embroidered kaftan, and three brass chest medallions, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Subject 4> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 6> and whose costume and build come from <Picture 7>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Charon.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s52_s53), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 4> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless blazing golden sunbeams over striped sandstone arches and crimson carpets carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same sunlit monumental Aleppo palace throne hall anchored by <Picture 1>, the camera holds the matched grand medium-wide three-shot in a static shot so sunbeams, dust motes, and throne positions remain perfectly locked without seam or color drift. Standing tall foreground right in his tall black fur-trimmed bork hat, dark embroidered kaftan with three brass medallions, and full white beard, unshaken chieftain <Subject 2> rests one strong hand flat over his heart while locking calm piercing eyes strictly left onto <Subject 3>. Seated atop the sole central carved wooden throne on the left dais in his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, <Subject 3> sits stiffly speechless as a quiet observer, pride faltering noticeably under the unbreakable moral stature before him. Beside the dais step, commander <Subject 4> glares stiffly right in burnished bronze armor and crimson cloak without daring to step forward as a quiet observer. Bright noon light gleams consistently across crimson floor carpets, hanging brass chandeliers, and towering striped sandstone columns. After a fearless dignified breath, <Subject 2> (S1) proclaims powerfully with historic unbroken faith in Turkish: <d>[Turkish] Senin ordun Allah'tan büyükse çık gel. Obamızda bekliyor olacağız!</d> The iconic ultimatum hangs triumphantly across the grand echoing chamber. Finishing with quiet majesty, <Subject 2> shuts his jaw lifting his proud white-bearded chin serenely straight left toward <Subject 3> in silence.

overall_soundscape:
Commanding reverberation fills the towering sandstone throne hall consistently beneath sunlit dust stillness. Subtle silk kaftan folds and faint shifting guard armor settle softly into hushed awe.

non_diegetic_music:
N/A
```

### Sahne 54 (07:53 – 08:02 | 9s | Base)
- **Ingredients (3):** Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Şehzade Numan
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Emir El-Aziz (Achird): "Selçuklu şehzadesi olduğunu biliyorum. Yanımda dur. Oğlunu kurtaralım."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`251` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.
<Subject 2> (S1) is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the gaunt late-50s Seljuk elder prince with grey-streaked beard wearing a worn dark blue-grey noble tunic, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Achird.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, late-afternoon golden light spilling steeply across carved striped sandstone arches, gleaming marble tiles, and deep crimson woven carpets.
[Shot 1] Inside the quieter late-afternoon Aleppo palace throne hall anchored by <Picture 1>, the camera holds a poised medium two-shot beside the raised wooden throne dais and pushes in with small amplitude at slow speed across dramatic warm shadows. Seated upright on the sole central carved wooden throne on the left wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, calculating young ruler <Subject 2> leans slightly forward on his carved armrest fixing calm piercing eyes strictly right onto <Subject 3>. Standing at wide respectful diplomatic distance foreground right wearing his worn dark blue-grey noble tunic with grey-streaked beard and weary stoic face, elder prince <Subject 3> stiffens visibly in sudden alarmed shock as a quiet observer, clasping both hands tighter before his belt as his secret identity stands exposed. Warm low-angle golden sunlight gleams across crimson rugs and hanging brass chandeliers while deep quiet shadows settle between tall striped columns behind them. After a shrewd deliberate silence, <Subject 2> (S1) reveals smoothly with calm persuasive royal calculation in Turkish: <d>[Turkish] Selçuklu şehzadesi olduğunu biliyorum. Yanımda dur. Oğlunu kurtaralım.</d> Mentioning his captive young son strikes straight into <Subject 3>'s agonized paternal heart, turning shock into silent desperate conflict. Ending cleanly, <Subject 2> closes his lips holding shrewd expectant eyes strictly right onto startled <Subject 3> in silence.

overall_soundscape:
Quiet lofty marble hall acoustics carry calm resonant speech across gentle afternoon breeze brushing high clerestory windows. Subtle wool robe rustles and a sharp quiet sigh underscore the tense diplomatic reveal.

non_diegetic_music:
N/A
```

---

## Perde 7: Yeni Yurt, Gizli Buluşma ve Koçbaşı Finali

### Sahne 55 (08:02 – 08:09 | 7s | Base | LocF0)
- **Ingredients (1):** Kayı Obası (Mekan)
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Kayılar yeni yurtlarına otağlarını kurdu. Atabey Şahabettin güvenle obaya sığındı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`180` kelime `detailed_description`):**

```text
subject_definitions:
<Picture 1> is the concrete opening frame of [Shot 1], showing the snow-covered 13th-century Kayı nomadic camp with wooden palisade gates, black felt yurts, and dark-blue IYI tribal banners.

summary:
[keyframe completion] Beginning directly from <Picture 1>, the target video delivers an atmospheric establishing transition with subtle camera motion and natural ambient sound.

retention_analysis:
<Picture 1> (appears in [Shot 1]): fully_preserved - architecture, lighting geometry, and atmosphere are anchored from the opening frame.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, bright crisp overcast winter sunlight across freshly pitched snow-dusted black felt Kayı yurts, wooden palisade gates, and billowing dark-blue IYI tribal banners.
[Shot 1] The shot begins from <Picture 1>, framing the sprawling snow-dusted 13th-century Kayı nomadic camp anchored beneath misty winter mountain ridges as the camera pushes in with small amplitude at slow speed straight through the sturdy open timber palisade entrance toward the grand chieftain's yurt. Rows of sturdy black felt nomadic tents exhale thin silver curls of hearth woodsmoke sharply upward against crisp pale blue-grey sky while proud dark-blue IYI tribal banners ripple bravely in the winter breeze. Across the snowy central yard faint wheel tracks and footprints lead past stacked timber logs, saddle racks, and glowing iron smithy coals radiating warm orange specks against white ground frost. Calm endurance and proud tribal rebirth shine across every banner and yurt frame as the snow-covered ridges stand sentinel behind the new homeland, ready to harbor both Atabey Şahabettin and the defiance of the Kayı tribe.

overall_soundscape:
Brisk open-valley winter wind flaps dark-blue felt banners steadily above faint crackling distant campfire logs and crisp snow ambience. Far muted horse whinnies echo gently beneath wide Anatolian mountain air.

non_diegetic_music:
N/A
```

### Sahne 56 (08:09 – 08:19 | 10s | Base | NEW_REF: aykiz)
- **Ingredients (3):** Halep İbn-i Arabi Dergâhı (Mekan), Deli Demir, Aykız
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Deli Demir (Umbriel): "Yüreğine kin tohumları ekme kızım. Umut tohumları ek."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`258` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the serene 13th-century Aleppo Sufi manuscript lodge and library interior with carved sandstone arches, cedar bookstands, Arabic manuscripts, and kilim rugs.
<Subject 2> (S1) is the stout weathered 60-year-old master blacksmith with thick grey beard and heavy brown leather blacksmith apron over dark wool tunic, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the early-20s Turkmen young woman wearing a traditional embroidered dark-teal nomad dress, patterned headscarf, and woven wool shawl, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Umbriel.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, soft amber late-afternoon sunbeams pouring through carved sandstone arches over crimson kilim carpets and peaceful manuscript shelves.
[Shot 1] Inside the tranquil late-afternoon Aleppo Sufi manuscript lodge anchored by <Picture 1>, the camera holds a deeply tender medium two-shot and pushes in with small amplitude at slow speed across soft golden light shafts and drifting dust motes. Seated warmly foreground left wearing his heavy weathered brown leather blacksmith apron over dark wool tunic with silver-grey beard softened in amber glow, grizzled father <Subject 2> cups one large gentle calloused palm tenderly beside <Subject 3>'s wet cheek, holding sorrowful loving eyes fixed strictly right onto his daughter. Seated close beside him on the right wearing her traditional embroidered dark-teal nomad dress and patterned headscarf, heartbroken young woman <Subject 3> draws a trembling tear-filled breath as a quiet observer, resting her forehead softly closer toward her father's steady shoulder seeking shelter from fierce grief and anger. Carved cedar bookstands, leather Arabic volumes, and hanging brass oil lamps glow gently inside the slanted golden afternoon rays along the sandstone arches behind them. After a compassionate silent beat, <Subject 2> (S1) comforts gently with deeply tender fatherly strength in Turkish: <d>[Turkish] Yüreğine kin tohumları ekme kızım. Umut tohumları ek.</d> As the gentle counsel settles warmly inside her aching heart, <Subject 3>'s tight fists relax softly against her woven wool shawl. Ending softly, <Subject 2> closes his lips cradling <Subject 3>'s trembling shoulder tenderly against his weathered chest in silence.

overall_soundscape:
Warm serene vaulted library acoustics soften delicate quiet sobs, rustling wool headscarf cloth, and slow comforting fatherly breaths. Faint peaceful breeze whispers quietly past open manuscripts inside the stone arch.

non_diegetic_music:
N/A
```

### Sahne 57 (08:19 – 08:27 | 8s | Base | MotionContext `s57_s58` clip 1)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Halime Hatun, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Saraydaki gizli odada Ertuğrul ile Halime'nin gözleri uzun bir hasretle buluştu."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`222` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> is the graceful early-20s Seljuk noblewoman wearing a high-necked embroidered burgundy and gold dress and dark burgundy headscarf, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, poetic midnight candlelight contrasting warm golden lantern edges against cool deep indigo lattice moonlight inside the sandstone chamber.
[Shot 1] Inside the hushed candlelit Aleppo palace side chamber anchored by <Picture 1>, the camera tracks slowly left with small amplitude at slow speed across crimson woven floor rugs toward an emotional silent reunion. Standing gracefully left-of-center beside the crimson silk divan dressed completely modestly in her high-necked embroidered burgundy dress and dark burgundy headscarf, recovering noblewoman <Subject 2> freezes mid-step as recognition floods her dark eyes with shining tearful disbelief, lifting one pale hand gently near her heart while staring right across the warm lantern glow. Standing quietly opposite near the carved sandstone arch on the right wearing soot-dusted dark brown fur-trimmed leather armor with calm deep longing softening his rugged battle-worn brow, <Subject 3> softens visibly from guarded warrior into devoted protector, taking one calm respectful step inward while keeping warm unblinking dark eyes locked strictly left onto <Subject 2>. Soft amber light from hanging brass oil lamps illuminates floating dust motes beside pale blue moonlight pouring gently across wooden mashrabiya latticework overhead. By the final frames both pause at modest tender proximity across warm candlelight, holding unbroken heartfelt eye contact overflowing with unspoken relief and shared endurance.

overall_soundscape:
Tender hushed palace room stillness glows softly beneath delicate fluttering oil-lamp wicks and faint night wind outside carved latticework. Soft trembling sighs and faint silk-and-leather shifts fill the quiet midnight air.

non_diegetic_music:
N/A
```

### Sahne 58 (08:27 – 08:37 | 10s | Extend | MotionContext `s57_s58` clip 2)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Ertuğrul Bey, Halime Hatun
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Ertuğrul (Schedar): "Ne senin gibi bir Kınık kızına ne Kayı oğluna teslim olmak yakışır."
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`250` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> (S1) is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the graceful early-20s Seljuk noblewoman wearing a high-necked embroidered burgundy and gold dress and dark burgundy headscarf, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Schedar.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s57_s58), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless midnight candlelight across burgundy silk and cool indigo latticework carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same hushed candlelit Aleppo palace side chamber anchored by <Picture 1>, the camera holds the matched intimate medium two-shot in a static shot so warm lamp light, dust motes, and modest dignified proximity flow seamlessly without cut. Standing resolute on the right in soot-dusted dark brown fur-trimmed leather armor, gentle warrior <Subject 2> lifts his calm chin very slightly while keeping warm loving dark eyes fixed strictly left straight into <Subject 3>'s tear-bright gaze. Standing modestly opposite on the left in her high-necked embroidered burgundy dress and dark burgundy headscarf, dignified noblewoman <Subject 3> straightens her shoulders gracefully as a quiet observer, quiet pride blooming cleanly across her damp tear-lined eyes replacing sorrow. Matching golden brass lamp glow shimmers smoothly across carved honey-sandstone walls, crimson silk divan cushions, and blue lattice shadows. Following a brief breathless pause, <Subject 2> (S1) speaks softly with tender unshakeable noble pride in Turkish: <d>[Turkish] Ne senin gibi bir Kınık kızına ne Kayı oğluna teslim olmak yakışır.</d> His calm vow brings a faint resilient smile onto <Subject 3>'s composed face just before distant corridor alarm murmurs faintly begin far off-screen. Ending cleanly, <Subject 2> closes his lips holding warm devoted unwavering eyes straight left onto <Subject 3> in silence.

overall_soundscape:
Intimate candlelit stone chamber tone remains unbroken across delicate flickering lamp flame and calm quiet breaths. Soft wool-and-silk stillness deepens gently over a very faint distant wooden door echo far down the hall.

non_diegetic_music:
N/A
```

### Sahne 59 (08:37 – 08:45 | 8s | Base)
- **Ingredients (3):** Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Dadı'nın getirdiği haber sarayı sarstı. El-Aziz öfkeyle Leyla'nın odasına yürüdü."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`217` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the grand 13th-century Ayyubid Aleppo palace throne hall with carved striped sandstone arches, polished marble floor, crimson carpets, single central wooden throne dais, and brass chandeliers.
<Subject 2> is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, dramatic midnight brazier fire throwing fierce orange glare over dark striped marble arches, deep shadows, and gleaming brass armor.
[Shot 1] Inside the blazing torchlit midnight Aleppo palace throne hall anchored by <Picture 1>, the camera tracks briskly right with small amplitude at medium speed capturing a sudden explosive burst of royal fury. Standing beside the raised carved wooden throne on the left wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, furious young ruler <Subject 2> jerks abruptly around from a retreating unreferenced elderly headscarf-clad palace nurse silhouette in the left shadow, face darkening with betrayed rage as his right hand slaps violently onto his ornate gilded saber hilt. Stepping instantly alert beside the right sandstone column wearing burnished bronze lamellar armor and heavy dark crimson cloak, rattled commander <Subject 3> widens his eyes briefly with alarmed urgency before snapping briskly into formation just behind his lord. Orange floor-brazier flames leap violently higher along the marble tile reflections as crimson curtains ripple sharply in the hurried motion. By the closing beat <Subject 2> strides furiously right straight toward the towering wooden palace exit doors with <Subject 3> marching close beside him, signaling the imminent storm headed straight for Leyla's hidden chamber.

overall_soundscape:
Sharp ringing palm slap against a gilded saber pommel bursts across thunderous hurried boots striking polished marble tiles. Roaring iron floor braziers crackle intensely beneath sweeping silk cloaks and sharp commanding armor clinks.

non_diegetic_music:
N/A
```

### Sahne 60 (08:45 – 08:54 | 9s | Base | MotionContext `s60_s61` clip 1)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Ertuğrul Bey, Emir El-Aziz
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Ertuğrul (Schedar): "Tapınakçıların oyuncağı oldun. Hâlâ farkında değilsin Emir!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`251` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> (S1) is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Schedar.

summary:
[reference generation + audio reuse] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, volatile midnight torch-and-lamp firelight cutting sharply across carved honey sandstone arches, crimson floor rugs, and furious emerald-and-leather contrast.
[Shot 1] Inside the stormed midnight Aleppo palace chamber anchored by <Picture 1> with the heavy carved wooden door swung violently open behind them, the camera holds an electrifying medium two-shot and pushes in with small amplitude at slow speed across dramatic warm flickering shadows. Standing defiantly foreground left wearing battle-dusted dark brown fur-trimmed leather armor gripping his lowered curved Turkish saber firmly beside his knee, fearless warrior <Subject 2> steps one protective pace forward across the crimson rug locking fierce blazing eyes strictly right onto <Subject 3>. Standing squarely inside the open torchlit doorway on the right wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan with hand gripping his drawn gilded scimitar half-raised, enraged ruler <Subject 3> glares sharply left as a quiet observer with flaring nostrils and wounded betrayed pride. Flaming corridor torches spill harsh orange glare right across the doorway framing pale drifting woodsmoke behind <Subject 3> against cooler midnight room shadow. Without backing down an inch, <Subject 2> (S1) shouts fiercely with blazing righteous conviction in Turkish: <d>[Turkish] Tapınakçıların oyuncağı oldun. Hâlâ farkında değilsin Emir!</d> Every word hits the furious emir like struck steel while the lamps flicker wildly across the carved masonry. Ending sharply, <Subject 2> shuts his jaw holding an unyielding defiant chest squared strictly right toward <Subject 3> in silence.

overall_soundscape:
Heavy carved wooden door bangs open echoing sharply inside stone arches ahead of ringing boots and crackling corridor torch fire. Fiery shouted defiance bounces fiercely off tiled walls over tense rapid breathing.

non_diegetic_music:
N/A
```

### Sahne 61 (08:54 – 09:04 | 10s | Extend | MotionContext `s60_s61` clip 2)
- **Ingredients (3):** Halep Sarayı Odası Gece (Mekan), Emir El-Aziz, Ertuğrul Bey
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** Emir El-Aziz (Achird): "Sen bir hainsin Ertuğrul. Güvenimi çiğneyen bir hain!"
- **Dış Ses (TR — Orus):** (Yok)
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`250` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> (S1) is the regal 30-year-old Ayyubid ruler of Aleppo wearing an ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.
<Subject 3> is the resolute 30-year-old Turkic warrior with dark wavy shoulder-length hair, trimmed black beard, brown leather vest with dark fur trim, studded bracers, and curved Turkish saber, whose face comes from <Picture 4> and whose costume and build come from <Picture 5>.
<Audio 1> is the exact pure-Turkish spoken dialogue track for <Subject 2> (S1), generated with Achird.

summary:
[video continuation + reference generation + audio reuse] Continuing seamlessly from the preceding raw latent motion context (clip 2 of chain s60_s61), the target video preserves consistent lighting, spatial layout, and character appearance inside the anchored scene.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Subject 3> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.
<Audio 1>: fully_copy - exact spoken Turkish wording, natural cadence, and speaker vocal timbre are reused verbatim with lip synchronization.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, seamless volatile midnight torch-and-lamp firelight carried forward from the preceding raw latent motion context.
[Shot 1] Continuing seamlessly from the preceding raw latent motion context inside the exact same volatile midnight Aleppo palace chamber anchored by <Picture 1>, the camera holds the matched electrifying medium two-shot in a static shot so orange doorway glare, smoke curls, and posture bridge cleanly with zero seam jump. Standing stiffly inside the open torchlit doorway on the right in his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan gripping his gleaming gilded scimitar firmly upward, trembling enraged ruler <Subject 2> steps aggressively inward glaring fiercely left onto <Subject 3>. Standing unbowed foreground left in dusty dark brown fur-trimmed leather armor holding his curved Turkish saber steady at his thigh, fearless warrior <Subject 3> meets the tirade completely steady as a quiet observer, calm blazing integrity shining brighter than the angry steel before him. Identical corridor torch reflections flicker vividly over honey-sandstone arches, wooden door panels, and crimson floor rugs across the join. Following a furious shuddering breath, <Subject 2> (S1) roars bitterly with trembling wounded royal fury in Turkish: <d>[Turkish] Sen bir hainsin Ertuğrul. Güvenimi çiğneyen bir hain!</d> The bitter accusation detonates across the shadowed room as smoke swirls sharply past the open wooden doorway behind him. Ending like taut drawn steel, <Subject 2> shuts his jaw glaring furiously straight left across gleaming steel and flickering torch fire in silence.

overall_soundscape:
Booming wounded fury echoes smoothly inside consistent stone chamber acoustics over roaring hallway torches and sharp leather hilt creaks. Tense breathless stillness holds tight across faint flickering flame hiss.

non_diegetic_music:
N/A
```

### Sahne 62 (09:04 – 09:14 | 10s | Base)
- **Ingredients (2):** Halep Sarayı Odası Gece (Mekan), Nasır
- **Parametreler:** `Singularity V3` + `Turbo-Fusion 8-step` + `Cinematic@0.40` + `Realism-People@0.45` + `Bunny@0.00` | `1024x576` | `euler/simple` | `SigmaShift 12.0/3.0`
- **Diyalog (TR):** (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR — Orus):** "Koçbaşı kapıya inerken, Halep Sarayı'nda artık hiçbir şey eskisi gibi kalmayacaktı."
- **ComfyUI MiniMax-H3 Ref2VA Prompt (`259` kelime `detailed_description`):**

```text
subject_definitions:
<Subject 1> is the location anchored by <Picture 1>, showing the midnight candlelit 13th-century Ayyubid Aleppo palace chamber with carved honey sandstone arches, cool blue lattice moonlight, crimson silk divans, and brass oil lamps.
<Subject 2> is the stern 45-year-old palace commander with clipped dark-grey beard wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, whose face comes from <Picture 2> and whose costume and build come from <Picture 3>.

summary:
[reference generation] The target video depicts a grounded 13th-century historical drama beat inside the anchored setting with natural 35mm film lighting, clear blocking, and clean diegetic sound.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - architectural structure, materials, and lighting mood are preserved.
<Subject 2> (appears in [Shot 1]): fully_preserved - facial identity, age, hair, and period costume are retained.

detailed_description:
Live-action 13th-century historical drama shot on 35mm film in crisp anamorphic 16:9 widescreen, thunderous blazing midnight orange torchlight hammering across billowing splinters, swirling plaster dust, and dark bronze armor shadows.
[Shot 1] Outside the towering carved iron-studded wooden chamber door in the flickering midnight torchlit Aleppo palace corridor anchored by <Picture 1>, the camera shakes strongly while pushing in with small amplitude at medium speed toward an explosive cliffhanger breach. Standing foreground left bathed in harsh leaping amber flame light wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, furious commander <Subject 2> leans forward howling silent commands with raised gloved fist pointing straight right toward the barricaded cedar portal. Beside him down the right half of the narrow torchlit stone passage, four unreferenced bronze-armored Aleppo palace soldiers haul back a heavy banded iron-tipped oak battering ram in strained synchronized rhythm, driving the colossal beam crashing violently straight into the barred wooden door panel. At the thunderous opening impact thick clouds of pale wood dust and bright orange wall-torch embers explode outward across the frame while heavy iron door hinges groan visibly under the shattering strike. Through the middle seconds the soldiers haul the heavy oak ram back swiftly and slam it a second brutal time into the cracking timber latch sending sharp wooden splinters bursting across the dark floor tiles. By the final cliffhanger frames the carved cedar planks bulge inward on the razor edge of giving way as <Subject 2>'s eyes gleam savagely beneath swirling orange smoke and trembling torch shadows, sealing an unforgettable dramatic finale.

overall_soundscape:
Colossal booming oak battering-ram strikes detonate repeatedly against thick timber planks over cracking hinges and scattering wood splinters. Roaring wall torches, heavy armored grunts, and rattling steel echo thunderously down the shadowed sandstone corridor.

non_diegetic_music:
N/A
```
