# The Founding Cut — Ertuğrul Efsanesi (6. Bölüm) — Özgür Kurgu 16:9 Scripti

- **Kaynak:** [Diriliş Ertuğrul 6. Bölüm (`5uVh7uxoAxM`)](https://www.youtube.com/watch?v=5uVh7uxoAxM)
- **Format:** 16:9 Yatay Widescreen (ComfyUI MiniMax H3 REF2VA, `Turbo-Fusion 8-step` + `SigmaShift 12.0/3.0`)
- **Toplam Süre:** 485 Saniye / 08:05 ham süre (42 Klip: 36 Base + 6 Extend) — Seçenek C ile final ~9 dakika
- **Kitle & Kurgu Prensibi (`25–40 Yaş Erkek`):**
  - TV dizisinin ağır iç mekân diyalogları `%40` azaltılmıştır (`17` diyalogsuz aksiyon / görsel geçiş / tensel yakınlık klibi, `25` kısa keskin replikli klip).
  - Her mekân değişiminde diyalogsuz görsel ara sahne (`S07`, `S13`, `S19`, `S25`, `S31`, `S35`, `S41`) ile hikâye akışı `Orus` belgesel dış sesi üzerinden taşınır.
  - Yetişkin tarih draması dozunda loş ışıkta yakın ten teması, omuz/boyun öpüşmesi ve tutkulu öpüşme sahneleri (`S10`, `S11`, `S17`, `S35`, `S38`) entegre edilmiştir.
- **İlgili Dosyalar:**
  - Bölüm 6 Analizi: [bolum6-analiz.md](file:///Users/hakantatli/Video/bolum6/bolum6-analiz.md)
  - Saf Türkçe Anlatıcı: [seslendirme-bolum6-TR.txt](file:///Users/hakantatli/Video/bolum6/seslendirme-bolum6-TR.txt)
  - Saf İngilizce Anlatıcı: [seslendirme-bolum6-EN.txt](file:///Users/hakantatli/Video/bolum6/seslendirme-bolum6-EN.txt)

---

## 1. Yeni Referans Gereksinimleri

Bölüm 5'teki mevcut `27` karakter ve `9` mekân referansı doğrudan kullanılır; ek olarak aşağıdaki `1` opsiyonel karakter (`İzadora`) ve `3` yeni mekân Flow üzerinden üretilip `osmanli/Karakterler/` ve `osmanli/Mekan/` klasörlerine eklenecektir:
- **Yeni Karakter (1 Adet):** `İzadora` (`İzadora_portre.jpg`, `İzadora_vucut.jpg`)
- **Yeni Mekânlar (3 Adet):** `Dag_Magarasi_Siginagi.jpg`, `Halep_Yolu_Kervan_Gecidi.jpg`, `Halep_Hani_Ici.jpg`

---

## 2. Sahne Akışı ve ComfyUI Promptları (42 Sahne)

### Perde 1: Ateş Çemberi ve Kanlı Yarma (00:00 – 01:21 | 81s)

#### Sahne 0 (00:00 – 00:12 | 12s | Extend | Blok 0) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second urgent chaotic night ambush continuing seamlessly in the snowy mountain pass: cradling bleeding unconscious S2 tightly in his armored arms on the left with an iron arrow shaft in her shoulder as orange firelight flickers across falling snow, furious S1 scans the dark rocky ridge while burning pitch arrows rain into the snow around the camp.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halime kanlar içinde Ertuğrul'un kollarına yığılırken, Titus'un ateş yağmuru dağ geçidini cehenneme çevirdi."

#### Sahne 1 (00:12 – 00:23 | 11s | Base | Blok 1) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Turgut Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second fierce smoky firelit standoff beside stone ruins: holding his curved steel sword drawn on the left under drifting glowing embers, furious armored S1 orders rugged axe-wielding S2 standing alert on the right while orange firelight illuminates the snowy mountain pass.`
- **Diyalog (TR):**
  Ertuğrul: "Turgut! Şehzadeleri al, çemberi yarıp şehre doğru ilerle!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 2 (00:23 – 00:34 | 11s | Base | Blok 2) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Turgut Alp, Bamsı Beyrek*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second visceral +16 kinetic handheld night battle shot strictly from behind the two allies at shoulder height already locked in close-quarters melee from the very first frame: axe-wielding S1 on the left and twin-saber fighter S2 on the right keep their backs toward the camera charging forward together against three dark-armored Crusader knights bearing red-cross shields within arm's reach directly ahead; using cold forged steel weapons catching flickering campfire light, S1 swings his heavy double-headed battle axe downward splitting an enemy wooden shield and cleaving into the knight's armored shoulder spraying dark crimson blood onto the snow while S2 parries a Crusader broadsword throwing bright steel sparks and whips both curved sabers brutally across a second lunging knight dropping him hard into blood-spattered snowy smoke, gritty realistic medieval violence.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Kılıç ve balta geceyi yarıp ateş çemberini kırarken, alpler düşman safını parçaladı."

#### Sahne 3 (00:34 – 00:46 | 12s | Base | Blok 3) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second ferocious +16 close-quarters night sword duel amidst roaring campfires, drifting smoke, and falling snow already crossing blades from the very first frame: locked in grim tight-lipped concentration with cold forged steel weapons catching natural orange firelight, armored S1 on the left trades rapid sweeping strikes and fierce steel-on-steel parries against heavy broadsword of scarred white-surcoated Templar commander S2 on the right throwing showers of bright sparks; deflecting S2's overhead chop wide, S1 whips his curved saber ruthlessly across S2's upper arm and shoulder spraying dark crimson blood across the white red-cross surcoat and snow before slamming a brutal forearm check into S2's chest driving him staggering backward hard into the snow while S1 keeps his blood-streaked blade raised in cold readiness, gritty realistic medieval violence.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ertuğrul karanlığın içinde Titus'la burun buruna çarpıştı; intikam ateşi çelikle bilendi."

#### Sahne 4 (00:46 – 00:57 | 11s | Base | Blok 4) — *Ingredients (2): Dağ Geçidi Kampı (Mekan), Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second raging firelit warrior closeup rising from snow: wiping blood from his split lip as embers glow behind his scarred face, furious Templar commander S1 grips his broadsword with blazing vengeful eyes barking sharp orders toward fleeing shadows off-frame.`
- **Diyalog (TR):**
  Titus: "Sağ bırakmayın! Halep'e varmadan başlarını getirin!"
- **Dış Ses (TR):**
  "Ancak ateş çemberini yaran Kayı alpleri karanlığa karışıp izini kaybettirdi."

#### Sahne 5 (00:57 – 01:09 | 12s | Base | Blok 5) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Doğan Alp, Şehzade Numan*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second tense misty night ambush-evasion shot filmed from low behind a tall jagged snow-covered granite boulder perched above a snowy mountain trail: a massive chest-high boulder spans across the lower center and midground, acting as a solid stone barrier directly BETWEEN the hidden trio and the open road beyond; in the shadowed rocky hollow on the camera side behind this stone barrier, bow-armed scout S1, elder gray-bearded S2, and the small hooded boy press their bodies flat against the back rock face with their torsos completely shielded behind the boulder, only S1 and S2's cautious eyes and foreheads barely peeking over the top snow-dusted rock edge; far beyond the top of the boulder across the misty trail in the background, dark armored enemy horsemen gallop rapidly left to right from the very first frame with active striding hooves kicking snow spray without seeing the concealed trio hidden on the far side of the rock.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlıkta farklı kollara dağılan kafile, Halep surlarında buluşmak üzere dağ geçidinden sıyrıldı."

#### Sahne 6 (01:09 – 01:21 | 12s | Base | Blok 6) — *Ingredients (3): Dağ Geçidi Kampı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second desperate urgent close shot beside saddled dark horses under icy mountain mist: lifting pale trembling S2 gently onto his cloak across his arms on the left, determined armored S1 murmurs fiercely as S2 barely keeps her eyes open.`
- **Diyalog (TR):**
  Ertuğrul: "Dayan sultanım... Seni bu dağlarda ölüme bırakmam!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 2: Loş Mağarada Yara ve Tutku (01:21 – 02:32 | 71s)

#### Sahne 7 (01:21 – 01:33 | 12s | Base | Blok 7 — Ara Geçiş) — *Ingredients (3): Karlı Orman (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second atmospheric winter storm tracking shot from a dynamic three-quarter front-side angle through towering snow-laden Anatolian pines: dark stallion galloping actively through deep snow drifts from left to right; grim armored warrior S1 rides behind gripping the reins while fragile pale S2 sits upright in the saddle directly in front of S1 wearing her high-necked burgundy wool dress and headscarf, wrapped in S1's dark fur-trimmed cloak and leaning weakly back against S1's chest as snow swirls around them toward a rocky cave overhang.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Tipinin örttüğü geçitlerde fırtınayla yarışan Ertuğrul, can çekişen sevdiğini kuytu bir dağ mağarasına ulaştırdı."

#### Sahne 8 (01:33 – 01:45 | 12s | Base | Blok 8) — *Ingredients (3): Dağ Mağarası Sığınağı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second wide full-body low-key amber-firelit cave interior showing the entire length of reclining pale S2 from head to booted feet resting on thick dark sheepskin furs beside crackling hearth embers: dressed completely in her modest high-necked buttoned burgundy wool dress and dark burgundy headscarf with her chest fully covered and her draped burgundy skirt and both legs clearly visible resting together on the furs, S2 lies still while armored S1 kneels beside her gently pulling aside only the outer top seam of her left shoulder sleeve to press a warm clean linen bandage over the small arrow wound on her upper outer shoulder as soft firelight dances across wet stone walls.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Soğuk taşın üzerinde yanan cılız ateş, hem ölümle savaşan yarayı hem de aralarındaki duvarları eritti."

#### Sahne 9 (01:45 – 01:57 | 12s | Base | Blok 9) — *Ingredients (3): Dağ Mağarası Sığınağı (Mekan), Halime Hatun, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second emotional amber-lit cave closeup beside flickering embers: reclining weakly on wool pelts on the left with damp dark tendrils framing her pale face and softly bare collarbone beneath her loosened burgundy cloak, S1 looks softly up with trembling whispered devotion at attentive S2 kneeling close on the right.`
- **Diyalog (TR):**
  Halime: "Ertuğrul... Eğer sabaha çıkamazsam beni burada yalnız bırakma."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 10 (01:57 – 02:09 | 12s | Extend | Blok 9) — *Ingredients (3): Dağ Mağarası Sığınağı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second deeply sensual intimate amber-lit closeup continuing from the cave floor two-shot: leaning closely over reclining S2 on the left with trembling warm intensity, S1 gently slides her headscarf slightly aside, presses tender lingering kisses softly along her bare neck and shoulder, then rises slowly locking an intense breath-close gaze with yearning eyes.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ölümün soğuk nefesine karşı sığınak bulan iki yürek, karanlıkta birbirine sığındı."

#### Sahne 11 (02:09 – 02:20 | 11s | Extend | Blok 9) — *Ingredients (3): Dağ Mağarası Sığınağı (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second tender emotional amber firelight closeup continuing seamlessly from the close gaze: cupping the side of S2's face warmly with his weathered hand on the right while S2 turns her head gently sideways with eyes softly shut presenting her cheek, S1 leans gently past her profile and presses a single slow tender lingering kiss directly onto the middle of S2's bare pale cheek beneath her closed eye; S1 then draws S2 warmly against his chest resting his chin gently against her headscarf-covered temple in quiet protective devotion as soft orange fireglow flickers across the dark stone cave wall and rain taps outside.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  (Yok — saf SFX ve müzik zirvesi)

#### Sahne 12 (02:20 – 02:32 | 12s | Base | Blok 10) — *Ingredients (3): Dağ Mağarası Sığınağı (Mekan), Ertuğrul Bey, Turgut Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second crisp cold blue dawn light spilling into the cave mouth: strapping on his leather chest vest and sword belt on the left while looking sharply over his shoulder, resolute S1 speaks with hardened grim purpose to battle-axe ally S2 standing silhouetted in the snowy dawn entrance on the right.`
- **Diyalog (TR):**
  Ertuğrul: "Yarası sarıldı. Gün doğmadan şehrin surlarına ineceğiz!"
- **Dış Ses (TR):**
  "Şafakla birlikte Ertuğrul yeniden çelik zırhını kuşandı; rota artık ateşten şehir Halep'ti."

---

### Perde 3: Obada Otorite Boşluğu ve Gece Manipülasyonu (02:32 – 03:43 | 71s)

#### Sahne 13 (02:32 – 02:44 | 12s | Base | Blok 11 — Ara Geçiş) — *Ingredients (2): Kayı Obası (Mekan), Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second sweeping silent winter overcast establishing shot across the snow-covered Kayi camp: smoke curling lazily above black felt yurts and saddled wooden supply wagons while bearded tribal elder S1 watches from the foreground timber palisade in heavy dark furs with cold hungry ambition scanning the chieftain yurt.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Obada ise Süleyman Şah yatağa düşmüş, başsız kalan otağın üzerinde kara bulutlar toplanmıştı."

#### Sahne 14 (02:44 – 02:55 | 11s | Base | Blok 12) — *Ingredients (3): Toy Çadırı (Mekan), Hayme Ana, Süleyman Şah*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second somber hearth-lit bedside scene inside the octagonal chieftain yurt: gently tucking heavy wolf pelts over pale trembling unconscious elder S2 lying motionless on the low bed on the right, stoic matriarch S1 closes his heavy eyes briefly in silent sorrow before turning firmly toward the tent entrance.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Hayme Ana ağırlaşan Süleyman Şah'ı göçe hazırlarken, Kurdoğlu fırsatın kapısını aralıyordu."

#### Sahne 15 (02:55 – 03:07 | 12s | Base | Blok 13) — *Ingredients (3): Toy Çadırı (Mekan), Kurdoğlu, Deli Demir*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second sharp firelit political clash near the central hearth pit inside the yurt: leaning triumphantly over the cedar council bench on the left in heavy dark fur robes, scheming S1 speaks with cold barbed authority while weathered blacksmith S2 glares back fiercely gripping his hammer handle on the right.`
- **Diyalog (TR):**
  Kurdoğlu: "Bey yatağa düştü Demir; bu obayı artık güçlü bir el yönetmeli!"
- **Dış Ses (TR):**
  "Süleyman Şah'ı hançerle yıkamayan Kurdoğlu, obadaki otorite boşluğunda yeniden baş kaldırdı."

#### Sahne 16 (03:07 – 03:19 | 12s | Base | Blok 14) — *Ingredients (3): Toy Çadırı (Mekan), Deli Demir, Kurdoğlu*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second continuous unbroken medium-wide two-shot held steadily inside the octagonal Toy Cadiri council yurt with carved cedar lattice walls, crimson-navy Anatolian kilims, brass oil lamps, heavy timber pillars, and the glowing circular stone hearth pit filling the entire background behind both men from the first frame to the last: slamming his calloused fist firmly onto the wooden table on the right while facing S2 squarely across the firelit yurt, furious blacksmith S1 roars back as wary elder S2 narrows his shrewd eyes on the left.`
- **Diyalog (TR):**
  Deli Demir: "Süleyman Şah nefes aldıkça bu postun sahibi bellidir Kurdoğlu!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 17 (03:19 – 03:31 | 12s | Base | Blok 15) — *Ingredients (3): Toy Çadırı (Mekan), Selcan Hatun (Hamile), Gündoğdu Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second dimly candlelit seductive nocturnal manipulation inside the felt sleeping tent: stepping flush against seated rigid nobleman S2 on the right in dark-blue silk with her pregnant belly pressed near his hip, calculating beauty S1 glides her slender fingers slowly along S2's collarbone, presses a slow warm lingering kiss lightly onto his neck just beneath his jaw, then whispers intensely into his ear.`
- **Diyalog (TR):**
  Selcan: "Baban göçerken bu obayı ve beni başkalarına bırakma Gündoğdu."
- **Dış Ses (TR):**
  "Selcan ise Gündoğdu'nun öfkesini ve zaafını gece karanlığında kendi oyunu için işledi."

#### Sahne 18 (03:31 – 03:43 | 12s | Base | Blok 16) — *Ingredients (3): Kayı Obası (Mekan), Gündoğdu Bey, Akçakoca*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second grim overcast winter morning shot beside packed covered ox wagons near the camp gate: resting a hand firmly on elder healer S2's shoulder on the right while facing the wintry road ahead, resolute S1 issues quiet stern orders before mounted riders depart.`
- **Diyalog (TR):**
  Gündoğdu: "Babam sana emanet hekim başı; ben bu obayı hainlere bırakmam."
- **Dış Ses (TR):**
  "Kayı kafilesi yola çıkarken Gündoğdu, obanın içinde tek başına nöbette kaldı."

---

### Perde 4: Halep Yolunda Takip ve İnfaz (03:43 – 04:53 | 70s)

#### Sahne 19 (03:43 – 03:55 | 12s | Base | Blok 17 — Ara Geçiş) — *Ingredients (3): Halep Yolu Kervan Geçidi (Mekan), Turgut Alp, Bamsı Beyrek*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second dramatic sunlit landscape transition shot showing mounted medieval Turkic warriors riding fast out of distant snowy mountains into warm golden Syrian limestone canyon trails leading toward faraway Aleppo walls: axe-bearing S1 and twin-sword fighter S2 ride hard side by side across dust-kicking rocky slopes scouting the horizon.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karlı geçitler geride kalırken kafile Halep'in sıcak taş yollarına indi; ancak ölüm izlerini hiç bırakmamıştı."

#### Sahne 20 (03:55 – 04:06 | 11s | Base | Blok 18) — *Ingredients (3): Halep Yolu Kervan Geçidi (Mekan), Bamsı Beyrek, Turgut Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second dusty sunlit rocky ambush alert along narrow canyon cliffs: pulling his stallion to a sliding halt beside red sandstone boulders on the left squinting toward glinting helmets on the ridge above, broad-shouldered S1 draws his twin curved blades grinning fiercely beside steady axe-gripping S2 on the right.`
- **Diyalog (TR):**
  Bamsı: "Turgut! Haçlılar izimizi bulmuş; kılıçlarımız bugün konuşacak!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 21 (04:06 – 04:18 | 12s | Base | Blok 19) — *Ingredients (2): Halep Yolu Kervan Geçidi (Mekan), Bamsı Beyrek*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second visceral +16 close-quarters sunlit canyon sword battle already locked in fierce combat from the very first frame: solitary twin-sword warrior S1 stands center-left slashing brutally through two dark-cloaked Crusader ambushers charging immediately within arm's reach on the right; S1 parries an enemy blade sending bright steel sparks flying, then drives both curved sabers ruthlessly across the first attacker's armored chest and shoulder spraying dark crimson blood droplets across the ochre gravel and limestone dust before kicking the staggered second attacker violently back into the rocks, gritty realistic historical violence.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Dar boğazda çınlayan çelik, Titus'un öncü birliğini taşların arasına gömdü."

#### Sahne 22 (04:18 – 04:29 | 11s | Base | Blok 19) — *Ingredients (2): Halep Yolu Kervan Geçidi (Mekan), Turgut Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second brutal +16 close-quarters sunlit canyon battle already engaged from the very first frame: solitary rugged axe-wielding warrior S1 drives his asymmetric double-headed battle axe heavily downward splitting a kneeling Crusader raider's wooden shield on the right, then whips the blood-stained steel blade across a lunging second enemy dropping him hard into blood-specked canyon dust; panting heavily over the defeated foes beneath towering sandstone cliffs, S1 wipes crimson streaks from his iron blade with grim warrior fury before striding onward toward distant Aleppo.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Yolu açan iki alp, Ertuğrul'un ardından Halep kapılarına doğru at sürdü."

#### Sahne 23 (04:29 – 04:41 | 12s | Base | Blok 20) — *Ingredients (2): Halep Yolu Kervan Geçidi (Mekan), Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second ruthless sunlit canyon aftermath shot beside fallen armored Templar bodies: kneeling swiftly beside a dead rider on the stony trail at center, scarred commander S1 snatches up a dusty parchment map with cold murderous composure and glares toward the distant fortress towers of Aleppo.`
- **Diyalog (TR):**
  Titus: "Kaçtılar... Ama Halep sokaklarından sağ çıkamayacaklar!"
- **Dış Ses (TR):**
  "Ancak arkadan yetişen Titus, ölen adamlarının cesedinden süzülen kinle pusuyu bizzat şehre taşıdı."

#### Sahne 24 (04:41 – 04:53 | 12s | Base | Blok 21) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), Şehzade Numan, Şehzade Yiğit Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second quiet warm afternoon sanctuary interior inside cedar-lined Aleppo library: gripping weary teenage prince S2 gently by both arms near ornate Islamic arches on the right, gaunt gray-bearded elder S1 speaks softly with protective steady dignity.`
- **Diyalog (TR):**
  Şehzade Numan: "Sabret Yiğit'im; Ertuğrul Bey bizi burada mutlaka bulacaktır."
- **Dış Ses (TR):**
  "Şehzadeler gizlice İbn-i Arabi dergâhına sığınırken, Halep'in kalbi büyük bir fırtınaya gebeydi."

---

### Perde 5: Halep Sokaklarında Pusu (04:53 – 06:02 | 69s)

#### Sahne 25 (04:53 – 05:05 | 12s | Base | Blok 22 — Ara Geçiş) — *Ingredients (2): Halep Sokakları ve Saray Avlusu (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second tense bustling golden-hour medieval Aleppo limestone bazaar tracking shot: wearing a dark hooded travel mantle over his leather armor walking alertly through crowded merchant arches and spice stalls at center frame, sharp-eyed warrior S1 spots armed cloaked assassins trailing him quietly from the shadows behind limestone pillars.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halep'in dar taş sokaklarına adım atan Ertuğrul, daha ilk köşede ölümün soğuk gölgesini ensesinde hissetti."

#### Sahne 26 (05:05 – 05:16 | 11s | Base | Blok 23) — *Ingredients (3): Halep Hanı İçi (Mekan), Ertuğrul Bey, Doğan Alp*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second shadowed lantern-lit arched Aleppo caravanserai courtyard meeting held in a clean medium-wide two-shot: standing near striped sandstone arches on the left with his hand resting on his sword hilt, alert armored S1 speaks sharply to hooded scout S2 stepping through the wooden gate to stand on the right facing him as warm hanging lanterns glow overhead.`
- **Diyalog (TR):**
  Ertuğrul: "Doğan! Şehir kaynıyor; Titus'un itleri her köşeyi tutmuş."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 27 (05:16 – 05:27 | 11s | Extend | Blok 23) — *Ingredients (3): Halep Hanı İçi (Mekan), Doğan Alp, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second urgent shadowy courtyard warning continuing seamlessly from the exact caravanserai two-shot: keeping his position on the right gripping his wooden bow while glancing sharply toward the shadowed wooden archway behind him, tense scout S1 whispers swiftly to watchful armored S2 standing ready on the left facing him.`
- **Diyalog (TR):**
  Doğan Alp: "Beyim, saraya giden her yol tutuldu; bu akşam hanı basacaklar!"
- **Dış Ses (TR):**
  "Çok geçmeden hanın taş avlusunu kılıç sesleri ve pusu çığlıkları bastı."

#### Sahne 28 (05:27 – 05:39 | 12s | Base | Blok 23) — *Ingredients (2): Halep Hanı İçi (Mekan), Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second brutal +16 close-quarters lantern-lit caravanserai ambush brawl already in full clash from the very first frame: solitary armored warrior S1 stands center-left fighting off two dark-turbaned hired assassins lunging immediately within arm's reach from the striped stone archway on the right; S1 deflects a curved dagger with bright sparks, slashes deeply across the first assassin's chest splashing dark crimson blood across the striped limestone pillar and floor stones, then grabs the second attacker slamming him violently crashing through a wooden merchant table beneath swaying warm lanterns.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Karanlık handa patlayan pusu, Ertuğrul'un çeliği karşısında saniyeler içinde dağıldı."

#### Sahne 29 (05:39 – 05:51 | 12s | Base | Blok 26) — *Ingredients (3): Halep İbn-i Arabi Dergâhı (Mekan), İbn-i Arabi, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second serene sunlit sanctuary encounter beside carved wooden bookstands: standing calmly on the left meeting bruised armored S2's steady gaze on the right in quiet stillness, luminous white-bearded sage S1 speaks right away with unshakeable spiritual clarity.`
- **Diyalog (TR):**
  İbn-i Arabi: "Ateşten ve pusudan korkma Ertuğrul; sarayda hakikat seni bekler."
- **Dış Ses (TR):**
  "İbn-i Arabi'nin sözleriyle güç bulan Ertuğrul, artık doğrudan Halep sarayına yürümeye hazırdı."

#### Sahne 30 (05:51 – 06:02 | 11s | Base | Blok 27) — *Ingredients (2): Halep Sokakları ve Saray Avlusu (Mekan), İbn-i Arabi*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second ominous twilight lookout shot from beneath a shaded sandstone archway in Aleppo: standing peacefully in the foreground left with hands folded calmly inside his coarse wool cloak, serene aged sage S1 gazes down the quiet torchlit limestone avenue toward the grand illuminated palace gates where stationary armored palace sentries stand guard holding glowing braziers and spears as silk banners flutter softly in the evening wind.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Fakat saray duvarlarının ardında çok daha kirli bir ihanet pazarı kurulmuştu."

---

### Perde 6: Saray Entrikası ve Tapınak İntikamı (06:02 – 07:13 | 71s)

#### Sahne 31 (06:02 – 06:14 | 12s | Base | Blok 28 — Ara Geçiş) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Atabey Şahabettin*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second cold tense palace throne hall silent establishing standoff: striding slowly across polished striped marble between crimson silk banners toward weary gray-bearded vizier S2 bowed stiffly on the right, regal young emir S1 stares coldly down from the throne steps with biting suspicion.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Halep sarayında kumpas Atabey Şahabettin'in boğazına ilmek gibi sarılırken, Emir El-Aziz kendi dayısından şüpheleniyordu."

#### Sahne 32 (06:14 – 06:25 | 11s | Base | Blok 29) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Emir El-Aziz, Nasır*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second cold sunlit throne hall command: gripping the golden arm of his carved throne on the left with sharp regal command, young emir S1 turns toward armored palace commander S2 bowing rigidly on the right.`
- **Diyalog (TR):**
  Emir El Aziz: "Şehirdeki Türkmen beyini bulun; saraya sağ salim getirilsin!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 33 (06:25 – 06:37 | 12s | Base | Blok 30) — *Ingredients (3): Halep Sarayı Taht Salonu (Mekan), Nasır, İzadora*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second continuous unbroken medium two-shot in a shadowed striped-sandstone palace corridor behind tall pillars: standing comfortably at full arm's-length conversational spacing, bronze-armored commander S1 on the left speaks lowly with cold urgency toward poised crimson-veiled noblewoman S2 standing on the right, steady camera framing from the first frame to the last.`
- **Diyalog (TR):**
  Nasır: "O Türkmen saraya girerse oyunumuz biter İzadora; bu gece ölmesi şart!"
- **Dış Ses (TR):**
  "Ancak Emir'in komutanı Nasır, Tapınakçılarla el ele verip infaz emrini çoktan imzalamıştı."

#### Sahne 34 (06:37 – 06:49 | 12s | Base | Blok 31) — *Ingredients (3): Tapınak Kalesi Zindanı (Mekan), Üstad Petruccio, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second grim torchlit fortress war chamber beside a carved wooden map table: standing steadily on the left meeting scarred armored knight S2's gaze on the right in quiet torchlit stillness, crimson-hooded Grand Master S1 speaks right away with icy vengeful resolve.`
- **Diyalog (TR):**
  Üstad Petruccio: "Kardeşimin kanı yerde kalmayacak Titus; Halep'i başlarına yıkacaksın!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 35 (06:49 – 07:04 | 15s | Base | Blok 32) — *Ingredients (3): Halep Hanı İçi (Mekan), Titus, İzadora*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 15-second heated mature cinematic romance in a dim amber candlelit Aleppo stone bedchamber with sheer crimson silk curtains and a low silk-draped bed: scarred commander S1 pulls alluring spy S2 close into a deep hungry passionate kiss, her crimson veil slipping away to free her long dark hair; S1 trails slow kisses down her neck as the brocade gown slides off her bare shoulder, S2 tugs his white surcoat cloak from his shoulders with eager hands, then the two sink together onto the silk bed in a tight embrace, their entwined silhouettes framed above the shoulders behind the glowing sheer curtain as candle flames flicker, tasteful implied intimacy in the style of a prestige historical drama.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Titus, şehirdeki casusu İzadora'nın koynundan sarayın bütün gizli kapılarını satın aldı."

#### Sahne 36 (07:01 – 07:13 | 12s | Base | Blok 33) — *Ingredients (2): Halep Hanı İçi (Mekan), İzadora*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second cold alluring solo closeup near flickering candle sconces: smoothing her crimson silk veil with a faint chilling half-smile toward the shadowy door, poised spy S1 speaks softly with silky lethal betrayal.`
- **Diyalog (TR):**
  İzadora: "Sabaha kadar Türkmen beyinin kellesi tepside olacak."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

---

### Perde 7: Handa Kavuşma ve Saray Kapısı Tuzağı (07:13 – 08:05 | 52s)

#### Sahne 37 (07:13 – 07:25 | 12s | Base | Blok 34 — Ara Geçiş) — *Ingredients (3): Halep Hanı İçi (Mekan), Turgut Alp, Bamsı Beyrek*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second warm lantern-lit night reunion inside the stone caravanserai courtyard: standing beside wooden stable arches with horses resting behind them, battle-axe warrior S1 on the left and twin-sword S2 on the right clasp forearms warmly with fierce relieved grins in warm lantern glow.`
- **Diyalog (TR):**
  Turgut Alp: "Şükürler olsun! Alpler, sonunda hepimiz sağ buluştuk!"
- **Dış Ses (TR):**
  "Gece yarısı alpler yeniden bir araya gelirken, Halep hanında hem hasret hem ölüm sessizce yaklaşıyordu."

#### Sahne 38 (07:25 – 07:37 | 12s | Base | Blok 35) — *Ingredients (3): Halep Hanı İçi (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second deeply emotional warm candlelit reunion chamber inside the Aleppo caravanserai: standing close beside woven kilim curtains and flickering wall candles, armored S1 on the left wraps his arms gently around recovering burgundy-clad S2 on the right pulling her softly into a protective heartfelt embrace; S2 rests her cheek quietly against S1's leather chest armor with eyes gently closed while S1 bows his head resting his chin softly atop her burgundy headscarf in silent devotion.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Ertuğrul iyileşmeye başlayan sevdiğini son kez bağrına bastı; çünkü kapıda ölüm onu bekliyordu."

#### Sahne 39 (07:37 – 07:49 | 12s | Base | Blok 36) — *Ingredients (3): Halep Hanı İçi (Mekan), Halime Hatun, Ertuğrul Bey*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 12-second aching tender farewell closeup in warm candlelit room: reaching lightly with trembling fingers across armored S2's chest armor on the right, dark-eyed S1 pleads softly with glistening emotion.`
- **Diyalog (TR):**
  Halime: "Sarayda sana pusu kurmuş olabilirler Ertuğrul; çok dikkatli ol!"
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 40 (07:49 – 08:00 | 11s | Extend | Blok 36) — *Ingredients (3): Halep Hanı İçi (Mekan), Ertuğrul Bey, Halime Hatun*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second resolute parting hero shot continuing cleanly in the candlelit doorway: gripping his curved sword hilt with fearless calm eyes while pausing briefly beside anxious S2 on the left, armored S1 steps boldly out into the shadowed hallway.`
- **Diyalog (TR):**
  Ertuğrul: "Devletimizin adaleti için o kapıdan girmek zorundayım."
- **Dış Ses (TR):**
  (Yok — saf diyalog)

#### Sahne 41 (08:00 – 08:11 | 11s | Base | Blok 37 — Kapanış Tuzağı) — *Ingredients (3): Halep Sokakları ve Saray Avlusu (Mekan), Ertuğrul Bey, Titus*
- **ComfyUI Prompt:**
  `16:9 widescreen composition, 11-second chilling dramatic cliffhanger finale at the torchlit arched limestone palace gate at midnight: stepping alone into the illuminated courtyard center on the left gripping his sword hilt, resolute S1 stops abruptly as iron gates slam shut behind him and scarred white-surcoated commander S2 steps slowly out from the shadows on the right flanked by armored knights raising steel blades around S1.`
- **Diyalog (TR):**
  (Sessiz — yalnızca SFX ve Dış Ses)
- **Dış Ses (TR):**
  "Saray kapısı ardında demir bir kafes gibi kapanırken, Ertuğrul gölgelerin içinden çıkan Titus ve yüzlerce düşman kılıcıyla kuşatıldı. Halep gecesi kanlı bir hesaplaşmaya açılıyordu."
