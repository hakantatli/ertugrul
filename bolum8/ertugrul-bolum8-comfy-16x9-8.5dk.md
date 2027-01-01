# The Founding Cut — Ertuğrul Efsanesi (8. Bölüm) — Özgür Kurgu 16:9 Scripti (8–10 Dakika Standardı)

- **Kaynak:** [Diriliş Ertuğrul 8. Bölüm (`-5eb7ON6IiQ`)](https://www.youtube.com/watch?v=-5eb7ON6IiQ) ("Yol Ayrımı")
- **Format:** 16:9 Yatay Widescreen (ComfyUI MiniMax H3 REF2VA, `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors` + `Turbo-Fusion 8-step` + `SigmaShift 12.0/3.0` + `Cinematic.safetensors@0.70`, `1024x576` native + FFmpeg `lanczos+cas=0.22`, Bunny LoRA kapalı)
- **Toplam Süre:** 544 Saniye / 09:04 ham (62 Klip: **48 Base + 14 Extend (`22f`)** — `17k+5` ızgarasında `22f` Extend kırpımı sonrası `~09:10` final süre, `8–10` dakika standardı)
- **Ritim & Güvenlik Kuralları:**
  - **YouTube-Güvenli PG-13 Standardı:** Kıvılcım/toz/darbe odaklı temiz çatışma (`S01, S02, S55, S56, S57`), sıfır dost ateşi (`1` referanslı kahraman `S1` + referanssız düşmanlar veya isimli `1v1` düello), çocuk karakter (`S06–S07`) çevresinde silah veya kan teması yok, saray/zindan sahnelerinde mütevazı dönem kostümü ve psikolojik gerilim.
  - **14 `Extend` Klibi (`22` kare + ses devamlılığı):** `S01->S02`, `S04->S05`, `S10->S11`, `S15->S16`, `S20->S21`, `S26->S27`, `S29->S30`, `S34->S35`, `S37->S38`, `S39->S40`, `S48->S49`, `S53->S54`, `S55->S56`, `S59->S60`.
  - **7 `LocF0` Boş Ara Geçiş:** `S03, S09, S14, S19, S28, S36, S45` (`ImageScale -> MiniMaxH3AddGuide(frame_idx=0)`).
  - **31 `fully_copy` Diyalog / 29 `Orus` Belgesel Dış Ses / 2 Saf Aksiyon (sıfır çakışma):** Diyalog ve dış ses metinlerinde noktalı virgül (`;`) yok.
  - **Müziksiz (`dry`) & `minimax-h3-prompting` Standardı:** Tüm `62` klip `minimax-h3-prompting` resmi 6 bölümlü `Ref2VA` şemasıyla (`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music: N/A`) ve doğal `Motion Type + Amplitude + Speed` kamera hareketleriyle `render_scenes.py` üzerinden derlenir.

---

## Sahne Akışı ve ComfyUI Promptları (62 Sahne)

### Perde 1: Tapınak Kapanından Çıkış, Zindan Direnişi ve Yiğit'in Gururu (00:00 – 01:16 | 76s)

#### Sahne 0 (00:00 – 00:07 | 7s | Base | Blok 1 — Bölüm 7 Köprüsü) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Ertuğrul Bey, Titus*
- **ComfyUI Prompt:**
  `In a taut medium two-shot inside the damp vaulted stone corridor of the Templar fortress dungeon illuminated by warm flickering orange wall torches against deep charcoal arch shadows and wet reflective flagstones, the camera trucks right with small amplitude at slow speed: standing foreground left wearing dark fur-trimmed leather armor with dust across his brow and shoulders, resolute warrior S1 holds his forged-steel curved Turkish saber lowered halfway beside his thigh, chest rising and falling sharply while locking dark unblinking eyes strictly right across the smoky aisle toward S2; positioned right beside rusted vertical iron cell bars in weathered chainmail and a dirty red-cross white surcoat, scarred Templar commander S2 stands rigidly poised gripping his broadsword hilt facing strictly left toward S1 as pale torch smoke and bright amber embers drift slowly between both rivals across breathless midnight tension.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kılıç yarıda, nefesler tutulmuştu. Tapınak zindanında tek bir an bile ölüm demekti."

#### Sahne 1 (00:07 – 00:15 | 8s | Base | Blok 2) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Ertuğrul Bey, Titus*
- **ComfyUI Prompt:**
  `Inside the smoky torchlit vaulted Templar stone dungeon corridor with the tall arched hinged iron-barred cell doorway standing open along the right wall and the deep dark vaulted hallway stretching straight into the background center, the camera shakes slightly while performing a tracking shot with small amplitude across the duel: at the opening beat a fast feathered wooden arrow streaks cleanly from left archway shadow shattering a burning wall torch beside the stone pillar into bright golden sparks and drifting smoke; seizing the instant, unhelmeted dark-haired warrior S1 lunges forward across the wet flagstones clashing his curved Turkish saber forcefully against scarred white-surcoated commander S2's broadsword on the right in erupting orange sparks; driving a heavy forward boot kick and shoulder shove straight into S2's chest, S1 knocks S2 backward inside the right-side stone cell opening, then forcefully swings the heavy hinged iron-barred gate shut in front of S2 and slams the iron latch bar across locking S2 inside the dark barred cell while turning back alertly toward the open far corridor, realistic PG-13 medieval swordplay focused on sparks and heavy impact.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Gölgeden fırlayan ok meşaleyi parçalayınca Ertuğrul atıldı. Çelik kıvılcımları karanlığı yırttı."

#### Sahne 2 (00:15 – 00:23 | 8s | Extend | Blok 2) — *Ingredients (2): Tapınak Kalesi Zindanı Kapalı (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `Continuing seamlessly inside the exact same torchlit vaulted Templar stone dungeon corridor from the preceding motion clip with the padlocked iron barred cell door along the right masonry wall shut tight, the camera tracks forward with small amplitude at medium speed right behind S1 as the unhelmeted dark-haired warrior in dark brown fur-trimmed leather armor runs down the center of the empty damp flagstones toward the far archway; the side arches and both edges of the corridor stay empty, and straight ahead in the distant central archway a single lone unreferenced Templar guard in a steel helmet and white surcoat with a red cross steps forward holding a broadsword. In one unbroken wide-medium shot with minimal air haze, S1 stays on the left side facing that sole helmeted guard on the right side. S1 raises his curved Turkish saber parrying the lone guard's overhead broadsword strike in sharp golden sparks, drives a heavy shoulder shove knocking that same guard down onto the wet flagstones beside the right-side stone pillar, then steps cleanly past him and keeps sprinting straight ahead toward the exit archway while the sole fallen guard stays visible beside the pillar, grounded PG-13 1v1 medieval swordplay.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  (Yok — saf aksiyon ve çelik çarpışması)

#### Sahne 3 (00:23 – 00:30 | 7s | Base | Blok 3 — Ara Geçiş) — *Ingredients (1): Tapınak Kalesi Zindanı Kapalı (Mekan)*
- **ComfyUI Prompt:**
  `In an oppressive low-angle architectural transition down the empty damp vaulted medieval Templar stone dungeon corridor, the camera pushes in with small amplitude at slow speed along the central wet flagstone floor: heavy rusted iron barred cell doors stand tightly shut and padlocked along the right masonry arches while flickering orange wall torches throw long warm amber reflections over damp stone pavers and pale dust shafts filter softly down from a barred high window left; hanging iron shackles stir gently beside shadowed timber barrels in a chilly underground draft as thin charcoal woodsmoke curls calmly past vaulted ribs, establishing somber medieval imprisonment.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kapanan demir kapı, Turgut ile Yiğit'i Tapınak zindanında bıraktı."

#### Sahne 4 (00:30 – 00:39 | 9s | Base | Blok 4) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Turgut Alp, Üstad Petruccio*
- **ComfyUI Prompt:**
  `In a stark chiaroscuro torchlit medium two-shot inside the damp vaulted Templar stone cell framed by rusted iron bars, hanging wall shackles, and glowing orange wall flame shadows, the camera trucks right with small amplitude at slow speed: kneeling heavily on the right wearing his dark olive-brown long-sleeve tunic and worn shaggy sheepskin fur vest with empty hands manacled in rusted iron wrist chains and tied-back dark wavy hair catching amber flame light, dizzy warrior S1 bows his forehead momentarily fighting off dark fog before breathing deeply and lifting fierce steady eyes strictly left; standing calmly left wrapped in his deep crimson-and-black striped hooded Templar robe and chainmail sleeves holding a dark hammered brass chalice emitting faint wisps of steam, calculating elder S2 watches S1 silently expecting collapse as iron links clink softly against limestone.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Zehirli şerbetle aklını bulandırmak istedikleri Turgut, zikirle karanlığa direniyordu."

#### Sahne 5 (00:39 – 00:49 | 10s | Extend | Blok 4) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Turgut Alp, Üstad Petruccio*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same chiaroscuro torchlit Templar stone cell and rusted iron shackles from the preceding motion clip, the camera pushes in with small amplitude at slow speed: kneeling upright on the right in his dark olive-brown long-sleeve tunic and worn shaggy sheepskin fur vest gripping his heavy iron wrist chains taut, unbroken warrior S1 raises his dust-streaked chin with blazing clarity locking fierce defiant eyes strictly left straight onto S2's face; standing left in his crimson-and-black striped hooded robe holding the dark brass chalice lowered slightly near his waist, cold elder S2 narrows his watchful eyes beneath his hood as warm orange wall embers drift upward across the damp vault.`
- **Diyalog (TR):**
  Turgut Alp: "Zehriniz de zindanınız da beni yıkamaz. Allah'ın adı yüreğimde diri!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 6 (00:49 – 00:59 | 10s | Base | Blok 5) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Üstad Petruccio, Şehzade Yiğit Alp*
- **ComfyUI Prompt:**
  `In a tense warm-torchlit medium two-shot inside a stone arched upper chamber of the Templar fortress illuminated by tall wall sconces, pale drifting embers, and deep vaulted shadows across rough limestone walls, the camera holds a static shot: standing smoothly left in his deep crimson-and-black striped hooded robe with open calm hands folded softly before his leather belt, poised elder S1 leans slightly forward speaking gently toward S2 with calculating smoothness; standing upright at clear respectful distance on the right wearing his weathered dark grey wool cloak over belted grey-brown tunic with clean spotless face and messy dark hair, resolute teenage prince S2 keeps both shoulders squared and hands resting steadily at his cloak lapels, locking proud unbroken dark eyes strictly left onto S1's face in quiet dignity.`
- **Diyalog (TR):**
  Üstad Petruccio: "Bize güvenirsen büyük bir gelecek seni bekler şehzade. Dostluğumuzu hafife alma."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 7 (00:59 – 01:08 | 9s | Base | Blok 6) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), İzadora, Şehzade Yiğit Alp*
