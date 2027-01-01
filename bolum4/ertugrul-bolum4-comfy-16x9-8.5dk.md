# The Founding Cut — Ertuğrul Efsanesi (4. Bölüm) — ComfyUI MiniMax H3 REF2VA 16:9 Scripti (8.5 Dakika)

- **Format:** 16:9 Yatay Widescreen (YouTube — ComfyUI MiniMax H3 REF2VA)
- **Toplam Süre:** 472 Saniye / 07:52 (42 Klip: 38 Base + 4 Extend, tüm devam blokları `<= 30s`)
- **Türkçe Diyalog & Lip-Sync Kuralı:** Resmi MiniMax H3 3 alanlı pozitif prompt şeması (`integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music: None.`) + `MiniMax-H3-Turbo-Fusion-8step` + `MiniMaxH3SigmaShift(12.0, 3.0)` kullanılır. Her diyaloglu klipte konuşmacı otomatik olarak `S1` (`<Picture 2-3>` + `32 kHz stereo` `<Audio 1>`) sırasına alınır ve repliği `<d>[Turkish] ... </d>` etiketiyle verilir; `S2`/`S3` sessiz gözlemci olarak konumlanır. Bölüm 3'ten taşınan 11 konuşmacının mevcut WAV sesleri birebir korunur; ilk kez konuşan 5 karakter (`Hayme Ana`, `Turgut Alp`, `Titus`, `Üstad Petruccio`, `İbn-i Arabi`) yeni ElevenLabs `eleven_multilingual_v2` sesleriyle kilitlenir.
- **Referans Mimarisi:** Her sahnede **1 Mekan (`<Picture 1>`) + 1–3 Karakter** (maksimum 7 referans görseli / MiniMax H3 9-ref limiti içinde); **Extend** sahneleri bir önceki sahnenin **son karesini** otomatik olarak `MiniMaxH3AddGuide(frame_idx=0)` üzerinden başlangıç karesi olarak alır.
- **İlgili Dosyalar:**
  - Bölüm 4 Analiz & Ses Planı: [bolum4-analiz.md](file:///Users/hakantatli/Video/bolum4/bolum4-analiz.md)
  - Saf Türkçe Anlatıcı: [seslendirme-bolum4-TR.txt](file:///Users/hakantatli/Video/bolum4/seslendirme-bolum4-TR.txt)
  - Saf İngilizce Anlatıcı: [seslendirme-bolum4-EN.txt](file:///Users/hakantatli/Video/bolum4/seslendirme-bolum4-EN.txt)

---

## 1. Bölüm 4 Referans Envanteri

Bölüm 3'ten [bolum3/refs](file:///Users/hakantatli/Video/bolum3/refs) içindeki nötralize karakter ve mekân referansları devralınır:
- **Yeni Karakter & Mekân Referansı (`0`):** Bu bölümde geçen `19` karakterin portre + gövde PNG'leri ve `7` mekânın (`Kayı Obası (Mekan)`, `Toy Çadırı (Mekan)`, `Dağ Geçidi Kampı (Mekan)`, `Karlı Orman (Mekan)`, `Kara Toygar Karargâhı (Mekan)`, `Halep Sokakları ve Saray Avlusu (Mekan)`, `Halep Sarayı Taht Salonu (Mekan)`) tamamı sıfır yeni görsel gerekmeden birebir kullanılır. `Sahne 16` karanlık taş salon için mevcut `Kara Toygar Karargâhı (Mekan)` referansını paylaşır.

---

## 2. Sahne Akışı ve ComfyUI Promptları (42 Sahne — 07:52)

### Bölüm 1: Aslanın İninde Rest ve Obada Taşlama (00:00 – 01:17 | 77s)

#### Sahne 0 (00:00 – 00:11 | 11s | Base | Blok 0) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Süleyman Şah, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second silent razor-edge confrontation continuing inside the dark stone garrison hall lit by flickering orange fire braziers: standing tall with full head and shoulders framed in the left-center third, elderly S1 holds his chin high meeting S2's eyes without blinking; across the oak table on the right, armored S2 presses his curved steel blade steady inches from S1's beard with cold furious tension.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Çelik kılıç boğazına dayansa da Süleyman Şah baş eğmedi. Kara Toygar'ın tehditleri, koca Kayı Beyi'nin imanla örülü duvarına çarpıp dağıldı."

#### Sahne 1 (00:11 – 00:22 | 11s | Extend | Blok 0) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Süleyman Şah, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second taut standoff inside the brazier-lit dark stone garrison hall: holding his weathered chin upright on the left with full head, shoulders, and torso framed cleanly, elderly S1 locks a steady fearless gaze onto armored S2 on the right and speaks with iron resolve while S2 lowers his blade a fraction listening in cold disbelief.`
- **Diyalog (TR):**
  Süleyman Şah: "Gündoğdu'nun kılına zarar verirsen, Sultan Alaaddin senin Tapınakçılarla ihanetini bilecek."
- **Dış Ses (TR):**
  (Yok — dış ses Sahne 0 introda okunur; yalnızca karakter diyaloğu)

#### Sahne 2 (00:22 – 00:33 | 11s | Base | Blok A) — *Ingredients (4): Kara Toygar Karargâhı (Mekan), Süleyman Şah, Gündoğdu Bey, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second urgent medium three-shot near the iron-studded garrison doors lit by warm orange braziers: standing firmly at center-left with commanding dignity, elderly S1 places a steady fatherly hand on the shoulder of S2, whose face bears a fresh crimson gash across his cheekbone, a dried blood cut above his eyebrow, and dark bruises from captivity, urging S2 firmly toward the open stone doorway while armored S3 watches coldly from beside the oak war table on the far right.`
- **Diyalog (TR):**
  Süleyman Şah: "Seni serbest bıraktı Gündoğdu. Durma. Hemen obaya dön evlat."
- **Dış Ses (TR):**
  "Mektup korkusuna kapılan komutan Gündoğdu'yu saldı; Süleyman Şah kendini rehin bıraktı."

#### Sahne 3 (00:33 – 00:44 | 11s | Base | Blok B) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Kara Toygar, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second sinister low-key conspiracy medium two-shot beside the oak map table in flickering orange firelight: leaning sharply across the parchment map on the left with venomous fury, armored S1 points impatiently toward a mountain ridge drawing while scarred knight S2 listens calmly from the shadowed right pillar.`
- **Diyalog (TR):**
  Kara Toygar: "En keskin okçuları Kartal Tepesi'ne diz; orayı Kayılara cehennem et!"
- **Dış Ses (TR):**
  "İntikam hırsıyla kuduran Kara Toygar, Kartal Tepesi'ne ölüm tuzağı kurdurdu."

#### Sahne 4 (00:44 – 00:55 | 11s | Base | Blok C) — *Ingredients (3): Kayı Obası (Mekan), Hayme Ana, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tense overcast winter daylight medium two-shot before a felt yurt in the snow-covered Kayi camp: standing boldly at center-left with fearless matriarchal authority, S1 spreads her arm shieldingly in front of pale S2 behind her, warning an unseen angry crowd off-frame with fierce unbroken poise and speaking with crisp, commanding Turkish articulation.`
- **Diyalog (TR):**
  Hayme Ana: "Bundan sonra Halime'ye taş atan, bana taş atmış olur!"
- **Dış Ses (TR):**
  "Kervan acısıyla çadır taşlanırken Hayme Ana dağ gibi mazlumların önüne dikildi."

#### Sahne 5 (00:55 – 01:06 | 11s | Base | Blok D) — *Ingredients (3): Toy Çadırı (Mekan), Halime Hatun, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second quiet warm amber hearth-lit two-shot inside the octagonal wooden council yurt: seated gently beside the fire pit on the left with luminous tear-brimmed eyes, S1 speaks from deep gratitude to compassionate elder S2 seated close on the right holding S1's hand warmly.`
- **Diyalog (TR):**
  Halime: "Hayme Ana, ömrüm boyunca yaşamadığım huzuru ben sizin obanızda buldum."
- **Dış Ses (TR):**
  "Korkudan yorgun düşen Halime, otağda ilk kez gerçek bir yuva sıcaklığı buldu."

#### Sahne 6 (01:06 – 01:17 | 11s | Base | Blok E) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tense firelit confrontation inside the grand octagonal wooden council yurt: standing near the carved chieftain seat on the right with shadowed ambition, bearded S1 gazes darkly toward S2 standing upright near the hearth on the left as he claims authority over the camp.`
- **Diyalog (TR):**
  Kurdoğlu: "Artık söz benimdir Hayme Ana; ya devlet başa, ya kuzgun leşe!"
- **Dış Ses (TR):**
  "Süleyman Şah'ın yokluğunu fırsat bilen Kurdoğlu, beylik alametlerini kendi çadırına taşıttı."

---

### Bölüm 2: Kartal Tepesi — Tuzak İçinde Tuzak (01:17 – 02:39 | 82s)

#### Sahne 7 (01:17 – 01:28 | 11s | Base | Blok F) — *Ingredients (4): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Şehzade Numan, Şehzade Yiğit Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second crisp overcast mountain pass medium shot among snow-dusted limestone ruins: standing squarely at center in dark fur armor with full head and shoulders framed clearly, S1 calls firmly out toward the pass trail while frail elder S2 and watchful teenage S3 stand poised behind stone walls beside tethered warhorses.`
- **Diyalog (TR):**
  Ertuğrul: "Şehzadeleri istiyorsan, önce babam Süleyman Şah'ı bize gönder Kara Toygar!"
- **Dış Ses (TR):**
  "Kartal Tepesi'nin dondurucu geçidinde nefesler tutuldu; büyük takas anı gelmişti."

#### Sahne 8 (01:28 – 01:39 | 11s | Base | Blok G) — *Ingredients (4): Dağ Geçidi Kampı (Mekan), Kara Toygar, Süleyman Şah, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second high-tension mountain pass confrontation among rocky winter ruins: armored S1 whips around furiously at center-left, leaning forward with neck veins straining, throwing one arm skyward and opening his mouth wide as he shouts furiously up at the snowy cliffs while elderly S2 and bruised S3 stand calmly on the right watching as nobody fires an arrow.`
- **Diyalog (TR):**
  Kara Toygar: "Hepsini öldürün! Neden saldırmıyorsunuz?! İhanet!"
- **Dış Ses (TR):**
  "Kara Toygar ölüm emrini haykırdı; fakat tepedeki askerler yerinden bile kıpırdamadı."

#### Sahne 9 (01:39 – 01:50 | 11s | Base | Blok H) — *Ingredients (3): Karlı Orman (Mekan), Afşin Bey, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second quiet sunlit misty pine forest flashback two-shot: standing in his dark hooded cloak on the left beside snow-laden pines, seasoned commander S1 locks a resolute honoring gaze on resolute S2 on the right, sealing a silent state pact.`
- **Diyalog (TR):**
  Afşin Bey: "Bugün mazlumun yanında, o zalime karşı saf tutacağız."
- **Dış Ses (TR):**
  "Çünkü Ertuğrul, Afşin Bey ile önceden anlaşıp Selçuklu askerlerini kendi safına çekmişti."

#### Sahne 10 (01:50 – 02:05 | 15s | Base | Blok I) — *Ingredients (4): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Kara Toygar, Turgut Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 15-second visceral, physically grounded handheld-style historical sword-and-axe battle on the snow-covered rocky Kartal Tepesi mountain pass with kicking snow spray, cold winter breath, and ringing steel sparks: armored S2 slashes fiercely with his curved steel saber at agile S1; S1 blocks the blow hard with clashing steel sparks, pivots inside S2's guard, strikes S2's sword cleanly out of his grip into the deep snow, and drives a heavy shoulder check hurling S2 violently backward onto his knees beside the snowy boulders; broad-shouldered S3 charges in dynamically from the right swinging his heavy double-headed battle axe to kick S2's fallen sword aside and plants the iron axe firmly across S2's armored chest pinning him down helplessly in the snow.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ertuğrul ve alpleri yıldırım gibi atılıp hainin kılıcını kırdı. Dakikalar içinde oyun tersine döndü; zalim komutan demir zincirlere vuruldu."

#### Sahne 11 (02:05 – 02:16 | 11s | Base | Blok I2) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Kara Toygar, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second raw winter mountain pass medium two-shot with strictly only two men in the entire frame and no other warriors beside them: kneeling bruised and disheveled in heavy iron wrist chains on the snowy ground at the left foreground with full head and shoulders framed clearly, furious S1 glares darkly upward while standing alone over him on the right, calm S2 looks down with cold quiet contempt.`
- **Diyalog (TR):**
  Kara Toygar: "Saru, bunun hesabını vereceksin! Soyunuzu kurutacağım!"
- **Dış Ses (TR):**
  "Kendi tuzağında avlanan Kara Toygar, çaresizlikle zehir saçmaya devam ediyordu."

#### Sahne 12 (02:16 – 02:27 | 11s | Base | Blok J) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Süleyman Şah, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second dignified winter daylight medium two-shot beside frosted stone pass walls: standing upright at center-left with unshakable tribal wisdom, elderly S1 looks sternly down toward bound S2 seated on snow-covered timber on the right.`
- **Diyalog (TR):**
  Süleyman Şah: "Nefesini boşuna tüketme. Töre konuştu mu, bey de susar sultan da."
- **Dış Ses (TR):**
  "Süleyman Şah, zalimin tehditlerine Kayı töresinin sarsılmaz hükmüyle karşılık verdi."

#### Sahne 13 (02:27 – 02:39 | 12s | Base | Blok K) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Gündoğdu Bey, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second brooding firelit stone garrison medium two-shot beside wooden table and braziers: standing stiffly on the right with wounded pride and clenched jaw, S1 turns coldly away from calm elderly S2 standing near the hearth on the left.`
- **Diyalog (TR):**
  Gündoğdu: "Başımıza bu bela geldiyse, bunun tek sorumlusu Ertuğrul'dur baba."
- **Dış Ses (TR):**
  "Ancak kurtarılmak Gündoğdu'nun gururunu kırdı; içindeki öfke artık kardeşine dönmüştü."

---

### Bölüm 3: Gölgedeki Şüphe, Şah ve Mat, Zaferle Dönüş (02:39 – 03:57 | 78s)

#### Sahne 14 (02:39 – 02:50 | 11s | Base | Blok L) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Deli Demir, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second hushed late-night stone garrison medium two-shot in dim ember glow: leaning close in secret confidence at the left, soot-stained elderly blacksmith S1 speaks gravely in low urgent tones while thoughtful S2 listens closely on the right beside a stone archway.`
- **Diyalog (TR):**
  Deli Demir: "O baskın gecesi beni çadırların yanından uzaklaştıran Kurdoğlu'ydu Ertuğrul."
- **Dış Ses (TR):**
  "Gece yarısı Deli Demir'in fısıldadığı gerçek, Ertuğrul'un içindeki şüpheyi ateşledi."

#### Sahne 15 (02:50 – 03:01 | 11s | Base | Blok M) — *Ingredients (3): Kara Toygar Karargâhı (Mekan), Şehzade Numan, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second earnest candlelit stone chamber two-shot: standing solemnly on the left with weathered stoic dignity, elder prince S1 addresses attentive armored S2 on the right, expressing urgent determination to flee Seljuk lands.`
- **Diyalog (TR):**
  Şehzade Numan: "Ortalık yeniden yangın yerine dönmeden Selçuklu topraklarından çıkmalıyız beyim."
- **Dış Ses (TR):**
  "Şehzade Numan evlatları için göç istedi; Ertuğrul onları Halep'e götürmeye söz verdi."

#### Sahne 16 (03:01 – 03:12 | 11s | Base | Blok N) — *Ingredients (2): Kara Toygar Karargâhı (Mekan), Üstad Petruccio*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second cold dark medieval stone hall medium shot behind a heavy oak table holding a carved wooden chessboard: hooded grand master S1 rests his pale fingers atop the black king piece, knocks it slowly onto its side, and looks forward with icy ruthless calculation.`
- **Diyalog (TR):**
  Üstad Petruccio: "Şah ve mat. Kara Toygar'ı Kayıların üstüne gazap ateşi gibi salın."
- **Dış Ses (TR):**
  "Tapınak kalesinde ise Üstad Petruccio, oyunu bozacak karanlık emrini çoktan vermişti."

#### Sahne 17 (03:12 – 03:23 | 11s | Base | Blok O) — *Ingredients (2): Toy Çadırı (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second warm firelit council yurt shot framing S1 standing smugly near the chieftain fur dais at center: stroking his grey-streaked beard with false solemnity, bearded S1 addresses unseen tribal elders calmly attempting to cancel the Aleppo migration.`
- **Diyalog (TR):**
  Kurdoğlu: "Vekalet bendedir; Halep'in aakıbeti meçhul yollarına gitmeye gönlüm raazı değildir."
- **Dış Ses (TR):**
  "Obada vekaleti kullanan Kurdoğlu, beyleri Halep göçünden vazgeçirmeye kalkıştı."

#### Sahne 18 (03:23 – 03:34 | 11s | Base | Blok P) — *Ingredients (4): Kayı Obası (Mekan), Süleyman Şah, Ertuğrul Bey, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second triumphant crisp winter daylight entrance through the snow-covered Kayi camp square with black felt yurts and fluttering dark-blue IYI banners: riding a sleek dark bay warhorse with a single natural equine head and clean anatomy, dignified elderly S1 halts at center raising his head proudly while S2 dismounts beside bound, chained S3 in the foreground.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Tam o anda Süleyman Şah zafer borularıyla obaya döndü. Zincire vurulmuş Kara Toygar'ı gören halkın öfkesi bir anda göğe yükseldi."

#### Sahne 19 (03:34 – 03:45 | 11s | Base | Blok P2) — *Ingredients (3): Kayı Obası (Mekan), Süleyman Şah, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second commanding snow-covered Kayi camp square medium two-shot with no horses anywhere in the frame and strictly only two men visible in the foreground: standing solidly on the snow at center-left with full head and shoulders framed clearly, elderly S1 raises his open right hand firmly toward the left off-frame to halt an unseen angry crowd while pointing decisively toward bruised, iron-chained S2 kneeling beside a heavy wooden execution post on the right.`
- **Diyalog (TR):**
  Süleyman Şah: "Durun! Toyda yargı konuşulacak; alın bu adamı kütüğe bağlayın."
- **Dış Ses (TR):**
  "Öfkeli kalabalığı tek işaretle durduran Süleyman Şah, hükmü yine töreye bıraktı."

#### Sahne 20 (03:45 – 03:57 | 12s | Base | Blok Q) — *Ingredients (3): Toy Çadırı (Mekan), Süleyman Şah, Hayme Ana*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second intimate warm amber hearth-lit two-shot inside the octagonal chieftain tent: leaning gently near a carved wooden chest on the left with hidden fatigue and pale brow, elderly S1 catches his breath quietly while concerned S2 touches his elbow tenderly on the right.`
- **Diyalog (TR):**
  Süleyman Şah: "Endişelenme Hayme, sadece yorgunum. Beylik alaametleri nerede?"
- **Dış Ses (TR):**
  "Otağına dönen Süleyman Şah yorgunluğunu saklasa da alametlerin yokluğunu hemen fark etti."

---

### Bölüm 4: İçerideki Hainin İzi ve "Sultan" Armağanı (03:57 – 05:15 | 78s)

#### Sahne 21 (03:57 – 04:08 | 11s | Base | Blok R) — *Ingredients (3): Karlı Orman (Mekan), Turgut Alp, Doğan Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second grim snow-dusted Anatolian pine forest interrogation shot: standing side by side as fierce allies on the left and center-left, broad-shouldered S1 grips a heavy jagged stone looming over an unidentified frightened peasant captive in a coarse brown wool cloak kneeling on the snowy ground in the lower-right foreground with his back three-quarters to the camera and face turned away; standing shoulder-to-shoulder just beside S1, alert scout S2 glares down at the same kneeling peasant with one hand on his dagger hilt while S1 looks strictly downward at the kneeling peasant (never at S2) interrogating him fiercely.`
- **Diyalog (TR):**
  Turgut Alp: "Söyle ulan köpek! Kim ateşleyip saldı ortalığa sizi? Konuş!"
- **Dış Ses (TR):**
  "Turgut ile Doğan taşlamacıları konuşturdu; fitnenin başındaki Baybora adı nihayet döküldü."

#### Sahne 22 (04:08 – 04:19 | 11s | Base | Blok S) — *Ingredients (3): Toy Çadırı (Mekan), Gündoğdu Bey, Selcan Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tense firelit domestic yurt two-shot beside woven carpets: sitting agitatedly on the left with bitter restless energy, S1 leans toward ambitious sharp-eyed S2 standing right, spilling a guarded royal secret under pressure.`
- **Diyalog (TR):**
  Gündoğdu: "Numan denilen o herif şehzade, o hakir gördüğün kız da sultan!"
- **Dış Ses (TR):**
  "Kine kapılan Gündoğdu, obadaki en büyük devlet sırrını Selcan'ın önüne serdi."

#### Sahne 23 (04:19 – 04:30 | 11s | Base | Blok T) — *Ingredients (3): Karlı Orman (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second warm crisp winter sunlight clearing shot beside frosted pine trees: standing on the left holding the leather bridle of a calm chestnut Arabian mare with a single natural equine head and clean anatomy, gentle S1 guides the horse softly toward graceful S2 standing admiringly on the right.`
- **Diyalog (TR):**
  Ertuğrul: "O artık senin; eğer sen de müsaade edersen adını Sultan koydum."
- **Dış Ses (TR):**
  "Ertuğrul, dağlarda ehlileştirdiği küheylanı Halime'ye uğurlu bir yoldaş diye verdi."

#### Sahne 24 (04:30 – 04:41 | 11s | Extend | Blok T) — *Ingredients (3): Karlı Orman (Mekan), Halime Hatun, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tender crisp winter daylight two-shot beside the calm chestnut Arabian mare: standing gracefully on the right stroking the horse's neck softly with shining eyes, S1 looks across toward faithful S2 standing quietly on the left holding the reins.`
- **Diyalog (TR):**
  Halime: "Sağ ol Ertuğrul Bey; Sultan'a ömrüm yettiğince gözüm gibi bakacağım."
- **Dış Ses (TR):**
  "Halime Sultan, bu sessiz armağanın arkasındaki derin sevdayı yüreğinde hissetti."

#### Sahne 25 (04:41 – 04:52 | 11s | Base | Blok U) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second cunning firelit audience shot inside the octagonal council yurt: bowing respectfully from the left while presenting bundled tribal banners, bearded S1 masks his deceit beneath smooth loyalty as elderly chieftain S2 seated on the right studies him with quiet suspicion.`
- **Diyalog (TR):**
  Kurdoğlu: "Öyle bir hain varsa beyim, obanın ortasında kendi ellerimle derisini yüzerim."
- **Dış Ses (TR):**
  "Alametleri geri getiren Kurdoğlu yeminler edip gölgelerin arkasında izlerini sildi."

#### Sahne 26 (04:52 – 05:03 | 11s | Base | Blok V) — *Ingredients (3): Kayı Obası (Mekan), Deli Demir, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second realistic winter daylight medium two-shot at the snow-dusted stone blacksmith forge: set back inside a recessed stone-and-mudbrick forge hearth behind them, deep glowing red-orange charcoal embers burn steadily beneath a soot-blackened hood with subtle shimmering heat wisps and faint tiny sparks—no loose floating flames in open air—casting natural warm amber light across the iron anvil; standing at the anvil on the left wearing his brown leather apron and resting his forging hammer calmly, wise elderly S1 counsels troubled young S2 standing respectfully on the right.`
- **Diyalog (TR):**
  Deli Demir: "Yüreğini sevdiğine açmazsan, koca bir çınar bile olsan devrilirsin evlat."
- **Dış Ses (TR):**
  "Öte yandan demirci ocağında Deli Demir, Ertuğrul'un susturduğu sevdaya tercüman oldu."

#### Sahne 27 (05:03 – 05:15 | 12s | Base | Blok W) — *Ingredients (3): Karlı Orman (Mekan), Kurdoğlu, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second dark moonlit snowy pine gorge conspiracy two-shot: wrapped in heavy dark fur cloak on the left after silencing witnesses in the dark, bearded S1 locks cold calculating eyes onto armored knight S2 standing half-shadowed on the right.`
- **Diyalog (TR):**
  Kurdoğlu: "Kara Toygar'ı obadan kaçırmam mümkün değil; güçlüyseniz onu sen kurtarabilirsin."
- **Dış Ses (TR):**
  "Baybora'yı pusuda susturan Kurdoğlu, ormanda Titus ile Kara Toygar'ı kaçırmak için anlaştı."

---

### Bölüm 5: Şehitlerin Cenazesi, Büyük Hüküm ve Süleyman Şah'ın Yıkılışı (05:15 – 06:11 | 56s)

#### Sahne 28 (05:15 – 05:26 | 11s | Base | Blok X) — *Ingredients (4): Kayı Obası (Mekan), Süleyman Şah, Ertuğrul Bey, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second solemn muted overcast winter funeral prayer shot in the snow-covered Kayi camp square: standing side by side with bowed heads and clasped hands before shrouded timber biers covered in felt cloths, elderly S1 flanked quietly by mournful sons S2 and S3 prays in deep unbroken stillness.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kervanda şehit düşen alpler dualarla toprağa verildi; karlı oba sessiz bir yasa büründü. Her göz yaşı, obadaki intikam yeminini biraz daha biledi."

#### Sahne 29 (05:26 – 05:37 | 11s | Base | Blok Y) — *Ingredients (3): Kayı Obası (Mekan), Süleyman Şah, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second stark overcast winter judgment shot in the Kayi camp square: standing tall at center-left with unbending judicial majesty, elderly S1 extends a firm condemning gesture toward bound, kneeled S2 chained by the timber post on the right.`
- **Diyalog (TR):**
  Süleyman Şah: "Bu soysuzun hesabını Sultan Alaaddin soracaktır; yarın Konya'ya götürülecek!"
- **Dış Ses (TR):**
  "Süleyman Şah zalimi kendi eliyle infaz etmedi; hükmü Sultan'ın adaletine bıraktı."

#### Sahne 30 (05:37 – 05:48 | 11s | Base | Blok Z) — *Ingredients (4): Kayı Obası (Mekan), Süleyman Şah, Gündoğdu Bey, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second crisp winter daylight decree shot in the camp square before black yurts: standing center facing slightly left, frail elderly S1 extends a rolled white parchment scroll firmly toward S2 on the left while loyal S3 stands respectfully to the right watching with sudden concern.`
- **Diyalog (TR):**
  Süleyman Şah: "Beratımızı Halep'e götürme işini sana veriyorum Gündoğdu!"
- **Dış Ses (TR):**
  "Göç vakti yaklaşırken Süleyman Şah, Halep beratını büyük oğlu Gündoğdu'ya emanet etti."

#### Sahne 31 (05:48 – 05:59 | 11s | Extend | Blok Z) — *Ingredients (4): Kayı Obası (Mekan), Süleyman Şah, Ertuğrul Bey, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second silent tragic winter daylight collapse shot in the snow-covered Kayi camp square: clutching his chest tightly in quiet shock, pale elderly S1 loses strength and collapses slowly downward into the snow as alarmed sons S3 and S2 lunge swiftly from both sides catching him gently in their arms. All three men keep their lips firmly closed and remain completely silent throughout the entire shot—no shouting, no speech, no vocal sounds—only the crisp crunch of snow and heavy wool cloaks.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ancak sözünü tamamlamaya koca çınarın ömrü yetmedi; Süleyman Şah bir anda karların üstüne yığıldı. Oba, başsız kalma korkusuyla buz kesildi."

#### Sahne 32 (05:59 – 06:11 | 12s | Base | Blok AA) — *Ingredients (3): Toy Çadırı (Mekan), Hayme Ana, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second quiet warm amber lamp-lit sickbed vigil inside the octagonal chieftain tent: kneeling resolutely beside a low felt pallet on the left with dry steady eyes of steel faith, S1 wipes the feverish brow of unconscious pale elderly S2 lying still beneath wool furs on the right.`
- **Diyalog (TR):**
  Hayme Ana: "O gözlerini açtığında hiçbir eksiğimizi görmesin; hiçbirimiz pes etmeyeceğiz."
- **Dış Ses (TR):**
  "Ateşler içinde yatan beyin başucunda Hayme Ana, tüm obayı metanetle ayakta tuttu."

---

### Bölüm 6: Kanlı Firar, Halep'te Veba Kumpası ve İbn-i Arabi (06:11 – 07:06 | 55s)

#### Sahne 33 (06:11 – 06:22 | 11s | Base | Blok AB) — *Ingredients (3): Karlı Orman (Mekan), Titus, Kara Toygar*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second clear winter daylight ambush-rescue aftermath on a snowy forest road with no flying blood droplets: in the snowy midground behind them, two defeated armored escort guards lie still beside an overturned wooden supply cart; in the crisp foreground on the left, armored Templar knight S1 calmly slides his dark steel broadsword back into its leather scabbard, while on the right bruised S2 pulls the last unlocked heavy iron wrist shackle off his hands and drops the broken iron chains onto the snow with a cold wicked smirk.`
- **Diyalog (TR):**
  Titus: "Konya'ya gidip Kayıların isyan ettiği yalanını Sultan'a anlatacaksın!"
- **Dış Ses (TR):**
  "Konya yolunda askerleri pusuda katleden Titus, Kara Toygar'a yeni bir iftira senaryosu çizdi."

#### Sahne 34 (06:22 – 06:33 | 11s | Base | Blok AC) — *Ingredients (2): Halep Sokakları ve Saray Avlusu (Mekan), İbn-i Arabi*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second serene golden afternoon medium shot beneath carved Aleppo limestone arches: standing peacefully in his plain coarse brown cloak with luminous calm gaze, white-bearded Sufi sage S1 speaks gently into warm sunlit air observing passing city crowds.`
- **Diyalog (TR):**
  İbn-i Arabi: "Her kuş kendi cinsiyle uçar; kartallar kartallarla, kargalar kargalarla."
- **Dış Ses (TR):**
  "Aynı gün Halep sokaklarında bilge İbn-i Arabi, yaklaşan fırtınayı kalp gözüyle görüyordu."

#### Sahne 35 (06:33 – 06:44 | 11s | Base | Blok AD) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Üstad Petruccio, Nasır*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second shadowed afternoon portico conspiracy two-shot inside a quiet Aleppo sandstone arcade: draped in dark crimson hooded robes on the left, icy elderly master S1 whispers sharp cold orders to bronze-armored palace commander S2 listening attentively on the right.`
- **Diyalog (TR):**
  Üstad Petruccio: "El Aziz'e gidip Kayıların obasında veba olduğunu söyle; sınırı kapat!"
- **Dış Ses (TR):**
  "Tapınak Üstadı, Nasır'ı veba yalanıyla harekete geçirdi."

#### Sahne 36 (06:44 – 06:55 | 11s | Base | Blok AE) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Nasır*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second sunlit royal throne hall shot framed through golden beams and striped sandstone columns: sitting upright on his ornate wooden dais on the left, young emerald-robed S1 raises a sharp decisive hand rebuking scheming armored S2 standing bowed on the right.`
- **Diyalog (TR):**
  Emir El Aziz: "Sakın Kayıları sınırdan geri döndürmeyin Nasır! Anladın mı?"
- **Dış Ses (TR):**
  "Fakat Emir El-Aziz bu kirli oyuna gelmedi ve Kayı obasına kapılarını açık tuttu."

#### Sahne 37 (06:55 – 07:06 | 11s | Base | Blok AF) — *Ingredients (3): Kayı Obası (Mekan), Selcan Hatun, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tense blue-black moonlit winter camp secret two-shot between dark felt yurts: stepping close under cold starlight on the left with desperate triumphant whisper, proud silver-headdressed S1 leaks the deepest family secret into shrewd bearded S2's ear on the right.`
- **Diyalog (TR):**
  Selcan: "Kendini tüccar diye tanıtan Numan meğerse Selçuklu şehzadesiymiş Kurdoğlu!"
- **Dış Ses (TR):**
  "Selcan, şehzade sırrını karanlıkta Kurdoğlu'na sattı."

---

### Bölüm 7: Şeytani Teklif ve Karanlık Baskın (07:06 – 07:52 | 46s — Cliffhanger)

#### Sahne 38 (07:06 – 07:17 | 11s | Base | Blok AG) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second low amber firelit midnight betrayal two-shot inside the dimly glowing council yurt: leaning intensely close across the low hearth coals on the left, cunning bearded S1 tempts conflicted seated S2 on the right toward treacherous midnight treason.`
- **Diyalog (TR):**
  Kurdoğlu: "Gündoğdu, vazgeç bu göçten; bu gece şehzadeleri alıp Sultan'a verelim!"
- **Dış Ses (TR):**
  "Zehirli meyveyi koparan Kurdoğlu, gece yarısı Gündoğdu'nun önüne büyük ihaneti koydu."

#### Sahne 39 (07:17 – 07:28 | 11s | Base | Blok AH) — *Ingredients (3): Toy Çadırı (Mekan), Hayme Ana, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second deeply moving candlelit night prayer two-shot inside the chieftain tent: raising both open palms skyward beside the sickbed on the left with silent glistening tears, devoted elderly S1 prays fervently over pale unconscious S2 sleeping peacefully on the right.`
- **Diyalog (TR):**
  Hayme Ana: "Allah'ım, Süleyman'ımı bize ve bu mazlum Kayılara bağışla."
- **Dış Ses (TR):**
  "Bir çadırda Hayme Ana gözyaşlarıyla dua ederken, dışarıda ihanet kılıçlarını çekiyordu."

#### Sahne 40 (07:28 – 07:40 | 12s | Base | Blok AI) — *Ingredients (2): Kayı Obası (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second ominous torchlit winter midnight shot near black felt yurts under drifting snow: standing centered with full head, shoulders, and fur cloak framed cleanly inside orange torchlight, cold-eyed bearded S1 draws his curved steel sword sharply and orders silent armed shadow raiders forward into the camp.`
- **Diyalog (TR):**
  Kurdoğlu: "Haydi beyler; şehzadelerin çadırına baskın için hazır olun!"
- **Dış Ses (TR):**
  (Yok — dış ses Sahne 41 kapanış cliffhanger'ında okunur; yalnızca karakter diyaloğu)

#### Sahne 41 (07:40 – 07:52 | 12s | Extend | Blok AI) — *Ingredients (2): Kayı Obası (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second silent epic cliffhanger closing shot inside the dark snow-swept Kayi camp lit by flaring orange torches: keeping his lips firmly closed with a cold ruthless stare, bearded S1 strides steadily forward toward the distant royal guest tent gripping his bare steel sword low while heavy winter snow swirls across the dark sky as the camera performs a slow dramatic push-in. The character remains completely silent throughout the entire shot.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Bir yanda can çekişen Süleyman Şah, diğer yanda hain kılıcını çeken Kurdoğlu vardı. Kanlı karanlık çökerken Kayı obası tarihinin en büyük sınavıyla yüzleşiyordu."
