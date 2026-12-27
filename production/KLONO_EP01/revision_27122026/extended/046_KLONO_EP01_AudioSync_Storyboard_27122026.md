# KLONO EP01 — Audio-driven storyboard / animasi 2D
**Tanggal:** 27 Desember 2026 | **Status:** draft review audio-sync; bukan lip-sync terverifikasi.

**MP3 asli:** arga_klono_vo_sfx_full.mp3 | 516.048980 detik (08:36.049), 44.1 kHz stereo; SHA-256: `3d9b40cf2d52e2502f61d88dd353c80def1c1efb4851cad0dec1b7342088ed70`.

**144 shot**, durasi 3.00–4.00 detik. Cut kontinu sampai akhir MP3. 108/143 cut internal berada di area aktivitas center rendah (heuristik), bukan bukti jeda ujaran.

## Metode dan batasan
1. Ukur durasi MP3 dan decode PCM; perbedaan durasi container vs sampel sekitar 29 ms (padding).
2. Hitung energi band 250–3500 Hz center/side dalam frame 20 ms, threshold center > -43 dB dan center-side > 13 dB, smoothing. Musik/SFX dapat keliru terdeteksi sebagai ujaran.
3. Optimasi cut dengan durasi 3–4 detik, penalti aktivitas center dan jarak dari panjang rata-rata.
4. Petakan referensi naskah lengkap ke aktivitas kumulatif berdasarkan bobot suku kata. Ini estimasi; bukan transcript hasil dengar atau ASR.
5. Map panel 72 visual lama ke 144 slot; variasi kamera adalah arahan produksi, bukan 144 gambar unik.
6. Simpan master audio utuh; tidak ada pemisahan, regenerasi, atau perubahan musik/SFX/VO.

## Production lock
- 16:9 target master animasi, 1920×1080; 25/30 fps sesuai editor, jangan stretch referensi. Matriks asli 1448×1086, 3×4; tiap panel sekitar 480×270 hanya referensi.
- Arga wajah polos, rambut hitam, baju marun; jangan tambahkan fitur mulut/mata. Nara sweater biru dan kantong kain; Ibu hijab krem. Topeng merah-emas sesuai aset asli CHAR-003 Klono Sewandono setelah cue nama pertama, wajib setelah audio diverifikasi.
- Jaga kepingan, arah layar, garis pandang, warna, lokasi dan staging. Jangan tambahkan caption/hard text. Hindari morphing, flicker, ekstra anggota tubuh, perubahan kostum.
- Matriks D: cameo Ibu/Nara pada crowd belum disahkan; koreksi sebelum render frame final. D/E ring sebagai foreshadowing, bukan mask dini.
- Shot berulang: pilih framing baru atau cutaway dari referensi; jangan mengklaim gambar baru sudah tersedia.
- I2V per shot: pakai referensi panel; gunakan visual_reference + camera + motion; durasi sesuai shot, lalu assembly dalam editor. Master MP3 berfungsi sebagai satu track timeline.
- Gate sebelum final: dengarkan audio dan buat timecoded transcript; geser cut bila cue semantik tidak pas; pastikan reveal tepat; cek karakter, frame individual, QC visual, lalu render.