- **ComfyUI Prompt:**
  `In a soft firelit medium two-shot beside an arched stone window recess inside the quiet upper gallery of the Templar fortress bathed in warm candle glow and cool evening haze, the camera pushes in with small amplitude at slow speed: standing gently left at modest distance dressed completely modestly in her fitted deep-crimson and gold-embroidered medieval court gown and matching silk veil covering her hair and shoulders, graceful noblewoman S1 tilts her head softly with sympathetic curiosity keeping warm hazel eyes locked strictly right onto S2; standing straight on the right wearing his weathered dark grey wool cloak and belted tunic with clean spotless face, guarded teenage prince S2 tightens his jaw subtly and shakes his head once with proud loyalty staring strictly left back at S1.`
- **Diyalog (TR):**
  İzadora: "Yine Turgut abini mi düşünüyorsun şehzade? İstersen amcamla senin için konuşurum."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 8 (01:08 – 01:16 | 8s | Base | Blok 7) — *Ingredients (4): Halep Hanı İçi (Mekan), Ertuğrul Bey, Bamsı Beyrek, Doğan Alp*
- **ComfyUI Prompt:**
  `In a heavy lantern-lit predawn medium-wide three-shot inside the striped-limestone Aleppo caravanserai hideout illuminated by swaying brass oil lanterns against deep indigo twilight sky and crimson kilims draped over stone benches behind, the camera trucks left with small amplitude at slow speed: seated heavily center-left upon a low stone ledge wearing dusty dark fur-trimmed leather armor with curved saber resting across his knees, battered warrior S1 exhales deeply pressing one clenched fist against his brow in quiet grief before raising hardened eyes across the yard; standing loyally center-right in fur-shouldered plated brown leather armor gripping his twin sword hilts, broad-shouldered bearded alp S2 exchanges a grim silent glance with scout S3 leaning tensely beside the striped stone arch far right with bow slung over his shoulder.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kapandan yaralı çıkan Ertuğrul ve alpleri, öfke ve hüzünle yeni günün hesabını kurdu."

---

### Perde 2: Sınırda Çevrilen Süleyman Şah, Hayber Ruhu ve Göç Yolu (01:16 – 02:45 | 89s)

#### Sahne 9 (01:16 – 01:23 | 7s | Base | Blok 8 — Ara Geçiş) — *Ingredients (1): Halep Yolu Kervan Geçidi (Mekan)*
- **ComfyUI Prompt:**
  `In a sweeping sunlit atmospheric establishing view along the completely empty rugged ochre and warm-sandstone Syrian border canyon pass, the camera pushes in with large amplitude at slow speed following the winding dusty caravan track downward between jagged rocky cliffs and dry winter scrub: far beyond the sunlit valley floor rises the pale limestone citadel silhouette of Aleppo resting beneath hazy golden afternoon sky and distant snow-capped mountain ridges; faint dry mountain breeze lifts tiny golden dust motes lazily across weathered trail boulders and warm ochre rock faces, capturing crisp historical border grandeur and quiet suspense.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halep kapısından çevrilen Süleyman Şah, soğuk dağ geçidinde bekleyişe çekildi."

#### Sahne 10 (01:23 – 01:33 | 10s | Base | Blok 9) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Süleyman Şah, Hayme Ana*
- **ComfyUI Prompt:**
  `In a deeply dignified overcast-winter medium two-shot beside the crackling orange campfire tucked beneath the snow-crusted medieval stone arch shelter of the mountain pass with saddled horses tethered along the snowy road behind, the camera pushes in with small amplitude at slow speed: seated squarely left-of-center on a low wooden camp stool wearing his tall black fur-trimmed bork hat, dark geometric embroidered kaftan with three brass medallions, and full white beard glowing warmly in firelight, weathered chieftain S1 warms both steady hands near rising orange embers while turning firm earnest eyes strictly right toward S2; standing protectively right in her dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, steady matriarch S2 drapes a thick woven shawl gently closer across S1's shoulder meeting his gaze squarely as snowflakes drift calmly past icicle-hung stone arches.`
- **Diyalog (TR):**
  Süleyman Şah: "Artık geri dönmek olmaz Hayme. Oba göçe çıktı, Ertuğrul'dan haber gelmeden dönmeyiz."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 11 (01:33 – 01:42 | 9s | Extend | Blok 9) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Hayme Ana, Süleyman Şah*
- **ComfyUI Prompt:**
  `Continuing smoothly beside the exact same crackling stone-arch campfire, drifting winter snowflakes, and tethered horses from the preceding motion clip, the camera holds a static shot: standing resolutely on the right in her dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan, noble matriarch S1 lifts her chin warmly keeping one steady reassuring hand resting gently upon S2's shoulder while locking unwavering affectionate eyes strictly left onto S2's weathered face; seated calmly left in his tall black fur-trimmed bork hat and dark embroidered kaftan, white-bearded chieftain S2 nods slowly absorbing her fierce quiet courage as bright amber campfire sparks curl upward into cool slate-blue winter air.`
- **Diyalog (TR):**
  Hayme Ana: "Kayı'nın hatunları dağ gibi duracak ki, yiğitlerimiz aslan gibi kükresin beyim."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 12 (01:42 – 01:50 | 8s | Base | Blok 10) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Deli Demir, Gökçe Hatun*
