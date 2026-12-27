# MEMORY · checkpoint 26 Desember 2026
- Sumber dua ZIP, katalog dan lima referensi tambahan diarsipkan; aset CHAR-001–005 asli.
- Baseline: 76 template, 6 golongan, 3 jalur TR-01/02/03. Raka #03; Arga adalah Klono CHAR-003, usia 16 pilot / 20 T0.
- Universe independen; 5 serial, 34 episode rencana (6+10+6+6+6); 10 screenplay Klono, pilot detail 12×10, sisanya 6×10 draft.
- Status: teks dokumentasi tersedia. Media baru = belum dibuat. Wajah polos versi source sheet mungkin berbeda; referensi aktif harus diperiksa. Nama mentor, identitas sekunder Raka, tanggal dunia belum disahkan.
- Berikut: review budaya/hak publikasi, approve canon, lock asset baru CHAR-006–014 dan lokasi KLONO, rekam VO; ukur; render reference frames/klip; QC.
- Tidak ada unggahan MP4; jangan mengubah JPG lama, jangan commit credential.

- Dashboard produksi snapshot v1.1: 34 episode, 11 sumber screenplay (10 Klono + 1 Rupa), 71 baris dialog, 72 adegan, 85 tugas; belum ada rekaman. Lihat dashboard/index.html dan dialogs/; regenerasi via scripts/build_dashboard.py.
- 27 Desember 2026: KLONO EP01 expressive Gemini TTS (13 dialog canon), storyboard sinematik 12 klip, dan visual contact sheet 12 panel tersedia di production/KLONO_EP01/revision_27122026. Ini adalah konsep/arah produksi; audio, frame individual, dan video tetap belum dibuat. Gunakan file 035 sebagai arahan performa aktif; screenplay tetap satu sumber dialog.

- Checkpoint 27 Desember 2026: empat dialog canon (Ibu, Pengawas, Sistem, Mentor) berhasil dirender Sound sebagai draft; sembilan dialog tidak tersedia karena pembuatan tiga profil terblokir. Master 120 detik parsial, WAV/MP3 individual, manifest dan paket ekspor tersedia di `production/KLONO_EP01/revision_27122026/voiceover/`. Audit pendengaran tertunda. Identitas suara privat/continuation tidak diterbitkan. Monolog Arga 12 scene disimpan sebagai alternatif teks (040), bukan canon baru atau audio. Gemini TTS untuk workflow masa depan baru rancangan konseptual. Gunakan 041–042 dan timeline audio sebagai checkpoint terbaru; baseline dashboard/manifest tetap historis.

- 27 Desember 2026: adapter Gemini 3.8 Flash TTS (v1beta) di `production/KLONO_EP01/revision_27122026/gemini_api/`, checkpoint 043. Empat preset suara provisional untuk empat line eligible; sembilan held tidak dikirim ke API. Uji offline lulus 3/3, validator universe PASS. Belum ada key/live call/audio Gemini. CLI plan, render dengan --execute, dan assemble dengan --approved; jangan commit key atau output lokal.

- 27 Desember 2026: kreator mengizinkan Free Tier; model metadata Gemini HTTP 200, permintaan generasi Ibu HTTP 403. Batch berhenti; tiga eligible lain dan sembilan held tidak dikirim. Tidak ada WAV/MP3 Gemini baru; tidak ada aktivasi billing. Catatan 044 dan journal sanitasi; jangan mengulang otomatis.

- 27 Desember 2026 — Extended Arga: 045 target 4:48 (72 panel), 046 MP3 pengguna 08:36.049 (144 slot, waveform-based; cue estimasi), 047 Director Lock V02 (72/72 panel, 83 render group, 61 continuation, 8 remap). 048 checkpoint di `production/KLONO_EP01/revision_27122026/extended/`. MP3 pengguna dipertahankan apa adanya; bukan audio baru Gemini/Sound. 25 fps / 1080p target, keyframe HD maupun video belum dihasilkan. Validasi ujaran dan cameos/canon sebelum produksi. Baseline canon 120 detik tidak berubah.

- 27 Desember 2026 — Arah kreator KLONO EP01–EP02 V05: kondensat abstrak P1 terurai ke aperture, tawa raksasa, mahkota sedikit terlihat dan Arga melarikan diri; satu mask mengejar, binding paksa, Arga melawan sampai berkeringat, gagal melepas/merusak topeng, pingsan sebagai penutup EP01. EP02 hari H dan H+1 mencari bantuan, mentor lalu ahli, keduanya tak dapat melepas. Lihat 049–054 dalam `production/KLONO_EP01/revision_27122026/extended/rejection_arc/`. V03/V04 dan V02 historis tetap; aset 9 PNG asli generasi. V05 editorial 18 slot/63 s, belum sinkron; master audio 08:36.049 tetap asli; audio baru belum ada. Warisan Merah tertunda, episode lain dan canon global tidak diubah.