## Shot list (cue VO = estimasi, bukan transkripsi aktual)
### SYNC-001 | 00:00:00.000–00:00:03.160 | 3.16 s
- **Panel:** A01 (EXT-001), baris 1, kolom 1.
- **VO acuan:** Aku bukan orang jahat.
- **Visual:** Low-angle close-up of unmasked Arga seated in a shadowed doorway, shoulders lowered, rain beyond
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** quiet, intimate, hesitant
- **Audio:** aktivitas center 46%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-002 | 00:00:03.160–00:00:06.900 | 3.74 s
- **Panel:** A02 (EXT-002), baris 1, kolom 2.
- **VO acuan:** Setidaknya... dulu aku percaya begitu. Aku
- **Visual:** A profile of Arga, blank face framed by window light, fingers loosen
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** reflective, vulnerable
- **Audio:** aktivitas center 55%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-003 | 00:00:06.900–00:00:10.580 | 3.68 s
- **Panel:** A03 (EXT-003), baris 1, kolom 3.
- **VO acuan:** selalu berpikir, orang baik adalah orang yang berani membela
- **Visual:** Wide rain-washed alley, Arga holds bag over Nara to shield her, cool blue lights
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** gentle, conversational
- **Audio:** aktivitas center 85%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-004 | 00:00:10.580–00:00:14.200 | 3.62 s
- **Panel:** A04 (EXT-004), baris 2, kolom 1.
- **VO acuan:** mereka yang disayanginya. Orang yang tidak tinggal diam ketika
- **Visual:** Arga pauses and looks toward the street, medium back three-quarter
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** growing conviction
- **Audio:** aktivitas center 71%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-005 | 00:00:14.200–00:00:17.820 | 3.62 s
- **Panel:** A04 (EXT-004), baris 2, kolom 1.
- **VO acuan:** melihat ketidakadilan. Dan aku...
- **Visual:** Arga pauses and looks toward the street, medium back three-quarter
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** growing conviction
- **Audio:** aktivitas center 51%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-006 | 00:00:17.820–00:00:21.480 | 3.66 s
- **Panel:** A05 (EXT-005), baris 2, kolom 2.
- **VO acuan:** ingin menjadi orang seperti
- **Visual:** Arga and Nara walk toward warm house lights from alley, silhouettes
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** hopeful, tender
- **Audio:** aktivitas center 34%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-007 | 00:00:21.480–00:00:24.780 | 3.30 s
- **Panel:** A05 (EXT-005), baris 2, kolom 2.
- **VO acuan:** itu. Terutama untuk keluargaku.
- **Visual:** Arga and Nara walk toward warm house lights from alley, silhouettes
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** hopeful, tender
- **Audio:** aktivitas center 49%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-008 | 00:00:24.780–00:00:28.620 | 3.84 s
- **Panel:** A06 (EXT-006), baris 2, kolom 3.
- **VO acuan:** Ibu sering mengingatkanku untuk beristirahat.
- **Visual:** Cozy kitchen, mother in cream hijab gestures for Arga to sit
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** nostalgic, affectionate
- **Audio:** aktivitas center 69%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-009 | 00:00:28.620–00:00:32.200 | 3.58 s
- **Panel:** A07 (EXT-007), baris 3, kolom 1.
- **VO acuan:** Katanya, aku tidak harus selalu
- **Visual:** Close-up of mother's hand resting gently over Arga's wrist on wooden table
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** gentle, concerned
- **Audio:** aktivitas center 45%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-010 | 00:00:32.200–00:00:36.200 | 4.00 s
- **Panel:** A07 (EXT-007), baris 3, kolom 1.
- **VO acuan:** memikirkan semuanya sendiri.
- **Visual:** Close-up of mother's hand resting gently over Arga's wrist on wooden table
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** gentle, concerned
- **Audio:** aktivitas center 36%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-011 | 00:00:36.200–00:00:39.840 | 3.64 s
- **Panel:** A08 (EXT-008), baris 3, kolom 2.
- **VO acuan:** Aku biasanya cuma tersenyum.
- **Visual:** Arga inclines head reassuringly toward mother, no facial features, rice bowl on table
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** warm reassurance
- **Audio:** aktivitas center 43%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-012 | 00:00:39.840–00:00:43.760 | 3.92 s
- **Panel:** A09 (EXT-009), baris 3, kolom 3.
- **VO acuan:** Enggak apa-apa, Bu. Tapi sebenarnya, aku sering
- **Visual:** Arga alone at window, shoulders tense, reflection of rain
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** quietly worried
- **Audio:** aktivitas center 70%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-013 | 00:00:43.760–00:00:47.000 | 3.24 s
- **Panel:** A10 (EXT-010), baris 4, kolom 1.
- **VO acuan:** merasa khawatir. Aku takut suatu hari
- **Visual:** Arga's hand clenches loosely on wooden sill, family softly out of focus behind
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** vulnerable, sincere
- **Audio:** aktivitas center 49%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-014 | 00:00:47.000–00:00:50.220 | 3.22 s
- **Panel:** A10 (EXT-010), baris 4, kolom 1.
- **VO acuan:** nanti, orang-orang yang kusayangi
- **Visual:** Arga's hand clenches loosely on wooden sill, family softly out of focus behind
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** vulnerable, sincere
- **Audio:** aktivitas center 41%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-015 | 00:00:50.220–00:00:53.740 | 3.52 s
- **Panel:** A10 (EXT-010), baris 4, kolom 1.
- **VO acuan:** membutuhkan pertolongan... dan
- **Visual:** Arga's hand clenches loosely on wooden sill, family softly out of focus behind
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** vulnerable, sincere
- **Audio:** aktivitas center 46%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-016 | 00:00:53.740–00:00:57.160 | 3.42 s
- **Panel:** A11 (EXT-011), baris 4, kolom 2.
- **VO acuan:** aku tidak mampu berbuat apa-apa. Aku takut
- **Visual:** Wide shot of Arga small against rainy dark window, empty space
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** slow, emotional
- **Audio:** aktivitas center 73%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-017 | 00:00:57.160–00:01:00.700 | 3.54 s
- **Panel:** A12 (EXT-012), baris 4, kolom 3.
- **VO acuan:** mengecewakan mereka. Terutama
- **Visual:** Nara in blue sweater holds cloth pouch beside Arga, warm quiet room
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** tender, apprehensive
- **Audio:** aktivitas center 54%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-018 | 00:01:00.700–00:01:04.180 | 3.48 s
- **Panel:** B01 (EXT-013), baris 1, kolom 1.
- **VO acuan:** Nara. Nara adalah adikku. Bagiku, menjadi
- **Visual:** Two-shot of older brother Arga and smaller Nara seated in doorway
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** brotherly, warm
- **Audio:** aktivitas center 56%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-019 | 00:01:04.180–00:01:07.500 | 3.32 s
- **Panel:** B02 (EXT-014), baris 1, kolom 2.
- **VO acuan:** seorang kakak bukan sekadar tentang siapa
- **Visual:** Arga helps Nara adjust worn cloth pouch strap, close-up hands
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** thoughtful, gentle
- **Audio:** aktivitas center 58%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-020 | 00:01:07.500–00:01:11.400 | 3.90 s
- **Panel:** B03 (EXT-015), baris 1, kolom 3.
- **VO acuan:** yang lebih tua. Aku ingin
- **Visual:** Arga walks beside Nara under muted storefront awnings, protective posture
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** protective
- **Audio:** aktivitas center 32%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-021 | 00:01:11.400–00:01:15.080 | 3.68 s
- **Panel:** B03 (EXT-015), baris 1, kolom 3.
- **VO acuan:** dia merasa aman. Aku
- **Visual:** Arga walks beside Nara under muted storefront awnings, protective posture
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** protective
- **Audio:** aktivitas center 25%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-022 | 00:01:15.080–00:01:18.760 | 3.68 s
- **Panel:** B03 (EXT-015), baris 1, kolom 3.
- **VO acuan:** ingin dia tahu bahwa ketika
- **Visual:** Arga walks beside Nara under muted storefront awnings, protective posture
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** protective
- **Audio:** aktivitas center 48%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-023 | 00:01:18.760–00:01:22.380 | 3.62 s
- **Panel:** B04 (EXT-016), baris 2, kolom 1.
- **VO acuan:** sesuatu terjadi, dia masih punya seseorang yang bisa
- **Visual:** Nara holds Arga's sleeve as they cross a rainy alley, wide side view
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** sincere
- **Audio:** aktivitas center 56%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-024 | 00:01:22.380–00:01:25.940 | 3.56 s
- **Panel:** B05 (EXT-017), baris 2, kolom 2.
- **VO acuan:** diandalkan. Aku ingin menjadi orang
- **Visual:** Arga shelters Nara under cloth bag, medium shot against amber lights
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** quiet determination
- **Audio:** aktivitas center 56%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-025 | 00:01:25.940–00:01:29.460 | 3.52 s
- **Panel:** B07 (EXT-019), baris 3, kolom 1.
- **VO acuan:** itu. Sampai hari itu tiba. Nara datang
- **Visual:** Nara approaches Arga anxiously at bench, pouch clutched
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** concerned
- **Audio:** aktivitas center 53%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-026 | 00:01:29.460–00:01:33.460 | 4.00 s
- **Panel:** B07 (EXT-019), baris 3, kolom 1.
- **VO acuan:** kepadaku. Wajahnya berbeda. Ada sesuatu yang
- **Visual:** Nara approaches Arga anxiously at bench, pouch clutched
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** concerned
- **Audio:** aktivitas center 67%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-027 | 00:01:33.460–00:01:37.380 | 3.92 s
- **Panel:** B08 (EXT-020), baris 3, kolom 2.
- **VO acuan:** membuatnya begitu gelisah. Lalu dia
- **Visual:** Nara freezes, shoulders hunched, fingers searching cloth pouch
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** growing tension
- **Audio:** aktivitas center 35%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-028 | 00:01:37.380–00:01:41.280 | 3.90 s
- **Panel:** B09 (EXT-021), baris 3, kolom 3.
- **VO acuan:** mengatakan bahwa kepingannya hilang. Aku bisa mendengar kecemasan
- **Visual:** Macro of empty pouch open in Nara's hands, maroon sleeve nearby
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** worried
- **Audio:** aktivitas center 89%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-029 | 00:01:41.280–00:01:45.280 | 4.00 s
- **Panel:** B11 (EXT-023), baris 4, kolom 2.
- **VO acuan:** dalam suaranya. Dan entah kenapa, mendengarnya
- **Visual:** Arga's fist slowly tightens beside his maroon shirt, wet paving
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** restrained anger
- **Audio:** aktivitas center 46%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-030 | 00:01:45.280–00:01:49.260 | 3.98 s
- **Panel:** B11 (EXT-023), baris 4, kolom 2.
- **VO acuan:** membuat dadaku terasa panas.
- **Visual:** Arga's fist slowly tightens beside his maroon shirt, wet paving
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** restrained anger
- **Audio:** aktivitas center 48%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-031 | 00:01:49.260–00:01:52.640 | 3.38 s
- **Panel:** B12 (EXT-024), baris 4, kolom 3.
- **VO acuan:** Aku tidak ingin melihatnya kecewa.
- **Visual:** Arga stands protectively between Nara and bustling market, pivots toward gray hooded figure
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** deeply protective
- **Audio:** aktivitas center 50%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-032 | 00:01:52.640–00:01:56.060 | 3.42 s
- **Panel:** C01 (EXT-025), baris 1, kolom 1.
- **VO acuan:** Aku tidak ingin
- **Visual:** Arga turns toward distant gray hoodie at market lane, Nara behind
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** reflective, firm
- **Audio:** aktivitas center 28%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-033 | 00:01:56.060–00:01:59.480 | 3.42 s
- **Panel:** C01 (EXT-025), baris 1, kolom 1.
- **VO acuan:** dia merasa bahwa
- **Visual:** Arga turns toward distant gray hoodie at market lane, Nara behind
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** reflective, firm
- **Audio:** aktivitas center 28%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-034 | 00:01:59.480–00:02:02.860 | 3.38 s
- **Panel:** C01 (EXT-025), baris 1, kolom 1.
- **VO acuan:** mengambil hak orang lain adalah sesuatu yang harus diterima
- **Visual:** Arga turns toward distant gray hoodie at market lane, Nara behind
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** reflective, firm
- **Audio:** aktivitas center 81%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-035 | 00:02:02.860–00:02:06.180 | 3.32 s
- **Panel:** C02 (EXT-026), baris 1, kolom 2.
- **VO acuan:** begitu saja. Aku ingin membantunya.
- **Visual:** Side close-up of Arga gripping bag strap; blank face turned toward motion
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** hesitant
- **Audio:** aktivitas center 60%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-036 | 00:02:06.180–00:02:09.320 | 3.14 s
- **Panel:** C02 (EXT-026), baris 1, kolom 2.
- **VO acuan:** Setidaknya... itulah yang kupikirkan saat itu.
- **Visual:** Side close-up of Arga gripping bag strap; blank face turned toward motion
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** hesitant
- **Audio:** aktivitas center 59%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-037 | 00:02:09.320–00:02:13.080 | 3.76 s
- **Panel:** C03 (EXT-027), baris 1, kolom 3.
- **VO acuan:** Aku mengejar orang yang mengambil kepingan
- **Visual:** Dynamic wide side tracking, Arga runs along slick market arcade, hooded teen ahead
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** urgent
- **Audio:** aktivitas center 60%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-038 | 00:02:13.080–00:02:16.780 | 3.70 s
- **Panel:** C04 (EXT-028), baris 2, kolom 1.
- **VO acuan:** itu. Berhenti!
- **Visual:** Low angle Arga calling after culprit, pointing toward lane, no physical contact
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** sharp, controlled anger
- **Audio:** aktivitas center 22%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-039 | 00:02:16.780–00:02:20.360 | 3.58 s
- **Panel:** C04 (EXT-028), baris 2, kolom 1.
- **VO acuan:** Itu bukan milikmu! Aku marah.
- **Visual:** Low angle Arga calling after culprit, pointing toward lane, no physical contact
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** sharp, controlled anger
- **Audio:** aktivitas center 31%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-040 | 00:02:20.360–00:02:24.360 | 4.00 s
- **Panel:** C06 (EXT-030), baris 2, kolom 3.
- **VO acuan:** Bagaimana mungkin seseorang mengambil
- **Visual:** Over-shoulder view of hooded teen approaching closed shutters, Arga behind
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** incredulous
- **Audio:** aktivitas center 55%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-041 | 00:02:24.360–00:02:27.900 | 3.54 s
- **Panel:** C06 (EXT-030), baris 2, kolom 3.
- **VO acuan:** sesuatu yang bukan haknya,
- **Visual:** Over-shoulder view of hooded teen approaching closed shutters, Arga behind
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** incredulous
- **Audio:** aktivitas center 31%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-042 | 00:02:27.900–00:02:31.320 | 3.42 s
- **Panel:** C06 (EXT-030), baris 2, kolom 3.
- **VO acuan:** lalu
- **Visual:** Over-shoulder view of hooded teen approaching closed shutters, Arga behind
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** incredulous
- **Audio:** aktivitas center 0%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-043 | 00:02:31.320–00:02:34.740 | 3.42 s
- **Panel:** C06 (EXT-030), baris 2, kolom 3.
- **VO acuan:** pergi begitu saja? Semakin
- **Visual:** Over-shoulder view of hooded teen approaching closed shutters, Arga behind
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** incredulous
- **Audio:** aktivitas center 54%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-044 | 00:02:34.740–00:02:38.200 | 3.46 s
- **Panel:** C07 (EXT-031), baris 3, kolom 1.
- **VO acuan:** kupikirkan, semakin aku merasa bahwa
- **Visual:** Arga strides closer with firm posture; culprit keeps distance
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** intensity rising
- **Audio:** aktivitas center 56%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-045 | 00:02:38.200–00:02:41.660 | 3.46 s
- **Panel:** C07 (EXT-031), baris 3, kolom 1.
- **VO acuan:** kemarahanku adalah sesuatu yang wajar. Aku membela
- **Visual:** Arga strides closer with firm posture; culprit keeps distance
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** intensity rising
- **Audio:** aktivitas center 61%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-046 | 00:02:41.660–00:02:45.520 | 3.86 s
- **Panel:** C08 (EXT-032), baris 3, kolom 2.
- **VO acuan:** adikku. Aku membela sesuatu yang
- **Visual:** Medium portrait, Arga clutches empty hand, stern body language, blank face
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** firm, self-righteous
- **Audio:** aktivitas center 61%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-047 | 00:02:45.520–00:02:49.200 | 3.68 s
- **Panel:** C10 (EXT-034), baris 4, kolom 1.
- **VO acuan:** benar. Bukankah begitu? Akhirnya, dia menyerah.
- **Visual:** Hooded teen lifts empty open hands from a safe distance; no weapons or assault
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** releasing tension
- **Audio:** aktivitas center 53%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-048 | 00:02:49.200–00:02:53.040 | 3.84 s
- **Panel:** C11 (EXT-035), baris 4, kolom 2.
- **VO acuan:** Dia meminta maaf. Kepingan itu bisa
- **Visual:** Insert gray wooden fragment on wet paving, Arga reaches to retrieve it
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** matter-of-fact
- **Audio:** aktivitas center 54%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-049 | 00:02:53.040–00:02:56.220 | 3.18 s
- **Panel:** C11 (EXT-035), baris 4, kolom 2.
- **VO acuan:** kembali kepada Nara. Seharusnya semuanya
- **Visual:** Insert gray wooden fragment on wet paving, Arga reaches to retrieve it
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** matter-of-fact
- **Audio:** aktivitas center 50%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-050 | 00:02:56.220–00:02:59.480 | 3.26 s
- **Panel:** C12 (EXT-036), baris 4, kolom 3.
- **VO acuan:** selesai. Tapi...
- **Visual:** Arga raises fragment in hand, culprit stands apart head lowered, market crowd beyond
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** uneasy
- **Audio:** aktivitas center 29%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-051 | 00:02:59.480–00:03:02.700 | 3.22 s
- **Panel:** D01 (EXT-037), baris 1, kolom 1.
- **VO acuan:** Ada sesuatu
- **Visual:** Arga standing with fragment, crowd begins gathering out of focus
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** reluctant confession
- **Audio:** aktivitas center 20%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-052 | 00:03:02.700–00:03:06.000 | 3.30 s
- **Panel:** D01 (EXT-037), baris 1, kolom 1.
- **VO acuan:** dalam diriku yang belum merasa
- **Visual:** Arga standing with fragment, crowd begins gathering out of focus
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** reluctant confession
- **Audio:** aktivitas center 52%; low-activity cut: False.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-053 | 00:03:06.000–00:03:09.860 | 3.86 s
- **Panel:** D02 (EXT-038), baris 1, kolom 2.
- **VO acuan:** puas. Saat itu, aku tidak hanya ingin mengembalikan kepingan Nara.
- **Visual:** Arga looks from fragment to hooded teen, wide street under gray sky
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** bitter, uneasy
- **Audio:** aktivitas center 89%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-054 | 00:03:09.860–00:03:13.320 | 3.46 s
- **Panel:** D03 (EXT-039), baris 1, kolom 3.
- **VO acuan:** Aku ingin orang lain tahu apa yang telah
- **Visual:** Arga confronts crowd with held fragment, medium public address, bystanders at distance
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** rising intensity
- **Audio:** aktivitas center 49%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-055 | 00:03:13.320–00:03:16.760 | 3.44 s
- **Panel:** D04 (EXT-040), baris 2, kolom 1.
- **VO acuan:** terjadi. Aku ingin mereka melihat siapa yang bersalah.
- **Visual:** Arga points toward hooded teen with bowed head, neutral group standing nearby
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** self-righteous
- **Audio:** aktivitas center 81%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-056 | 00:03:16.760–00:03:20.160 | 3.40 s
- **Panel:** D05 (EXT-041), baris 2, kolom 2.
- **VO acuan:** Dan mungkin... Aku juga ingin mereka melihat
- **Visual:** Close-up Arga's pointing hand gradually drops, shallow focus on silent witnesses
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** hesitant
- **Audio:** aktivitas center 69%; low-activity cut: False.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-057 | 00:03:20.160–00:03:23.160 | 3.00 s
- **Panel:** D05 (EXT-041), baris 2, kolom 2.
- **VO acuan:** siapa yang berhasil menangkapnya. Aku.
- **Visual:** Close-up Arga's pointing hand gradually drops, shallow focus on silent witnesses
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** hesitant
- **Audio:** aktivitas center 55%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-058 | 00:03:23.160–00:03:26.760 | 3.60 s
- **Panel:** D07 (EXT-043), baris 3, kolom 1.
- **VO acuan:** Aku mempermalukannya
- **Visual:** Reverse wide, culprit bowed at edge of group, Arga in center, no violence
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** remorseful
- **Audio:** aktivitas center 29%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-059 | 00:03:26.760–00:03:30.380 | 3.62 s
- **Panel:** D07 (EXT-043), baris 3, kolom 1.
- **VO acuan:** di hadapan orang lain. Aku
- **Visual:** Reverse wide, culprit bowed at edge of group, Arga in center, no violence
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** remorseful
- **Audio:** aktivitas center 43%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-060 | 00:03:30.380–00:03:33.660 | 3.28 s
- **Panel:** D08 (EXT-044), baris 3, kolom 2.
- **VO acuan:** membenarkan
- **Visual:** Arga holds fragment aloft amid bystanders, light on maroon shirt
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** self-justifying
- **Audio:** aktivitas center 13%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-061 | 00:03:33.660–00:03:36.960 | 3.30 s
- **Panel:** D08 (EXT-044), baris 3, kolom 2.
- **VO acuan:** setiap tindakanku
- **Visual:** Arga holds fragment aloft amid bystanders, light on maroon shirt
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** self-justifying
- **Audio:** aktivitas center 20%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-062 | 00:03:36.960–00:03:40.760 | 3.80 s
- **Panel:** D08 (EXT-044), baris 3, kolom 2.
- **VO acuan:** karena aku yakin
- **Visual:** Arga holds fragment aloft amid bystanders, light on maroon shirt
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** self-justifying
- **Audio:** aktivitas center 29%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-063 | 00:03:40.760–00:03:44.560 | 3.80 s
- **Panel:** D08 (EXT-044), baris 3, kolom 2.
- **VO acuan:** sedang membela
- **Visual:** Arga holds fragment aloft amid bystanders, light on maroon shirt
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** self-justifying
- **Audio:** aktivitas center 34%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-064 | 00:03:44.560–00:03:48.320 | 3.76 s
- **Panel:** D09 (EXT-045), baris 3, kolom 3.
- **VO acuan:** kebenaran. Dia memang telah melakukan
- **Visual:** Reverse close framing on culprit's open hands and lowered hood, crowd recedes
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** thoughtful
- **Audio:** aktivitas center 24%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-065 | 00:03:48.320–00:03:52.100 | 3.78 s
- **Panel:** D09 (EXT-045), baris 3, kolom 3.
- **VO acuan:** kesalahan. Tapi apakah kesalahannya
- **Visual:** Reverse close framing on culprit's open hands and lowered hood, crowd recedes
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** thoughtful
- **Audio:** aktivitas center 67%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-066 | 00:03:52.100–00:03:55.840 | 3.74 s
- **Panel:** D09 (EXT-045), baris 3, kolom 3.
- **VO acuan:** memberiku hak untuk memperlakukannya sesuka hati?
- **Visual:** Reverse close framing on culprit's open hands and lowered hood, crowd recedes
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** thoughtful
- **Audio:** aktivitas center 70%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-067 | 00:03:55.840–00:03:59.040 | 3.20 s
- **Panel:** D10 (EXT-046), baris 4, kolom 1.
- **VO acuan:** Pertanyaan itu tidak muncul saat itu. Saat itu,
- **Visual:** Arga looks down toward his own hand, crowd blurred
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** bitter realization
- **Audio:** aktivitas center 66%; low-activity cut: False.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-068 | 00:03:59.040–00:04:02.580 | 3.54 s
- **Panel:** D11 (EXT-047), baris 4, kolom 2.
- **VO acuan:** aku hanya merasa menang. Aku merasa
- **Visual:** Arga upright in strong foreground, silhouettes watch, no celebratory crowd
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gestur tangan terkendali, saksi latar diam; jaga jarak antar tokoh; tanpa kekerasan fisik.
- **Performa:** pride remembered
- **Audio:** aktivitas center 52%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon

### SYNC-069 | 00:04:02.580–00:04:06.080 | 3.50 s
- **Panel:** D12 (EXT-048), baris 4, kolom 3.
- **VO acuan:** benar. Dan perasaan itu... ternyata menyenangkan. Lalu
- **Visual:** Arga holds fragment; faint blue-gold and maroon ring reflections just emerging behind
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** unsettling honesty
- **Audio:** aktivitas center 75%; low-activity cut: True.
- **QC:** REVIEW: crowd cameo Ibu/Nara tidak sah canon; ring pre-reveal hanya foreshadowing redup

### SYNC-070 | 00:04:06.080–00:04:09.160 | 3.08 s
- **Panel:** E01 (EXT-049), baris 1, kolom 1.
- **VO acuan:** sesuatu
- **Visual:** Two separate imperfect brushstroke rings, blue-gold and maroon, float behind unmasked Arga
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** mysterious, stunned
- **Audio:** aktivitas center 3%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-071 | 00:04:09.160–00:04:12.220 | 3.06 s
- **Panel:** E01 (EXT-049), baris 1, kolom 1.
- **VO acuan:** terjadi. Dua warna
- **Visual:** Two separate imperfect brushstroke rings, blue-gold and maroon, float behind unmasked Arga
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** mysterious, stunned
- **Audio:** aktivitas center 35%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-072 | 00:04:12.220–00:04:15.900 | 3.68 s
- **Panel:** E02 (EXT-050), baris 1, kolom 2.
- **VO acuan:** muncul. Aku terdiam. Dua warna? Kenapa dua
- **Visual:** Arga tilts blank face upward in astonishment, two rings visible at sides
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** genuine disbelief
- **Audio:** aktivitas center 54%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-073 | 00:04:15.900–00:04:19.560 | 3.66 s
- **Panel:** E03 (EXT-051), baris 1, kolom 3.
- **VO acuan:** warna? Aku mencoba memahami apa yang sedang kulihat.
- **Visual:** Medium profile of Arga holding fragment, colored reflected lighting; no mask yet
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** conflicted
- **Audio:** aktivitas center 80%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-074 | 00:04:19.560–00:04:22.580 | 3.02 s
- **Panel:** E03 (EXT-051), baris 1, kolom 3.
- **VO acuan:** Bukankah aku membela
- **Visual:** Medium profile of Arga holding fragment, colored reflected lighting; no mask yet
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** conflicted
- **Audio:** aktivitas center 32%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-075 | 00:04:22.580–00:04:26.060 | 3.48 s
- **Panel:** E03 (EXT-051), baris 1, kolom 3.
- **VO acuan:** seseorang yang kehilangan
- **Visual:** Medium profile of Arga holding fragment, colored reflected lighting; no mask yet
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** conflicted
- **Audio:** aktivitas center 27%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-076 | 00:04:26.060–00:04:29.480 | 3.42 s
- **Panel:** E04 (EXT-052), baris 2, kolom 1.
- **VO acuan:** haknya? Bukankah aku
- **Visual:** Arga's fingers curl around fragment, shoulders sag, rings diffuse
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** vulnerable
- **Audio:** aktivitas center 29%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-077 | 00:04:29.480–00:04:32.920 | 3.44 s
- **Panel:** E04 (EXT-052), baris 2, kolom 1.
- **VO acuan:** berani melakukan sesuatu ketika orang lain
- **Visual:** Arga's fingers curl around fragment, shoulders sag, rings diffuse
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** vulnerable
- **Audio:** aktivitas center 76%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-078 | 00:04:32.920–00:04:36.480 | 3.56 s
- **Panel:** E04 (EXT-052), baris 2, kolom 1.
- **VO acuan:** mungkin memilih diam? Lalu... mengapa aku justru mulai
- **Visual:** Arga's fingers curl around fragment, shoulders sag, rings diffuse
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** vulnerable
- **Audio:** aktivitas center 73%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-079 | 00:04:36.480–00:04:39.880 | 3.40 s
- **Panel:** E04 (EXT-052), baris 2, kolom 1.
- **VO acuan:** meragukan diriku sendiri? Aku menatap Nara.
- **Visual:** Arga's fingers curl around fragment, shoulders sag, rings diffuse
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** vulnerable
- **Audio:** aktivitas center 64%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-080 | 00:04:39.880–00:04:43.240 | 3.36 s
- **Panel:** E05 (EXT-053), baris 2, kolom 2.
- **VO acuan:** Tidak ada kebanggaan seperti yang kubayangkan.
- **Visual:** Quiet warm interior, Nara seated looking down, Arga across table
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** tender, saddened
- **Audio:** aktivitas center 56%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-081 | 00:04:43.240–00:04:46.740 | 3.50 s
- **Panel:** E05 (EXT-053), baris 2, kolom 2.
- **VO acuan:** Dia hanya mengatakan sesuatu yang sangat
- **Visual:** Quiet warm interior, Nara seated looking down, Arga across table
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** tender, saddened
- **Audio:** aktivitas center 75%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-082 | 00:04:46.740–00:04:50.260 | 3.52 s
- **Panel:** E06 (EXT-054), baris 2, kolom 3.
- **VO acuan:** sederhana. Dia cuma ingin
- **Visual:** Close-up of Arga returning small gray wooden fragment to Nara's open palms
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** quiet realization
- **Audio:** aktivitas center 16%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-083 | 00:04:50.260–00:04:53.880 | 3.62 s
- **Panel:** E06 (EXT-054), baris 2, kolom 3.
- **VO acuan:** kepingannya kembali. Sesederhana itu. Tidak ada
- **Visual:** Close-up of Arga returning small gray wooden fragment to Nara's open palms
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** quiet realization
- **Audio:** aktivitas center 78%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-084 | 00:04:53.880–00:04:57.680 | 3.80 s
- **Panel:** E07 (EXT-055), baris 3, kolom 1.
- **VO acuan:** permintaan untuk
- **Visual:** Nara closes hands gently around fragment, Arga sits bowed
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** remorseful
- **Audio:** aktivitas center 27%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-085 | 00:04:57.680–00:05:01.480 | 3.80 s
- **Panel:** E07 (EXT-055), baris 3, kolom 1.
- **VO acuan:** mempermalukan siapa pun. Tidak ada permintaan
- **Visual:** Nara closes hands gently around fragment, Arga sits bowed
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** remorseful
- **Audio:** aktivitas center 54%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-086 | 00:05:01.480–00:05:05.280 | 3.80 s
- **Panel:** E07 (EXT-055), baris 3, kolom 1.
- **VO acuan:** agar aku membuktikan bahwa aku
- **Visual:** Nara closes hands gently around fragment, Arga sits bowed
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** remorseful
- **Audio:** aktivitas center 43%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-087 | 00:05:05.280–00:05:09.000 | 3.72 s
- **Panel:** E07 (EXT-055), baris 3, kolom 1.
- **VO acuan:** lebih kuat. Tidak ada permintaan agar aku menjadi seorang
- **Visual:** Nara closes hands gently around fragment, Arga sits bowed
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** remorseful
- **Audio:** aktivitas center 72%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-088 | 00:05:09.000–00:05:12.640 | 3.64 s
- **Panel:** E08 (EXT-056), baris 3, kolom 2.
- **VO acuan:** pahlawan. Dia hanya menginginkan
- **Visual:** Midshot of brother reaching out but stops, Nara keeps fragment
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** soft confession
- **Audio:** aktivitas center 46%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-089 | 00:05:12.640–00:05:16.260 | 3.62 s
- **Panel:** E08 (EXT-056), baris 3, kolom 2.
- **VO acuan:** apa yang menjadi haknya. Dan aku...
- **Visual:** Midshot of brother reaching out but stops, Nara keeps fragment
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Animasi tangan/jari 1 aksi kecil saja; tahan pose akhir; jaga bentuk kepingan dan tangan.
- **Performa:** soft confession
- **Audio:** aktivitas center 36%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-090 | 00:05:16.260–00:05:19.820 | 3.56 s
- **Panel:** E09 (EXT-057), baris 3, kolom 3.
- **VO acuan:** Telah menjadikan masalahnya sebagai panggung untuk membuktikan
- **Visual:** Arga alone in dim window reflection, flashback crowd appears as soft translucent memory
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** ashamed
- **Audio:** aktivitas center 92%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-091 | 00:05:19.820–00:05:23.340 | 3.52 s
- **Panel:** E10 (EXT-058), baris 4, kolom 1.
- **VO acuan:** diriku sendiri. Untuk pertama kalinya, aku
- **Visual:** Arga sits head bent on low stool, hands resting open
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** sincere remorse
- **Audio:** aktivitas center 55%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-092 | 00:05:23.340–00:05:26.840 | 3.50 s
- **Panel:** E10 (EXT-058), baris 4, kolom 1.
- **VO acuan:** merasa malu. Bukan karena
- **Visual:** Arga sits head bent on low stool, hands resting open
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** sincere remorse
- **Audio:** aktivitas center 41%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-093 | 00:05:26.840–00:05:30.340 | 3.50 s
- **Panel:** E10 (EXT-058), baris 4, kolom 1.
- **VO acuan:** aku kalah. Tapi
- **Visual:** Arga sits head bent on low stool, hands resting open
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** sincere remorse
- **Audio:** aktivitas center 35%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-094 | 00:05:30.340–00:05:34.280 | 3.94 s
- **Panel:** E11 (EXT-059), baris 4, kolom 2.
- **VO acuan:** karena aku mulai memahami bahwa kemenangan yang
- **Visual:** Quiet shot of Arga looking at empty seat, warm light and rain beyond
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** vulnerable
- **Audio:** aktivitas center 66%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-095 | 00:05:34.280–00:05:38.280 | 4.00 s
- **Panel:** E11 (EXT-059), baris 4, kolom 2.
- **VO acuan:** kurasakan mungkin telah menyakiti orang lain.
- **Visual:** Quiet shot of Arga looking at empty seat, warm light and rain beyond
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** vulnerable
- **Audio:** aktivitas center 52%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-096 | 00:05:38.280–00:05:41.820 | 3.54 s
- **Panel:** E12 (EXT-060), baris 4, kolom 3.
- **VO acuan:** Aku bahkan tidak pernah bertanya
- **Visual:** Arga and Nara in kitchen separated by table, fragment safe in Nara's hands
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** bitter realization
- **Audio:** aktivitas center 39%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-097 | 00:05:41.820–00:05:45.820 | 4.00 s
- **Panel:** E12 (EXT-060), baris 4, kolom 3.
- **VO acuan:** kepada Nara tentang apa yang sebenarnya dia
- **Visual:** Arga and Nara in kitchen separated by table, fragment safe in Nara's hands
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** bitter realization
- **Audio:** aktivitas center 64%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-098 | 00:05:45.820–00:05:49.540 | 3.72 s
- **Panel:** E12 (EXT-060), baris 4, kolom 3.
- **VO acuan:** inginkan. Aku langsung memutuskan semuanya untuknya.
- **Visual:** Arga and Nara in kitchen separated by table, fragment safe in Nara's hands
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** bitter realization
- **Audio:** aktivitas center 47%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-099 | 00:05:49.540–00:05:53.540 | 4.00 s
- **Panel:** F01 (EXT-061), baris 1, kolom 1.
- **VO acuan:** Aku menyebutnya perlindungan. Padahal... mungkin aku sedang
- **Visual:** Arga glances back at family home then walks into bright courtyard, no mask
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** quiet reflection
- **Audio:** aktivitas center 84%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-100 | 00:05:53.540–00:05:57.220 | 3.68 s
- **Panel:** F01 (EXT-061), baris 1, kolom 1.
- **VO acuan:** memaksakan kehendakku sendiri. Ketika
- **Visual:** Arga glances back at family home then walks into bright courtyard, no mask
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Gerak langkah/ayunan kain seperlunya, latar parallax pelan; jangan ubah posisi tangan atau properti secara mendadak.
- **Performa:** quiet reflection
- **Audio:** aktivitas center 58%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-101 | 00:05:57.220–00:06:00.840 | 3.62 s
- **Panel:** F02 (EXT-062), baris 1, kolom 2.
- **VO acuan:** penutupan Batch dimulai, suasana terasa berbeda.
- **Visual:** Wide pavilion courtyard with tiled roof and quiet participants in orderly rows, daylight
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** solemn, anxious
- **Audio:** aktivitas center 63%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-102 | 00:06:00.840–00:06:04.580 | 3.74 s
- **Panel:** F03 (EXT-063), baris 1, kolom 3.
- **VO acuan:** Aku berusaha terlihat tenang. Namun di dalam diriku,
- **Visual:** Arga stands unmasked before pavilion steps, hands open, two rings above
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** vulnerable
- **Audio:** aktivitas center 65%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-103 | 00:06:04.580–00:06:08.500 | 3.92 s
- **Panel:** F03 (EXT-063), baris 1, kolom 3.
- **VO acuan:** berbagai pertanyaan terus bermunculan.
- **Visual:** Arga stands unmasked before pavilion steps, hands open, two rings above
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** vulnerable
- **Audio:** aktivitas center 39%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-104 | 00:06:08.500–00:06:12.380 | 3.88 s
- **Panel:** F03 (EXT-063), baris 1, kolom 3.
- **VO acuan:** Bagaimana jika selama ini
- **Visual:** Arga stands unmasked before pavilion steps, hands open, two rings above
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** vulnerable
- **Audio:** aktivitas center 58%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-105 | 00:06:12.380–00:06:15.920 | 3.54 s
- **Panel:** F03 (EXT-063), baris 1, kolom 3.
- **VO acuan:** aku salah memahami
- **Visual:** Arga stands unmasked before pavilion steps, hands open, two rings above
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** vulnerable
- **Audio:** aktivitas center 37%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-106 | 00:06:15.920–00:06:19.340 | 3.42 s
- **Panel:** F03 (EXT-063), baris 1, kolom 3.
- **VO acuan:** keberanian?
- **Visual:** Arga stands unmasked before pavilion steps, hands open, two rings above
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** vulnerable
- **Audio:** aktivitas center 12%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-107 | 00:06:19.340–00:06:22.800 | 3.46 s
- **Panel:** F04 (EXT-064), baris 2, kolom 1.
- **VO acuan:** Bagaimana jika niat baik tidak selalu
- **Visual:** Side medium shot, Arga alone, people soft silhouettes and empty space
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** questioning
- **Audio:** aktivitas center 51%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-108 | 00:06:22.800–00:06:26.260 | 3.46 s
- **Panel:** F04 (EXT-064), baris 2, kolom 1.
- **VO acuan:** menghasilkan tindakan yang baik? Bagaimana
- **Visual:** Side medium shot, Arga alone, people soft silhouettes and empty space
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Napas halus, perubahan postur kecil melalui kepala/bahu, latar bergerak perlahan; wajah tetap tanpa fitur.
- **Performa:** questioning
- **Audio:** aktivitas center 49%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-109 | 00:06:26.260–00:06:30.180 | 3.92 s
- **Panel:** F05 (EXT-065), baris 2, kolom 2.
- **VO acuan:** jika sesuatu yang selama ini kuanggap sebagai kekuatanku...
- **Visual:** Arga looking up towards blue-gold and maroon rings, hands open
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** suspenseful
- **Audio:** aktivitas center 73%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-110 | 00:06:30.180–00:06:34.180 | 4.00 s
- **Panel:** F05 (EXT-065), baris 2, kolom 2.
- **VO acuan:** Justru merupakan kelemahanku? Kemudian sebuah nama terdengar. Klono
- **Visual:** Arga looking up towards blue-gold and maroon rings, hands open
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** suspenseful
- **Audio:** aktivitas center 84%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-111 | 00:06:34.180–00:06:38.180 | 4.00 s
- **Panel:** F06 (EXT-066), baris 2, kolom 3.
- **VO acuan:** Sewandono. Klono. Nama itu kini melekat pada
- **Visual:** Transition reveal: exact red and antique-gold Klono MASK-027 now on Arga, same maroon shirt
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** awestruck
- **Audio:** aktivitas center 71%; low-activity cut: True.
- **QC:** REVIEW: timing pengungkapan mask wajib cek dengar