- **ComfyUI Prompt:**
  `In a brooding twilight campfire-lit medium two-shot inside the snowy stone-arch mountain pass shelter with icicles glinting coldly along stone masonry and pale woodsmoke rising into deep blue winter dusk, the camera pans right with small amplitude at slow speed: seated despondently on a wooden crate right wearing her fur-trimmed patterned cap and embroidered dark wool nomad coat, weary young woman S2 stares downward toward glowing embers with shadowed worry across her eyes; stepping squarely into the warm orange firelight on the left in his heavy weathered brown leather blacksmith apron over dark wool tunic, stout grey-bearded veteran S1 taps the hilt of a forged saber firmly on his boot sole calling S2's head upward with fierce fatherly resolve.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Şehre sokulmayışın ağırlığı kampı sararken, Deli Demir alplerin başını yeniden kaldırdı."

#### Sahne 13 (01:50 – 02:00 | 10s | Base | Blok 11) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Deli Demir, Süleyman Şah*
- **ComfyUI Prompt:**
  `In a stirring firelit winter-dusk medium two-shot inside the snowy stone-arch ruin shelter framed by glowing orange hearth flames, rising thin woodsmoke, dark timber awning beams, and snow-covered mountain cliffs looming in slate-blue twilight behind, the camera pushes in with small amplitude at slow speed: standing squarely left wearing his heavy weathered brown leather blacksmith apron over dark wool tunic with thick grey beard illuminated by bright orange embers, spirited veteran S1 raises one sturdy gloved fist warmly toward chest height speaking with roaring faithful conviction while looking strictly right toward S2; seated solidly right beside the warm fire in his tall black fur-trimmed bork hat and dark kaftan, proud white-bearded chieftain S2 listens with lifting eyes and renewed quiet strength as glowing sparks drift steadily across the cold dusk air.`
- **Diyalog (TR):**
  Deli Demir: "Zaferle değil, seferle yükümlüyüz beyim. Hayber kapısını açan Allah, Halep'i de açar!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 14 (02:00 – 02:07 | 7s | Base | Blok 12 — Ara Geçiş) — *Ingredients (1): Karlı Orman (Mekan)*
- **ComfyUI Prompt:**
  `In a crisp melancholic winter establishing view overlooking the misty snow-laden Anatolian pine gorge, the camera tilts up with small amplitude at slow speed from foreground dark felt Kayi yurt roofs and wooden palisade posts exhaling thin silver plumes of morning woodsmoke upward across towering snow-draped evergreen slopes and sheer frost-rimmed mountain crags fading gently into pale grey winter mist: light powdery snow drifts softly through freezing mountain air over silent pine boughs and deep winter stillness, establishing solemn migration journey scale and atmospheric depth.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Yoldaki göç kafilesinde Gündoğdu umutla yürürken, Kurdoğlu sinsice fırsat kolluyordu."

#### Sahne 15 (02:07 – 02:17 | 10s | Base | Blok 13) — *Ingredients (3): Karlı Orman (Mekan), Gündoğdu Bey, Selcan Hatun (Hamile)*
- **ComfyUI Prompt:**
  `In a poignant overcast-winter medium two-shot along a misty snow-covered Anatolian pine trail framed by frosted evergreen branches and quiet drifting snowflakes, the camera trucks right with small amplitude at slow speed: standing warmly left dressed in his thick wolf-fur collared dark brown embroidered leather coat with neat dark beard, hopeful nobleman S1 steps gently closer resting one reassuring gloved palm softly on S2's upper arm while looking earnestly right into S2's eyes; standing gracefully right wearing her ornate silver beaded headdress, silver-turquoise belt, and deep navy-and-gold brocade gown over her pronounced pregnant belly with both hands cradled tenderly over her belly, proud dark-eyed noblewoman S2 gazes strictly left at her husband with quiet emotional depth as pale winter breath curls briefly in the cold mountain air.`
- **Diyalog (TR):**
  Gündoğdu: "Yolumuz zorludur hatun. Lakin evladımızı yeni yurdumuz Halep'te huzurla büyüteceğiz."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 16 (02:17 – 02:26 | 9s | Extend | Blok 13) — *Ingredients (3): Karlı Orman (Mekan), Selcan Hatun (Hamile), Gündoğdu Bey*
- **ComfyUI Prompt:**
  `Continuing smoothly along the exact same misty snow-covered Anatolian pine trail and drifting winter snowflakes from the preceding motion clip, the camera holds a static shot: standing gracefully right wearing her ornate silver beaded headdress, silver-turquoise belt, and deep navy-and-gold brocade gown over her pronounced pregnant belly, proud noblewoman S1 lifts one delicate hand gently onto S2's wolf-fur sleeve keeping steady devoted eyes locked strictly left straight onto S2's face; standing left in his wolf-fur collared brown leather coat, bearded nobleman S2 smiles faintly with reassuring protective warmth as powdery snow settles lightly across their shoulders.`
- **Diyalog (TR):**
  Selcan: "Hava iyice sertleşti Gündoğdu. Senin yanında oldukça bana hiçbir şey olmaz."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 17 (02:26 – 02:36 | 10s | Base | Blok 14) — *Ingredients (3): Karlı Orman (Mekan), Kurdoğlu, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `In a guarded cool-winter medium two-shot beside frosted pine trunks along the snowy migration path draped in pale grey mountain fog, the camera pushes in with small amplitude at slow speed: standing slightly hunched left wrapped in his heavy dark grey fur robe with grey-streaked beard and shrewd watchful eyes, scheming tribal elder S1 extends a small cloth-sealed earthenware honey jar smoothly forward with calculated warmth while fixing sharp subtle eyes strictly right onto S2; standing upright right in his thick wolf-fur collared brown leather coat with tightened jaw and cautious brow, suspicious nobleman S2 receives the clay jar slowly keeping guarded eyes locked strictly left on S1's face as snowflakes settle softly across fur collars.`
