# The Founding Cut — Ertuğrul Efsanesi (3. Bölüm) — ComfyUI MiniMax H3 REF2VA 16:9 Scripti (8.5 Dakika)

- **Format:** 16:9 Yatay Widescreen (YouTube — ComfyUI MiniMax H3 REF2VA)
- **Toplam Süre:** 451 Saniye / 07:31 (41 Klip: 34 Base + 7 Extend, tüm devam blokları `<= 30s`)
- **Türkçe Diyalog & Lip-Sync Kuralı:** Resmi MiniMax H3 3 alanlı pozitif prompt şeması (`integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music: None.`) + `MiniMax-H3-Turbo-Fusion-8step` + `MiniMaxH3SigmaShift(12.0, 3.0)` kullanılır. Her diyaloglu klipte konuşmacı otomatik olarak `S1` (`<Picture 2-3>` + `32 kHz stereo` `<Audio 1>`) sırasına alınır ve repliği `<d>[Turkish] ... </d>` etiketiyle verilir; `S2`/`S3` sessiz gözlemci olarak konumlanır.
- **Referans Mimarisi:** Her sahnede **1 Mekan (`<Picture 1>`) + 1–3 Karakter** (maksimum 7 referans görseli / MiniMax H3 9-ref limiti içinde); **Extend** sahneleri bir önceki sahnenin **son karesini** otomatik olarak `MiniMaxH3AddGuide(frame_idx=0)` üzerinden başlangıç karesi olarak alır. Sansürsüz savaş, kan, esaret ve veba detayları korunur.
- **İlgili Dosyalar:**
  - Saf Türkçe Anlatıcı: [seslendirme-bolum3-TR.txt](file:///Users/hakantatli/Video/bolum3/seslendirme-bolum3-TR.txt)
  - Saf İngilizce Anlatıcı: [seslendirme-bolum3-EN.txt](file:///Users/hakantatli/Video/bolum3/seslendirme-bolum3-EN.txt)
  - ComfyUI Render Scripti: [render_scenes.py](file:///Users/hakantatli/Video/bolum3/render_scenes.py)

---

## 1. Bölüm 3 Yeni Referans Envanteri

Bölüm 2'deki 20 karakter ve 5 mekân referansı (`/Users/hakantatli/Video/bolum3/refs/`) korunmuş, Bölüm 3 için şu **3 yeni karakter + 2 yeni mekân** eklenmiştir:
- `Emir El-Aziz` (`emir_el_aziz_portrait.png`, `emir_el_aziz_body.png`)
- `Nasır` (`nasir_portrait.png`, `nasir_body.png`)
- `Rachelle` (`rachelle_portrait.png`, `rachelle_body.png`)
- `Halep Sarayı Taht Salonu (Mekan)` (`loc_halep_taht_salonu.png`)
- `Kara Toygar Karargâhı (Mekan)` (`loc_kara_toygar_karargah.png`)

---

## 2. Sahne Akışı ve ComfyUI Promptları (41 Sahne — 07:31)

### Bölüm 1: Halep'ten Gelen Yurt ve Kervan Pususu (00:00 – 01:16 | 76s)

#### Sahne 0 (00:00 – 00:11 | 11s | Base | Blok 0) — *Ingredients (2): Halep Sokakları ve Saray Avlusu (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second majestic sunlit establishing wide-medium shot inside the grand carved sandstone Aleppo palace courtyard with fluttering silk banners, arched colonnades, and towering ornate wooden palace doors ahead: framed cleanly in full figure with generous architectural headroom, S1 walks steadily forward along the sunlit stone walkway clutching a rolled parchment scroll toward the great palace entrance in warm golden afternoon light.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halep'in görkemli sarayına yürüyen Ertuğrul, obasının kaderini sırtlamıştı. Emir El-Aziz karşısında diz çökmeyecek, iki bin alplik gücüyle bereketli bir kışlak isteyecekti."

#### Sahne 1 (00:11 – 00:21 | 10s | Base | Blok A) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Ertuğrul Bey, Emir El-Aziz*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second steady eye-level medium shot inside the sunlit Aleppo throne hall with carved striped sandstone columns and warm golden sunbeams behind: S1 stands centered in the left-center third facing three-quarters right with full head, shoulders, and torso cleanly framed inside the image, holding a rolled parchment scroll and pressing his right fist over his heart; S2 sits upright and still on his wooden throne in the right-side midground in natural perspective while the camera holds steadily on S1.`
- **Diyalog (TR):**
  Ertuğrul: "Emir El Aziz, obam için yurt isterim. Karşılığında iki bin alp emrindedir."
- **Dış Ses (TR):**
  (Yok — dış ses Sahne 0 introda okunur; yalnızca karakter diyaloğu)

#### Sahne 2 (00:21 – 00:31 | 10s | Base | Blok A2) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Nasır*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second steady medium shot framing S1 seated regally on the carved wooden throne inside the sunlit Aleppo palace hall while S2 stands respectfully one full step behind the stone pillar on the far right watching calmly and still: S1 narrows his observant dark eyes with composed royal authority and looks firmly ahead toward his guest while the camera holds steadily on S1.`
- **Diyalog (TR):**
  Emir El Aziz: "Size Asi Nehri'nin batısını veriyorum. Toprağı bereketli, düşmanı da boldur."
- **Dış Ses (TR):**
  "Ancak perde arkasında kirli bir tuzak kuruluyordu. Başkomutan Nasır'ın fısıltısıyla Emir, Kayılara Haçlı sınırındaki Asi Nehri kıyılarını vermeyi kabul etti."

#### Sahne 3 (00:31 – 00:42 | 11s | Base | Blok B) — *Ingredients (3): Karlı Orman (Mekan), Gündoğdu Bey, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second grounded winter cavalry ambush on a snowy Anatolian pine trail: mounted firmly on dark warhorses from frame 1, S1 rides forward in the center-left foreground with steel armor and cold commanding focus while armored raiders clash with trade wagons beside fallen crates and crimson blood on fresh white snow; on the snowy trail at the right, S2 defends himself firmly with a drawn sword amidst blowing pine snow.`
- **Diyalog (TR):**
  Kara Toygar: "Saldırın! Gündoğdu'yu canlı isterim!"
- **Dış Ses (TR):**
  "Ertuğrul Halep'te zaferle ayrılırken, ticaret kervanını götüren ağabeyi Gündoğdu karlı geçitte kanlı bir pusuya düştü. Yağan oklar ve savrulan kılıçlarla kar kıpkırmızıya boyandı."

#### Sahne 4 (00:42 – 00:54 | 12s | Extend | Blok B) — *Ingredients (3): Karlı Orman (Mekan), Gündoğdu Bey, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second grim aftermath shot in the blood-stained snowy pine gorge: fallen Kayi warriors lie across crimson-marked snow beside overturned wooden crates; bruised with a cut above his brow, S2 kneels bound in heavy iron wrist chains at the left while armored S1 steps firmly forward before him looking down with cold ruthless superiority.`
- **Diyalog (TR):**
  Kara Toygar: "Baban şimdi düşünsün bakalım; töresini mi, yoksa evladını mı seçecek?"
- **Dış Ses (TR):**
  "Kervandaki alpler son nefesine kadar direnip şehit düştü. Yüzü kanlar içinde kalan Gündoğdu Bey ise ağır demir zincirlere vurularak Kara Toygar'ın eline esir düştü."

#### Sahne 5 (00:54 – 01:04 | 10s | Base | Blok C) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Ertuğrul Bey, Titus (Tüccar Kılığında)*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second crisp sunlit tracking shot through the carved limestone Aleppo palace courtyard: riding a sleek chestnut Arabian horse with a single natural equine head and clean anatomy facing forward, S1 sits tall in the leather saddle steering smoothly under the sandstone archway in bright afternoon sunlight; high in the shadowed upper stone arcade behind, S2 watches quietly with a cold calculating gaze.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Obanın yaşadığı felaketten habersiz olan Ertuğrul, yeni yurdun mühürlü fermanıyla Halep'ten at sürdü. Gölgelerden onu izleyen Tapınakçı Titus ise ölümcül takibini çoktan başlatmıştı."

#### Sahne 6 (01:04 – 01:16 | 12s | Base | Blok D) — *Ingredients (3): Kayı Obası (Mekan), Ertuğrul Bey, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second crisp overcast winter daylight medium two-shot in the bright white snow-covered Kayi camp square of <Picture 1> with black felt yurts and dark-blue IYI banners: standing calmly on the right, elderly S2 keeps his right hand steady at waist height throughout the greeting; bowed deeply forward from the left, S1 gently holds S2's steady waist-level hand, kisses the back of the hand, stays deeply bowed low as he lowers his own forehead directly down onto the back of S2's hand at low chest height for a respectful moment, and only afterward releases the hand and rises tall to stand upright facing S2.`
- **Diyalog (TR):**
  Ertuğrul: "Yüzünü kara çıkarmadan döndüm baba. Artık bereketli bir kışlağımız var."
- **Dış Ses (TR):**
  "Günler süren yolculuğun ardından Ertuğrul muştulu haberle obaya döndü. Babası Süleyman Şah'ın elini öpüp fermanı sunduğunda, kışlağın kara bulutları ilk kez dağılır gibi oldu."

---

### Bölüm 2: Halime'nin Sırrı ve Toy Çadırında Çatışma (01:16 – 02:17 | 61s)

#### Sahne 7 (01:16 – 01:27 | 11s | Base | Blok E) — *Ingredients (3): Karlı Orman (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second quiet cool-blue dusk two-shot beside frost-dusted pine trees overlooking a bright snowy valley: S2 stands on the left extending a delicate silver Aleppo hand-mirror warmly toward S1 standing centered-right in a crimson winter cloak; S1 accepts the mirror gently with tender sorrowful eyes as light snowflakes drift in the cold twilight air.`
- **Diyalog (TR):**
  Halime: "Kara Toygar peşimizi asla bırakmayacak Ertuğrul. Bu güzel rüyanın da bir sonu var."
- **Dış Ses (TR):**
  "Ertuğrul ilk solukta Halep'ten getirdiği gümüş aynayı Halime'ye uzattı. Ancak Halime'nin gözlerindeki ışık çabuk söndü; Kara Toygar'ın gölgesi hala peşlerindeydi."

#### Sahne 8 (01:27 – 01:37 | 10s | Base | Blok F) — *Ingredients (3): Kayı Obası (Mekan), Ertuğrul Bey, Deli Demir*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second steady medium two-shot outside the snow-dusted stone blacksmith forge in cool winter daylight accented by warm orange glowing hearth coals: already turned toward S2 from the first frame, soot-stained master blacksmith S1 stands steady on the left wearing his brown leather apron and speaks with earnest urgency to S2 standing respectfully on the right.`
- **Diyalog (TR):**
  Deli Demir: "O gece çadırı bastılar Ertuğrul. Bizi de, onları da Afşin kurtardı."
- **Dış Ses (TR):**
  "Demirci ocağında Deli Demir'i dinleyen Ertuğrul sarsıcı gerçeği öğrendi. Kendisi yokken çadır basılmış, gizemli misafirler o gece kaçmaya kalkmış ve esrarengiz Afşin onları kurtarmıştı."

#### Sahne 9 (01:37 – 01:47 | 10s | Base | Blok G) — *Ingredients (3): Kayı Obası (Mekan), Ertuğrul Bey, Doğan Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second crisp natural cool winter daylight medium two-shot in the bright white snow-covered Kayi camp square with black felt yurts and dark-blue IYI tribal banners behind: S1 stands centered-left with focused determination leaning slightly closer to alert scout S2 on the right, delivering an urgent command in crisp winter daylight.`
- **Diyalog (TR):**
  Ertuğrul: "Doğan, bu Afşin kimdir bilmek isterim. Nefesin ensesinde olsun."
- **Dış Ses (TR):**
  "Obaya dışarıdan sızan herkes tehlikeliydi. Ertuğrul tereddüt etmedi; iz sürücü Doğan Alp'i, tüccar kılığındaki Afşin'in her adımını gölge gibi takip etmekle görevlendirdi."

#### Sahne 10 (01:47 – 01:57 | 10s | Base | Blok H) — *Ingredients (4): Toy Çadırı (Mekan), Süleyman Şah, Ertuğrul Bey, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second steady firelit medium council shot inside the warm octagonal wooden council yurt with glowing central stone hearth: framed clearly at center, S1 stands upright facing forward with poised conviction while elderly S2 sits sternly beside the fire to the left and S3 watches calmly from the right.`
- **Diyalog (TR):**
  Ertuğrul: "Yeni yurdumuz bereketlidir, lakin hemen sınırında Haçlı Kontluğu var."
- **Dış Ses (TR):**
  "Toy çadırında Ertuğrul, Yelkesen topraklarının hem bereketini hem de Haçlı sınırındaki ateşten çemberini anlattı. Kurdoğlu'nun kışkırttığı beyler ise öfkeyle homurdandı: Mezar değil yurt istiyorlardı."

#### Sahne 11 (01:57 – 02:07 | 10s | Base | Blok H2) — *Ingredients (3): Toy Çadırı (Mekan), Deli Demir, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second steady bright warm amber hearth-lit medium two-shot inside the octagonal wooden council yurt with constant uniform firelight: already standing firmly on the left from frame 1, stout master blacksmith S1 turns squarely toward S2 standing calmly on the right and presses his open bare right palm firmly over his wool-vested chest with fierce heartfelt pride.`
- **Diyalog (TR):**
  Deli Demir: "Toprağı yurt yapan mezardır! Mezarımız olsun ki toprağımız vatan olsun!"
- **Dış Ses (TR):**
  "Demirci ocağının bilgesi Deli Demir gürledi: Toprağı yurt yapan mezardır! Ertuğrul'un atalardan kalan kararlılığı ise meclisteki tüm şüpheleri susturdu."

#### Sahne 12 (02:07 – 02:17 | 10s | Base | Blok I) — *Ingredients (3): Toy Çadırı (Mekan), Süleyman Şah, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second steady warm hearth-lit medium two-shot inside the octagonal wooden council yurt: framed clearly across the central stone fire pit, elderly chieftain S1 locks a resolute gaze onto S2 and raises his weathered right hand cleanly to seal the migration decree while S2 bows his head quietly in composed stillness.`
- **Diyalog (TR):**
  Süleyman Şah: "Madem herkes hemfikir, göç hazırlıkları derhal başlasın!"
- **Dış Ses (TR):**
  "Süleyman Şah gözlerini kan kardeşi Kurdoğlu'na dikti. Köşeye sıkışan Kurdoğlu zehrini yutup göçe destek verdi; toy çadırından tarihi göç emri çıktı."

---

### Bölüm 3: Esaret ve Şölen Gecesinde Veba Sabotajı (02:17 – 03:35 | 78s)

#### Sahne 13 (02:17 – 02:28 | 11s | Base | Blok J) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Kara Toygar, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tight low-key dungeon medium-closeup inside the dark stone garrison hall lit by warm orange fire braziers: centered sharply in frame, bruised and bloodied S1 is bound with heavy iron chains against an oak pillar lifting his defiant chin high with blazing determination; standing slightly back to the side in dim brazier shadow, S2 observes with arms folded and cold silent stillness.`
- **Diyalog (TR):**
  Gündoğdu: "Eğer bir gün bey olursam, senin derini yüzer köpeklere yediririm Kara Toygar!"
- **Dış Ses (TR):**
  "Kara Toygar'ın taş zindanında zincire vurulan Gündoğdu işkenceye rağmen boyun eğmedi. Komutanın fitne dolu beylik teklifini kanlı yüzüne tükürürcesine reddetti."

#### Sahne 14 (02:28 – 02:40 | 12s | Extend | Blok J) — *Ingredients (2): Kara Toygar Karargâhı (Mekan), Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second cold sinister medium shot inside the dark stone garrison hall lit by flickering orange firelight: turning away from the stone pillar toward the oak war table and iron-studded doorway, S1 drops a crimson-stained parchment scroll onto the oak table and issues his icy ultimatum toward the open doorway.`
- **Diyalog (TR):**
  Kara Toygar: "Babana söyle, yarın esirleri getirmezse önce Gündoğdu'yu, sonra tüm Kayıları kılıçtan geçiririm."
- **Dış Ses (TR):**
  "Öfkelenen Kara Toygar son kozunu oynadı. Yaralı bir Kayı alpini kanlı bir ültimatomla Süleyman Şah'a gönderdi: Ya misafirler verilecek ya Gündoğdu başsız kalacaktı."

#### Sahne 15 (02:40 – 02:51 | 11s | Base | Blok K) — *Ingredients (4): Kayı Obası (Mekan), Turgut Alp, Bamsı Beyrek, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second wide torchlit winter night festival shot showcasing the full snow-covered Kayi camp square of <Picture 1> with bright white snow, timber palisade walls, black felt yurts, fluttering dark-blue IYI banners, and a tall blazing wooden bonfire clearly visible behind: illuminated by warm firelight, broad-shouldered warriors S1 and S2 perform an energetic ceremonial sword-and-shield dance throwing golden sparks while elderly S3 sits warmly on patterned carpets before his yurt watching with a proud smile.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "O gece Kayı obası yaklaşan fırtınadan habersiz yeni yurdu kutluyordu. Ateş başında Turgut ve Bamsı'nın kılıç-kalkan oyunu kış gecesini ısıtıyordu."

#### Sahne 16 (02:51 – 03:02 | 11s | Base | Blok L) — *Ingredients (4): Kayı Obası (Mekan), Selcan Hatun, Gökçe Hatun, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second crisp firelit night medium three-shot beside the snow-dusted Kayi camp bonfire in natural winter color tones: S2 stands quietly in the background on the far left watching silently; centered-left, S1 turns her head and shoulders sharply toward the right edge of frame, locking fierce dark eyes directly onto S3 standing on the right in a burgundy embroidered dress and pointing a sharp accusing finger straight right toward S3.`
- **Diyalog (TR):**
  Selcan: "Beni iyi dinle Halime! Ertuğrul'dan uzak dur, yoksa ecelin olurum!"
- **Dış Ses (TR):**
  "Şölenin gölgesinde ise kıskançlık zehir gibi sızıyordu. Gökçe'yi Ertuğrul'a hazırlayan Selcan, Halime'nin önünü keserek onu ağır sözlerle tehdit etti."

#### Sahne 17 (03:02 – 03:13 | 11s | Base | Blok M) — *Ingredients (2): Kayı Obası (Mekan), Rachelle*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second moody stealth medium shot behind steaming black iron soup cauldrons in the shadowed cooking corner of the snow-covered Kayi camp at night: gaunt and ash-pale under her dark tattered charcoal hood, S1 creeps beside the bubbling cauldron, uncorks a small dark glass vial, and pours thick dark poison into the simmering broth.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Herkes şölene dalmışken, Tapınakçıların karanlık ölüm elçisi obanın kalbine sızdı. Vebalı casus Rachelle, zehir şişesini kaynayan aş kazanlarının içine boşalttı."

#### Sahne 18 (03:13 – 03:24 | 11s | Base | Blok M2) — *Ingredients (4): Kayı Obası (Mekan), Süleyman Şah, Ertuğrul Bey, Rachelle*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second torchlit winter night confrontation medium-wide shot inside the snow-covered Kayi camp square of <Picture 1> with visible black felt yurts, wooden fences, and steaming iron cauldrons behind: kneeling in the snow at center-left with pale fanatic intensity, S1 turns her head and shoulders sharply right locking eyes directly onto S3 standing tall right in front of her on the right, while elderly S2 stands further back on the far left observing calmly.`
- **Diyalog (TR):**
  Rachelle: "Sana Tapınak Şövalyelerinden selam getirdim Ertuğrul!"
- **Dış Ses (TR):**
  "Suçüstü yakalanan kadın Tapınakçıların lanetini haykırdı. Süleyman Şah ise salgının yayılmasını engellemek için kazanları da casusu da derhal ateşe verdirdi."

#### Sahne 19 (03:24 – 03:35 | 11s | Base | Blok N) — *Ingredients (3): Toy Çadırı (Mekan), Süleyman Şah, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second solemn warm firelit night medium-wide two-shot inside the richly detailed octagonal council yurt interior of <Picture 1> with clearly illuminated carved cedar wood lattice walls, heavy timber support pillars, crimson-navy woven kilim carpets, glowing brass oil lamps, and the central stone-rimmed fire pit visible behind: seated upright on patterned cushions beside the hearth glow, S1 speaks with firm chieftain resolve to S2 standing respectfully opposite him.`
- **Diyalog (TR):**
  Süleyman Şah: "Yabanın kızından obanın kızı olmaz Ertuğrul. Seni Gökçe ile evlendireceğiz."
- **Dış Ses (TR):**
  "Bu saldırı bardağı taşırdı. Süleyman Şah, misafirlerin tehlikeli bir sır sakladığını vurgulayıp Ertuğrul'a kesin kararını bildirdi: Tez vakitte Gökçe ile evlenecekti."

---

### Bölüm 4: Kara Haber ve Büyük Sır (03:35 – 04:55 | 80s)

#### Sahne 20 (03:35 – 03:46 | 11s | Base | Blok O) — *Ingredients (3): Toy Çadırı (Mekan), Ertuğrul Bey, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second intimate warm hearth-lit night two-shot inside the council yurt: kneeling tenderly beside caring elderly mother S2 near the glowing stone hearth, S1 speaks with quiet heartfelt anguish while S2 rests one gentle weathered hand on his shoulder listening with compassionate eyes.`
- **Diyalog (TR):**
  Ertuğrul: "Ana, Hak onu bir ceylanla karşıma çıkardı. Nasıl git derim ona?"
- **Dış Ses (TR):**
  "Gece yarısı otağda yüreği yanan Ertuğrul, içindeki fırtınayı yalnızca annesi Hayme Ana'ya açabildi: Halime'ye duyduğu sevda, töreyle çarpışıyordu."

#### Sahne 21 (03:46 – 03:58 | 12s | Base | Blok P) — *Ingredients (4): Toy Çadırı (Mekan), Süleyman Şah, Ertuğrul Bey, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second urgent dawn interior shot inside the council yurt as crisp pale winter daylight pours through the swept-open felt entrance: a wounded crimson-stained Kayi scout staggers in and collapses heavily onto the woven kilim rug while S1 and S2 rush swiftly forward to catch him as S3 watches in shocked grief.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Şafak vakti otağa kanlar içinde sürünerek giren yaralı alp, obayı yıkan haberi getirdi: Kervan basılmış, yiğitler kılıçtan geçirilmiş, Gündoğdu esir düşmüştü."

#### Sahne 22 (03:58 – 04:09 | 11s | Extend | Blok P) — *Ingredients (4): Toy Çadırı (Mekan), Selcan Hatun, Ertuğrul Bey, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second intense emotional confrontation inside the dawn-lit council yurt: rushing inside trembling with grief and rage, S1 points a furious accusing hand at S2 while matriarch S3 steps firmly between them gripping S1's arms to steady her.`
- **Diyalog (TR):**
  Selcan: "Hepsi senin yüzünden Ertuğrul! O belaları bu obaya sen getirdin!"
- **Dış Ses (TR):**
  "Acı haberi duyan Selcan çılgına döndü ve tüm felaketin sorumlusu olarak Ertuğrul'u suçladı. Süleyman Şah ise derhal misafirlerin reisi Numan'ı otağa çağırdı."

#### Sahne 23 (04:09 – 04:20 | 11s | Base | Blok Q) — *Ingredients (4): Kayı Obası (Mekan), Selcan Hatun, Halime Hatun, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tense outdoor winter daylight confrontation outside a black felt yurt in the snowy Kayi camp: frantic with fear for her husband, S1 steps sharply forward grabbing S2's wool cloak collar to warn her face-to-face as S2 recoils startled and matriarch S3 steps quickly in holding S1's shoulder back.`
- **Diyalog (TR):**
  Selcan: "Gündoğdu'nun kılına zarar gelirse, gözümü kırpmadan canınızı alırım!"
- **Dış Ses (TR):**
  "Gözü dönen Selcan, misafir çadırını basıp Gündoğdu'nun kılına zarar gelirse Halime'nin canını alacağını haykırdı. Hayme Ana öfkeli gelinini güçlükle durdurdu."

#### Sahne 24 (04:20 – 04:32 | 12s | Base | Blok R) — *Ingredients (4): Toy Çadırı (Mekan), Süleyman Şah, Şehzade Numan, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second solemn dramatic revelation inside the firelit council yurt: standing tall with quiet royal bearing in the warm orange hearth glow, gaunt S1 lifts his chin proudly to declare his true Seljuk lineage while chieftain S2 and warrior S3 watch attentively from opposite sides.`
- **Diyalog (TR):**
  Şehzade Numan: "Ben Sultan Kılıçarslan'ın torunu, Selçuklu Şehzadesi Muzafferiddin Davud'um."
- **Dış Ses (TR):**
  "Otağda Süleyman Şah'ın demir gibi sorusu karşısında sır perdesi nihayet yırtıldı: Numan aslında Sultan Kılıçarslan'ın torunu, Selçuklu Şehzadesi Muzafferiddin Davud'du."

#### Sahne 25 (04:32 – 04:44 | 12s | Extend | Blok R) — *Ingredients (4): Toy Çadırı (Mekan), Süleyman Şah, Ertuğrul Bey, Şehzade Numan*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second focused tactical planning medium shot around the glowing central hearth inside the council yurt: leaning decisively forward into warm firelight, S1 sketches an ambush route in the air with sharp certainty as S2 and S3 listen gravely beside him.`
- **Diyalog (TR):**
  Ertuğrul: "Madem takas istiyor, kuralları biz koyacağız baba. Onu Kartal Tepesi'nde vuracağız."
- **Dış Ses (TR):**
  "Kara Toygar şehzadeleri Konya'ya teslim edip sarayda yükselecekti. Baba ve oğul kuralları tersine çevirdi: Önce Gündoğdu kurtarılacak, Kara Toygar Kartal Tepesi'nde pusuya düşürülecekti."

#### Sahne 26 (04:44 – 04:55 | 11s | Base | Blok S) — *Ingredients (2): Kayı Obası (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second ominous secret night conspiracy shot beside darkened felt tents in the snowy Kayi camp under cold blue twilight: standing closely in deep shadow near a distant flickering torch, S1 leans forward clutching the wool collar of a cloaked conspirator with cold ruthless ambition.`
- **Diyalog (TR):**
  Kurdoğlu: "Kara Toygar ikisini de ortadan kaldıracak. Bu obanın yeni beyi ben olacağım."
- **Dış Ses (TR):**
  "Ancak obanın gölgelerinde en karanlık ihanet fısıldanıyordu: Kervan baskınını bizzat Kara Toygar'la tezgâhlayan Kurdoğlu, Süleyman Şah'ın sonunu izlemek için pusudaydı."

---

### Bölüm 5: Çifte İhanet ve Gizli Görev (04:55 – 06:00 | 65s)

#### Sahne 27 (04:55 – 05:06 | 11s | Base | Blok T) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Kara Toygar, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second sinister torchlit war-council two-shot across the heavy oak map table inside the rough grey limestone garrison hall of <Picture 1> lit by glowing iron fire braziers: a heavy metal goblet and parchment map rest motionless on the oak table while S1 leans both hands firmly onto the table edge smirking arrogantly across at armored Templar commander S2 standing attentively opposite in his red-crossed white surcoat.`
- **Diyalog (TR):**
  Kara Toygar: "Merak etme Titus, Kurdoğlu bizim adamımız. Süleyman Şah bu akşam ayağımıza gelecek."
- **Dış Ses (TR):**
  "Kara Toygar'ın karargâhında zırhını kuşanan Titus sabırsızdı. Ancak Kara Toygar kendinden emindi: Kurdoğlu'nun ihanetiyle Süleyman Şah bu gece ayaklarına gelecekti."

#### Sahne 28 (05:06 – 05:17 | 11s | Base | Blok U) — *Ingredients (2): Karlı Orman (Mekan), Afşin Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second crisp misty pine-forest rendezvous along a snow-covered Anatolian ridge: dressed in hooded leather armor, stern frontier commander S1 draws a curved steel dagger smoothly half out of its leather sheath while facing a kneeling hooded scout in drifting white forest fog.`
- **Diyalog (TR):**
  Afşin Bey: "Şehzadeleri Kara Toygar'a kaptırmayacağız. Gerekirse onları kendi elimle öldürürüm."
- **Dış Ses (TR):**
  "Ormanın sisinde devletin gizli kılıcı Afşin Bey'in gerçek yüzü ortaya çıktı. Tapınakçıların Konya'ya sızmaması için gerekirse şehzadelerin canını bizzat almaya hazırdı."

#### Sahne 29 (05:17 – 05:28 | 11s | Base | Blok V) — *Ingredients (3): Toy Çadırı (Mekan), Süleyman Şah, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second deeply moving ceremonial two-shot inside the warm firelit council yurt: dressed in heavy winter travel fur, elderly chieftain S1 rests both weathered hands warmly upon S2's shoulders with total brotherly trust while S2 bows his head in calm composed stillness.`
- **Diyalog (TR):**
  Süleyman Şah: "Bu seferin sonu meçhul Kurdoğlu. Ben yokken obanın vekâleti sende."
- **Dış Ses (TR):**
  "Ölüme tek başına yürümeye kararlı Süleyman Şah, tarihî bir yanılgıyla ardında bıraktığı obanın vekâletini bizzat kan kardeşi Kurdoğlu'na emanet etti."

#### Sahne 30 (05:28 – 05:38 | 10s | Extend | Blok V) — *Ingredients (2): Toy Çadırı (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second chilling solo push-in inside the quiet hearth-lit council yurt: once left alone beside the glowing embers, S1 slowly lifts his head, his bowed respectful posture shifting into a cold proud tyrant's smile as his eyes lock onto the chieftain's empty carved seat.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Süleyman Şah otağdan çıktığı an, Kurdoğlu'nun sahte sadakat maskesi düştü; gözleri beylik postuna kilitlenmişti."

#### Sahne 31 (05:38 – 05:49 | 11s | Base | Blok W) — *Ingredients (4): Kayı Obası (Mekan), Halime Hatun, Şehzade Numan, Şehzade Yiğit Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tender snowy twilight farewell outside the black felt guest yurt in the snow-covered Kayi camp square of <Picture 1>: young brother S3 already wears his thick dark fur winter cloak neatly draped over his shoulders from frame 1; kneeling warmly before him on packed snow, S1 gently adjusts the front fur collar at S3's shoulders and holds him tenderly while speaking as gaunt father S2 stands beside them watching warmly.`
- **Diyalog (TR):**
  Halime: "Korkma aslan kardeşim, yalnız değiliz. Babamın yanından sakın ayrılma."
- **Dış Ses (TR):**
  "Ayrılık saati geldiğinde Halime, küçük kardeşi Yiğit'in omuzlarına kürkünü sardı ve babası Şehzade Numan'a bir daha görememe korkusuyla gözyaşları içinde sarıldı."

#### Sahne 32 (05:49 – 06:00 | 11s | Base | Blok X) — *Ingredients (3): Toy Çadırı (Mekan), Süleyman Şah, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second poignant husband-and-wife farewell two-shot inside the quiet firelit council yurt: straightening with calm warrior dignity despite his weathered pain, S1 cradles loyal wife S2's hands warmly between his own while S2 gazes back with tear-shining steadfast love.`
- **Diyalog (TR):**
  Süleyman Şah: "Ne bu dertler kalıcı, ne bu ömür bâki Hayme. Hakkını helal et."
- **Dış Ses (TR):**
  "Yılların yükü ve sırtındaki yaraya rağmen Süleyman Şah, ömrünü paylaştığı Hayme Ana ile helalleşip kaderiyle yüzleşmeye hazırlandı."

---

### Bölüm 6: Son Veda ve Selcan'ın Ölümcül İhaneti (06:00 – 06:45 | 45s)

#### Sahne 33 (06:00 – 06:12 | 12s | Base | Blok Y) — *Ingredients (3): Toy Çadırı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second heartfelt golden amber firelit farewell two-shot inside the council yurt: gazing earnestly up with luminous tearful dark eyes, S1 rests her hands softly over armored S2's forearm pleading tenderly while S2 stands close watching her with deep quiet devotion.`
- **Diyalog (TR):**
  Halime: "Yalvarırım sen de onlarla dön Ertuğrul. Dön ki içimde eksik olanı tamamla."
- **Dış Ses (TR):**
  "Artık karşısında sıradan bir yolcu değil, Halime Sultan vardı. Ertuğrul ailesini sağ salim getireceğine and içerken, Halime tek bir dilekte bulundu: Geri dönmesini istedi."

#### Sahne 34 (06:12 – 06:24 | 12s | Base | Blok Z) — *Ingredients (3): Kayı Obası (Mekan), Selcan Hatun, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second urgent shadowed winter night encounter beside wooden camp walls in the snowy Kayi camp: trembling with fear and desperation, S1 steps close to S2 in the cold moonlight to pass an urgent secret warning while S2 narrows his sharp calculating eyes listening closely.`
- **Diyalog (TR):**
  Selcan: "Süleyman Şah, Kara Toygar'ı Kartal Tepesi'nde tuzağa düşürecek Kurdoğlu. Gündoğdu'yu feda ediyor!"
- **Dış Ses (TR):**
  "Gündoğdu'nun feda edileceğinden korkan Selcan Hatun ise tarihî bir hata yaptı: Ertuğrul'un gizli Kartal Tepesi tuzağını gizlice Kurdoğlu'na ispiyonladı."

#### Sahne 35 (06:24 – 06:34 | 10s | Extend | Blok Z) — *Ingredients (2): Kayı Obası (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second swift ominous winter night departure near the side palisade gate of the snowy Kayi camp: pulling his heavy dark fur cloak tight over his shoulders, S1 swings smoothly onto a dark stallion and spurs the horse swiftly outward into the freezing darkness kicking up crisp snow spray.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Beklediği fırsatı yakalayan hain Kurdoğlu, kara kış gecesinde atını doğrudan Kara Toygar'a haber uçurmak üzere sürdü."

#### Sahne 36 (06:34 – 06:45 | 11s | Base | Blok AA) — *Ingredients (4): Kayı Obası (Mekan), Ertuğrul Bey, Turgut Alp, Bamsı Beyrek*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second dramatic low-angle torchlit night departure as heavy wooden Kayi camp gates swing wide open: sitting tall on dark warhorses under flaring orange torches, S1 leads axe-bearing S2 and sword-bearing S3 galloping steadily out into swirling winter snow.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "İhanetten habersiz olan Ertuğrul ve sadık alpleri, yanlarında şehzadelerle birlikte obanın meşaleli kapılarından karanlığa doğru at sürdü."

---

### Bölüm 7: Alp Yemini ve Aslanın İnine Yürüyüş (06:45 – 07:31 | 46s — Cliffhanger)

#### Sahne 37 (06:45 – 06:57 | 12s | Base | Blok AB) — *Ingredients (4): Karlı Orman (Mekan), Ertuğrul Bey, Turgut Alp, Doğan Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second visceral high-speed night cavalry tracking shot galloping through frost-covered Anatolian pine trees under silver-blue moonlight: leaning low over thundering horses amidst flying snow, S1 leads axe-armed S2 and bow-armed S3 up the rocky Kartal Tepesi trail.`
- **Diyalog (TR):**
  Ertuğrul: "Soluk soluğa koşan atlara and olsun! Boyumuz için ölmekten korkarsam kılıcımla biçileyim!"
- **Dış Ses (TR):**
  "Soluk soluğa koşan atlara ve nallarından kıvılcım çıkanlara and olsun! Ertuğrul, ölümün ve ihanetin ortasında Kartal Tepesi'ne doğru rüzgâr gibi at sürüyordu."

#### Sahne 38 (06:57 – 07:08 | 11s | Base | Blok AC) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Kara Toygar, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second smug tense anticipation shot inside the blazing brazier-lit dark stone garrison hall: lounging confidently behind the oak war table carving dried meat with a steel dagger, S1 speaks arrogantly toward armored S2 standing beside a stone pillar just before the heavy doors stir.`
- **Diyalog (TR):**
  Kara Toygar: "Gün bizim günümüz Titus. İkimiz de istediğimizi bu gece alacağız."
- **Dış Ses (TR):**
  "Aynı anda Kara Toygar ve Titus zafer sarhoşluğu içindeydi; ancak kapıdaki nöbetçi beklenmedik haberi getirdi: Süleyman Şah tek başına gelmişti."

#### Sahne 39 (07:08 – 07:19 | 11s | Base | Blok AD) — *Ingredients (4): Kara Toygar Karargâhı (Mekan), Süleyman Şah, Kara Toygar, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second explosive garrison entrance confrontation in flickering warm brazier light: standing behind the oak table and springing fiercely to his feet, S1 glares across the stone floor toward unarmed elderly S2 walking calmly forward down the center aisle while armored S3 stands beside the side archway.`
- **Diyalog (TR):**
  Kara Toygar: "Sen ne işler çeviriyorsun Süleyman Şah? Nerede şehzadeler?"
- **Dış Ses (TR):**
  "Ağır kapılar kapandı ve koca Kayı Beyi aslanın inine tek başına girdi. Şehzadeleri göremeyen Kara Toygar öfkeyle kükrerken, Süleyman Şah tek adım geri atmadı."

#### Sahne 40 (07:19 – 07:31 | 12s | Extend | Blok AD) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Süleyman Şah, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second razor-edge cliffhanger medium close-up inside the warm brazier-lit stone garrison hall: lunging across the table edge, fierce S2 holds his curved steel blade steady inches from elderly S1's beard; bathed in harsh warm torchlight, calm S1 holds his chin high meeting S2's eyes with fearless iron dignity.`
- **Diyalog (TR):**
  Süleyman Şah: "Oğlumu bıraktığında istediğini alacaksın. Oğlumla benim canım mı kıymetli, yoksa şehzadelerin mi?"
- **Dış Ses (TR):**
  "Çelik kılıç Süleyman Şah'ın boğazına dayandığında bile Kayı Beyi gözünü kırpmadı. İhanet ve pusuyla örülen bu kanlı gecede asıl hesaplaşma şimdi başlıyordu."

#### Sahne 41 (07:31 – 07:43 | 12s | Extend | Blok AE) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Süleyman Şah, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second silent epic cliffhanger closing shot inside the flickering brazier-lit stone garrison hall: keeping his curved steel blade pressed near elderly S1's throat, fierce S2 glares darkly across the frame while calm S1 keeps his lips closed, holds his chin high, and meets S2's eyes without blinking once; warm torch flames flicker across the stone arches as the camera performs a slow, dramatic cinematic push-in onto S1's fearless iron gaze. Both characters remain completely silent throughout the entire shot.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Çelik kılıç Süleyman Şah'ın boğazına dayandığında bile Kayı Beyi gözünü kırpmadı. İhanet ve pusuyla örülen bu kanlı gecede asıl hesaplaşma şimdi başlıyordu."
