# The Founding Cut — Diriliş: Ertuğrul (5. Bölüm) Analiz ve Üretim Planı

- **Kaynak Video:** [Diriliş Ertuğrul 5. Bölüm (YouTube — `Pt3wZN6fusQ`)](https://www.youtube.com/watch?v=Pt3wZN6fusQ) (`01:56:54` / `7014` sn; `00:00:00–00:12:55` Bölüm 4 özeti ve jenerik, `00:12:57–01:55:39` yeni olay örgüsü)
- **Hedef Format:** `16:9` Yatay Widescreen (`1280x720 @ 24fps`, ComfyUI MiniMax H3 REF2VA, `Turbo-Fusion 8-step` + `SigmaShift 12.0/3.0`) + Alt B2 duygulu Türkçe karakter diyaloğu + `Orus` belgesel dış ses + AudioCraft BGM
- **Planlanan Yapı:** `40–42` Sahne (`~8.0–8.5` dakika); sahne başı öncelikle `1–2` referanslı karakter (maks. `3`, kimlik karışmasını önlemek için), her sahnede tek konuşmacı (`S1` + `<Audio 1>`), `build_nat_edge_filters` ve Seçenek C sessiz-kısım uzatma mimarisi baştan dahil

---

## 1. Kaynak ve Devamlılık Özeti

- **Bölüm 4'ten Devamlılık Köprüsü:** Bölüm 4'ün [41.mp4](file:///Users/hakantatli/Video/bolum4/Sahne/41.mp4) kapanışında Kurdoğlu ve silahlı adamlarının karanlıkta şehzadelerin çadırına yürüdüğü anın birebir devamıyla (`00:12:57`) açılır.
- **Ana Dramatik Çatışma:** Kurdoğlu'nun çadır baskınında Gündoğdu'nun ters köşesiyle bozguna uğraması; Ertuğrul'un Halep yolunda kardeş kanı dökmeden aştığı 5 Kayı Alpinin Titus tarafından katledilip Kurdoğlu tarafından toyda Ertuğrul'a iftira olarak atılması; obada hayvan vebası patlak verirken Selcan ile Kurdoğlu'nun hasta Süleyman Şah'ı öldürmek için kurduğu gece suikastı (ve Selcan'ın ikili oyunu); Halep'te Üstad Petruccio–İbn-i Arabi karşılaşması, Atabey Şahabettin'e kurulan kumpas, Tapınak zindanında Elenora'nın öldürülmesi; finalde Ertuğrul'un Halime'ye aşk itirafı ve Titus'un pususu.
- **Bölüm 6'ya Kapanış (Cliffhanger):** Gece kampında Ertuğrul yüreğini açıp Halime'ye kalmasını ister; Halime babası ve kardeşi uğruna acıyla arkasını döndüğü saniyede (`01:54:57`) Titus'un pususundan atılan ok Halime'yi vurur; Ertuğrul'un feryatlarıyla bölüm biter.

---

## 2. Yedi Perdelik Dramatik Akış ve Zaman Damgası Eşlemesi

| Perde | Orijinal Zaman (`Pt3wZN6fusQ`) | Tahmini Sahne | Ana Olay Örgüsü |
| :--- | :--- | :--- | :--- |
| **1. Çadırda Ters Köşe ve Gizli Çıkış** | `00:12:57 – 00:19:15` | `~6` sahne | Kurdoğlu çadırı basar ama şehzadeler yerine Gündoğdu ile karşılaşır. Gündoğdu beratı ve şehzadeleri gizlice Ertuğrul'a emanet etmiştir. Gündoğdu Selcan'ı sırrı sızdırmakla sıkıştırır; Selcan hamilelik kozunu sürer. Kurdoğlu Alpargu'yu ve adamlarını Ertuğrul'un peşine salar. |
| **2. Halep Çarşısında Yüzleşme ve Ormanda Çifte Pusu** | `00:19:45 – 00:37:20` | `~6` sahne | Halep kitapçısında Üstad Petruccio aradığı *Mevâkî'un Nucûm* kitabının yazarının karşısındaki İbn-i Arabi olduğunu öğrenir. Ormanda Kurdoğlu'nun 5 alpi Ertuğrul'un yolunu keser; Ertuğrul kardeş kanı dökmeden onları bağlayıp geçer. Arkadan gelen Titus 5 alpi sorgulayıp katleder, rotanın Halep olduğunu öğrenir ve şövalyeleri çağırır. |
| **3. Baybora'nın Cesedi, Toyda Büyük Kapışma ve Haçlı Oku** | `00:38:02 – 00:53:00` | `~7` sahne | Deli Demir, Dündar ve Yiğit'in Baybora'nın cesedini bulduğunu Gündoğdu'ya bildirir. Toyda Gündoğdu Kurdoğlu'nu nifak ve cinayetle suçlar; Kurdoğlu ise "Ertuğrul 5 alpimizi öldürdü" iftirasıyla beyleri ayağa kaldırıp toyu terk eder. Çadırına dönen Kurdoğlu cesetten çıkan Haçlı okunu görüp katilin Titus olduğunu anlar ama yalanını sürdürür. Hayme Ana, Gündoğdu ve Deli Demir hasta Süleyman Şah'ı ertesi sabah Halep'e götürme kararı alır. |
| **4. Oğuz Kağan Vasiyeti, Halep Kumpası ve Kudüs Minberi** | `00:53:37 – 01:15:55` | `~7` sahne | Halep yolunda Alpler (Turgut, Bamsı, Doğan) ve Yiğit arasında kardeşlik/sevda sohbetleri; Şehzade Numan, Ertuğrul'a Oğuz Kağan'dan Sultan Alparslan'a "yeni bir kahraman" vasiyetini anlatır. Halep Sarayı'nda suikastçı kumpasla Emir El-Aziz'in dayısı Atabey Şahabettin'i suçlar. Petruccio Nasır'a "Selahaddin Eyyubi'yi unutma, Kayılara göz yumarsak yarın göz açtırmazlar" der. İbn-i Arabi, Kudüs'e konan Sedefli Minber kıssasıyla umut aşılar. |
| **5. Obada Veba Alarmı, İhanet Pazarlığı ve Zindan Şantajı** | `01:17:00 – 01:30:30` | `~5` sahne | Akçakoca obadaki hayvanlarda veba salgını çıktığını Gündoğdu'ya bildirir ve gizli itlaf başlar. Gökçe, Ertuğrul'a olan karşılıksız sevdasının acısını yaşar. Selcan ile Kurdoğlu gizlice anlaşır: Selcan gece Hayme Ana ve Gündoğdu'yu çadırdan uzaklaştıracak, Kurdoğlu Süleyman Şah'ı öldürecektir. Tapınak Kalesi'nde Vatikan'dan gelen Kardinal Thomas, İbn-i Arabi'nin sandığındaki kutsal emanetleri ister; Petruccio zindandaki Müslüman kardeşi Claudius'u (Ömer) kızı Elenora ile tehdit/şantaj eder. |
| **6. Otağda Gece Suikastı, Kırılmayan Oklar ve Zindanda Katliam** | `01:31:36 – 01:49:15` | `~6` sahne | Selcan sahte sancı çığlıklarıyla Hayme Ana ve Gündoğdu'yu kendi çadırına çeker. Kurdoğlu otağın bezini kesip hasta Süleyman Şah'a hançer kaldırır; gençliklerindeki "kırılmayan oklar" yemini aklına düşer. Selcan'ın ikili oyunuyla Gündoğdu otağa yetişir, Kurdoğlu saniyelerle kaçar ama kesik çadır ve sönük kandiller fark edilir; bu arada Selcan'ın gerçekten gebe olduğu müjdelenir. Aynı gece obada vebalı sürü yakılır. Tapınak zindanında babasına kavuşan Elenora, gölgelerden gelen kılıçla babasının kollarında katledilir. |
| **7. Aşk İtirafı ve Kanlı Pusu (Final)** | `01:50:43 – 01:55:39` | `~4` sahne | Gece kampında ateş başında Ertuğrul, Halime'ye kalbini açar ("Gönlümün sultanı, çocuklarımın anası, ömrümün candaşı ol"). Halime babası ve kardeşi uğruna acıyla reddedip uzaklaşırken, Titus'un pususundan atılan ok Halime'yi vurur; Ertuğrul'un feryatlarıyla bölüm kapanır. |

---

## 3. Anlatıcı ve Karakter Ses Bütünlüğü Planı (Alt B2 — Bölüm 4 Final Kilitleri)

### 3.1 Dış Ses Anlatıcı
- **Model ve Ses:** Değişmez kural — Gemini TTS `Orus` (`gemini-3.8-flash-tts`, Bölüm 3 ve Bölüm 4 `DOC_CUE_PREFIX` belgesel tonu).
- **Mikser Korumaları:** MiniMax H3 sahne başı/sonu yapay nefes ve patlamalarını temizlemek için `build_nat_edge_filters` ve konuşma pencerelerini çakıştırmadan `1.00x` dudak senkronunu koruyan Seçenek C sessiz-kısım uzatma mimarisi baştan uygulanır.

### 3.2 Bölüm 4 Finalinden Birebir Taşınan Alt B2 Sesler (14 Aktif Konuşmacı)
| Konuşmacı | Gemini TTS Ses | Not |
| :--- | :--- | :--- |
| `Ertuğrul` | `Schedar` | Bölüm 4 final kilidi |
| `Süleyman Şah` | `Charon` | Bölüm 4 final kilidi |
| `Hayme Ana` | `Gacrux` | Bölüm 4 final kilidi |
| `Gündoğdu` | `Iapetus` | Bölüm 4 sonu güncellemesi korunur |
| `Kurdoğlu` | `Umbriel` | Bölüm 4 sonu güncellemesi korunur |
| `Halime` | `Aoede` | Bölüm 4 final kilidi |
| `Selcan` | `Kore` | Bölüm 4 final kilidi |
| `Turgut Alp` | `Fenrir` | Bölüm 4 final kilidi |
| `Deli Demir` | `Umbriel` | Bölüm 4 final kilidi |
| `Şehzade Numan` | `Enceladus` | Bölüm 4 final kilidi |
| `Titus` | `Rasalgethi` | Bölüm 4 final kilidi |
| `Üstad Petruccio` | `Sadaltager` | Bölüm 4 final kilidi |
| `İbn-i Arabi` | `Zubenelgenubi` | Bölüm 4 final kilidi |
| `Emir El-Aziz` | `Achird` | Bölüm 4 final kilidi |

### 3.3 Mevcut Görseli Olup Bölüm 5'te İlk Kez Konuşabilecek Karakterler (5 Karakter)
Her biri için kişiliklerine uygun ayrı, saf Türkçe çok satırlı duygusal Alt B2 WAV referansı üretilecektir:
- `Bamsı Beyrek`: `Alnilam`
- `Doğan Alp`: `Puck`
- `Gökçe Hatun`: `Leda`
- `Şehzade Yiğit Alp`: `Zephyr`
- `Nasır`: `Algenib`

### 3.4 Yeni Karakterler Eklenirse
Seçenek B tercih edilirse `Atabey Şahabettin`, `Akçakoca`, `Elenora` ve `Claudius (Ömer)` için de çakışmayan ayrı Gemini TTS sesleri kilitlenecektir.

---

## 4. Görsel Referans Envanteri ve Yeni Karakter/Mekân Seçenekleri

- **Hazır Varlıklar ([refs_manifest.json](file:///Users/hakantatli/Video/bolum4/refs/refs_manifest.json)):**
  - `19` aktif karakter (`Ertuğrul`, `Süleyman Şah`, `Hayme Ana`, `Gündoğdu`, `Kurdoğlu`, `Selcan`, `Gökçe`, `Turgut`, `Bamsı`, `Doğan`, `İbn-i Arabi`, `Halime`, `Şehzade Numan`, `Şehzade Yiğit Alp`, `Titus`, `Üstad Petruccio`, `Deli Demir`, `Emir El-Aziz`, `Nasır`) portre + gövde PNG'leri doğrudan hazırdır.
  - `7` mekân (`Kayı Obası`, `Toy Çadırı`, `Dağ Geçidi Kampı`, `Karlı Orman`, `Halep Sokakları ve Saray Avlusu`, `Halep Sarayı Taht Salonu`, `Kara Toygar Karargâhı`) doğrudan hazırdır (`Kara Toygar Karargâhı` karanlık taş zindan/kale içi için yeniden kullanılabilir).

- **Bölüm 5'te Yeni Görünen Önemli Karakterler (Referansı Henüz Yok):**
  1. `Atabey Şahabettin Tuğrul` (Emir El-Aziz'in dayısı — Halep saray kumpası ve İbn-i Arabi sahnesi; ileri bölümlerde de kritik).
  2. `Akçakoca` (Obanın aksakallı şifacısı — hayvan vebasını teşhis ediyor; ileri bölümlerde de var).
  3. `Elenora` ve `Claudius (Ömer)` (Üstad Petruccio'nun zindandaki Müslüman kardeşi ve kızı — sandık şantajı ve zindan katliamı; Claudius sonraki bölümlerde kilit).
  4. **Kısa/Yan Roller (Ref Gerektirmez):** `Alpargu`, `Aykız`, `Kardinal Thomas`, `Dündar`, `Rahman`, `Ebe Hatun` (figüran, dış ses veya mevcut karakterle çözülebilir).

### Üretim Stratejisi (Seçenek B Uygulandı — Yeni Karakterler ve Mekânlar Hazır)
- **Yeni Eklenenler:** `Akçakoca`, `Atabey Şahabettin`, `Claudius`, `Elenora` (`27` karaktere çıktı) ve `Tapınak Kalesi Zindanı (Mekan)`, `Halep İbn-i Arabi Dergâhı (Mekan)` (`9` mekâna çıktı) [prepare_bolum5_refs.py](file:///Users/hakantatli/Video/bolum5/prepare_bolum5_refs.py) ile nötralize edilip doğrulandı.
- **Hazırlanan Üretim Dosyaları:**
  - Senaryo (42 Sahne / `07:56`): [ertugrul-bolum5-comfy-16x9-8.5dk.md](file:///Users/hakantatli/Video/bolum5/ertugrul-bolum5-comfy-16x9-8.5dk.md)
  - Render Scripti & Windows Başlatıcı: [render_scenes.py](file:///Users/hakantatli/Video/bolum5/render_scenes.py) ve [run_bolum5_windows.bat](file:///Users/hakantatli/Video/bolum5/run_bolum5_windows.bat)
  - Windows Paketi: [bolum5_win_pack.zip](file:///Users/hakantatli/Video/bolum5_win_pack.zip)
  - Dış Ses Metinleri: [seslendirme-bolum5-TR.txt](file:///Users/hakantatli/Video/bolum5/seslendirme-bolum5-TR.txt) ve [seslendirme-bolum5-EN.txt](file:///Users/hakantatli/Video/bolum5/seslendirme-bolum5-EN.txt)