- **Diyalog (TR):**
  Kurdoğlu: "Selcan kızımız bu baldan yesin, güçlensin. Bu obaya bey olma sırası sendedir Gündoğdu."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 18 (02:36 – 02:45 | 9s | Base | Blok 15) — *Ingredients (2): Karlı Orman (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `In a chilling winter close-medium study along the fog-wrapped snow-covered Anatolian pine ridge with pale overcast winter light sharpening deep weathered creases across S1's face, the camera pushes in with small amplitude at slow speed: standing solitary center-frame wrapped tightly in his heavy dark grey fur robe beneath frosty evergreen boughs, shrewd grey-bearded elder S1 watches steadily off-screen right as his polite courteous mask melts away into an icy calculating half-smile; folding both gnarled hands slowly behind his back while icy mountain wind blows thin snow mist across the dark tree trunks behind him, S1 narrows cold patient eyes like a winter predator awaiting news from afar.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Gündoğdu'ya tatlı sözlerle yaklaşan Kurdoğlu, gölgede büyük fırtınanın vaktini bekliyordu."

---

### Perde 3: Halep Sarayı'nda Altın Kafes ve Akdeniz Ticaret Kumpası (02:45 – 04:03 | 78s)

#### Sahne 19 (02:45 – 02:52 | 7s | Base | Blok 16 — Ara Geçiş) — *Ingredients (1): Halep Sarayı Odası (Mekan)*
- **ComfyUI Prompt:**
  `In a serene sunlit architectural transition across the completely empty opulent 13th-century Ayyubid Aleppo palace guest chamber, the camera trucks right with small amplitude at slow speed past carved honey-colored sandstone Islamic arches and glowing antique hammered brass hanging lanterns: tall geometric wooden mashrabiya lattice windows spill warm golden morning sunbeams alive with slowly floating sunlit dust motes across crimson-and-gold woven silk divan cushions, an inlaid octagonal cedar side table, and patterned Anatolian-Syrian carpets laid neatly over cool polished limestone flagstones, evoking luminous tranquil medieval splendor.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Yarası ağırlaşan Halime, hekim tavsiyesiyle Halep Sarayı'na, Leyla'nın odasına alındı."

#### Sahne 20 (02:52 – 03:00 | 8s | Base | Blok 17) — *Ingredients (3): Halep Sarayı Odası (Mekan), Halime Hatun, Leyla Hatun*
- **ComfyUI Prompt:**
  `In a graceful golden-hour medium two-shot inside the sunlit carved-sandstone Aleppo palace chamber illuminated by slanted sunbeams pouring through tall geometric mashrabiya wooden lattice windows and warm hanging brass lanterns, the camera pans left with small amplitude at slow speed featuring only two women in the frame: seated upright modestly left-of-center propped gently against crimson-and-gold silk divan cushions completely dressed in her high-necked embroidered burgundy dress and dark burgundy headscarf, recovering noblewoman S1 folds her hands softly in her lap gazing warily right across the unfamiliar chamber; entering serenely from the sandstone archway on the right dressed modestly in her deep emerald-green and antique-gold embroidered silk caftan and matching emerald headscarf, kind Ayyubid princess S2 carries a polished hammered silver goblet gliding quietly across patterned rugs toward S1 as golden dust motes drift warmly in the air.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Saray entrikalarından kaçan Halime, bu yabancı duvarlar arasında ilk şefkati Leyla'da buldu."

#### Sahne 21 (03:00 – 03:09 | 9s | Extend | Blok 17) — *Ingredients (3): Halep Sarayı Odası (Mekan), Leyla Hatun, Halime Hatun*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same sunlit honey-sandstone Aleppo palace guest chamber from the preceding motion clip, the camera pushes in with small amplitude at slow speed: standing gracefully on the right in her modest deep emerald-green and antique-gold embroidered silk caftan and emerald headscarf, warm hazel-eyed princess S1 sets the hammered silver goblet gently down onto the inlaid octagonal cedar side table beside the divan, folds her hands calmly at her waist, and turns a sincere gentle reassuring smile strictly left toward S2; seated modestly left against crimson silk cushions in her embroidered burgundy dress and dark burgundy headscarf, attentive noblewoman S2 relaxes her shoulders slightly meeting S1's kind eyes steadily amidst bright slanted sunbeams.`
- **Diyalog (TR):**
  Leyla Hatun: "Merak etme misafir. Yaraların iyileşene kadar kendi odamda güvendesin."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 22 (03:09 – 03:17 | 8s | Base | Blok 18) — *Ingredients (4): Halep Sarayı Odası (Mekan), Emir El-Aziz, Halime Hatun, Leyla Hatun*
- **ComfyUI Prompt:**
  `In a luminous sunlit three-shot inside the carved honey-sandstone Aleppo palace guest chamber where golden morning rays cut across tall geometric wooden lattice windows and crimson rugs, the camera trucks right with small amplitude at slow speed: stepping calmly across the arched threshold right wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, handsome ruler S1 pauses dead mid-stride the instant his gaze settles strictly left upon S2, softening into startled spellbound fascination; resting modestly left-of-center against crimson silk cushions completely dressed in her burgundy dress and dark headscarf, recovering noblewoman S2 lowers her dark eyes politely in quiet shy reserve; standing gracefully center-right beside the divan in her emerald silk caftan and headscarf, perceptive sister S3 watches her brother's transfixed expression with subtle knowing surprise.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kardeşini ziyarete gelen Emir El-Aziz, Halime'yi gördüğü an bambaşka bir ateşle tutuldu."

#### Sahne 23 (03:17 – 03:27 | 10s | Base | Blok 19) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Şehzade Numan*
- **ComfyUI Prompt:**
  `In a stately golden-afternoon medium-wide two-shot inside the grand Aleppo palace throne hall framed by carved striped sandstone Islamic arches, hanging hammered brass chandeliers, smooth draped rear curtains, and patterned crimson carpets over polished marble tiles, the camera pushes in with small amplitude at slow speed: seated squarely on the sole central carved wooden throne atop the three-step dais left-of-center wearing his ornate ivory-and-gold silk turban and deep emerald gold-embroidered kaftan, regal ruler S1 rests one poised palm calmly on the throne armrest keeping his head turned and eyes locked strictly right onto S2 throughout the shot; standing upright at wide respectful diplomatic distance foreground right in his worn dark blue-grey noble tunic with hands clasped humbly before his belt, gaunt elder prince S2 looks steadily left toward S1 with guarded quiet courtesy as warm slanted sunbeams illuminate drifting motes across the vast hall.`
- **Diyalog (TR):**
  Emir El-Aziz: "Kızın şifa bulana kadar sarayımda kal Numan Efendi. Sana da hemen bir oda hazırlattım."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 24 (03:27 – 03:37 | 10s | Base | Blok 20) — *Ingredients (4): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Nasır, Titus (Tüccar)*
- **ComfyUI Prompt:**
  `In an imperial afternoon medium-wide three-shot inside the sunlit Aleppo palace throne hall framed by towering striped sandstone Islamic arches, hanging brass chandeliers, and patterned red carpets across polished marble tiles, the camera trucks left with small amplitude at slow speed: seated squarely on the sole central carved wooden throne atop the three-step dais left-of-center in his ivory-and-gold turban and emerald gold-embroidered kaftan, confident ruler S1 gestures graciously right granting trade authority while keeping eyes fixed strictly right onto S2 and S3; standing dutifully center-right in burnished bronze lamellar armor and crimson cloak, scheming commander S2 bows his head with smooth deference beside disguised scarred merchant S3 standing respectfully far right wrapped in coarse earth-brown wool merchant robes and travel scarf concealing cold triumphant eyes.`
- **Diyalog (TR):**
  Emir El-Aziz: "Senin güvendiğin adama ben de güvenirim Nasır. Halep'in bütün ticaret yolları artık avuçlarındadır."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 25 (03:37 – 03:44 | 7s | Base | Blok 21) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, İzadora*
- **ComfyUI Prompt:**
  `In an atmospheric late-afternoon depth shot along the grand striped-sandstone colonnade of the Aleppo palace throne hall bathed in warm golden sunbeams and cool shadowed arches, the camera performs an arc shot with small amplitude at slow speed: standing foreground left wearing his ivory-and-gold silk turban and deep emerald gold-embroidered kaftan with hands clasped thoughtfully behind his back, handsome Emir S1 gazes wistfully out toward the bright arched courtyard doorway lost in private fascination; deep in the shadowed colonnade background right beside a carved limestone column dressed modestly in her fitted deep-crimson and gold-embroidered court gown and matching silk veil covering shoulders and chest, observant Byzantine noblewoman S2 watches S1's profile sharply with narrowed calculating hazel eyes and a subtle cold crease along her brow.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halime'ye tutulan Emir'in değişimi, saraydaki gizli göz İzadora'dan kaçmadı."

#### Sahne 26 (03:44 – 03:54 | 10s | Base | Blok 22) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), İzadora, Nasır*
- **ComfyUI Prompt:**
  `In a conspiratorial low-key dusk medium two-shot tucked inside a shadowed carved sandstone alcove off the Aleppo palace hall lit by a single glowing amber brass wall oil lamp slicing across cool evening stone shadow, the camera holds a static shot: standing crisply left at modest arms-length distance wearing her modest deep-crimson and gold-embroidered medieval court gown and matching crimson silk veil, shrewd spy S1 turns swiftly toward S2 locking intense sharp hazel eyes strictly right onto S2's face; standing rigidly right in burnished bronze-and-leather lamellar armor and heavy dark crimson cloak with one gloved hand resting steadily on his sword pommel, cold commander S2 listens with grim unblinking stillness facing strictly left toward S1 as dim courtyard lantern light flickers softly beyond the carved arch.`
- **Diyalog (TR):**
  İzadora: "El-Aziz'in aklı o yeni kızda Nasır. Onu avucumuzda tutmak için şahitleri hemen susturmalıyız."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 27 (03:54 – 04:03 | 9s | Extend | Blok 22) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Nasır, İzadora*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same shadowed carved sandstone colonnade alcove and warm flickering wall oil lamp from the preceding motion clip, the camera pushes in with small amplitude at slow speed: standing rigidly on the right in burnished bronze-and-leather lamellar armor and heavy dark crimson cloak, cold commander S1 tilts his bearded chin slightly tightening his gloved fingers around his sword pommel while locking icy ruthless eyes strictly left onto S2's face; standing composed left in her modest deep-crimson and gold-embroidered court gown and matching silk veil, sharp-eyed noblewoman S2 nods subtly with cool dark satisfaction as twilight deepens beyond the arches.`
- **Diyalog (TR):**
  Nasır: "Merak etme. Yalancı şahitlerin işini bu gece bitiriyorum. Sen gözünü Emir'den ayırma."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 4: Dergâh Baskını, İbn-i Arabi'nin Dersi ve Saray Haberi (04:03 – 05:16 | 73s)

#### Sahne 28 (04:03 – 04:10 | 7s | Base | Blok 23 — Ara Geçiş) — *Ingredients (1): Halep İbn-i Arabi Dergâhı (Mekan)*
- **ComfyUI Prompt:**
  `In a tranquil golden-morning establishing view inside the completely empty 13th-century Aleppo Sufi manuscript lodge and library, the camera pushes in with small amplitude at slow speed across patterned crimson-and-ochre kilim floor rugs toward the luminous sunlit far sanctuary wall: pale carved sandstone Islamic arches frame neat rows of dark cedar bookstands holding worn leather-bound Arabic manuscripts and neatly tied parchment scrolls, antique brass hanging oil lamps glowing warm amber, and delicate ribbons of aromatic white incense rising slowly through slanted dawn sunbeams pouring across quiet polished stone flagstones.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Atabey'in izini süren Nasır, sabah ezanıyla İbn-i Arabi'nin dergahına dayandı."

#### Sahne 29 (04:10 – 04:20 | 10s | Base | Blok 24) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), Nasır, İbn-i Arabi*
- **ComfyUI Prompt:**
  `In a tense morning-lit medium two-shot inside the sunlit Aleppo Sufi manuscript hall framed by carved sandstone arches, cedar manuscript stands, woven kilim carpets, and gentle curls of incense smoke drifting through golden dawn rays, the camera trucks right with small amplitude at slow speed: striding firmly into the left half of the frame in burnished bronze-and-leather lamellar armor and heavy dark crimson cloak with hand poised taut on his leather sword belt, stern commander S1 raises his chin arrogantly locking hard eyes strictly right onto S2; standing serenely right beside a cedar bookstand wearing his crisp white wrapped turban and plain dark brown coarse wool cloak with hands tucked calmly inside wide sleeves, venerable white-bearded Sufi sage S2 meets S1's glare squarely left in unshakeable calm stillness.`
- **Diyalog (TR):**
  Nasır: "Emir'in emridir! Şahabettin'i arıyoruz. Sakın engel olmayın!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 30 (04:20 – 04:31 | 11s | Extend | Blok 24) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), İbn-i Arabi, Nasır*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same sunlit Aleppo Sufi manuscript lodge, golden dawn rays, and curling incense wisps from the preceding motion clip, the camera pushes in with small amplitude at slow speed: standing completely unmoved on the right in his white wrapped turban and plain dark brown wool cloak, luminous white-bearded sage S1 raises one calm open palm lightly in timeless spiritual dignity keeping piercing serene eyes locked strictly left straight into S2's gaze; standing stiffly left in burnished bronze lamellar armor and dark crimson cloak, impatient commander S2 stiffens slightly beneath the quiet weight of S1's gaze as sunlit dust motes float steadily between the carved arches.`
- **Diyalog (TR):**
  İbn-i Arabi: "Aşık isen can baş üzere gel beri. Münkir isen bak kapıdan dön geri. Nice içi kafir dışı Müslüman vardır."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 31 (04:31 – 04:39 | 8s | Base | Blok 25) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), Nasır, İbn-i Arabi*
