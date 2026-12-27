---
name: topeng-malangan-universe
description: Produksi agentic micro-drama Topeng Malangan dengan canon, 76 mask, timeline, dan continuity ledger.
---
# Workflow
Baca AGENTS.md, SOUL.md, MEMORY.md, CANON_REGISTRY.md; cari mask ID di db/masks.json, event di docs/004, host di docs/006. Pilih episode hanya jika dependensi canon valid. Jalankan python scripts/validate.py. Untuk produksi pilot lanjutkan manifest pada production/KLONO_EP01. Gunakan scripts/seri.py untuk refresh/mark done (dengan hasil nyata). Buat file serial baru tanpa overwrite nomor lama, masukkan dialog master, shots dengan urutan waktu, prompt Inggris per shot, reference frame identity, rencana audio, cek kontinuitas, catat status. Hasil media hanya done bila file aktual dan QC ada. Jika layanan generasi tidak tersedia, keluarkan prompt dan catat blocker. Catat perubahan canon dalam MEMORY dan registry; minta persetujuan untuk perubahan penting.

## Extended production lane
Untuk monolog Arga 08:36.049 buka `production/KLONO_EP01/revision_27122026/extended/README.md`, 048 checkpoint, dan Director Lock V02 manifest; jalankan validator extended. Gunakan panel asli sebagai composition lock, 83 render group dengan continuation last-frame. Verifikasi cue VO aktual/canon sebelum generate keyframe dan render silent I2V. Baseline 120 detik tidak diganti; MP3 pengguna dipertahankan.

## Story routing
Baca `serials/README.md` dan `db/story_directory.json` sebelum memilih episode. Gunakan folder episode untuk output baru, ikuti tautan indeks untuk baseline, perbarui registry/status dan jalankan `python scripts/validate_story_directory.py`.

## Canon System dan filosofi wajah (058)
System menentukan hasil akhir usaha dan rapalan pengharapan; manusia bukan pencipta dirinya sendiri. Wajah utuh dewasa hasil perkembangan yang ditetapkan System, bukan hadiah topeng semata. Anak/remaja pre-mask mata dan mulut stickman; karakter dewasa normal fitur wajah utuh yang dipengaruhi template. Arah kreator 058 mengungguli versi lama yang konflik. Jangan mengarang mekanisme, rapalan, atau keputusan System. Baca `docs/058_TMU_ALL_SystemPengharapanFilosofiWajah_27122026_1337.md` serta `serials/KLONO/characters/059_KLONO_ALL_CharacterSheetRevisi_27122026_1337.md` sebelum menulis/menghasilkan aset; pertahankan state, timeline, katalog, dan aset historis.

Di dalam universe, para pemuka dan ahli juga menyebut System sebagai “Sing Kuwoso” atau “Maha Kuasa”. Sebutan ini adalah istilah in-world yang ditetapkan kreator; bukan konfirmasi identitas, hakikat, asal-usul System, atau klaim teologis tentang dunia nyata.

## MASK-019 research routing
Gunakan `docs/060_TMU_MASK019_DewiKiliSuciGroundTruth_27122026_1352.md` dan `db/dewi_kili_suci_ground_truth.json`; validasi fakta sejarah vs tradisi, desain konseptual vs foto sumber, host CHAR-007 / MASK-019 telah disetujui melalui 061; jangan mengubah host tanpa kreator.

## 061 — Canon lock Ibu Arga
CHAR-007 = MASK-019 Dewi Kili Suci, keputusan kreator 27 Desember 2026. Wajah dewasa normal utuh, bukan topeng fisik. Sumber keputusan: `serials/KLONO/characters/061_KLONO_CHAR007_DewiKiliSuciCanonLock_27122026_1406.md`. Tidak mengunci nama pribadi/masa lalu/rapalan/kemampuan baru.

## Aturan topeng dewasa (062)
Orang dewasa bertemplate wajib mengenakan topeng identitas pada acara tertentu/momen penting yang ditetapkan kreator, saat mengembara/bepergian lama, perjalanan >8 jam, atau masuk daerah baru/kota lain/wilayah lain (pemicu OR). Keseharian biasa wajah utuh; tepat 8 jam saja tidak memenuhi ambang. Jangan mengarang sanksi, detail wilayah/acara, durasi atau mekanisme pemakaian. Binding remaja dan P3 tetap terpisah. Baca `docs/062_TMU_ALL_AturanPemakaianTopengDewasa_27122026_1416.md`.

## Sanksi tanda wajah (063)
Sanksi paling ringan atas pelanggaran kewajiban topeng dewasa: tanda khusus menyerupai tato pada wajah, berciri motif khas template topeng masing-masing; semakin banyak pelanggaran, semakin penuh tanda wajah. Jumlah/tahap, lokasi/warna, permanensi, penghapusan, mekanisme pendeteksian, sanksi lebih berat dan pengecualian belum ditetapkan. Tidak otomatis menjadi ukuran moral atau berlaku pada remaja binding. Baca `docs/063_TMU_ALL_SanksiTandaWajah_27122026_1424.md`.