- 27 Desember 2026 — Kreator memperbarui ground truth Klono dari tradisi Jawa. Dokumen 055 dan `db/klono_cultural_ground_truth.json` mencatat audit; #027 tetap Antagonis, pemberani, teguh pendirian, sombong. Klono bukan identitas jahat otomatis; penolakan Arga adalah perspektif tokoh. Reog/daerah lain pembanding, pusaka belum canon. V05 tidak diubah.

- 27 Desember 2026 — 056 psychological bible CHAR-003: self-discrepancy, disonansi moral, reaktansi kehilangan kebebasan, shame/guilt dan perkembangan identitas remaja. Long-term arc usulan, tidak mengubah V05/055 atau canon. JSON `db/klono_psychological_character_bible.json`.

- 27 Desember 2026 — layout 057: 5 serial / 34 folder episode, indeks dan registry rute. Output baru berdasarkan cerita/episode; baseline dan aset asli tetap di path historis. EP01/EP02 Klono ikuti arah V05, bukan status dashboard baseline.

## Canon System dan filosofi wajah (058)
System menentukan hasil akhir usaha dan rapalan pengharapan; manusia bukan pencipta dirinya sendiri. Wajah utuh dewasa hasil perkembangan yang ditetapkan System, bukan hadiah topeng semata. Anak/remaja pre-mask mata dan mulut stickman; karakter dewasa normal fitur wajah utuh yang dipengaruhi template. Arah kreator 058 mengungguli versi lama yang konflik. Jangan mengarang mekanisme, rapalan, atau keputusan System. Baca `docs/058_TMU_ALL_SystemPengharapanFilosofiWajah_27122026_1337.md` serta `serials/KLONO/characters/059_KLONO_ALL_CharacterSheetRevisi_27122026_1337.md` sebelum menulis/menghasilkan aset; pertahankan state, timeline, katalog, dan aset historis.

Di dalam universe, para pemuka dan ahli juga menyebut System sebagai “Sing Kuwoso” atau “Maha Kuasa”. Sebutan ini adalah istilah in-world yang ditetapkan kreator; bukan konfirmasi identitas, hakikat, asal-usul System, atau klaim teologis tentang dunia nyata.

- 27 Desember 2026 — 060: ground truth Dewi Kili Suci (MASK-019), nilai nastiti, nyagah katyun, tumemen ing sedya dalam lakon Adege Kadiri. Foto asli katalog dan sheet konsep terdaftar; host Ibu saat 060 masih rekomendasi; penetapan kreator 061 kemudian mengunci MASK-019. Baca `docs/060_TMU_MASK019_DewiKiliSuciGroundTruth_27122026_1352.md`.

## 061 — Canon lock Ibu Arga
CHAR-007 = MASK-019 Dewi Kili Suci, keputusan kreator 27 Desember 2026. Wajah dewasa normal utuh, bukan topeng fisik. Sumber keputusan: `serials/KLONO/characters/061_KLONO_CHAR007_DewiKiliSuciCanonLock_27122026_1406.md`. Tidak mengunci nama pribadi/masa lalu/rapalan/kemampuan baru.

## Aturan topeng dewasa (062)
Orang dewasa bertemplate wajib mengenakan topeng identitas pada acara tertentu/momen penting yang ditetapkan kreator, saat mengembara/bepergian lama, perjalanan >8 jam, atau masuk daerah baru/kota lain/wilayah lain (pemicu OR). Keseharian biasa wajah utuh; tepat 8 jam saja tidak memenuhi ambang. Jangan mengarang sanksi, detail wilayah/acara, durasi atau mekanisme pemakaian. Binding remaja dan P3 tetap terpisah. Baca `docs/062_TMU_ALL_AturanPemakaianTopengDewasa_27122026_1416.md`.

## Sanksi tanda wajah (063)
Sanksi paling ringan atas pelanggaran kewajiban topeng dewasa: tanda khusus menyerupai tato pada wajah, berciri motif khas template topeng masing-masing; semakin banyak pelanggaran, semakin penuh tanda wajah. Jumlah/tahap, lokasi/warna, permanensi, penghapusan, mekanisme pendeteksian, sanksi lebih berat dan pengecualian belum ditetapkan. Tidak otomatis menjadi ukuran moral atau berlaku pada remaja binding. Baca `docs/063_TMU_ALL_SanksiTandaWajah_27122026_1424.md`.


- 27 Desember 2026 — 064: kreator mengonfirmasi `arga_klono_vo_sfx_full.mp3` sebagai VO aktual EP01. Git blob dan SHA-256 identik dengan arsip extended 048; 516.049 s. Tidak ada audio baru/duplikat. V05 belum sinkron, QA ujaran dan publikasi belum disetujui. [Catatan](serials/KLONO/episodes/EP01/audio/064_KLONO_EP01_VOActualConfirmation_27122026_1718.md)