- **ComfyUI Prompt:**
  `In a crisp sunlit medium-wide exit view inside the peaceful Aleppo Sufi manuscript hall framed by carved sandstone Islamic arches, cedar bookstands, and sunlit dust shafts, the camera pans left with small amplitude at slow speed: glaring fiercely one final heartbeat on the left in burnished bronze lamellar armor and heavy dark crimson cloak, humiliated commander S1 pivots sharply on his heel sweeping his dark crimson cloak outward and marching briskly back out through the arched wooden entrance doorway; remaining calmly anchored right in his white turban and plain coarse brown wool cloak, serene white-bearded sage S2 folds both hands peacefully forward watching S1 depart as tranquil incense ribbons curl softly upward.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Büyük alimin ağır sözleri karşısında eli boş kalan Nasır, öfkeyle dergahtan çekildi."

#### Sahne 32 (04:39 – 04:49 | 10s | Base | Blok 26) — *Ingredients (3): Halep Hanı İçi (Mekan), Doğan Alp, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In an urgent twilight lantern-lit medium two-shot inside the medieval Aleppo striped-limestone caravanserai courtyard arches illuminated by glowing hanging brass oil lanterns against deep indigo dusk sky and crimson kilim-draped stone benches behind, the camera pushes in with small amplitude at slow speed: stepping quickly through the stone archway left wearing rugged brown fur-trimmed leather armor with bow and leather quiver strapped across his back, breathless scout S1 lifts both dusty hands in sharp alarm looking strictly right into S2's eyes; standing solidly right beside a striped sandstone pillar in dark fur-trimmed leather armor, resolute warrior S2 pivots swiftly facing strictly left toward S1 with jaw tightening in sudden shock as swaying brass lamps cast warm flickering light across weathered stone.`
- **Diyalog (TR):**
  Doğan Alp: "Nasır dergahı bastı ama eli boş döndü beyim. Lakin Halime Sultan'ın yarası ağırlaşmış, saraya almışlar!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 33 (04:49 – 04:57 | 8s | Base | Blok 27) — *Ingredients (4): Halep Hanı İçi (Mekan), Ertuğrul Bey, Bamsı Beyrek, Doğan Alp*
- **ComfyUI Prompt:**
  `In a heavy lantern-lit evening three-shot inside the striped-limestone Aleppo caravanserai chamber glowing amber beneath suspended pierced brass oil lamps, the camera pushes in with small amplitude at slow speed: frozen center-left in dark fur-trimmed leather armor with stunned grief flashing swiftly into iron focus across his dark eyes, torn warrior S1 clenches his right fist hard beside his leather sword belt turning slowly toward the distant arched doorway; watching solemnly from center-right in fur-shouldered plated brown leather armor, bearded warrior S2 lays a steady silent hand on his own chest beside watchful scout S3 standing far right with grim quiet resolve.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halime'nin sarayda olduğunu duyan Ertuğrul, bir kez daha zorlu bir yol ayrımındaydı."

#### Sahne 34 (04:57 – 05:07 | 10s | Base | Blok 28) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Ertuğrul Bey, Şehzade Numan*
- **ComfyUI Prompt:**
  `In a hushed sunlit-shadow medium two-shot sheltered inside a quiet striped-sandstone archway off the medieval Aleppo limestone courtyard with warm sunlit domes and hanging silk trade banners softened deeply out of focus in the rear, the camera holds a static shot: leaning earnestly close on the left in weathered dark fur-trimmed leather armor with intense protective concern tightening his brow, fierce warrior S1 clasps one firm steadying hand lightly on S2's forearm locking dark urgent eyes strictly right onto S2's face; standing upright right in his worn dark blue-grey noble tunic with tired stoic eyes and grey-streaked beard, worried elder prince S2 listens intently looking strictly left at S1 as warm afternoon courtyard dust drifts through shaded sandstone masonry.`
- **Diyalog (TR):**
  Ertuğrul: "O saray tehlikeli bir yılan yuvasıdır şehzadem. Halime'yi de kendinizi de oradan çıkarmanız gerek."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 35 (05:07 – 05:16 | 9s | Extend | Blok 28) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Şehzade Numan, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `Continuing smoothly beneath the exact same shaded striped-sandstone Aleppo courtyard archway from the preceding motion clip, the camera pushes in with small amplitude at slow speed: standing right in his worn dark blue-grey noble tunic, gaunt elder prince S1 places his weathered right hand firmly over S2's leather-bracered forearm nodding once with grave trust while keeping resolute tired eyes locked strictly left straight onto S2's face; standing steady left in dusty fur-trimmed leather armor, watchful warrior S2 holds his protective stance listening quietly as warm sunlit dust motes shimmer softly beyond the shadowed sandstone arch.`
- **Diyalog (TR):**
  Şehzade Numan: "Sana inanıyorum Ertuğrul. Bir yolunu bulup El-Aziz'i atlatarak kızımı çıkaracağım."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 5: Afşin Bey'in Zindana Sızması, Büyük Plan ve Sınırdan Elçi (05:16 – 06:35 | 79s)

#### Sahne 36 (05:16 – 05:22 | 6s | Base | Blok 29 — Ara Geçiş) — *Ingredients (2): Tapınak Kalesi Zindanı Kapalı (Mekan), Afşin Bey*
- **ComfyUI Prompt:**
  `In a suspenseful low-angle midnight stealth tracking shot inside the damp vaulted medieval Templar stone dungeon passage lined with padlocked iron cell bars and flickering orange wall torches reflecting over wet flagstones, the camera tracks backward with small amplitude at slow speed ahead of S1: emerging silently from the deep shadowed far archway wearing his heavy dark brown hooded wool cloak over brown quilted leather armor, solitary composed intelligence master S1 glides smoothly forward hugging the mossy stone wall, pausing briefly beneath a flickering torch to scan the dark corridor with sharp piercing eyes before slipping quietly deeper into the vaulted shadows.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Aynı gece Tapınak kalesinin karanlığına beklenmedik bir gölge sızdı."

