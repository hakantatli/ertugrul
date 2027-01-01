# The Founding Cut — Ertuğrul Efsanesi (5. Bölüm) — ComfyUI MiniMax H3 REF2VA 16:9 Scripti (8.5 Dakika)

- **Format:** 16:9 Yatay Widescreen (YouTube — ComfyUI MiniMax H3 REF2VA)
- **Toplam Süre:** 476 Saniye / 07:56 (42 Klip: 37 Base + 5 Extend, tüm devam blokları `<= 24s`)
- **Türkçe Diyalog & Lip-Sync Kuralı:** Resmi MiniMax H3 3 alanlı pozitif prompt şeması (`integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music: None.`) + `MiniMax-H3-Turbo-Fusion-8step` + `MiniMaxH3SigmaShift(12.0, 3.0)` kullanılır. Her diyaloglu klipte konuşmacı otomatik olarak `S1` (`<Picture 2-3>` + `32 kHz stereo` `<Audio 1>`) sırasına alınır ve repliği `<d>[Turkish] ... </d>` etiketiyle verilir; `S2` sessiz gözlemci olarak konumlanır. Bölüm 4 finalindeki tüm Alt B2 sesler korunurken yeni karakterler (`Atabey Şahabettin`, `Akçakoca`, `Elenora`, `Claudius`) ve ilk kez konuşan mevcut karakterler (`Bamsı`, `Doğan`, `Gökçe`) Gemini TTS duygulu Alt B2 WAV referanslarıyla kilitlenir.
- **Referans Mimarisi:** Kimlik karışmasını önlemek için her sahnede **1 Mekân (`<Picture 1>`) + en fazla 1–2 Karakter** (maksimum 5 referans görseli / MiniMax H3 9-ref limiti içinde); **Extend** sahneleri bir önceki sahnenin **son karesini** otomatik olarak `MiniMaxH3AddGuide(frame_idx=0)` üzerinden başlangıç karesi olarak alır.
- **İlgili Dosyalar:**
  - Bölüm 5 Analiz & Ses Planı: [bolum5-analiz.md](file:///Users/hakantatli/Video/bolum5/bolum5-analiz.md)
  - Saf Türkçe Anlatıcı: [seslendirme-bolum5-TR.txt](file:///Users/hakantatli/Video/bolum5/seslendirme-bolum5-TR.txt)
  - Saf İngilizce Anlatıcı: [seslendirme-bolum5-EN.txt](file:///Users/hakantatli/Video/bolum5/seslendirme-bolum5-EN.txt)

---

## 1. Bölüm 5 Referans Envanteri

[bolum4/refs](file:///Users/hakantatli/Video/bolum4/refs) içindeki nötralize karakter ve mekân referanslarına ek olarak 4 yeni karakter (`Akçakoca`, `Atabey Şahabettin`, `Claudius`, `Elenora`) ve 2 yeni mekân (`Tapınak Kalesi Zindanı (Mekan)`, `Halep İbn-i Arabi Dergâhı (Mekan)`) eklenerek toplam `27` karakter ve `9` mekân referansı [bolum5/refs](file:///Users/hakantatli/Video/bolum5/refs) altında hazırlanmıştır.

---

## 2. Sahne Akışı ve ComfyUI Promptları (42 Sahne — 07:56)

### Perde 1: Çadırda Ters Köşe ve Gizli Çıkış (00:00 – 01:07 | 67s)

#### Sahne 0 (00:00 – 00:11 | 11s | Base | Blok 0) — *Ingredients (2): Kayı Obası (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tense silent midnight infiltration outside the snow-covered Kayi camp yurts lit by flaring orange torches and cold blue winter moonlight: gripping his sword hilt under a heavy dark fur robe at center-left, scheming elder S1 signals unseen armed tribal guards behind him toward the illuminated guest yurt entrance as cold snow swirls through the night air.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlık çöktüğünde Kurdoğlu hançerini kuşanıp şehzadelerin çadırına yürüdü. Ancak hainin kurduğu tuzağı çoktan bozan biri vardı."

#### Sahne 1 (00:11 – 00:22 | 11s | Base | Blok 1) — *Ingredients (3): Toy Çadırı (Mekan), Gündoğdu Bey, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second sharp midnight confrontation inside the dimly warm hearth-lit yurt: seated calmly near the wooden table at center-right with cold sarcastic composure, S1 turns his gaze toward startled elder S2 standing stiffly near the parted doorway curtain on the left in heavy dark fur robes.`
- **Diyalog (TR):**
  Gündoğdu: "Hoş geldin emmi; gece vakti çadır basıp şehzade mi kaçıracaksın?"
- **Dış Ses (TR):**
  "Çadırı basan Kurdoğlu, karşısında şehzadeler yerine Gündoğdu'yu buldu."

#### Sahne 2 (00:22 – 00:33 | 11s | Extend | Blok 1) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second taut low-key verbal standoff continuing inside the hearth-lit yurt: standing stiffly near the doorway on the left with narrowed calculating eyes, bearded elder S1 leans slightly forward speaking in biting defiant defense while S2 watches steadily from center-right without blinking.`
- **Diyalog (TR):**
  Kurdoğlu: "Aklına bu kuşkuyu kim soktuysa, git hesabını ondan sor Gündoğdu!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 3 (00:33 – 00:45 | 12s | Base | Blok 2) — *Ingredients (3): Kayı Obası (Mekan), Gündoğdu Bey, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second crisp dawn farewell medium two-shot near the snow-dusted timber camp gate under pale blue winter light: standing resolutely on the left in wolf-fur collared coat, S1 places the sealed Halep parchment scroll firmly into the armored hands of younger brother S2 on the right beside saddled horses.`
- **Diyalog (TR):**
  Gündoğdu: "Berat da şehzadeler de sana emanet kardeşim; yolun açık olsun."
- **Dış Ses (TR):**
  "Gündoğdu, Halep beratını ve şehzadeleri gece yarısı gizlice Ertuğrul'a teslim etmişti."

#### Sahne 4 (00:45 – 00:56 | 11s | Base | Blok 3) — *Ingredients (3): Toy Çadırı (Mekan), Selcan Hatun, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second intense intimate confrontation inside the warm firelit yurt: standing close on the left in ornate silver headdress with proud tear-glistening manipulative eyes, S1 places S2's large hand gently against her belly pleading fiercely while suspicious S2 stands rigid on the right.`
- **Diyalog (TR):**
  Selcan: "Karnında evladını taşıyan, sana oğul verecek hatununa güvenmez misin?"
- **Dış Ses (TR):**
  "Sorguya çekilen Selcan, hamilelik müjdesini kalkan yaparak şüpheleri dağıttı."

#### Sahne 5 (00:56 – 01:07 | 11s | Base | Blok 4) — *Ingredients (2): Kayı Obası (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second bright overcast winter daylight medium-wide outdoor shot inside the snow-covered Kayi camp clearly showing wooden palisade fences, snow-topped black felt yurts, distant pine-covered snowy hills, and overcast grey winter sky filling the entire background behind S1 from the very first frame: standing outdoors beside the snowy timber palisade gate at center-left in his heavy dark fur cloak with furious ruthless eyes, scheming elder S1 extends his arm pointing firmly toward the snowy mountain road ordering mounted riders off-frame.`
- **Diyalog (TR):**
  Kurdoğlu: "Ertuğrul'un peşine düşün! Gerekirse kan dökmekten bile çekinmeyin!"
- **Dış Ses (TR):**
  "Avını kaçıran Kurdoğlu, ertesi sabah alplerini ölüm emriyle yola çıkardı."

---

### Perde 2: Halep Çarşısında Yüzleşme ve Ormanda Çifte Pusu (01:07 – 02:26 | 79s)

#### Sahne 6 (01:07 – 01:19 | 12s | Base | Blok 5) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), İbn-i Arabi, Üstad Petruccio*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second luminous afternoon spiritual encounter inside the carved sandstone Aleppo Sufi library with diagonal sunbeams and wooden bookshelves: seated serenely beside a carved cedar lectern on the left holding a leather-bound Quran, white-bearded sage S1 raises calm radiant eyes toward cloaked visitor S2 standing stiffly on the right.`
- **Diyalog (TR):**
  İbn-i Arabi: "Güneş doğduktan sonra yıldızlara bakılmaz; aradığın o kitabın yazarı benim."
- **Dış Ses (TR):**
  "Halep'te hakikati arayan Tapınak Üstadı, karşısında İbn-i Arabi'yi buldu."

#### Sahne 7 (01:19 – 01:29 | 10s | Extend | Blok 5) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), Üstad Petruccio, İbn-i Arabi*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 10-second stunned hushed revelation continuing inside the sunlit sandstone Aleppo Sufi library: stepping half a pace back on the right in his deep crimson hooded robe with widened shocked eyes, S1 stares intensely at tranquil white-bearded sage S2 seated on the left.`
- **Diyalog (TR):**
  Üstad Petruccio: "Bu adam... İbn-i Arabi'nin ta kendisi!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 8 (01:29 – 01:40 | 11s | Base | Blok 6) — *Ingredients (3): Karlı Orman (Mekan), Doğan Alp, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second sharp mountain forest ambush standoff in misty snow-covered pines: at the opening of the shot, a feathered wooden arrow whistles swiftly from off-frame narrowly missing armored commander S2 on the right and thudding into the snowy pine behind him as S2 ducks sharply; furious scout S1 on the left lunges forward gripping his dagger hilt and shouts toward unseen archers in the trees while calm S2 straightens up holding a steady restraining palm on the right.`
- **Diyalog (TR):**
  Doğan Alp: "Densiz herifler! Ertuğrul Beyimize ok atmak da ne demektir?!"
- **Dış Ses (TR):**
  "Yolları kesilen alpler, Kurdoğlu'nun gönderdiği Kayı okçularıyla burun buruna geldi."

#### Sahne 9 (01:40 – 01:52 | 12s | Base | Blok 7) — *Ingredients (2): Karlı Orman (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second heroic commanding close medium shot along the snowy pine trail: standing tall at center in fur-trimmed leather armor gripping his sword pommel, S1 speaks with ringing unwavering authority toward unseen kinsmen off-frame as faint winter mist drifts behind him.`
- **Diyalog (TR):**
  Ertuğrul: "Ben atamın töresine uyarım! Ne sığınanı veririm, ne de kardeş kanı dökerim!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 10 (01:52 – 02:03 | 11s | Base | Blok 8) — *Ingredients (3): Karlı Orman (Mekan), Ertuğrul Bey, Turgut Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second crisp dynamic winter forest skirmish in deep snow: loyal allies S1 and battle-axe warrior S2 stand side-by-side on the left fighting together in the same direction toward the right against three unfamiliar hooded rival raiders in dark fur caps approaching from the right; S1 and S2 never raise weapons against each other—S1 swiftly knocks a wooden bow from a raider's hands using the flat of his sword without shedding blood while S2 shoulder-throws another raider into the snow, then S1 and S2 ride onward together into the snowy pine mist.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ertuğrul kardeş kanı dökmeden alpleri bağlayıp geçit verdi. Ancak ormanda pusuda bekleyen kara gölge çok daha merhametsizdi."

#### Sahne 11 (02:03 – 02:14 | 11s | Base | Blok 9) — *Ingredients (3): Karlı Orman (Mekan), Halime Hatun, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tender anxious winter trail medium two-shot beside resting horses in the snowy pines: wrapped closely in her burgundy cloak at center-left with worried dark eyes, noblewoman S1 looks earnestly at reassuring armored S2 standing close beside her on the right.`
- **Diyalog (TR):**
  Halime: "Ertuğrul Bey, Gündoğdu Bey çadırda tek başınaydı; başına bir iş gelmesin."
- **Dış Ses (TR):**
  "Kervan yol alırken Halime'nin yüreği geride kalan Gündoğdu için endişeliydi."

#### Sahne 12 (02:14 – 02:26 | 12s | Base | Blok 10) — *Ingredients (2): Karlı Orman (Mekan), Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second brutal ruthless forest aftermath under cold grey winter pines: crouching beside silent fallen fur-clad shapes in red-stained snow on the left, scarred Templar commander S1 wipes blood off his steel blade on his white cross surcoat, rises slowly, and barks fierce vengeance toward unseen knights.`
- **Diyalog (TR):**
  Titus: "Demek El Aziz'e gidiyorlar! Şövalyeleri topla, yolda tepelerine bineceğiz!"
- **Dış Ses (TR):**
  "Arkadan yetişen Titus, alpleri konuşturup katlettikten sonra Halep izini sürdü."

---

### Perde 3: Baybora'nın Cesedi, Toyda Kapışma ve Haçlı Oku (02:26 – 03:43 | 77s)

#### Sahne 13 (02:26 – 02:37 | 11s | Base | Blok 11) — *Ingredients (3): Kayı Obası (Mekan), Deli Demir, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second grim overcast winter morning two-shot beside the blacksmith anvil in the snowy camp: gripping Gündoğdu's arm urgently on the left in heavy leather apron, weathered blacksmith S1 speaks with grave warning as S2 stiffens in cold shock on the right.`
- **Diyalog (TR):**
  Deli Demir: "Çocuklar Karadere'de Baybora'nın cesedini bulmuş; ellerine kan bulaştırdılar beyim."
- **Dış Ses (TR):**
  "Şafakta derede bulunan Baybora'nın cesedi, obadaki hesaplaşmayı ateşledi."

#### Sahne 14 (02:37 – 02:48 | 11s | Base | Blok 12) — *Ingredients (3): Toy Çadırı (Mekan), Gündoğdu Bey, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second explosive council yurt confrontation around the central stone hearth: stepping forward decisively at center-left with fierce accusatory authority, S1 points directly at seated elder S2 on the right across flickering firelight.`
- **Diyalog (TR):**
  Gündoğdu: "Obaya fitne soktun, çadır taşlattın Kurdoğlu! Şimdi toya hesap vereceksin!"
- **Dış Ses (TR):**
  "Toyda ayağa kalkan Gündoğdu, Baybora cinayetini Kurdoğlu'nun önüne koydu."

#### Sahne 15 (02:48 – 02:59 | 11s | Extend | Blok 12) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second venomous dramatic counter-attack continuing inside the warm firelit octagonal council yurt: rising quietly to his full height on the right in dark fur robes with cold stern outrage before speaking, bearded elder S1 hurls false accusations while stunned S2 freezes at center-left.`
- **Diyalog (TR):**
  Kurdoğlu: "Beni dinleyin oba beyleri! Ertuğrul, beş alpimizi yolda öldürdü!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 16 (02:59 – 03:10 | 11s | Base | Blok 13) — *Ingredients (3): Toy Çadırı (Mekan), Deli Demir, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second outraged council eruption near the kilim-draped council benches inside the yurt: slamming his fist toward the center table on the left with roaring fury, aged blacksmith S1 stands beside dignified S2 whose eyes blaze with quiet unbreakable indignation on the right.`
- **Diyalog (TR):**
  Deli Demir: "İftira! Beyimizin oğullarına yalan atmaya hiç utanmaz mısın Kurdoğlu?!"
- **Dış Ses (TR):**
  "Deli Demir ve Hayme Ana haykırsa da hain beyleri zehirleyip toyu terk etti."

#### Sahne 17 (03:10 – 03:21 | 11s | Base | Blok 14) — *Ingredients (2): Toy Çadırı (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second dark solitary study inside a shadowed side tent lit by a single oil lamp: holding a short blood-stained steel Crusader crossbow bolt close to his face at center, scheming elder S1 examines the iron arrowhead with cold narrowed calculating eyes.`
- **Diyalog (TR):**
  Kurdoğlu: "Bu bir Haçlı oku... Ertuğrul değil, Titus halletmiş onları."
- **Dış Ses (TR):**
  "Cesetten çıkan Haçlı oku gerçeği ele verse de Kurdoğlu iftirayı sürdürdü."

#### Sahne 18 (03:21 – 03:32 | 11s | Base | Blok 15) — *Ingredients (3): Toy Çadırı (Mekan), Hayme Ana, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second quiet heartbreaking bedside vigil inside the softly lit warm wooden yurt: leaning tenderly beside the fur-covered low bed on the left, compassionate S1 wipes a damp cloth across the feverish brow of unconscious pale elder S2 resting on the right.`
- **Diyalog (TR):**
  Hayme Ana: "Babanı yarın sabah Halep'e götürelim oğul; derdine orada derman buluruz."
- **Dış Ses (TR):**
  "Ateşler içindeki Süleyman Şah için şafakta Halep yoluna çıkma kararı alındı."

#### Sahne 19 (03:32 – 03:43 | 11s | Base | Blok 16) — *Ingredients (3): Kayı Obası (Mekan), Deli Demir, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second warm brotherly winter afternoon moment beside an oak wooden travel wagon in the snowy camp: resting a heavy reassuring hand on the shoulder of S2 on the right, loyal elder S1 smiles with proud quiet steel while S2 nods gravely knowing he must stay behind.`
- **Diyalog (TR):**
  Deli Demir: "Toyda baban gibi dik durdun Gündoğdu; aslı kurt olanın nesli de kurt olur!"
- **Dış Ses (TR):**
  "Gündoğdu fitneye karşı obada kalmayı seçti; göç yükü Deli Demir'e emanet edildi."

---

### Perde 4: Oğuz Kağan Vasiyeti, Halep Kumpası ve Kudüs Minberi (03:43 – 05:04 | 81s)

#### Sahne 20 (03:43 – 03:54 | 11s | Base | Blok 17) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Turgut Alp, Şehzade Yiğit Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second warm sunset campfire conversation beside mossy stone ruins in the snowy mountain pass: seated on a wooden log on the left with his battle axe leaning beside him, broad-shouldered warrior S1 clasps the shoulder of wistful teenage boy S2 seated on the right.`
- **Diyalog (TR):**
  Turgut Alp: "Üzülme Yiğit'im; dağ dağa kavuşmaz, insan elbet insana kavuşur."
- **Dış Ses (TR):**
  "Hududu aşan kafilede Yiğit Alp'in Dündar hasretini Turgut Alp teselli etti."

#### Sahne 21 (03:54 – 04:05 | 11s | Base | Blok 18) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Bamsı Beyrek, Doğan Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second lighthearted snowy mountain pass campfire banter: nudging his companion cheerfully on the left with a wide rugged grin, boisterous bearded warrior S1 gestures playfully toward the nearby camp tents while sharp-eyed scout S2 laughs shaking his head on the right.`
- **Diyalog (TR):**
  Bamsı: "Ertuğrul Beyimiz sevdalandıysa babasından istesin; vermezse kaçırırız Halime Sultan'ı!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 22 (04:05 – 04:17 | 12s | Base | Blok 19) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Şehzade Numan, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second solemn dusk firelight mentor two-shot against dark mountain cliffs: seated upright on the left wrapped in dark wool cloak, gaunt elder prince S1 gazes deeply into the eyes of attentive armored warrior S2 listening with humbled reverence on the right.`
- **Diyalog (TR):**
  Şehzade Numan: "Bu milleti bir ve diri tutacak, yeni bir rüya gördürecek kahraman lazım Ertuğrul."
- **Dış Ses (TR):**
  "Şehzade Numan, Oğuz Kağan'dan Alparslan'a uzanan devlet yükünü Ertuğrul'a anlattı."

#### Sahne 23 (04:17 – 04:29 | 12s | Base | Blok 20) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Atabey Şahabettin*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second stunned dramatic throne hall confrontation beneath striped Ayyubid sandstone arches: stepping down from the golden throne dais at center-left in his emerald kaftan with hurt shocked eyes, young emir S1 stares incredulously at calm dignified elder vizier S2 standing upright in navy silk on the right.`
- **Diyalog (TR):**
  Emir El Aziz: "Dayıcığım... Bu suikastçı bana ihanet edenin sen olduğunu söylüyor!"
- **Dış Ses (TR):**
  "Halep sarayında yakalanan suikastçı, alçak bir kumpasla Atabey Şahabettin'i suçladı."

#### Sahne 24 (04:29 – 04:41 | 12s | Base | Blok 21) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), İbn-i Arabi, Atabey Şahabettin*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second peaceful golden late-afternoon counsel inside the Aleppo Sufi manuscript hall: seated across carved kilim rugs on the left with luminous serene eyes, sage S1 speaks gently with an open reassuring palm while troubled vizier S2 listens intently on the right holding a wooden box.`
- **Diyalog (TR):**
  İbn-i Arabi: "Biz o marangoz gibi minber yontarız; emaneti yerine koyacak yiğit elbet çıkar."
- **Dış Ses (TR):**
  "Umutsuzluğa kapılan Atabey'e İbn-i Arabi, Kudüs minberi ve Selahaddin kıssasıyla güç verdi."

#### Sahne 25 (04:41 – 04:53 | 12s | Base | Blok 22) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Üstad Petruccio, Nasır*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second tense shaded limestone alley conspiracy near Aleppo palace colonnades: stepping close in his deep crimson hooded robe on the left with ice-cold urgency, Templar Master S1 grips the bronze-armored shoulder of palace traitor S2 standing stiffly beside a sunlit arch on the right.`
- **Diyalog (TR):**
  Üstad Petruccio: "Selahaddin Eyyubi'yi unutma Nasır! Bugün Kayılara göz yumarsak, yarın göz açtırmazlar!"
- **Dış Ses (TR):**
  "Üstad Petruccio, Kayıların Kudüs yolundaki yeni bir Selahaddin olmasından korkuyordu."

#### Sahne 26 (04:53 – 05:04 | 11s | Base | Blok 23) — *Ingredients (2): Karlı Orman (Mekan), Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second chilling lone oath in dark twilight winter pines beside a rough stone grave marker topped with an iron sword hilt: kneeling on one knee at center with scarred face twisted in cold obsession, knight S1 kisses his blade hilt swearing vengeance upward into the mist.`
- **Diyalog (TR):**
  Titus: "Ertuğrul'u sana göndereceğim kardeşim; ruhun artık huzur bulacak!"
- **Dış Ses (TR):**
  "Kardeşinin mezarı başında yemin eden Titus, otuz şövalyeyle ava çıktı."

---

### Perde 5: Obada Veba Alarmı, İhanet Pazarlığı ve Zindan Şantajı (05:04 – 06:13 | 69s)

#### Sahne 27 (05:04 – 05:16 | 12s | Base | Blok 24) — *Ingredients (3): Kayı Obası (Mekan), Akçakoca, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second urgent grim overcast medium two-shot beside wooden animal pens at the edge of the snowy camp: wearing his fur-trimmed healer cap and herb satchel on the left, white-bearded elder S1 speaks softly in grave alarm to stunned S2 beside him on the right.`
- **Diyalog (TR):**
  Akçakoca: "Durum ağır beyim, hayvanlarda veba çıktı! Hepsini gizlice yakmazsak oba mahvolur."
- **Dış Ses (TR):**
  "Obanın üzerinde kara bulutlar toplanırken Akçakoca hayvanlarda veba tespit etti."

#### Sahne 28 (05:16 – 05:27 | 11s | Base | Blok 25) — *Ingredients (3): Kayı Obası (Mekan), Gökçe Hatun, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second quiet poignant winter afternoon two-shot beside wool bundles near the family yurt: looking wistfully toward the distant snowy mountain horizon on the left with sorrowful glistening eyes, young S1 speaks softly while compassionate matriarch S2 comforts her gently on the right.`
- **Diyalog (TR):**
  Gökçe: "Ertuğrul dönse de ana, aramızdaki mesafe yollar değil; ben hep uzağındayım."
- **Dış Ses (TR):**
  "Yüreği kavrulan Gökçe, Ertuğrul'la arasına giren aşılmaz mesafeye yanıyordu."

#### Sahne 29 (05:27 – 05:38 | 11s | Base | Blok 26) — *Ingredients (2): Kayı Obası (Mekan), Akçakoca*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second solemn silent night scene at a rocky snow trench outside the camp palisade: towering orange flames and thick smoke rise from a quarantined livestock pit on the right as white-bearded healer S1 stands silently on the left in sorrowful prayer beneath falling snow.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kıyımdan başka çare kalmayınca salgın bulaşan sürü gece karanlığında gizlice ateşe verildi. Akçakoca obayı büyük bir felaketten kurtarmak için sessizce nöbet tuttu."

#### Sahne 30 (05:38 – 05:50 | 12s | Base | Blok 27) — *Ingredients (3): Kayı Obası (Mekan), Selcan Hatun, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second sinister twilight secret meeting behind a wooden granary wall in the snowy camp: leaning close in her ornate dark cloak on the left with venomous cold whisper, S1 makes a deadly pact with shadowy elder S2 watching sharply in dark fur robes on the right.`
- **Diyalog (TR):**
  Selcan: "Bu gece hepsini çadırdan çıkaracağım; Süleyman Şah ölürse oba senindir Kurdoğlu!"
- **Dış Ses (TR):**
  "Karanlıkta buluşan Selcan ve Kurdoğlu, Süleyman Şah için ölüm fermanı kesti."

#### Sahne 31 (05:50 – 06:02 | 12s | Base | Blok 28) — *Ingredients (3): Tapınak Kalesi Zindanı Kapalı (Mekan), Üstad Petruccio, Claudius*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second cold torchlit dungeon confrontation across a completely closed and padlocked heavy iron-barred prison cell gate separating S1 and S2: standing outside in the damp stone corridor on the left in deep crimson Templar robes with icy cruel leverage, S1 speaks calmly through the locked shut vertical iron bars to gaunt ragged prisoner brother S2 trapped behind the closed iron cell bars on the right gripping the locked bars from inside.`
- **Diyalog (TR):**
  Üstad Petruccio: "İbn-i Arabi'nin sandığındaki emanetleri getir kardeşim; bu gece kızın Elenora'yı göreceksin."
- **Dış Ses (TR):**
  "Tapınak zindanında Petruccio, Müslüman olan kardeşi Claudius'a kızının canıyla şantaj yaptı."

#### Sahne 32 (06:02 – 06:13 | 11s | Extend | Blok 28) — *Ingredients (3): Tapınak Kalesi Zindanı Kapalı (Mekan), Claudius, Üstad Petruccio*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second agonized defiant dungeon outcry continuing across the completely closed, padlocked heavy vertical iron prison bars: trapped inside the locked dark stone cell on the right clutching the shut vertical iron bars violently with gaunt trembling hands, ragged-bearded S1 cries out in heartbroken defiance through the closed bars toward icy crimson-robed S2 standing outside in the stone corridor on the left.`
- **Diyalog (TR):**
  Claudius: "Elenora'm burada mı?! Şeyhime ihanet edeceğimi hâlâ nasıl umarsın?!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 6: Otağda Gece Suikastı ve Zindanda Katliam (06:13 – 07:09 | 56s)

#### Sahne 33 (06:13 – 06:24 | 11s | Base | Blok 29) — *Ingredients (3): Toy Çadırı (Mekan), Selcan Hatun (Hamile), Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second frantic midnight candlelit scene inside a sleeping yurt: doubled forward clutching her visibly pronounced pregnant belly on the patterned kilim cushions on the left, S1 cries out loudly in panicked simulated labor pains while alarmed matriarch S2 rushes to kneel beside her on the right.`
- **Diyalog (TR):**
  Selcan: "Dayanamıyorum ana! Sancım tuttu, Gündoğdu tez ebe hatunu getirsin!"
- **Dış Ses (TR):**
  "Gece yarısı Selcan yalancı sancı çığlıklarıyla herkesi otağdan uzaklaştırdı."

#### Sahne 34 (06:24 – 06:36 | 12s | Base | Blok 30) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second breathless pitch-dark silent suspense inside the darkened chieftain yurt: slicing quietly through the back felt wall with a glinting steel dagger on the left, shadowy bearded S1 creeps toward unconscious pale elder S2 on the low fur bed on the right, raises his blade high over S2's chest, and suddenly freezes trembling in dark inner conflict.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kandilleri söndüren Kurdoğlu çadır bezini yarıp hançerini kaldırdı. Ancak kan kardeşinin kırılmayan oklar yemini aklına düşünce eli titreyip tereddüde kapıldı."

#### Sahne 35 (06:36 – 06:47 | 11s | Base | Blok 31) — *Ingredients (3): Toy Çadırı (Mekan), Gündoğdu Bey, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second urgent lantern-lit discovery inside the darkened chieftain yurt: bursting through the yurt doorway holding an iron lantern high at center-left, S1 spots the freshly sliced slit in the felt wall beside unconscious elder S2 resting on the right and orders unseen guards sharply.`
- **Diyalog (TR):**
  Gündoğdu: "Kandiller neden sönük?! Bu yarığı kapatın, babamın başından bir an ayrılmayın!"
- **Dış Ses (TR):**
  "Kurdoğlu saniyelerle kaçsa da otağa koşan Gündoğdu kesik çadırı fark etti."

#### Sahne 36 (06:47 – 06:58 | 11s | Base | Blok 32) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Elenora, Claudius*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second deeply emotional torchlit dungeon reunion inside the barred stone cell: standing in her emerald velvet gown and ivory veil on the left, tearful young noblewoman S1 holds gaunt bearded prisoner father S2 by the shoulders on the right, speaks earnestly, then leans gently once to the side of his face to press a single brief tender kiss onto his cheek and remains resting her forehead peacefully against his shoulder.`
- **Diyalog (TR):**
  Elenora: "Baba! Yıllarca öldüğünü sandım; amcamla konuşup seni hemen çıkaracağım!"
- **Dış Ses (TR):**
  "Zindanda yıllar sonra babasına kavuşan Elenora, gerçeği öğrenmeye hazırlanıyordu."

#### Sahne 37 (06:58 – 07:09 | 11s | Base | Blok 33) — *Ingredients (4): Tapınak Kalesi Zindanı (Mekan), Claudius, Elenora, Üstad Petruccio*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second devastating tragic climax in the torchlit stone dungeon corridor outside the open cell gate: hooded Templar Master S3 lunges swiftly out of the dark archway on the right and thrusts his naked steel sword directly into emerald-clad S2; S2 gasps and collapses instantaneously at the exact moment of impact straight into the arms of kneeling father S1 on the cold stone floor at center-left as S3 withdraws into the corridor shadow; anguished S1 cradles her lifeless body and screams upward in crushing grief.`
- **Diyalog (TR):**
  Claudius: "Yavrum! Elenora'm! Medet ya Rab, medet!"
- **Dış Ses (TR):**
  "Ancak Petruccio'nun kancık kılıcı, zavallı kızı babasının kollarında katletti."

---

### Perde 7: Aşk İtirafı ve Kanlı Pusu (07:09 – 07:56 | 47s)

#### Sahne 38 (07:09 – 07:21 | 12s | Base | Blok 34) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second intimate moonlit campfire confession beside weathered mountain ruins: standing very close on the left bathed in warm amber firelight with deep vulnerable tenderness in his eyes, S1 confesses his heart to motionless stunned S2 wrapped in dark burgundy cloak on the right.`
- **Diyalog (TR):**
  Ertuğrul: "Gitme Halime. Benimle kal; gönlümün sultanı, ömrümün candaşı ol."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 39 (07:21 – 07:33 | 12s | Extend | Blok 34) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Halime Hatun, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second heartbroken noble refusal continuing in the amber campfire glow against dark mountain stones: lowering her tear-filled dark eyes on the right in trembling dignity, S1 shakes her head gently resisting her own heart before stepping slightly back from S2 standing heartbroken on the left.`
- **Diyalog (TR):**
  Halime: "Babamı ve kardeşimi bırakıp gidemem Ertuğrul; ben senin yüreğinin sultanı olamam."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 40 (07:33 – 07:44 | 11s | Extend | Blok 35) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second deeply emotional intimate mountain pass climax continuing seamlessly from the opening two-shot: standing very close on the left facing tearful S2 on the right, S1 calls out earnestly, then gently cups S2's cheek as S1 and S2 lean in together and share a tender, deeply emotional kiss on the lips while dark hooded archers aim silently from high rocks in the distant background.`
- **Diyalog (TR):**
  Ertuğrul: "Bunu dilin söyler Halime, ya yüreğin? Gitme!"
- **Dış Ses (TR):**
  "Tam o anda karanlık kayalıklarda Titus'un yayları gerildi."

#### Sahne 41 (07:44 – 07:56 | 12s | Extend | Blok 36) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Halime Hatun, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second shocking tragic cliffhanger finale continuing seamlessly from the close two-shot in the mountain pass: standing close together with armored S2 on the left and S1 on the right just as they part gently from their embrace, a whistling feathered iron arrow flies swiftly from the snowy ridge behind and strikes S1 squarely in the chest; S1 gasps and collapses immediately as S2 lunges desperately forward catching S1 in his arms in the snowy pass while dark hooded silhouettes watch from the rocks above.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlıktan süzülen hain ok Halime'nin göğsüne saplandı; beyaz karlar kızıl kana boyandı. Ertuğrul sevdiğini kollarında tutarken, Halep yolu büyük bir kanlı hesaplaşmaya dönüşüyordu."
