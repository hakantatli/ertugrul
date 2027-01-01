# The Founding Cut — Diriliş: Ertuğrul (9. Bölüm) Analiz ve Üretim Planı

- **Kaynak Video:** [Diriliş Ertuğrul 9. Bölüm (YouTube — `vVrzxFPMi3g`)](https://www.youtube.com/watch?v=vVrzxFPMi3g) (135 dk resmi Türkçe altyazı transkripti: `1,482` satır — [transcript_vVrzxFPMi3g.txt](file:///Users/hakantatli/Video/bolum9/transcript_vVrzxFPMi3g.txt))
- **Hedef Süre (`Kurallar.md`):** **`8`–`10` dakika** bandı — **`63` sahne (`46 Base + 17 Extend [22f]`)**, **`554s` (`09:14`) ham** / `17 × 22f` (`15.6s`) `MiniMaxH3MotionContextTrim` kırpımı sonrası **`~538s` (`~08:58` – `09:10`) final süre**.
- **Model ve LoRA Stack (Bölüm 9+ Yeni Standart):**
  - UNet: `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors`
  - Turbo: `minimax_h3_ref2v_turbo_fusion_8step_v1.0_pruned_comfyui.safetensors` (`8 step`, `euler` / `simple`, `MiniMaxH3SigmaShift(shift_video=12.0, shift_audio=3.0)`)
  - Stil & Gerçekçilik: **`Cinematic.safetensors@0.40`** + **`h3-realism-people-t2v-i2v-r2v.safetensors@0.45`**
  - Çatışma LoRA'sı (yalnızca `S05, S37, S38, S40`): **`Bunny_weapon_combatV1.safetensors@0.30`**
  - Çözünürlük ve Upscale: Lokal RTX 4070'te **`1024x576` native (`--no-realesrgan`)** + final montajda FFmpeg `scale=1280:720:flags=lanczos+accurate_rnd,cas=strength=0.22:planes=1,setsar=1`.
- **Extend Mimarisi (`NikoDemon80/ComfyUI-H3-Motion-Context` — Ham Latent Zincirleme):**
  - H.264 / INT8 VAE piksel round-trip (`LoadVideo -> GetVideoComponents -> MiniMaxH3AddGuide`) tamamen kaldırıldı.
  - Aynı kamera açısından devam eden **`17` Extend sahnesi** (`S02->S03`, `S08->S09`, `S15->S16`, `S18->S19`, `S22->S23`, `S25->S26`, `S28->S29`, `S31->S32`, `S34->S35`, `S41->S42->S43` [3'lü zincir], `S44->S45`, `S47->S48`, `S49->S50`, `S52->S53`, `S57->S58`, `S60->S61`) ham latent üzerinden zincirlenir:
    - **Base klip:** `MiniMaxH3MotionContext(context_length="22", audio_context_length=18, geiru_drop=False, sound_release=12)` → Sampler → `MiniMaxH3MotionContextSaveLatent(filename_prefix="bolum9_ctx/<chain_id>", clip_index=1)` → `VAEDecode` / `VAEDecodeAudio`.
    - **Extend klip:** `MiniMaxH3MotionContextLoadLatent(latent_path="bolum9_ctx/<chain_id>", clip_index=k-1)` → `MiniMaxH3MotionContext(context_latent=loaded, context_length="22", audio_context_length=18, geiru_drop=False, sound_release=12)` → Sampler → `MiniMaxH3MotionContextSaveLatent(..., clip_index=k)` → `VAEDecode` / `VAEDecodeAudio` → `MiniMaxH3MotionContextTrim(trim_frames=22, fps=24.0, match_tail=True)`.
  - LoRA eşleşmesi: Her Base + Extend zincirinde birebir aynı LoRA ağırlıkları (`Cinematic@0.40 + Realism@0.45`) kullanılır; renk sıçraması önlenir.
  - `audio_context_length=18` (`22` karelik görsel bağlamın altında tutularak önceki repliğin tekrarlanması engellenir; ayrıca her diyalog Base klibinin sonunda `>= 1.0s` sessiz pay bırakılır).
- **Boş Mekan Çapası (`LocF0` — `9` sahne):** `S01, S07, S10, S17, S21, S36, S46, S51, S55` (`ImageScale -> MiniMaxH3AddGuide(frame_idx=0)`).
- **Diyalog Ses Standardı (`fully_copy` — `35` sahne):** Saf Türkçe metin (`;`, virgülle birleşik bağımsız cümle ve `"lakin"` yok; `gemini-3.8-flash-tts`, `429` durumunda `gemini-3.8-flash-lite-tts`), `140 ms` patlama kesici + `25 ms` cosine fade + `32000 Hz stereo pcm_s16le` `-1.5 dBTP` + `0.6s` baş / `1.0s` son sessizlik. MiniMax bağlamı: `audio reuse` + `<Audio 1>: fully_copy`.
- **Dış Ses Standardı (`Orus` Belgesel Tonu — `26` sahne):** `DOC_CUE_PREFIX` + `gemini-3.8-flash-tts` (`Orus`), `4` blok halinde (`7+6+6+7`) [seslendirme-bolum9-TR.txt](file:///Users/hakantatli/Video/bolum9/seslendirme-bolum9-TR.txt).
- **Prompt Standardı (`minimax-h3-prompting`):** Tüm `63` sahne resmi 6 bölümlü `Ref2VA` şemasıyla (`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music: N/A`) ve YouTube-güvenli PG-13 kurallarıyla üretilir.
- **Saf Aksiyon (diyalogsuz, dış sessiz):** `S05, S37` (`2` sahne).

---

## 1. Gerçek 9. Bölüm (`vVrzxFPMi3g`) Olay Örgüsü ve Bölüm 8 Köprüsü

1. **Perde 1 — Sarayda Sürpriz Kaçırma, Halı Planı ve Kara Haber (`S00–S09`, `00:12–00:21`):** Bölüm 8 finalindeki demir mızrak çemberinden (`S00`) geriye dönülerek Ertuğrul'un aslında Nasır'ı meşgul etmek için bilerek yakalandığı ortaya çıkar (`S02–S03`). Bamsı ve Doğan saraydaki yalancı şahit hizmetçi **Esma**'yı halı içinde kaçırır (`S04–S06`). Deli Demir, **Aykız** ve Gökçe'yi İbn-i Arabi'nin dergâhına getirip Turgut ve Yiğit'in esaret haberini verir (`S07–S09`).
2. **Perde 2 — Tapınak Kalesi'nde Turgut'un Direnişi ve İzadora (`S10–S16`, `00:22–00:26`):** Rahip kılığında kaleye sızan Afşin Bey, Turgut'a kurtuluş sözü verir (`S10–S11`). Turgut, Üstad Petruccio'nun baskısına ve Yiğit'i kazanma oyununa direnir (`S12–S13`). İzadora, Turgut'u babasının katilleriyle suçlar; Turgut `"Katili kendi dinine saygısızlarda ara"` sözüyle onu sarsar (`S14–S16`).
3. **Perde 3 — Dağ Geçidinde Kara Haber ve Zindanda Tarihi Pazarlık (`S17–S26`, `00:27–00:38`):** Hayme Ana ve Süleyman Şah beklerken Deli Demir Ertuğrul'un hapis haberini getirir (`S17–S20`). Zindanda Nasır, Şahabettin'i teslim etmesi karşılığında yurt teklif eder; Ertuğrul tarihi cevabını verir: `"İhanetle kazanılan toprak Kayılara yurt olmaz. Ancak cehennem olur."` (`S21–S23`). Sarayda Emir El-Aziz, Halime'ye Ertuğrul'un yakalandığını söyler; Halime sarsılır (`S24–S26`).
4. **Perde 4 — Esma Yüzleşmesi, Kumpas ve İbrahim Kıssası (`S27–S35`, `00:40–00:54`):** Gizli handa Atabey Şahabettin, Esma'yı sorgular (`S27–S29`). Tüccar kılığındaki Titus (`Ebu Hişam`) ile Nasır Halep madenlerini ve tarlalarını ele geçirme planını konuşur (`S30`). Dergâhta İbn-i Arabi, Hz. İbrahim kıssasıyla Aykız ve Gökçe'yi teselli eder (`S31–S32`). Esma'nın kaçırılması El-Aziz'i çileden çıkarır (`S33`); zindanda Ertuğrul, Titus'la yüzleşir (`S34–S35`).
5. **Perde 5 — Ay Kutluk'un Fedakârlığı, Kaçış ve Nasır'ı Kıstırma (`S36–S45`, `01:06–01:28`):** Nasır'ın adamları hanı basar; Bamsı ve Doğan Atabey'i kurtarırken sadık yiğitler geçidi tutar (`S36–S38`). İçerideki bir dost Ertuğrul'un hücresini açar; Ertuğrul koridordaki muhafızları yarıp Nasır'ın odasını basar (`S39–S41`). Nasır, Halime-Yiğit-Turgut'un hayatıyla tehdit ederek kurtulur; Ertuğrul onu teşhir etme yemini eder (`S42–S43`, **3'lü `MotionContext` zinciri**). Alarmlar çalarken Leyla Hatun, Ertuğrul'u gizli odasına saklar (`S44–S45`).
6. **Perde 6 — Turgut'un Vasiyeti, Oba Gerilimi ve Süleyman Şah'ın Tarihi Resti (`S46–S54`, `01:29–02:05`):** Nasır kaçışı El-Aziz'den gizler (`S46`). Zindanda Turgut, Aykız için Afşin Bey'e vasiyet bırakır (`S47–S48`). Göç yolunda Selcan öfkesini Gündoğdu'ya kusar (`S49–S50`). Ertesi gün Süleyman Şah, Halep Taht Salonu'nda El-Aziz'e tarihi meydan okumasını yapar (`"Oğlum bırakılmazsa burada bir şehir yıkılır. Halep'e yazık olur!"`, `S51–S53`). El-Aziz, Numan'ın Selçuklu şehzadesi olduğunu bildiğini açığa çıkarıp ittifak ister (`S54`).
7. **Perde 7 — Yeni Yurt, Buluşma ve Koçbaşıyla Kırılan Kapı — Final (`S55–S62`, `02:01–02:13`):** Kayılar yeni yurduna yerleşir, Atabey Şahabettin obaya ulaşır (`S55`). Dergâhta Deli Demir Aykız'a umut verir (`S56`). Leyla'nın gizli odasında Ertuğrul ile Halime buluşur (`S57–S58`). Dadı'nın ihbarıyla El-Aziz odaya yürür (`S59`). Ertuğrul ile El-Aziz sertçe yüzleşir (`S60–S61`). Final karesinde Nasır ve askerleri koçbaşıyla kapıyı kırarken bölüm dorukta biter (`S62`).

---

## 2. Perde Dağılımı (7 Perde — `63` Sahne: `46` Base + `17` Extend | `554s` ham / `~538s` final)

| Perde | Sahneler | `Extend` (`MotionContext 22f`) | `LocF0` | `Bunny@0.30` | Ham Süre |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Saray Baskını ve Kara Haber** | `S00–S09` (10) | `S02->S03`, `S08->S09` | `S01, S07` | `S05` | `79s` |
| **2. Tapınak Kalesi ve İzadora** | `S10–S16` (7) | `S15->S16` | `S10` | — | `63s` |
| **3. Kara Haber ve Zindan Pazarlığı** | `S17–S26` (10) | `S18->S19`, `S22->S23`, `S25->S26` | `S17, S21` | — | `89s` |
| **4. Yüzleşme ve İbrahim Kıssası** | `S27–S35` (9) | `S28->S29`, `S31->S32`, `S34->S35` | — | — | `81s` |
| **5. Kaçış ve Nasır'ı Kıstırma** | `S36–S45` (10) | `S41->S42->S43`, `S44->S45` | `S36` | `S37, S38, S40` | `89s` |
| **6. Vasiyet ve Süleyman Şah Resti** | `S46–S54` (9) | `S47->S48`, `S49->S50`, `S52->S53` | `S46, S51` | — | `81s` |
| **7. Yeni Yurt ve Koçbaşı Finali** | `S55–S62` (8) | `S57->S58`, `S60->S61` | `S55` | — | `72s` |

---

## 3. Referans & Eksik Asset Durumu

### Mevcut (`bolum8/refs/` üzerinden birebir hazır)
- **Mekanlar (`0` yeni Flow mekanı gerekiyor):** `halep_taht_salonu`, `halep_avlusu`, `halep_hani_ici`, `halep_saray_odasi`, `halep_saray_odasi_night`, `halep_saray_zindani`, `ibni_arabi_dergahi`, `tapinak_zindani`, `tapinak_zindani_kapali`, `dag_gecidi_kampi`, `snowy_forest`, `kayi_obasi`.
- **Karakterler (`23` mevcut):** `ertugrul`, `suleyman_sah`, `hayme_ana`, `gundogdu_bey`, `selcan_hatun_pregnant`, `gokce_hatun`, `turgut_alp`, `bamsi_beyrek`, `dogan_alp`, `deli_demir`, `ibni_arabi`, `halime_hatun`, `sehzade_yigit`, `sehzade_numan`, `titus`, `titus_tuccar`, `ustad_petruccio`, `emir_el_aziz`, `atabey_sahabettin`, `nasir`, `leyla_hatun`, `izadora`, `afsin_bey`.

### Eksik (`2` yeni Flow karakter referansı gerekli)
1. **`Aykız`** (`aykiz_portrait.png`, `aykiz_body.png`) — `S08, S09, S31, S32, S56`. Önerilen ses: `Laomedeia` (veya `Leda` — genç, duygusal, diri Türkmen kızı; diğer kadın seslerle çakışmaması için: Halime, Hayme, Selcan=`Kore`, Leyla=`Erinome`, İzadora=`Despina`, Gökçe mevcut).
2. **`Esma` (Eftelya)** (`esma_portrait.png`, `esma_body.png`) — `S04, S27, S28, S29`. Önerilen ses: `Callirrhoe` (saray hizmetçisi / gizli casus; `Aoede` Halime'de olduğu için çakışmaz).

*(Ümmül Hayr dadı, Ay Kutluk ve Thomas için ek Flow referansı açılmadı: dadının ihbarı `S59`'da dış sesle, Ay Kutluk'un fedakârlığı `S38`'de referanssız arka plan savaşçısı + dış sesle aktarılıyor.)*