#### Sahne 37 (05:22 – 05:30 | 8s | Base | Blok 30) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Afşin Bey, Turgut Alp*
- **ComfyUI Prompt:**
  `In a stealthy torchlit midnight medium two-shot beside the vertical rusted iron cell bars inside the damp vaulted Templar stone dungeon lit by flickering warm orange wall sconces and pale hanging haze, the camera trucks right with small amplitude at slow speed: gliding silently along the left corridor wall wearing his heavy dark brown hooded wool cloak pulled neatly over his quilted brown leather armor, composed Seljuk master S1 halts close outside the iron bars glancing briefly down the dark hallway before fixing calm sharp eyes strictly right onto S2; kneeling inside the shadowed right cell wearing his dark olive-brown tunic and worn shaggy sheepskin vest with iron wrist chains hanging from his hands, dust-streaked warrior S2 lifts his head abruptly widening dark startled eyes strictly left in silent recognition.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Rahip kılığında kaleye giren Afşin Bey, zincir altındaki Turgut'un hücresine ulaştı."

#### Sahne 38 (05:30 – 05:40 | 10s | Extend | Blok 30) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Afşin Bey, Turgut Alp*
- **ComfyUI Prompt:**
  `Continuing smoothly beside the exact same rusted vertical iron cell bars and flickering torchlit stone vaults from the preceding motion clip, the camera pushes in with small amplitude at slow speed: leaning close left in his dark brown hooded wool cloak and brown quilted leather armor resting one gloved palm firmly along an iron bar, resolute intelligence master S1 lowers his voice with fierce unwavering certainty locking piercing eyes strictly right onto S2's face; crouched upright right inside the shadowed cell in his dark olive-brown tunic and shaggy fur vest gripping his iron wrist chains tightly, unbroken warrior S2 nods once fiercely with renewed fire shining in his eyes as warm orange torch embers drift softly through the damp vaulted air.`
- **Diyalog (TR):**
  Afşin Bey: "Şimdi konuşacak zaman değil Turgut. Acılarını bilirim, en kısa zamanda seni buradan çıkaracağız."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 39 (05:40 – 05:50 | 10s | Base | Blok 31) — *Ingredients (3): Halep Hanı İçi (Mekan), Atabey Şahabettin, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a focused lantern-lit evening medium two-shot inside the dim striped-limestone Aleppo caravanserai chamber glowing warmly under hanging pierced brass lanterns beside wooden crates, leather tack, and crimson woven kilims, the camera holds a static shot: standing upright left wearing his dark navy-and-cream silk turban and dark indigo velvet kaftan with neatly trimmed salt-and-pepper beard, dignified vizier S1 places one deliberate palm firmly upon a wooden supply crate locking serious determined eyes strictly right onto S2; standing solidly right in weathered dark fur-trimmed leather armor with arms poised and fierce focused gaze locked strictly left onto S1, resolute warrior S2 listens keenly as warm amber lantern light gleams softly across striped stone arches.`
- **Diyalog (TR):**
  Atabey Şahabettin: "El-Aziz'in önünde aklanmalıyım Ertuğrul. Mahkemedeki yalancı şahitleri konuşturursak bütün oyun bozulur."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 40 (05:50 – 05:59 | 9s | Extend | Blok 31) — *Ingredients (3): Halep Hanı İçi (Mekan), Ertuğrul Bey, Atabey Şahabettin*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same warm lantern-lit striped-limestone Aleppo caravanserai chamber and wooden crate table from the preceding motion clip, the camera pushes in with small amplitude at slow speed: standing solidly on the right wearing dark fur-trimmed leather armor, determined warrior S1 leans slightly forward setting his steady gloved hand firmly over the wooden crate edge locking resolute dark eyes strictly left onto S2's face; standing left in his dark navy-and-cream silk turban and dark indigo velvet kaftan, dignified elder S2 nods once with renewed solemn hope as warm swaying brass lantern light ripples gently across the carved arches.`
- **Diyalog (TR):**
  Ertuğrul: "Bu oyunu biz bozacağız Atabeyim. Önce seni aklayıp sonra obamızın yurdunu kurtaracağız."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 41 (05:59 – 06:09 | 10s | Base | Blok 32) — *Ingredients (3): Halep Hanı İçi (Mekan), Titus, Nasır*
- **ComfyUI Prompt:**
  `In a menacing low-key night medium two-shot tucked inside a shadowed striped-limestone corner archway of the Aleppo caravanserai lit from below by a single glowing iron brazier throwing flickering amber light and curling grey smoke upward, the camera pushes in with small amplitude at slow speed: leaning forward left wearing weathered chainmail and his dirty red-cross white surcoat shadowed under dark cloak folds, cold scarred commander S1 gestures sharply with one gloved hand locking shrewd ruthless eyes strictly right onto S2; standing taut right in burnished bronze lamellar armor and dark crimson cloak clasping his sword hilt tightly, calculating palace commander S2 watches S1 strictly left with cold wicked composure as glowing brazier sparks rise gently between dark stone pillars.`
- **Diyalog (TR):**
  Titus: "Ertuğrul şahitlerin peşine düşecek Nasır. Onları biz susturalım, tuzağı da tam önüne kuralım."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 42 (06:09 – 06:19 | 10s | Base | Blok 33) — *Ingredients (4): Dağ Geçidi Kampı (Mekan), Süleyman Şah, Deli Demir, Gökçe Hatun*
- **ComfyUI Prompt:**
  `In a solemn overcast winter-morning medium-wide three-shot beneath the snow-dusted stone-arch mountain pass shelter with saddled horses waiting along the snowy road behind, the camera pushes in with small amplitude at slow speed: standing dignified left wearing his tall black fur-trimmed bork hat and dark geometric embroidered kaftan with full white beard, resolute chieftain S1 rests one firm hand on his belt speaking with solemn trust strictly right toward S2 and S3; standing upright center-right in his brown leather blacksmith apron over dark wool tunic, loyal grey-bearded veteran S2 nods firmly beside brave young woman S3 standing far right in her fur-trimmed patterned cap and embroidered dark wool nomad coat who listens attentively with lifted chin.`
- **Diyalog (TR):**
  Süleyman Şah: "Halep'te neler döndüğünü bilmeliyiz Deli Demir. Gökçe'yi yanına al, şehre girip Ertuğrul'u bul."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 43 (06:19 – 06:27 | 8s | Base | Blok 34) — *Ingredients (4): Dağ Geçidi Kampı (Mekan), Hayme Ana, Deli Demir, Gökçe Hatun*
- **ComfyUI Prompt:**
  `In a moving overcast winter-morning departure shot outside the snow-dusted stone-arch mountain pass shelter along the curving snowy trail flanked by rugged white cliffs, the camera pans right with small amplitude at slow speed: standing warmly foreground left in her dark patterned headscarf and crimson-and-dark-green embroidered wool kaftan with both palms raised softly in quiet prayer, dignified matriarch S1 watches affectionately right as stout grey-bearded veteran S2 in his leather blacksmith apron and hooded young woman S3 in her embroidered nomad coat lead two bay saddle horses steadily forward along the slushy snow track heading toward the misty mountain pass ahead.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Hayme Ana'nın duasıyla yola çıkan Deli Demir ve Gökçe, gizlice Halep'e doğru sürdü."

#### Sahne 44 (06:27 – 06:35 | 8s | Base | Blok 35) — *Ingredients (3): Halep Sarayı Odası (Mekan), Halime Hatun, Leyla Hatun*
- **ComfyUI Prompt:**
  `In a tender moonlit midnight medium two-shot inside the dimly lit Aleppo palace guest chamber illuminated by pale silver moonlight filtering softly through tall geometric wooden mashrabiya lattice windows and one warm amber bedside brass oil lamp, the camera pushes in with small amplitude at slow speed featuring only two women in the frame: resting modestly propped against crimson silk pillows on the left divan completely dressed in her high-necked burgundy dress and dark burgundy headscarf, feverish noblewoman S1 lies calmly asleep turning her head slightly on the pillow in quiet rest; seated gently on the divan edge right dressed modestly in her deep emerald-green silk caftan and emerald headscarf, compassionate princess S2 leans tenderly left pressing a cool folded white linen compress gently across S1's warm forehead with quiet protective empathy.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Sarayda ateşler içinde sayıklayan Halime, yalnızca Ertuğrul ile Yiğit'in adını anıyordu."

---

### Perde 6: Susturulan Şahitler ve Gece Yarısı Saraya Sızma (06:35 – 07:42 | 67s)

