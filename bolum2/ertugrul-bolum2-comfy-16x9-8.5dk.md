# The Founding Cut — Ertuğrul Efsanesi (2. Bölüm) — Özgür Kurgu 16:9 Scripti

- **Kaynak:** [Diriliş Ertuğrul 2. Bölüm (`aHj-PkwU4ps`)](https://www.youtube.com/watch?v=aHj-PkwU4ps)
- **Format:** 16:9 Yatay Widescreen (ComfyUI MiniMax H3 REF2VA, `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors` + `Turbo-Fusion 8-step` + `SigmaShift 12.0/3.0` + `Cinematic.safetensors@0.70`, Bunny LoRA kapalı)
- **Toplam Süre:** 335 Saniye / 05:35 ham (42 Klip: **35 Base + 7 Extend** — `5s`–`12s` değişken sinematik ritim)
- **Ritim & Güvenlik Kuralları:**
  - **YouTube-Güvenli PG-13 Standardı:** Kıvılcım/toz/darbe odaklı temiz çatışma, sıfır dost ateşi (`1` referanslı kahraman `S1` + düşmanlar), açık/yatak yakınlaşması yok.
  - **7 `Extend` Klibi (22 kare + ses devamlılığı):** `S01->S02`, `S08->S09`, `S16->S17`, `S21->S22`, `S29->S30`, `S36->S37`, `S40->S41`.
  - **17 Diyalog / 23 `Orus` Dış Ses (sıfır çakışma):** Diyaloglarda noktalı virgül (`;`) yok.
  - **Türk El Öpme Kuralı:** `S04` (Ertuğrul & Süleyman Şah) avuç aşağı el öpülüp doğrulmadan doğrudan alna konur.
  - **Müziksiz (`dry`) & `minimax-h3-prompting` Standardı:** Tüm klipler `minimax-h3-prompting` resmi 6 bölümlü `Ref2VA` şemasıyla (`non_diegetic_music: N/A`) ve doğal `Motion Type + Amplitude + Speed` kamera hareketleriyle `render_scenes.py` üzerinden derlenir.

---

## Sahne Akışı ve ComfyUI Promptları (42 Sahne)

### Perde 1: Halep Yolunda Emanet ve Veda (00:00 – 00:48 | 48s)

#### Sahne 0 (00:00 – 00:05 | 5s | Base | Blok 1 — Ara Geçiş) — *Ingredients (1): Kayı Obası (Mekan)*
- **ComfyUI Prompt:**
  `In a crisp winter dawn establishing view, the camera performs a tracking shot at slow speed forward through the wooden palisade gate of a snow-covered 13th-century Kayi nomadic camp: dark felt yurts exhale thin vertical plumes of morning woodsmoke into pale indigo-gold sky while dark-blue IYI tribal banners ripple gently in icy wind across trampled snow paths, glowing iron braziers beside woven tent entrances, and distant pine-clad Anatolian ridges fading softly into frosted morning mist.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kayı Obası'nda ağır bir kış çökmüş, yurt bulma umudu Halep'e giden yola bağlanmıştı."

#### Sahne 1 (00:05 – 00:16 | 11s | Base | Blok 2) — *Ingredients (3): Toy Çadırı (Mekan), Süleyman Şah, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `In a dignified firelit medium two-shot inside the grand octagonal cedar council yurt framed by crimson-navy kilim carpets, brass oil lamps, and a crackling stone-rimmed circular hearth fire pit, the camera pushes in with small amplitude at slow speed: seated squarely left-of-center in his tall black fur-trimmed bork hat and dark geometric embroidered kaftan with three brass medallions, weathered chieftain S1 rests one steady palm on the low carved council table looking gravely across; standing right in his thick wolf-fur collared dark brown leather coat with tightened jaw, proud elder son S2 listens intently as orange hearth embers drift gently upward between them.`
- **Diyalog (TR):**
  Süleyman Şah: "Gündoğdu, göç kervanını hazırla. Halep şehrine Ertuğrul gidecek, sözümüzü o taşıyacak."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 2 (00:14 – 00:22 | 8s | Extend | Blok 2) — *Ingredients (3): Toy Çadırı (Mekan), Gündoğdu Bey, Süleyman Şah*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same firelit octagonal cedar council yurt from the preceding motion clip, the camera holds a static shot: standing taut on the right in his thick wolf-fur collared dark brown leather coat, ambitious elder son S1 shifts his weight forward pressing clenched knuckles lightly onto the wooden table edge with shadowed resentment across his brow; seated calmly left in his tall black fur-trimmed bork hat, stern chieftain S2 watches his son silently as hearth flames flicker warm amber across both faces.`
- **Diyalog (TR):**
  Gündoğdu: "Her yükü yine ona emanet ediyorsun baba. Bu obanın büyük oğlu benim!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 3 (00:22 – 00:30 | 8s | Base | Blok 3) — *Ingredients (3): Kayı Obası (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `In a tender cool-morning medium two-shot beside wooden supply carts dusted with fresh snow inside the Kayi nomadic camp, the camera pans left with small amplitude at slow speed: standing left in dark fur-trimmed leather armor adjusting his leather saddle strap, resolute warrior S1 pauses turning dark steady eyes across toward S2; standing modestly right at respectful arms-length in her high-necked burgundy dress, dark burgundy headscarf, and heavy wool shawl, graceful noblewoman S2 holds her palms quietly together returning a soft longing glance as pale snowflakes drift calmly between them.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kayı Obası'na sığınan Halime'nin gözlerinde ise sessiz bir veda ve yeniden görme umudu vardı."

#### Sahne 4 (00:30 – 00:40 | 10s | Base | Blok 4 — El Öpüp Alna Koyma) — *Ingredients (3): Kayı Obası (Mekan), Süleyman Şah, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a deeply reverent winter-morning medium two-shot beside tethered bay horses near the wooden camp gate of the snow-covered Kayi camp, the camera holds a static shot: standing upright right in his tall black fur-trimmed bork hat and dark geometric kaftan with full white beard, dignified elder chieftain S1 extends his weathered palm-down right hand calmly forward; respectful warrior S2 standing left in fur-trimmed leather armor bows forward taking S1's palm-down hand tenderly, kisses the back of S1's hand once, and staying bowed smoothly lifts S1's hand directly upward pressing it gently against his own forehead in one single unbroken fluid motion before rising once respectfully to meet S1's proud eyes.`
- **Diyalog (TR):**
  Süleyman Şah: "Yolun açık olsun Ertuğrul. Halep'te Kayı'nın onurunu başın dik taşı."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 5 (00:40 – 00:48 | 8s | Base | Blok 5) — *Ingredients (2): Halep Yolu Kervan Geçidi (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a sweeping late-afternoon establishing tracking shot along the sunlit ochre and red sandstone Syrian border canyon pass winding toward the distant pale limestone citadel of Aleppo, the camera tracks alongside a lone rider: wrapped in a dark fur-trimmed cloak over leather armor, resolute warrior S1 sits upright on a steady trotting bay stallion kicking faint warm dust puffs across rocky trail stones beneath golden clouds and crisp canyon breeze.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ertuğrul ve alpleri Halep yoluna çıkarken, gölgelerde karanlık bir pusu kurulmuştu."

---

### Perde 2: Kara Toygar'ın Kumpası ve Obaya Baskın (00:48 – 01:43 | 55s)

#### Sahne 6 (00:48 – 00:53 | 5s | Base | Blok 6 — Ara Geçiş) — *Ingredients (1): Kara Toygar Karargahı (Mekan)*
- **ComfyUI Prompt:**
  `In a stark ominous dusk architectural transition view across the completely deserted, empty timber-and-stone war courtyard of Kara Toygar's encampment beneath brooding slate-grey clouds, the camera pushes in with small amplitude at slow speed: burning iron wall braziers throw flickering orange light over dark hanging banners, iron weapon racks, drifting woodsmoke, and shadowed stone archways across the vacant courtyard.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Aynı akşam Kara Toygar, Kayı Obası'nı sarsacak kanlı kumpasının emrini verdi."

#### Sahne 7 (00:53 – 01:02 | 9s | Base | Blok 7) — *Ingredients (3): Kara Toygar Karargahı (Mekan), Kara Toygar, Titus*
- **ComfyUI Prompt:**
  `In a grim firelit medium two-shot beside a rough wooden war table scattered with parchment maps and iron daggers inside the dark encampment lit by flickering orange braziers, the camera holds a static shot: leaning forward left in heavy dark Seljuk-style leather lamellar armor with cold cruel eyes, scheming commander S1 slams one gloved finger firmly onto the map; standing calmly right in weathered chainmail and dark hooded cloak, scarred Templar ally S2 inclines his head in quiet cold agreement amidst drifting ash smoke.`
- **Diyalog (TR):**
  Kara Toygar: "Tüccar kılığında peşlerine düş Titus. Obadaki emanetleri bu gece alacağız!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 8 (01:02 – 01:10 | 8s | Base | Blok 8) — *Ingredients (2): Kayı Obası (Mekan), Deli Demir*
- **ComfyUI Prompt:**
  `In a tense torchlit night defense shot beside dark snow-dusted felt yurts inside the Kayi nomadic camp lit by glowing orange braziers and drifting woodsmoke, the camera shakes slightly while tracking the clash: solitary stout grey-bearded blacksmith S1 wearing his heavy brown leather apron grips a forged steel saber standing firmly center-left as two hooded unreferenced night raiders rush inward within arm's reach from the right; planting his boots solidly, S1 parries the lead raider's descending blade in a crisp shower of golden sparks and drives a heavy shoulder shove knocking him backward into snow dust, grounded PG-13 medieval combat focused on sparks and knockback.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Gece yarısı obaya sızan haydutların karşısına ilk dikilen Deli Demir oldu."

#### Sahne 9 (01:10 – 01:18 | 8s | Extend | Blok 8) — *Ingredients (2): Kayı Obası (Mekan), Deli Demir*
- **ComfyUI Prompt:**
  `Continuing smoothly at pitch-dark midnight beside the exact same torchlit snow-dusted felt yurts and flickering iron braziers from the preceding motion clip, the camera tracks with small amplitude under deep indigo night sky: stout grey-bearded warrior S1 center-left pivots squarely toward the second hooded raider advancing from the dark right shadows, catching his iron blade overhead in bright orange sparks and shoving him stumbling hard back into billowing brazier smoke beside the dark wooden yurt wall, heavy grounded PG-13 steel impact.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  (Yok — saf aksiyon ve çarpışma sesi)

#### Sahne 10 (01:18 – 01:25 | 7s | Base | Blok 9) — *Ingredients (2): Kayı Obası (Mekan), Afşin Bey*
- **ComfyUI Prompt:**
  `In a crisp moonlit night action frame beside the open wooden palisade gate of the snowy Kayi camp, the camera pans right with small amplitude: solitary fierce Seljuk warrior S1 wearing dark leather-and-steel armor stands anchored center-left blocking a fleeing hooded night raider surging past on the right, deflecting his raised sword sharply aside in bright sparks and forcing him retreating hurriedly outward into dark pine mist.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlıktan yetişen Afşin Bey, kaçan saldırganların izini dağıttı."

#### Sahne 11 (01:25 – 01:35 | 10s | Base | Blok 10) — *Ingredients (3): Kayı Obası (Mekan), Afşin Bey, Süleyman Şah*
- **ComfyUI Prompt:**
  `In a grave torchlit night medium two-shot near the guest yurt entrance inside the snow-covered Kayi camp with orange braziers flickering against dark fur curtains, the camera pushes in with small amplitude at slow speed: standing sharply left in dark weathered armor with hand resting steadily on his belt, vigilant warrior S1 holds up a dark cloth badge recovered from the ambush looking earnestly into S2's eyes; standing tall right in his black fur-trimmed bork hat and dark embroidered kaftan, white-bearded chieftain S2 studies the cloth with deepening frown and firm quiet authority.`
- **Diyalog (TR):**
  Afşin Bey: "Beyim, bunlar basit eşkıya değil. Obamızın içine kadar giren bir el var!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 12 (01:35 – 01:43 | 8s | Base | Blok 11) — *Ingredients (3): Kayı Obası (Mekan), Hayme Ana, Halime Hatun*
- **ComfyUI Prompt:**
  `In a warm firelit night medium two-shot inside the sheltered wool-draped Kayi yurt lit by soft orange lantern glow with quiet snowfall visible outside the doorway, the camera holds a static shot featuring only two women in the entire frame: seated together center-frame, dignified matriarch S1 in her dark patterned headscarf and crimson-green embroidered kaftan draws shaken noblewoman S2 gently into a warm comforting motherly embrace, wrapping both arms protectively around S2's shoulders and resting her cheek tenderly near S2's headscarf; in her high-necked burgundy dress and dark burgundy headscarf, S2 leans gratefully against S1's shoulder closing her eyes briefly and exhaling in quiet relief.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Sarsılan Halime'yi Hayme Ana bağrına basarken, obada herkes içteki hainin kim olduğunu sorguluyordu."

---

### Perde 3: Kervan Geçidinde Pusu ve Turgut'un Yaralanması (01:43 – 02:38 | 55s)

#### Sahne 13 (01:43 – 01:48 | 5s | Base | Blok 12 — Ara Geçiş) — *Ingredients (1): Dağ Geçidi Kampı (Mekan)*
- **ComfyUI Prompt:**
  `In a moody twilight establishing view, the camera pushes in with small amplitude at slow speed across a rugged snowy stone-ruin mountain pass camp nestled beneath dark Anatolian cliffs: a crackling stone-ringed campfire sends glowing sparks upward into slate-blue dusk air beside tethered horses, dark saddle packs, and thin drifting woodsmoke.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Dağ geçidinde geceleyen Ertuğrul'un kampına ise kılığa girmiş bir yılan sızdı."

#### Sahne 14 (01:48 – 01:56 | 8s | Base | Blok 13) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Titus (Tüccar), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a suspenseful campfire-lit medium two-shot beside steaming brass tea cups at the snowy stone-ruin mountain pass camp, the camera trucks right with small amplitude at slow speed: seated left wrapped in coarse brown merchant robes and a heavy travel scarf partially shadowing his scarred brow, disguised spy S1 lowers his warm cup watching S2 carefully with shrewd quiet eyes; seated upright right in dark fur-trimmed leather armor sharpening a short belt knife calmly, vigilant warrior S2 studies the stranger's hands with quiet unblinking alertness.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Tüccar kılığındaki Titus, ateşin başında Ertuğrul'un niyetini ve gücünü tartmaya başladı."

#### Sahne 15 (01:56 – 02:05 | 9s | Base | Blok 14) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Titus (Tüccar), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a taut campfire-lit side-profile close medium two-shot at the snowy ruined mountain pass camp with sparks floating gently against dark indigo cliffs, the camera holds a static shot: leaning slightly forward left in coarse brown merchant robes turned in three-quarter profile facing strictly toward S2, disguised enemy S1 offers a faint polite half-smile masking cold calculating eyes; seated solidly right in dark fur-trimmed leather armor facing strictly left toward S1 across the crackling fire with calm steady brow, resolute warrior S2 rests his palm near his sheathed saber hilt returning an unreadable gaze.`
- **Diyalog (TR):**
  Titus: "Yol tehlikelidir yiğidim. Halep'e kimin adına gittiğinizi bilseniz iyi olur."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 16 (02:05 – 02:13 | 8s | Base | Blok 15) — *Ingredients (2): Dağ Geçidi Kampı (Mekan), Bamsı Beyrek*
- **ComfyUI Prompt:**
  `In a fierce torchlit night ambush shot beside the blazing stone-ringed campfire at the snowy mountain pass camp, the camera shakes slightly while tracking the clash: solitary broad-shouldered warrior S1 wielding twin curved forged-steel sabers stands center-left directly confronting two hooded unreferenced raiders lunging inward within close striking range; catching the lead raider's descending blade between crossed twin sabers unleashing bright golden sparks, S1 drives a heavy shoulder shove knocking him back into swirling snow and woodsmoke, grounded PG-13 medieval combat focused on sparks and impact.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlıkta patlayan pusuyla Bamsı ikiz kılıçlarını çekti, kamp ateşinin başında çelik çınladı."

#### Sahne 17 (02:13 – 02:21 | 8s | Extend | Blok 15) — *Ingredients (2): Dağ Geçidi Kampı (Mekan), Bamsı Beyrek*
- **ComfyUI Prompt:**
  `Continuing smoothly beside the exact same blazing stone-ringed campfire and snowy ruins from the preceding motion clip, the camera tracks with small amplitude: fierce broad-shouldered warrior S1 center-left pivots smoothly meeting the second hooded raider closing from the right, deflecting his heavy iron strike outward in glowing orange sparks before driving him stumbling backward into dark snowy boulders and dense campfire smoke, grounded PG-13 swordplay.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  (Yok — saf aksiyon ve çarpışma sesi)

#### Sahne 18 (02:21 – 02:29 | 8s | Base | Blok 16) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Turgut Alp, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a dramatic low-key campfire-lit medium two-shot amidst settling snow and fading woodsmoke at the mountain pass camp, the camera pushes in with small amplitude at slow speed: standing left wearing only his shaggy fur vest over his dark tunic with no cloak, loyal muscular warrior S1 is suddenly struck as a fast feathered wooden arrow flies in from the dark left shadows and lodges visibly into the upper right shoulder of his fur vest with the wooden arrow shaft and dark fletching sticking clearly out of his shoulder without graphic blood; jolted backward in sharp pain, S1 staggers clutching near the protruding arrow shaft and drops onto one knee breathing hard as anxious brother S2 rushes close from the right in dusty fur-trimmed leather armor catching S1 firmly by the shoulders beside the warm stone hearth.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ertuğrul'a siper olan Turgut Alp, karanlıktan fırlayan okla omzundan ağır yaralandı."

#### Sahne 19 (02:29 – 02:38 | 9s | Base | Blok 17) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Doğan Alp, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In an urgent firelit night medium two-shot beside dark pine boulders above the snowy camp, the camera holds a static shot: hurrying in from the left carrying his recurve bow and quiver in rugged fur-trimmed leather armor, breathless scout S1 points urgently south along the dark canyon trail; kneeling briefly right beside the campstones, resolute leader S2 turns sharply up toward S1 listening intently as glowing embers drift upward.`
- **Diyalog (TR):**
  Doğan Alp: "Ertuğrul, kaçanlar Halep yönüne sürdü. Turgut'u hemen bir hekime yetiştirmeliyiz!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 4: İbn-i Arabi'nin Şifası ve Obadaki Gerilim (02:38 – 03:35 | 57s)

#### Sahne 20 (02:38 – 02:43 | 5s | Base | Blok 18 — Ara Geçiş) — *Ingredients (1): Halep İbn-i Arabi Dergâhı (Mekan)*
- **ComfyUI Prompt:**
  `In a serene golden-morning architectural establishing view inside the tranquil 13th-century Aleppo Sufi manuscript lodge, the camera pushes in with small amplitude at slow speed across the quiet uninhabited sandstone hall: carved pale sandstone Islamic arches frame cedar bookstands holding leather-bound manuscripts, still hanging brass oil lanterns, woven kilim rugs, and faint ribbons of pale incense haze drifting gently through warm morning sunbeams with only dust motes and soft light moving across the still floor.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Yaralı Turgut Alp, şafakla birlikte İbn-i Arabi'nin huzurlu dergahına ulaştırıldı."

#### Sahne 21 (02:43 – 02:52 | 9s | Base | Blok 19) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), İbn-i Arabi, Turgut Alp*
- **ComfyUI Prompt:**
  `In a warm luminous medium two-shot beside low embroidered floor cushions and a terracotta herb bowl inside the sunlit Aleppo Sufi lodge, the camera holds a static shot: kneeling serenely left in his clean white wrapped turban and plain dark brown coarse wool cloak, wise gentle sage S1 presses a clean linen herbal compress lightly over the bandaged shoulder of S2 speaking with tranquil spiritual warmth; reclining patiently right in his dark tunic with long braided hair and quiet resolute endurance, muscular warrior S2 relaxes his clenched jaw meeting S1's calm eyes.`
- **Diyalog (TR):**
  İbn-i Arabi: "Sabret yiğit evlat. Çelik yara açar, ama iman her karanlığı şifaya çevirir."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 22 (02:52 – 03:00 | 8s | Extend | Blok 19) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), Turgut Alp, İbn-i Arabi*
- **ComfyUI Prompt:**
  `Continuing smoothly beside the exact same sunlit floor cushions and sandstone arches from the preceding motion clip, the camera pushes in with small amplitude at slow speed: resting right with clean linen bandage neatly secured across his upper shoulder, determined warrior S1 exhales deeply lifting his chin with steady gratitude; seated serenely left folding his calm hands inside coarse wool sleeves, gentle sage S2 offers a reassuring nod amidst warm floating incense haze.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Büyük alimin şifalı eli ve duasıyla Turgut Alp yeniden hayata tutundu."

#### Sahne 23 (03:00 – 03:05 | 5s | Base | Blok 20 — Ara Geçiş) — *Ingredients (1): Kayı Obası (Mekan)*
- **ComfyUI Prompt:**
  `In a crisp overcast winter transition view, the camera trucks right with small amplitude at slow speed across the busy snow-dusted courtyard of the Kayi nomadic camp: rolled woven rugs and canvas bundles rest beside timber carts, dark-blue IYI pennants snap sharply in icy mountain wind, and thin woodsmoke curls above black felt yurts.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Obada ise göç telaşı büyürken, kadınlar arasında soğuk bir fırtına kopuyordu."

#### Sahne 24 (03:05 – 03:14 | 9s | Base | Blok 21) — *Ingredients (3): Kayı Obası (Mekan), Selcan Hatun, Halime Hatun*
- **ComfyUI Prompt:**
  `In a tense cool-overcast medium two-shot beside stacked wooden wool-weaving looms outside a black felt yurt in the snowy Kayi camp, the camera holds a static shot: stepping sharply forward left in her ornate silver beaded headdress and dark blue-and-gold embroidered dress beneath a heavy fur-trimmed cloak, proud sharp-eyed noblewoman S1 raises her chin glaring coldly across at modest arms-length distance; standing quietly right in her burgundy dress and dark burgundy headscarf holding folded woven wool, dignified noblewoman S2 steadies her breath under S1's piercing gaze.`
- **Diyalog (TR):**
  Selcan: "Gelişinizle obaya bela getirdiniz! Kendi yükünüzü başkalarına yıkmayın."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 25 (03:14 – 03:26 | 12s | Base | Blok 22) — *Ingredients (3): Kayı Obası (Mekan), Halime Hatun, Selcan Hatun*
- **ComfyUI Prompt:**
  `In a composed overcast-winter reverse-angle medium two-shot beside the same woven wool bundles in the snowy Kayi camp, the camera pushes in with small amplitude at slow speed: standing gracefully upright right in her high-necked embroidered burgundy dress and dark burgundy headscarf, calm proud noblewoman S1 lifts her steady dark eyes directly onto S2 refusing to flinch; standing taut left in her ornate silver beaded headdress, surprised noblewoman S2 narrows her eyes listening tightly in icy silence.`
- **Diyalog (TR):**
  Halime: "Biz kimseye yük olmaya gelmedik. Allah şahittir, hesabımızı kendimiz veririz."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 26 (03:26 – 03:35 | 9s | Base | Blok 23) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `In a brooding firelit medium two-shot beside the circular stone-rimmed hearth fire pit inside the carved cedar council yurt, the camera pushes in with small amplitude at slow speed: leaning close at modest shoulder-width left in his heavy dark grey fur robe with shrewd narrowed eyes, scheming elder S1 gestures subtly toward the empty wooden chieftain dais; standing tensely right in his wolf-fur collared brown leather coat watching the flickering amber flames, conflicted elder son S2 tightens his jaw absorbing S1's quiet poison.`
- **Diyalog (TR):**
  Kurdoğlu: "Babanın devri kapanıyor Gündoğdu. Obayı kurtaracak el artık seninkidir."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 5: Halep Kapıları ve Emir'in Divanı (03:35 – 04:22 | 47s)

#### Sahne 27 (03:35 – 03:40 | 5s | Base | Blok 24 — Ara Geçiş) — *Ingredients (1): Halep Sokakları ve Saray Avlusu (Mekan)*
- **ComfyUI Prompt:**
  `In a regal sunlit afternoon establishing view, the camera performs a tracking shot at slow speed down the striped-limestone medieval Aleppo courtyard framed by towering sandstone Islamic arches, fluttering silk banners, sunlit domes, and warm amber flagstones stretching toward the carved palace entrance.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ertuğrul nihayet Halep'e ulaştı ve obasının kaderi için Emir El-Aziz'in huzuruna çıktı."

#### Sahne 28 (03:40 – 03:48 | 8s | Base | Blok 25) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Ertuğrul Bey, Emir El-Aziz*
- **ComfyUI Prompt:**
  `In a monumental sunlit wide tracking shot inside the grand colonnaded Aleppo throne hall lined with striped sandstone arches, motionless warm wall drapes, crimson carpets, and gleaming marble tiles, the camera pushes in with small amplitude: striding steadily forward foreground center-left in dusted fur-trimmed leather armor with sheathed saber at his hip, proud warrior S1 halts several paces back before the raised stepped dais at a respectful diplomatic distance; seated squarely atop the sole grand carved wooden throne on the central elevated dais in his ornate ivory-and-gold silk turban and emerald gold-embroidered kaftan with no second chair anywhere in the hall, regal ruler S2 watches S1's bold bearing with keen curiosity.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Türkmen beyinin vakur duruşu, saray duvarları arasında derin bir sessizlik yarattı."

#### Sahne 29 (03:48 – 03:58 | 10s | Base | Blok 26) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Ertuğrul Bey, Emir El-Aziz*
- **ComfyUI Prompt:**
  `In a dignified golden-afternoon medium-wide two-shot inside the sunlit Aleppo throne hall framed by tall striped sandstone arches, warm golden sunbeams, and completely still palace columns with no hanging flags or banners, the camera holds a static shot: standing several paces back on the left edge of the crimson marble carpet at a respectful diplomatic distance in dark fur-trimmed leather armor, resolute envoy S1 rests his right palm briefly over his chest in noble respect before lowering it cleanly while speaking directly toward S2; seated upright right atop his elevated carved wooden throne in emerald gold-embroidered kaftan and ivory silk turban resting both forearms on the carved armrests, poised Emir S2 keeps his head and eyes turned steadily left looking directly at S1 throughout the entire shot with calm measured scrutiny.`
- **Diyalog (TR):**
  Ertuğrul: "Emir El-Aziz, obamıza kışlık yurt isteriz. Kılıcımız adaletin yanındadır."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 30 (03:58 – 04:07 | 9s | Extend | Blok 26) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `Continuing smoothly across the exact same sunlit sandstone arches and elevated wooden throne from the preceding motion clip with no hanging banners, the camera pushes in with small amplitude at slow speed: seated right atop his carved throne in emerald gold-embroidered kaftan and ivory silk turban, calm regal Emir S1 keeps his head and eyes turned left looking directly at S2 throughout his entire speech, raising one composed hand slightly while addressing S2; standing several paces back left on the marble carpet in dusty leather armor with unwavering proud stillness, fearless envoy S2 faces S1 steadily waiting for the verdict.`
- **Diyalog (TR):**
  Emir El Aziz: "Sözün cesurdur Ertuğrul. Dileğini divanda görüşeceğiz, sarayımda misafirimsin."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 31 (04:07 – 04:15 | 8s | Base | Blok 27) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Atabey Şahabettin, Nasır*
- **ComfyUI Prompt:**
  `In a hushed shaded-colonnade medium two-shot along the side arcade of the sunlit Aleppo throne hall framed by carved striped sandstone pillars, the camera pans right with small amplitude at slow speed: standing left in his dark navy-and-cream silk turban and indigo velvet kaftan, dignified vizier S1 turns quietly observing the throne hall with calm watchful wisdom; standing stiffly right in burnished bronze lamellar armor and dark crimson cloak, stern commander S2 narrows cold calculating eyes tracking Ertuğrul across the marble tiles.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Atabey Şahabettin umutla izlerken, saray komutanı Nasır'ın bakışlarında karanlık bir hesap vardı."

#### Sahne 32 (04:15 – 04:22 | 7s | Base | Blok 28) — *Ingredients (3): Halep Hanı İçi (Mekan), Bamsı Beyrek, Doğan Alp*
- **ComfyUI Prompt:**
  `In a moody lantern-lit medium two-shot inside the authentic striped-limestone Aleppo caravanserai courtyard lined with crimson kilims and heavy wooden stable doors, the camera holds a static shot: seated left resting his twin curved sword hilts across his knees in brown fur-shouldered armor, broad-shouldered bearded alp S1 scans the shadowed arched doorway sharply; perched alertly right adjusting his leather bowstring, watchful scout S2 listens intently to faint footsteps beyond the stone arches.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kervansarayda bekleyen Bamsı ve Doğan ise şehrin gölgelerinden bir an olsun gözünü ayırmadı."

---

### Perde 6: Saray Odasında Mum Tuzağı (04:22 – 05:09 | 47s)

#### Sahne 33 (04:22 – 04:27 | 5s | Base | Blok 29 — Ara Geçiş) — *Ingredients (1): Halep Sarayı Odası (Mekan)*
- **ComfyUI Prompt:**
  `In a quiet shadowed night architectural establishing view inside the tranquil uninhabited Aleppo palace guest chamber, the camera pushes in with small amplitude at slow speed across the still sandstone floor: cool silver-blue moonlight filters softly through geometric wooden mashrabiya lattice windows over honey-colored sandstone arches, crimson silk divan cushions, antique hanging brass lanterns, and an inlaid cedar side table with only faint dust motes and soft moonlit shadows shifting calmly.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Gece çöktüğünde ise sarayın sessiz misafir odasında ölümcül bir tuzak hazırlandı."

#### Sahne 34 (04:27 – 04:35 | 8s | Base | Blok 30) — *Ingredients (2): Halep Sarayı Odası (Mekan), Nasır*
- **ComfyUI Prompt:**
  `In a conspiratorial low-key night tracking shot inside the dim lantern-lit Aleppo palace guest chamber with moonlight slicing through carved wooden latticework, the camera pans left with small amplitude at slow speed: stepping stealthily center-frame in burnished bronze lamellar armor and heavy dark crimson cloak, cold commander S1 sets a tall ornate brass candle holder onto the low inlaid cedar side table releasing a faint curl of pale grey smoke before turning swiftly back toward the shadowed archway.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlıkta odaya sızan Nasır, zehirli duman yayan mumu sessizce başucuna bıraktı."

#### Sahne 35 (04:35 – 04:43 | 8s | Base | Blok 31) — *Ingredients (2): Halep Sarayı Odası (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a tense night medium shot inside the quiet lantern-lit Aleppo palace guest chamber beside the crimson silk divan and glowing tall brass candle, the camera pushes in with small amplitude at slow speed: entering quietly center-right in dusty fur-trimmed leather armor unbuckling his leather sword belt, weary warrior S1 halts abruptly sniffing the strange faint pale smoke curling upward from the candle flame, dark watchful eyes locking sharply toward the flame and shadowed doorway.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "İçeri giren Ertuğrul, havaya karışan yabancı kokuyu sezdiği an tetikte durdu."

#### Sahne 36 (04:43 – 04:53 | 10s | Base | Blok 32) — *Ingredients (3): Halep Sarayı Odası (Mekan), İbn-i Arabi, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a dramatic warm-lantern medium two-shot beside the inlaid cedar table inside the dim Aleppo palace guest chamber, the camera holds a static shot: stepping serenely forward from the left arched doorway in his clean white wrapped turban and plain dark brown wool cloak, wise Sufi sage S1 calmly places an inverted bronze cup over the tall brass candle flame snuffing out the faint grey smoke instantly; standing alertly right in dusty leather armor gripping his belt hilt, startled warrior S2 watches the thin smoke vanish meeting S1's deep serene eyes.`
- **Diyalog (TR):**
  İbn-i Arabi: "Uyanık ol Ertuğrul. Bu sarayın karanlığı kılıçtan daha keskin tuzaklarla doludur."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 37 (04:53 – 05:01 | 8s | Extend | Blok 32) — *Ingredients (3): Halep Sarayı Odası (Mekan), Ertuğrul Bey, İbn-i Arabi*
- **ComfyUI Prompt:**
  `Continuing smoothly beside the exact same snuffed bronze-covered candle and cedar table from the preceding motion clip, the camera pushes in with small amplitude at slow speed: standing taut right in dusty leather armor, hardened warrior S1 shifts his steady dark eyes past the carved wooden lattice window toward the moonlit palace courtyard with iron resolve tightening his jaw; standing serenely left in his plain wool cloak, wise sage S2 watches silently as lingering pale wisps clear.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Tuzak bozuldu, ama Ertuğrul artık Halep'te dostuyla düşmanını ayırt etmek zorunda olduğunu anladı."

#### Sahne 38 (05:01 – 05:09 | 8s | Base | Blok 33) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Üstad Petruccio, Titus*
- **ComfyUI Prompt:**
  `In a brooding torchlit night medium two-shot inside the damp vaulted Templar stone chamber lit by flickering orange wall sconces and rolling brazier smoke, the camera holds a static shot: standing composed left shadowed inside his heavy deep-crimson and black hooded robe, cold calculating Master S1 folds pale hands inside wide sleeves glancing shrewdly at S2; standing rigid right in weathered chainmail and white red-cross surcoat, scarred commander S2 bows his brow tightly reporting in taut silence.`
- **Diyalog (TR):**
  Üstad Petruccio: "Kayı'nın gözünü korkutun. Bu topraklarda hiçbir Türkmen rahat uyuyamayacak!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 7: Şafakta Dönüş Sözü ve Final (05:09 – 05:35 | 26s)

#### Sahne 39 (05:09 – 05:18 | 9s | Base | Blok 34) — *Ingredients (3): Kayı Obası (Mekan), Halime Hatun, Gökçe Hatun*
- **ComfyUI Prompt:**
  `In a poignant cold-dawn medium two-shot looking out past the wooden palisade gate of the snowy Kayi nomadic camp under pale golden sunrise clouds, the camera pans left with small amplitude at slow speed: standing modestly left in her burgundy dress, dark burgundy headscarf, and heavy wool shawl pulled gently around her shoulders, graceful noblewoman S1 gazes wistfully down the empty snowy road; standing quietly right in her fur-trimmed nomad cap and embroidered wool coat, young companion S2 watches S1 with gentle sympathy.`
- **Diyalog (TR):**
  Halime: "Gündüz gece yolunu gözlüyorum Gökçe. Acaba Ertuğrul sağ salim dönecek mi?"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 40 (05:18 – 05:27 | 9s | Base | Blok 35) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Turgut Alp, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a stirring golden-sunrise medium two-shot beside waiting saddled bay horses beneath the striped sandstone archway of the Aleppo courtyard, the camera pushes in with small amplitude at slow speed: standing tall left in his dark tunic and fur vest with clean bandaged shoulder strapped securely underneath, recovering broad-shouldered warrior S1 grips his double-headed battle axe firmly lifting fierce loyal eyes to S2; standing right holding his horse reins in weathered fur-trimmed leather armor, resolute leader S2 nods with warm proud brotherhood.`
- **Diyalog (TR):**
  Turgut Alp: "Omzum iyileşti Ertuğrul. Şimdi obamız için savaşma vaktidir!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 41 (05:27 – 05:35 | 8s | Extend | Blok 35) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Ertuğrul Bey, Turgut Alp*
- **ComfyUI Prompt:**
  `Continuing smoothly beside the exact same sunlit sandstone archway and saddled bay horses from the preceding motion clip, the camera tracks with small amplitude: resolute warrior S1 right tightens his leather reins swinging decisively toward the bright sunlit courtyard gateway as his dark cloak lifts softly in morning wind; loyal warrior S2 left steps evenly beside him gripping his battle axe handle, both gazing straight ahead toward the road home in a heroic cliffhanger tableau.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kıvılcım çakmış, savaş artık kapıya dayanmıştı. Kayı için asıl imtihan şimdi başlıyordu."
