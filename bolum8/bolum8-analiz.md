# The Founding Cut — Diriliş: Ertuğrul (8. Bölüm) Yeniden Analiz ve Özgür Kurgu Planı (8–10 Dakika Standardı)

- **Kaynak Video:** [Diriliş Ertuğrul 8. Bölüm (YouTube — `-5eb7ON6IiQ`)](https://www.youtube.com/watch?v=-5eb7ON6IiQ) ("Yol Ayrımı", 121 dk resmi Türkçe altyazı transkripti üzerinden analiz edildi)
- **Hedef Süre (`Kurallar.md`):** Final kurgu **`8`–`10` dakika** bandı — bu bölümde **`62` sahne (`48 Base + 14 Extend [22f]`)**, `544s` (`09:04`) ham / `17k+5` ızgarasında `22f` Extend kırpımı sonrası **`~09:10` final süre**.
- **Model Stack (Varsayılan — Bölüm 2 Final Standardı):**
  - `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors` + `minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors` (`8 step`, `euler`/`simple`) + `MiniMaxH3SigmaShift(12.0, 3.0)` + `Cinematic.safetensors@0.70`, **Bunny LoRA kapalı**.
  - **Çözünürlük ve Upscale:** Lokal RTX 4070 üzerinde **`1024x576` native (`--no-realesrgan`)** üretim + final montajda FFmpeg `scale=1280:720:flags=lanczos+accurate_rnd,cas=strength=0.22:planes=1,setsar=1`.
- **Extend Kuralı (`22` Kare + Ses Devamlılığı):** `14` adet aynı açılı Extend zinciri (`S01->S02`, `S04->S05`, `S10->S11`, `S15->S16`, `S20->S21`, `S26->S27`, `S29->S30`, `S34->S35`, `S37->S38`, `S39->S40`, `S48->S49`, `S53->S54`, `S55->S56`, `S59->S60`) `LoadVideo -> GetVideoComponents -> MiniMaxH3AddGuide(frame_idx=0, image, audio)` ile bağlanır; final kurguda baştaki `22` kare kırpılır.
- **Boş Mekan Çapası (`LocF0`):** `7` adet tek-mekanlı boş ara geçiş sahnesi (`S03, S09, S14, S19, S28, S36, S45`) `ImageScale -> MiniMaxH3AddGuide(frame_idx=0)` ile 0. karede kilitlenir. Gece saray odası sahneleri (`S44, S51`) [loc_halep_saray_odasi_night.png](file:///Users/hakantatli/Video/bolum8/refs/loc_halep_saray_odasi_night.png) ile eşleşir.
- **Diyalog Ses Standardı (`fully_copy`):** Tüm `31/31` Türkçe diyalog sahnesi [generate_dialogue_audio.mjs](file:///Users/hakantatli/Video/bolum8/generate_dialogue_audio.mjs) üzerinden saf Türkçe metinle `gemini-3.8-flash-tts` (`429` durumunda `gemini-3.8-flash-lite-tts`), `140 ms` patlama kesici + `25 ms` cosine fade + `32000 Hz stereo pcm_s16le` `-1.5 dBTP` + `0.6s` baş / `1.0s` son sessizlik ile hazırlanır ve `[reference generation + audio reuse]` + `<Audio 1>: fully_copy` olarak bağlanır.
- **Dış Ses Standardı (`Orus` Belgesel Tonu — 4 Blok):** Tüm `29` dış anlatıcı repliği [generate_bolum8_narrator_blocks.mjs](file:///Users/hakantatli/Video/bolum8/generate_bolum8_narrator_blocks.mjs) üzerinden `DOC_CUE_PREFIX` + `gemini-3.8-flash-tts` (`Orus`) + 4 çok-paragraflı blok (`7+7+8+7`) halinde üretilip DP sessizlik bölücüyle kesilir.
- **Prompt Standardı (`minimax-h3-prompting`) & YouTube-Güvenli PG-13:** Tüm `62` sahne resmi 6 bölümlü `Ref2VA` şemasıyla (`non_diegetic_music: N/A`), doğal `Motion Type + Amplitude + Speed` kamera hareketleriyle, eş-odaklı bakış kilitleriyle, sıfır negatif kelime duvarıyla ve sıfır dost ateşiyle (`S01, S02, S55, S56, S57`) derlenir. Çocuk karakter (`Şehzade Yiğit Alp`, `S06–S07`) çevresinde silah ve kan teması yok.

---

## 1. Gerçek 8. Bölüm (`-5eb7ON6IiQ`) Olay Örgüsü ve Bölüm 7 Köprüsü

1. **Perde 1 — Tapınak Kapanından Çıkış, Zindan Direnişi ve Yiğit'in Gururu (`S00–S08`):** Bölüm 7 finalindeki (`45_cinematic.mp4`, `S46`) zindan kapanından Doğan'ın meşaleyi parçalayan okuyla çıkan Ertuğrul, Titus'la çarpışıp dışarı yarılır ancak kapanan demir parmaklıklar Turgut ve Yiğit'i içeride bırakır (`S00–S03`). Zindanda zehirli şerbete zikirle direnen Turgut (`S04–S05`) kırılmaz; Petruccio (`S06`) ve İzadora (`S07`) Yiğit'i yumuşak sözlerle kazanmaya çalışır; handa nefes toplayan Ertuğrul ve alpleri (`S08`) ertesi günün hesabına hazırlanır.
2. **Perde 2 — Sınırda Çevrilen Süleyman Şah, Hayber Kıssası ve Göç Yolu (`S09–S18`):** Halep sınırından çevrilen Süleyman Şah dağ geçidinde bekler (`S09–S10`); Hayme Ana metanet verir (`S11`); Deli Demir alplerin başını kaldırıp Hayber/Hz. Ali konuşmasıyla (`"Zaferle değil, seferle yükümlüyüz!"`) moral ateşini yakar (`S12–S13`). Karlı orman göç yolunda Gündoğdu ve hamile Selcan yarını konuşurken (`S14–S16`), Kurdoğlu ikiyüzlü bal hediyesi ve Hazar Denizi planıyla pusuda bekler (`S17–S18`).
3. **Perde 3 — Halep Sarayı'nda Altın Kafes ve Akdeniz Ticaret Kumpası (`S19–S27`):** Yarası ağırlaşan Halime, Halep Sarayı'nda Leyla Hatun'un odasına alınır (`S19–S21`). Emir El-Aziz Halime'yi görünce vurulur (`S22`) ve babası Numan'a sarayda oda teklif eder (`S23`). Taht salonunda Nasır'ın kefaletiyle tüccar kılığındaki Tapınak temsilcisine (`Titus (Tüccar)`) Halep'in tüm ticaret damarları teslim edilir (`S24`). Emir'in değişimini yakalayan İzadora, Nasır'la şahitleri susturma düğmesine basar (`S25–S27`).
4. **Perde 4 — Dergâh Baskını, İbn-i Arabi'nin Dersi ve Saray Haberi (`S28–S35`):** Nasır sabah ezanıyla İbn-i Arabi'nin dergâhını basar (`S28–S29`); İbn-i Arabi `"Aşık isen can baş üzere gel beri, münkir isen bak kapıdan dön geri"` sözüyle onu susturur ve Nasır eli boş döner (`S30–S31`). Doğan, Halime'nin saraya götürüldüğü haberini getirir (`S32–S33`). Ertuğrul gizlice buluştuğu Numan'ı sarayın bir *"yılan yuvası"* olduğuna dair uyarır (`S34–S35`).
5. **Perde 5 — Afşin Bey'in Zindana Sızması, Atabey'in Planı ve Sınırdan Elçi (`S36–S44`):** Rahip kılığında Tapınak kalesine sızan Afşin Bey, zincirli Turgut'a ulaşıp kurtuluş sözü verir (`S36–S38`). Atabey Şahabettin ile Ertuğrul mahkemedeki yalancı şahitleri konuşturma planı kurarken (`S39–S40`), Titus ile Nasır şahitleri ortadan kaldırıp karşı kapanı hazırlar (`S41`). Süleyman Şah, Deli Demir ile Gökçe'yi gizlice Halep'e yollar (`S42–S43`); sarayda ateşler içinde sayıklayan Halime'nin başında Leyla bekler (`S44`).
6. **Perde 6 — Susturulan Şahitler ve Gece Yarısı Saraya Sızma (`S45–S52`):** Susturulan şahitlere geç kalan Ertuğrul (`S45–S46`), Bamsı ve Doğan'la saraya bizzat sızma kararı alır (`S47`). Dışarıda nöbet tutan Bamsı ve Doğan dertleşirken (`S48–S49`), Ertuğrul gece gölgesi gibi saraya girer (`S50`); İzadora kumpasın son halkasını taşır (`S51`) ve Ertuğrul karanlık koridorda çeliğin sesini duyar (`S52`).
7. **Perde 7 — Kurt Tuzağı, Çelik Çarpışması ve Sarayda Hapis — Büyük Final (`S53–S61`):** Titus pusuyu açar (`"Kurduğumuz tuzağa kuş gibi uçtun"`, `S53`); Ertuğrul ikonik cevabını verir (`"Kuş avlayacağım derken kurda yem oldunuz!"`, `S54`). Ertuğrul koridorda Titus ve pusucuları (`S55–S56`), Bamsı arka geçitte devriyeleri (`S57`) kıvılcımlı çelik çarpışmasıyla yarar. Üst salona çıkan Ertuğrul muhafızların mızrak çemberine alınır (`S58`); Nasır onu tutuklar (`S59`) ve Ertuğrul'un soğukkanlı final cevabı (`"Sen ne dersin Nasır?"`, `S60–S61`) ile bölüm biter.

---

## 2. Perde Yapısı (7 Perde — 62 Sahne: 48 Base + 14 Extend | 544s ham / ~09:10 final | 31 Diyalog | 29 Dış Ses | 7 LocF0)

| Perde | Mekan | Sahneler | `Extend` (`22f`) | `LocF0` | Ham Süre |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Tapınak Kapanı, Zindan Direnişi ve Yiğit** | Tapınak Zindanı (Açık/Kapalı), Halep Hanı | `S00–S08` (9) | `S01->S02`, `S04->S05` | `S03` | `76s` |
| **2. Sınırda Bekleyiş, Hayber Ruhu ve Göç** | Kervan Geçidi, Dağ Kampı, Karlı Orman | `S09–S18` (10) | `S10->S11`, `S15->S16` | `S09, S14` | `89s` |
| **3. Altın Kafes ve Akdeniz Ticaret Kumpası** | Halep Sarayı Odası, Taht Salonu | `S19–S27` (9) | `S20->S21`, `S26->S27` | `S19` | `78s` |
| **4. Dergâh Baskını ve Saray Haberi** | İbn-i Arabi Dergâhı, Halep Hanı, Avlu | `S28–S35` (8) | `S29->S30`, `S34->S35` | `S28` | `73s` |
| **5. Afşin Bey'in Sızması ve Büyük Plan** | Tapınak Zindanı, Han, Dağ Kampı, Saray Odası | `S36–S44` (9) | `S37->S38`, `S39->S40` | `S36` | `79s` |
| **6. Susturulan Şahitler ve Gece Sızması** | Halep Saray Zindanı, Han, Saray Odası (Gece) | `S45–S52` (8) | `S48->S49` | `S45` | `67s` |
| **7. Kurt Tuzağı ve Sarayda Hapis (Final)** | Halep Saray Zindanı, Han, Taht Salonu (Gece) | `S53–S61` (9) | `S53->S54`, `S55->S56`, `S59->S60` | — | `82s` |

---

## 3. Referans & Asset Durumu (`0` Yeni Flow Görseli Gerekiyor)

- Tüm `24` karakter (yeni eklenen sahneler dahil: `Titus (Tüccar)`, `Selcan Hatun (Hamile)`, `Gökçe Hatun`, `Afşin Bey`, `Leyla Hatun`, `İzadora`) ve `12` mekan (`loc_halep_saray_odasi_night.png` dahil) [refs_manifest.json](file:///Users/hakantatli/Video/bolum8/refs/refs_manifest.json) altında %100 hazırdır.
- `31` sahne-özel saf Türkçe `fully_copy` WAV dosyası [generate_dialogue_audio.mjs](file:///Users/hakantatli/Video/bolum8/generate_dialogue_audio.mjs) ile, `29` belgesel `Orus` anlatım satırı [generate_bolum8_narrator_blocks.mjs](file:///Users/hakantatli/Video/bolum8/generate_bolum8_narrator_blocks.mjs) ile 4 blokta (`7+7+8+7`) üretilmeye hazırdır.