#### Sahne 45 (06:35 – 06:42 | 7s | Base | Blok 36 — Ara Geçiş) — *Ingredients (1): Halep Saray Zindanı (Mekan)*
- **ComfyUI Prompt:**
  `In an ominous symmetrical midnight architectural transition down the completely empty grand striped-limestone lower palace corridor of Aleppo, the camera pushes in with small amplitude at slow speed along damp reflective stone flagstones: alternating beige-and-dark-ochre Islamic sandstone arches stretch deep into dark shadow lined symmetrically by heavy iron barred alcoves, hanging iron chains, and flickering orange wall torches casting shimmering warm gold pools across wet floor pavers while pale blue moonlight seeps downward through iron ceiling grates, framing chilling nocturnal conspiracy.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Gece çöktüğünde Nasır ve Titus, yalancı şahitleri susturup ölümcül kapanı kurdu."

#### Sahne 46 (06:42 – 06:50 | 8s | Base | Blok 37) — *Ingredients (3): Halep Hanı İçi (Mekan), Ertuğrul Bey, Bamsı Beyrek*
- **ComfyUI Prompt:**
  `In a tense midnight lantern-lit medium two-shot inside an abandoned striped-limestone side chamber of Aleppo where an overturned brass lantern flickers low over scattered parchment sheets on rough stone tiles, the camera pushes in with small amplitude at slow speed: crouching swiftly foreground left wearing dark fur-trimmed leather armor, sharp-eyed warrior S1 lifts a torn red-wax-sealed parchment scrap from the cold flagstones and rises slowly with grim realization hardening his jaw; standing guard right beside the open timber doorway gripping his twin curved sword hilts, broad-shouldered bearded alp S2 scans the dark empty archway shaking his head grimly as cold night breeze flutters loose papers across the stone floor.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlık sokakta şahitlere geç kalan Ertuğrul, kumpasın çoktan kurulduğunu anladı."

#### Sahne 47 (06:50 – 07:00 | 10s | Base | Blok 38) — *Ingredients (4): Halep Hanı İçi (Mekan), Ertuğrul Bey, Bamsı Beyrek, Doğan Alp*
- **ComfyUI Prompt:**
  `In a resolute night lantern-lit medium-wide three-shot inside the dim striped-limestone Aleppo caravanserai hideout illuminated by warm swaying pierced brass oil lamps casting deep shadow across carved arches and wooden stable doors, the camera pushes in with small amplitude at slow speed: standing firmly left wearing dark fur-trimmed leather armor with one steady hand resting atop his curved sword hilt, commanding warrior S1 turns sharp fearless eyes strictly right addressing his two sworn brothers; standing taut center-right in fur-shouldered plated brown leather armor gripping his twin curved sword hilts, broad-shouldered bearded alp S2 listens intently alongside alert scout S3 standing far right in rugged brown fur-trimmed armor with bow slung across his back, both locking fierce loyal eyes strictly left onto S1 amidst quiet drifting twilight air.`
- **Diyalog (TR):**
  Ertuğrul: "Üç şahide de yetişemedik. Kazanmış sandıkları an sarayın içine bizzat biz gireceğiz."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 48 (07:00 – 07:09 | 9s | Base | Blok 39) — *Ingredients (3): Halep Hanı İçi (Mekan), Bamsı Beyrek, Doğan Alp*
- **ComfyUI Prompt:**
  `In a tense night lantern-lit medium two-shot tucked beside a thick striped-limestone archway pillar inside the darkened Aleppo caravanserai passage illuminated by one dim flickering hanging brass lamp against deep indigo night shadow, the camera trucks left with small amplitude at slow speed: positioned restlessly left in fur-shouldered plated brown leather armor with thick braided black beard resting heavy knuckles on his twin curved sword hilts, loyal warrior S1 turns troubled fierce eyes strictly right toward S2; braced calmly right beside the carved stone column in rugged brown fur-trimmed armor holding his bow ready, keen-eyed scout S2 meets S1's gaze strictly left with steady composure as cool night breeze stirs faint courtyard dust.`
- **Diyalog (TR):**
  Bamsı: "Beyimizi o yılan yuvasında yalnız koyduk Doğan kardeş. Vallahi bu içime dokunur."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 49 (07:09 – 07:18 | 9s | Extend | Blok 39) — *Ingredients (3): Halep Hanı İçi (Mekan), Doğan Alp, Bamsı Beyrek*
- **ComfyUI Prompt:**
  `Continuing smoothly beside the exact same shadowed striped-limestone archway pillar and dim hanging brass lamp from the preceding motion clip, the camera holds a static shot: braced steadily right in rugged brown fur-trimmed leather armor gripping his recurve bow cleanly across his chest, calm scout S1 lifts his chin warmly offering steadfast brotherhood while locking reassuring eyes strictly left straight onto S2's face; standing left in fur-shouldered plated leather armor with hand resting on his twin sabers, fiery bearded warrior S2 exhales slowly nodding once in fierce agreement as pale moonlight rims the stone arches behind them.`