### SYNC-112 | 00:06:38.180–00:06:42.120 | 3.94 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** diriku. Aku tidak langsung memahami maknanya. Aku hanya
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 57%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-113 | 00:06:42.120–00:06:46.060 | 3.94 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** merasakan sesuatu yang sulit kujelaskan. Seolah-olah aku sedang
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 89%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-114 | 00:06:46.060–00:06:49.760 | 3.70 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** berhadapan dengan bagian dari diriku
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 56%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-115 | 00:06:49.760–00:06:53.420 | 3.66 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** sendiri yang selama ini tidak
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 29%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-116 | 00:06:53.420–00:06:57.040 | 3.62 s
- **Panel:** F09 (EXT-069), baris 3, kolom 3.
- **VO acuan:** ingin kulihat. Aku masih ingin melindungi keluargaku.
- **Visual:** Masked Arga with open hand near chest, warm visual memory of Nara and mother in background
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** tender
- **Audio:** aktivitas center 70%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-117 | 00:06:57.040–00:07:00.620 | 3.58 s
- **Panel:** F09 (EXT-069), baris 3, kolom 3.
- **VO acuan:** Aku masih ingin menjadi kakak yang bisa diandalkan oleh
- **Visual:** Masked Arga with open hand near chest, warm visual memory of Nara and mother in background
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** tender
- **Audio:** aktivitas center 89%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-118 | 00:07:00.620–00:07:03.900 | 3.28 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** Nara. Keinginan itu tidak berubah.
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 56%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-119 | 00:07:03.900–00:07:07.440 | 3.54 s
- **Panel:** F10 (EXT-070), baris 4, kolom 1.
- **VO acuan:** Tapi mungkin caraku memahaminya yang harus berubah.
- **Visual:** Masked Arga faces elder Mentor on pavilion stairs, black-maroon mantle, mature #27 distinct from Arga
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** thoughtful
- **Audio:** aktivitas center 75%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-120 | 00:07:07.440–00:07:11.060 | 3.62 s
- **Panel:** F09 (EXT-069), baris 3, kolom 3.
- **VO acuan:** Melindungi seseorang tidak
- **Visual:** Masked Arga with open hand near chest, warm visual memory of Nara and mother in background
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** tender
- **Audio:** aktivitas center 39%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-121 | 00:07:11.060–00:07:14.380 | 3.32 s
- **Panel:** F09 (EXT-069), baris 3, kolom 3.
- **VO acuan:** berarti mengambil alih semua keputusannya. Membela
- **Visual:** Masked Arga with open hand near chest, warm visual memory of Nara and mother in background
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** tender
- **Audio:** aktivitas center 74%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-122 | 00:07:14.380–00:07:17.660 | 3.28 s
- **Panel:** F10 (EXT-070), baris 4, kolom 1.
- **VO acuan:** kebenaran tidak berarti aku boleh merendahkan
- **Visual:** Masked Arga faces elder Mentor on pavilion stairs, black-maroon mantle, mature #27 distinct from Arga
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** thoughtful
- **Audio:** aktivitas center 67%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-123 | 00:07:17.660–00:07:21.440 | 3.78 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** orang lain. Dan keberanian... Mungkin keberanian
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 61%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-124 | 00:07:21.440–00:07:24.640 | 3.20 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** juga berarti berani mengakui
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 41%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-125 | 00:07:24.640–00:07:28.000 | 3.36 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** bahwa diriku bisa salah. Mentorku pernah
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 65%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-126 | 00:07:28.000–00:07:31.200 | 3.20 s
- **Panel:** F11 (EXT-071), baris 4, kolom 2.
- **VO acuan:** berkata... Berani itu baik. Merasa selalu
- **Visual:** Mentor full-height on stairs with open palm, calm authority, Arga listening respectfully
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** solemn
- **Audio:** aktivitas center 59%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-127 | 00:07:31.200–00:07:34.800 | 3.60 s
- **Panel:** F10 (EXT-070), baris 4, kolom 1.
- **VO acuan:** benar... tidak. Kalimat yang sederhana. Tapi semakin
- **Visual:** Masked Arga faces elder Mentor on pavilion stairs, black-maroon mantle, mature #27 distinct from Arga
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** thoughtful
- **Audio:** aktivitas center 73%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-128 | 00:07:34.800–00:07:38.120 | 3.32 s
- **Panel:** F07 (EXT-067), baris 3, kolom 1.
- **VO acuan:** kupikirkan, semakin berat maknanya. Karena
- **Visual:** Macro of red carved mask and antique gold wing sumping, visible fixed features, shirt collar
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** mysterious
- **Audio:** aktivitas center 70%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-129 | 00:07:38.120–00:07:41.740 | 3.62 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** mengalahkan orang lain mungkin tidak sesulit
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 54%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-130 | 00:07:41.740–00:07:45.640 | 3.90 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** mengalahkan kesombongan dalam diri sendiri.
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 57%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-131 | 00:07:45.640–00:07:48.840 | 3.20 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** Aku belum menjadi seseorang yang lebih baik.
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 61%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-132 | 00:07:48.840–00:07:52.020 | 3.18 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** Aku masih belajar. Aku
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 39%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-133 | 00:07:52.020–00:07:55.860 | 3.84 s
- **Panel:** F07 (EXT-067), baris 3, kolom 1.
- **VO acuan:** masih bisa marah. Masih bisa takut. Masih bisa salah. Namun
- **Visual:** Macro of red carved mask and antique gold wing sumping, visible fixed features, shirt collar
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** mysterious
- **Audio:** aktivitas center 80%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-134 | 00:07:55.860–00:07:59.580 | 3.72 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** sekarang, aku tahu bahwa musuh
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 41%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-135 | 00:07:59.580–00:08:02.880 | 3.30 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** terbesarku mungkin bukan selalu orang yang
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 70%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-136 | 00:08:02.880–00:08:06.220 | 3.34 s
- **Panel:** F08 (EXT-068), baris 3, kolom 2.
- **VO acuan:** berdiri di hadapanku. Mungkin... Dia adalah
- **Visual:** Profile masked Arga looking at colored rings, sunlit courtyard
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Dua warna berdenyut lembut dengan lapisan cahaya terpisah; Arga tetap utuh; tanpa perubahan bentuk topeng.
- **Performa:** contemplative
- **Audio:** aktivitas center 38%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-137 | 00:08:06.220–00:08:09.660 | 3.44 s
- **Panel:** F07 (EXT-067), baris 3, kolom 1.
- **VO acuan:** bagian dari diriku sendiri. Namaku Arga.
- **Visual:** Macro of red carved mask and antique gold wing sumping, visible fixed features, shirt collar
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** mysterious
- **Audio:** aktivitas center 81%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-138 | 00:08:09.660–00:08:13.120 | 3.46 s
- **Panel:** F09 (EXT-069), baris 3, kolom 3.
- **VO acuan:** Aku hanya ingin melindungi orang-orang yang kucintai.
- **Visual:** Masked Arga with open hand near chest, warm visual memory of Nara and mother in background
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** tender
- **Audio:** aktivitas center 62%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-139 | 00:08:13.120–00:08:16.460 | 3.34 s
- **Panel:** F10 (EXT-070), baris 4, kolom 1.
- **VO acuan:** Tapi perjalanan ini akan mengajarkanku...
- **Visual:** Masked Arga faces elder Mentor on pavilion stairs, black-maroon mantle, mature #27 distinct from Arga
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** thoughtful
- **Audio:** aktivitas center 71%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-140 | 00:08:16.460–00:08:20.460 | 4.00 s
- **Panel:** F12 (EXT-072), baris 4, kolom 3.
- **VO acuan:** Bahwa kekuatan tanpa kebijaksanaan bisa berubah menjadi
- **Visual:** Final wide heroic-yet-humble silhouette of young masked Arga at foot of pavilion, warm light and two fading rings
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** quiet conviction
- **Audio:** aktivitas center 67%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-141 | 00:08:20.460–00:08:24.300 | 3.84 s
- **Panel:** F12 (EXT-072), baris 4, kolom 3.
- **VO acuan:** sesuatu yang berbahaya. Dan inilah
- **Visual:** Final wide heroic-yet-humble silhouette of young masked Arga at foot of pavilion, warm light and two fading rings
- **Arah kamera:** Medium/detail alternatif dari referensi; gerakan kamera pelan 3–5%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** quiet conviction
- **Audio:** aktivitas center 40%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-142 | 00:08:24.300–00:08:28.200 | 3.90 s
- **Panel:** F12 (EXT-072), baris 4, kolom 3.
- **VO acuan:** awal kisahku. Sebagai...
- **Visual:** Final wide heroic-yet-humble silhouette of young masked Arga at foot of pavilion, warm light and two fading rings
- **Arah kamera:** Cutaway detail tangan/properti atau ruang kosong; gaya dan lokasi tetap.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** quiet conviction
- **Audio:** aktivitas center 42%; low-activity cut: False.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-143 | 00:08:28.200–00:08:32.120 | 3.92 s
- **Panel:** F12 (EXT-072), baris 4, kolom 3.
- **VO acuan:** Klono Sewandono.
- **Visual:** Final wide heroic-yet-humble silhouette of young masked Arga at foot of pavilion, warm light and two fading rings
- **Arah kamera:** Kembali ke komposisi referensi; pull-back halus 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** quiet conviction
- **Audio:** aktivitas center 19%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)

### SYNC-144 | 00:08:32.120–00:08:36.049 | 3.93 s
- **Panel:** F12 (EXT-072), baris 4, kolom 3.
- **VO acuan:** [Ekor audio / fade — indikatif]
- **Visual:** Final wide heroic-yet-humble silhouette of young masked Arga at foot of pavilion, warm light and two fading rings
- **Arah kamera:** Tahan komposisi referensi; push-in 2–4%.
- **Motion:** Tahan bentuk topeng dan kostum; gerak napas/bahu, kain serta cahaya lembut; tanpa ekspresi wajah buatan.
- **Performa:** quiet conviction
- **Audio:** aktivitas center 0%; low-activity cut: True.
- **QC:** REVIEW timing VO (estimasi)
