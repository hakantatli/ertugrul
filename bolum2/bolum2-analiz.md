# The Founding Cut — Diriliş: Ertuğrul (2. Bölüm) Analiz ve Özgür Kurgu Planı

- **Kaynak Video:** [Diriliş Ertuğrul 2. Bölüm (YouTube — `aHj-PkwU4ps`)](https://www.youtube.com/watch?v=aHj-PkwU4ps)
- **Model Stack (Varsayılan):** `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors` + `Turbo-Fusion 8-step` + `MiniMaxH3SigmaShift(12.0, 3.0)` + `Cinematic.safetensors@0.70`, **Bunny LoRA kapalı** (daha ağır ve gerçekçi sinematik çatışma ritmi).
- **Extend Kuralı (22 Kare):** Aynı kamera açısından devam eden `7` Extend sahnesinde (`S01->S02`, `S08->S09`, `S16->S17`, `S21->S22`, `S29->S30`, `S36->S37`, `S40->S41`) önceki klibin **son `22` karesi (`~0.92s`, `17k+5`) ve sesi** `LoadVideo -> GetVideoComponents -> MiniMaxH3AddGuide(frame_idx=0, image, audio)` ile bağlanır; final kurguda baştaki `22` kare kırpılır.
- **Prompt Standardı:** `minimax-h3-prompting` resmi 6 bölümlü `Ref2VA` şeması (`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music: N/A`) ve doğal `Motion Type + Amplitude + Speed` kamera hareketleri.
- **YouTube-Güvenli PG-13 Standardı:**
  - Kıvılcım, toz, çelik sesi ve savrulma odaklı temiz çatışma (kan patlaması yok).
  - Kalıcı dost ateşi engeli: her yakın dövüş klibinde en fazla `1` referanslı kahraman (`S1`) + referanssız düşmanlar.
  - Açık/yatak yakınlaşması yok; `S03` (Ertuğrul–Halime) saygılı mesafede veda bakışı.
  - Türk el öpme kuralı (`S04`, Ertuğrul & Süleyman Şah): avuç içi aşağı elin üstü öpülür, doğrulmadan tek akıcı harekette alna konur.
  - Müziksiz (`dry`) ilk teslim (`non_diegetic_music: N/A`).
- **Mevcut Asset Yeniden Kullanımı:** Tüm karakterler (`bolum8/refs/`), mekanlar (`bolum8/refs/`), `titus_tuccar` ve `32 kHz stereo` karakter sesleri (`bolum8/refs/voices/` — `Gündoğdu = Iapetus`, `Kurdoğlu = Umbriel`, `Afşin Bey = voice_afsin_bey_resolute.wav`, `Kara Toygar = voice_kara_toygar_angry.wav`) %100 yeniden kullanılır. Yeni Flow veya TTS üretimi gerekmez.

---

## 1. Perde Yapısı (7 Perde — 42 Sahne: 35 Base + 7 Extend | 332s / 05:32 ham | 17 Diyalog | 23 Dış Ses)

| Perde | Mekan | Sahneler | `Extend` (22f) | Süre |
| :--- | :--- | :--- | :--- | :--- |
| **1. Halep Yolunda Emanet ve Veda** | Kayı Obası, Toy Çadırı, Kervan Geçidi | `S00–S05` | `S01->S02` | `48s` |
| **2. Kara Toygar'ın Kumpası ve Obaya Baskın** | Kara Toygar Karargahı, Kayı Obası | `S06–S12` | `S08->S09` | `55s` |
| **3. Kervan Geçidinde Pusu ve Turgut'un Yaralanması** | Dağ Geçidi Kampı | `S13–S19` | `S16->S17` | `55s` |
| **4. İbn-i Arabi'nin Şifası ve Obadaki Gerilim** | Dergah, Kayı Obası, Toy Çadırı | `S20–S26` | `S21->S22` | `54s` |
| **5. Halep Kapıları ve Emir'in Divanı** | Halep Avlusu, Taht Salonu, Han | `S27–S32` | `S29->S30` | `47s` |
| **6. Saray Odasında Mum Tuzağı** | Halep Sarayı Odası, Tapınak Zindanı | `S33–S38` | `S36->S37` | `47s` |
| **7. Şafakta Dönüş Sözü ve Final** | Kayı Obası, Halep Avlusu | `S39–S41` | `S40->S41` | `26s` |