- **Diyalog (TR):**
  Doğan Alp: "Beyimiz başının çaresine bakar Bamsı kardeş. Allah büyüktür, işler yoluna girecek."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 50 (07:18 – 07:26 | 8s | Base | Blok 40) — *Ingredients (2): Halep Hanı İçi (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a sleek moonlit stealth tracking view beneath shadowed striped-limestone courtyard arches leading toward a heavy iron-studded wooden palace side portal bathed in cool indigo night haze and faint warm lantern light, the camera performs a tracking shot at slow speed following S1 from behind-right three-quarter angle: dressed in dark fur-trimmed leather armor with curved saber sheathed cleanly along his hip, solitary agile warrior S1 glides silently along the shadowed sandstone wall pausing a half-beat beside the timber portal to scan the quiet corridor ahead with hawk-like vigilance, eases the heavy wooden door quietly inward, and slips smoothly into the dark stone passage beyond.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Gece gibi sessiz adımlarla saraya sızan Ertuğrul, doğrudan canavarın koynuna yürüyordu."

#### Sahne 51 (07:26 – 07:34 | 8s | Base | Blok 41) — *Ingredients (2): Halep Sarayı Odası (Mekan), İzadora*
- **ComfyUI Prompt:**
  `In a suspenseful midnight candlelit medium view along the dimly lit Aleppo palace arched stone passage bathed in pale blue moonlight through carved latticework and flickering amber wall lamps, the camera trucks right with small amplitude at slow speed keeping pace beside S1: dressed completely modestly in her fitted deep-crimson and gold-embroidered court gown and matching silk veil covering her hair and shoulders, composed Byzantine spy S1 glides smoothly left-to-right across patterned floor rugs carrying a small hammered brass covered tray steadily in both hands, slowing slightly beneath a carved sandstone arch to cast a sharp triumphant side-glance down the shadowed hallway as warm lamp flame reflects darkly in her eyes.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Sarayın loş koridorlarında kurulan kumpas, son halkasına kadar örülmüştü."

#### Sahne 52 (07:34 – 07:42 | 8s | Base | Blok 42) — *Ingredients (2): Halep Saray Zindanı (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a razor-sharp torchlit midnight tracking view inside the striped-limestone lower Aleppo palace corridor where flickering orange wall torches cast shimmering amber reflections across damp stone flagstones and iron cell rings, the camera tracks backward with small amplitude at slow speed ahead of S1: advancing cautiously center-frame in dark fur-trimmed leather armor with weathered steady features catching warm wall flame, alert warrior S1 freezes abruptly mid-step at a faint metallic ring ahead in the shadows, dropping his right palm smoothly onto his curved saber hilt and turning his narrowed piercing gaze sharply toward the dark stone archways ahead.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Meşaleli taş koridorda ilerleyen Ertuğrul, gölgelerden gelen çeliğin sesini sezdi."

---

### Perde 7: Kurt Tuzağı, Çelik Çarpışması ve Sarayda Hapis — Büyük Final (07:42 – 09:04 | 82s)

#### Sahne 53 (07:42 – 07:52 | 10s | Base | Blok 43) — *Ingredients (3): Halep Saray Zindanı (Mekan), Titus, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In an electrifying torchlit midnight medium two-shot inside the grand striped-limestone lower Aleppo palace corridor glowing with flickering orange wall torches, wet reflective flagstones, and hanging iron wall rings, the camera pushes in with small amplitude at slow speed: stepping smoothly out from a shadowed left archway wearing weathered chainmail and his dirty red-cross white surcoat gripping a drawn steel broadsword angled low beside his knee, scarred Templar commander S1 smiles coldly with venomous triumph locking fierce eyes strictly right onto S2; standing centered-right in dusty dark fur-trimmed leather armor with calm steady shoulders and hand poised calmly atop his sheathed saber hilt, fearless warrior S2 holds his ground staring strictly left into S1's eyes as orange torch embers drift slowly across the corridor.`
- **Diyalog (TR):**
  Titus: "Tuzağa kuş gibi uçtun Ertuğrul! Artık kurtuluşun yok!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 54 (07:52 – 08:01 | 9s | Extend | Blok 43) — *Ingredients (3): Halep Saray Zindanı (Mekan), Ertuğrul Bey, Titus*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same torchlit striped-limestone lower Aleppo palace corridor and wet reflective flagstones from the preceding motion clip, the camera holds a static shot: standing upright on the right in dark fur-trimmed leather armor with icy fearless composure, resolute warrior S1 draws his gleaming forged-steel curved Turkish saber crisply out of its scabbard in one fluid ring of steel, raising the blade steadily into balanced guard while locking blazing unyielding eyes strictly left straight into S2's face; positioned left in chainmail and red-cross surcoat gripping his drawn broadsword, scarred rival S2 narrows his angry eyes tightening his grip as flickering orange wall flame flashes sharply along both steel edges.`
- **Diyalog (TR):**
  Ertuğrul: "Bizde kuş avlanmaz, yemlenir! Kuş avlayacağım derken kurda yem oldunuz!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 55 (08:01 – 08:10 | 9s | Base | Blok 44) — *Ingredients (3): Halep Saray Zindanı (Mekan), Ertuğrul Bey, Titus*
- **ComfyUI Prompt:**
  `Inside the smoky torchlit striped-limestone lower Aleppo palace corridor lit by blazing wall sconces and gleaming wet stone pavers, the camera shakes slightly while performing a tight tracking shot around the duel already colliding within close arm's reach from frame 1: fierce unhelmeted dark-haired warrior S1 on the left unleashes a swift blistering offensive exchange with his curved Turkish saber against scarred white-surcoated Templar commander S2 on the right; first catching S2's heavy downward broadsword cleave overhead in a bright erupting shower of golden sparks, S1 spins smoothly inside S2's reach slamming a heavy hilt-to-hilt blade lock glowing fiercely in orange flame light before driving a thunderous shoulder thrust that hurls S2 crashing hard backward against a striped sandstone archway pillar amidst swirling dust and torch smoke, grounded PG-13 medieval swordplay focused on sparks and heavy steel impact.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kılıçlar çekildi, karanlık koridorda çakan kıvılcımlar hainlerin tuzağını paramparça etti."

#### Sahne 56 (08:10 – 08:18 | 8s | Extend | Blok 44) — *Ingredients (2): Halep Saray Zindanı (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same smoky torchlit striped-limestone corridor and wet reflective flagstones from the preceding motion clip, the camera shakes slightly while tracking backward with small amplitude: standing squarely center-left in dusty fur-trimmed leather armor breathing sharply amidst bright swirling embers and drifting smoke, solitary fierce warrior S1 intercepts two unreferenced dark-armored palace ambushers lunging inward within arm's reach from the right arched shadows; whipping his curved Turkish saber diagonally upward deflecting the lead attacker's iron sword in dazzling golden sparks, S1 plants a solid boot kick into his chest armor sending him stumbling hard back into the second ambusher, then pivots cleanly deflecting a wide steel slash off the damp stone masonry with loud ringing steel sparks before striding forward toward the palace stair arch, kinetic PG-13 medieval combat.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  (Yok — saf aksiyon ve çelik çarpışması)

#### Sahne 57 (08:18 – 08:26 | 8s | Base | Blok 45) — *Ingredients (2): Halep Hanı İçi (Mekan), Bamsı Beyrek*
- **ComfyUI Prompt:**
  `In an energetic torchlit midnight courtyard clash inside the striped-limestone Aleppo rear passage illuminated by swaying brass oil lamps and drifting indigo haze, the camera shakes slightly while tracking the fight: solitary broad-shouldered warrior S1 wielding twin curved forged-steel sabers stands firmly anchored center-left confronting two unreferenced bronze-armored Aleppo night patrol guards charging inward within close arm's reach from the right arches; crossing both gleaming blades upward catching the lead guard's descending spear shaft in bright golden sparks, S1 wrenches the polearm aside driving a heavy shoulder tackle that knocks the first guard stumbling into wooden crates before whipping a crisp dual-blade parry scattering sparks off the second guard's shield, grounded PG-13 medieval swordplay focused on sparks and knockback.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Arka geçidi tutan Bamsı, ikiz kılıçlarıyla saray devriyelerini kıvılcımlar içinde dağıttı."

#### Sahne 58 (08:26 – 08:34 | 8s | Base | Blok 46) — *Ingredients (2): Halep Sarayı Taht Salonu (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a sweeping dramatic torchlit midnight reveal inside the grand Aleppo palace throne hall bathed in blazing amber floor braziers casting towering flame shadows across polished marble tiles and striped sandstone arches, the camera performs a slow arc shot with small amplitude around S1: striding swiftly center-frame in battle-dusted dark fur-trimmed leather armor gripping his drawn curved saber, fearless warrior S1 halts abruptly as a disciplined ring of unreferenced bronze-armored Aleppo palace guards step rapidly out from behind carved marble columns lowering gleaming steel-tipped spears cleanly inward at respectful distance all around him; lowering his saber tip slowly beside his thigh with jaw set like iron, S1 sweeps calm unbroken eyes across the gleaming iron circle.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Üst salona adım atan Ertuğrul'un etrafı bir anda zırhlı saray muhafızlarıyla sarıldı."

#### Sahne 59 (08:34 – 08:44 | 10s | Base | Blok 47) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Nasır, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `In a dramatic torchlit midnight medium-wide two-shot inside the grand Aleppo palace throne hall illuminated by blazing amber floor braziers throwing tall dancing flame light across reflective marble tiles, crimson carpets, and towering striped sandstone arches, the camera pushes in with small amplitude at slow speed: stepping boldly forward on the left wearing burnished bronze-and-leather lamellar armor and heavy dark crimson cloak flanked cleanly in soft depth behind him by a disciplined semicircle of unreferenced bronze-armored Aleppo palace guards holding upright steel-tipped spears angled steadily inward at respectful distance, triumphant commander S1 points an accusing hand strictly right locking cold stern eyes onto S2; standing tall and composed right in soot-dusted fur-trimmed leather armor holding his lowered saber calmly at his side, unflinching warrior S2 meets S1's gaze straight left in unbroken dignity.`
- **Diyalog (TR):**
  Nasır: "Masum şahitleri ve Emir'in muhafızlarını öldürmekten hapis altına alındın Ertuğrul!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 60 (08:44 – 08:55 | 11s | Extend | Blok 47 — Büyük Cliffhanger) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Ertuğrul Bey, Nasır*
- **ComfyUI Prompt:**
  `Continuing smoothly inside the exact same torchlit midnight grand Aleppo palace throne hall surrounded by the silent semicircle of unreferenced spear-holding guards and blazing amber braziers from the preceding motion clip, the camera holds a static shot: standing completely calm on the right in battle-dusted dark fur-trimmed leather armor, fearless warrior S1 sweeps one cool unhurried glance briefly across the gleaming spear tips flanking him before turning his head back strictly left onto S2's face with a subtle razor-sharp half-smile of utter defiance; standing rigidly left in burnished bronze armor and heavy crimson cloak, proud commander S2 narrows his watchful eyes uneasily as bright orange embers rise lazily between them across hushed vaulted echoes.`
- **Diyalog (TR):**
  Ertuğrul: "Bu kadar muhafızı görünce sarayın emniyetiyle ilgili şüphe ettim. Sen ne dersin Nasır?"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 61 (08:55 – 09:04 | 9s | Base | Blok 48 — Kapanış Karesi) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Ertuğrul Bey, Nasır*
- **ComfyUI Prompt:**
  `In a monumental low-key midnight finale tableau inside the grand torchlit Aleppo palace throne hall bathed in flickering orange floor-brazier glow and deep charcoal sandstone arch shadows, the camera pushes in with large amplitude at slow speed tightening steadily toward the standoff: standing erect center-right encircled by gleaming brass-tipped guard spears with battle dust across his brow and quiet fire burning steadily in his dark eyes, unshaken warrior S1 holds an unbreakable direct stare strictly left across glowing drifting embers; framed foreground left in partial bronze-armored three-quarter profile, startled uneasy commander S2 grips his sword hilt tighter beneath the silent pressure of S1's gaze as warm orange sparks ascend slowly upward into the dark vaulted ceiling framing an unforgettable cliffhanger.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halep Sarayı'nda demir bir çembere alınan Ertuğrul için, asıl hesaplaşma henüz yeni başlıyordu."
