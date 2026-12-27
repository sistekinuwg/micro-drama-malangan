# AGENTS.md · Topeng Malangan Universe
Baca README, CANON_REGISTRY, docs/001–006, database masks, global timeline, lalu bible serial dan screenplay terkait. Arsip read-only. Bahasa dokumen/dialog Indonesia atau Arekan sesuai lock; prompt teknis Inggris.
## Peran dan prosedur
1. Canon steward memeriksa ID, event, mask, fase, umur, pengetahuan karakter; catat konflik dan usul perubahan, jangan overwrite canon.
2. Writer membuat screenplay bernomor, satu dialog master; setiap scene wajib punya waktu rencana, aksi, karakter, lokasi, pose akhir dan cliffhanger.
3. Voice director menyusun VO line ID, pembicara, gaya/accent, jeda; render hanya setelah instruksi, ukur file aktual; jangan menebak durasi.
4. Visual director kunci sheet dan reference frame; prompt standalone selalu sertakan identity, anatomi mask, wardrobe, camera, lighting dan negative prompt.
5. Motion editor sinkronkan VO terlebih dahulu, klip 3–10 detik sesuai alat, konsisten arah, simpan manifest dan output; jangan unggah MP4 ke repo.
6. QC review continuity, kecocokan katalog, hak aset, durasi, transisi, lisensi musik/SFX; blok publikasi jika salah.
## Eksekusi dan penamaan
Gunakan 00x_JUDUL_EPxx_NamaFile_DDMMYYYY_HM.md untuk proses baru (dokumen baseline lama tanggal saja). Pertahankan nomor yang sudah dipakai, arsipkan versi sebelum revisi. Buka production/KLONO_EP01/manifest.json dan pilih status ready saja. Jalankan scripts/seri.py next DIR dan done DIR ID FILE. Jangan tandai aset/rekaman/video selesai jika hanya prompt. Parallelizable: episode berbeda setelah canon lock; satu writer per file. Buat branch/PR untuk perubahan, validasi python scripts/validate.py; jangan force push.

## KLONO EP01 extended (jalur alternatif)
Baca `production/KLONO_EP01/revision_27122026/extended/README.md` dan 048 checkpoint. Gunakan Director Lock V02 JSON sebagai arahan panel-to-shot; jangan mengganti baseline 120 detik atau canon. 144 shot marker, 83 render group, 61 continuation; pertahankan panel/axis/prop/mask, lanjutkan last-frame, tanpa reset pose atau lip-sync wajah polos, silent I2V. MP3 pengguna asli satu track. Cue semantik estimasi; gate validasi dengar/ASR, cameo/canon, keyframe HD, dan QC video sebelum publish. Jalankan validator extended. Jangan commit MP4/API key atau ZIP besar.

## KLONO EP01–EP02 · rejection arc V05
Baca `production/KLONO_EP01/revision_27122026/extended/rejection_arc/README.md` dan 054 terlebih dahulu untuk arah cerita terbaru. EP01 berhenti saat Arga pingsan; EP02 mengikuti usaha pelepasan hari H dan H+1 hingga mentor dan ahli gagal. Jangan lanjutkan mentor/acceptance di EP01, jangan overwrite V02 atau MP3 asli. V05 adalah rancangan 18 shot/63 s, belum sinkron VO. Jangan anggap topeng permanen, identitas tawa, nama ahli atau pengrajin sebagai canon global. Tunda Warisan Merah tanpa renumber otomatis. Jalankan validator rejection arc dan extended sebelum PR; jangan commit ZIP besar, MP4, atau API key.

## Cultural ground truth · Klono
Wajib baca `docs/055_TMU_KLONO_CulturalGroundTruth_27122026.md` sebelum menulis atau mengubah Klono. Kategori Antagonis #027 = fungsi lakon, bukan kejahatan otomatis; sifat literal katalog tetap pemberani, teguh pendirian, sombong. Pisahkan sumber Malangan dari varian Reog/Cirebon/Yogyakarta/Surakarta dan mekanisme fiksi. Jangan mengimpor Pecut Samandiman, Bantarangin, atau Singo Barong sebagai canon Arga tanpa keputusan kreator.

## Psychological character bible · Klono
Baca `docs/056_KLONO_CHAR003_PsychologicalCharacterBible_27122026.md` dengan 055 sebagai guardrail adaptasi. Pertahankan autonomy, rasa malu vs rasa bersalah, reaktansi dan self-discrepancy sebagai lensa penulisan, bukan diagnosis. EP01 berhenti pingsan; EP02 gagal melepas. Jangan memperlakukan proses psikologi sebagai tahap pasti atau binding sebagai hukuman yang layak.

## Story-first directory (057)
Mulai dari `serials/README.md`, pilih serial/episode di `db/story_directory.json`, lalu baca indeks episode. Output baru masuk ke `serials/<ID>/episodes/EPxx/<kategori>/` (screenplay, dialog, audio, storyboard, production, qc, characters, research); gunakan kategori relevan dan nomor dokumen sesuai aturan. Aset satu cerita lintas episode masuk ke `serials/<ID>/<kategori>/`. Referensi baseline tetap pada path lama, tanpa duplikasi; materi bersama tetap terpusat. Registrasikan setiap output baru dan statusnya. Jalankan validator story directory.

## Canon System dan filosofi wajah (058)
System menentukan hasil akhir usaha dan rapalan pengharapan; manusia bukan pencipta dirinya sendiri. Wajah utuh dewasa hasil perkembangan yang ditetapkan System, bukan hadiah topeng semata. Anak/remaja pre-mask mata dan mulut stickman; karakter dewasa normal fitur wajah utuh yang dipengaruhi template. Arah kreator 058 mengungguli versi lama yang konflik. Jangan mengarang mekanisme, rapalan, atau keputusan System. Baca `docs/058_TMU_ALL_SystemPengharapanFilosofiWajah_27122026_1337.md` serta `serials/KLONO/characters/059_KLONO_ALL_CharacterSheetRevisi_27122026_1337.md` sebelum menulis/menghasilkan aset; pertahankan state, timeline, katalog, dan aset historis.

Di dalam universe, para pemuka dan ahli juga menyebut System sebagai “Sing Kuwoso” atau “Maha Kuasa”. Sebutan ini adalah istilah in-world yang ditetapkan kreator; bukan konfirmasi identitas, hakikat, asal-usul System, atau klaim teologis tentang dunia nyata.

## Ground truth MASK-019 (060)
Baca `docs/060_TMU_MASK019_DewiKiliSuciGroundTruth_27122026_1352.md` sebelum mengembangkan Dewi Kili Suci/Ibu Arga. Pisahkan prasasti (identitas Sanggramawijaya diperdebatkan), tradisi Kediri, lakon Adege Kadiri, dan fiksi. MASK-019 telah dikunci sebagai template CHAR-007 melalui 061; jangan mengubah CAN-009/masks tanpa penetapan kreator. Foto katalog otoritatif untuk anatomi; concept sheet bukan busana historis.

## 061 — Canon lock Ibu Arga
CHAR-007 = MASK-019 Dewi Kili Suci, keputusan kreator 27 Desember 2026. Wajah dewasa normal utuh, bukan topeng fisik. Sumber keputusan: `serials/KLONO/characters/061_KLONO_CHAR007_DewiKiliSuciCanonLock_27122026_1406.md`. Tidak mengunci nama pribadi/masa lalu/rapalan/kemampuan baru.

## Aturan topeng dewasa (062)
Orang dewasa bertemplate wajib mengenakan topeng identitas pada acara tertentu/momen penting yang ditetapkan kreator, saat mengembara/bepergian lama, perjalanan >8 jam, atau masuk daerah baru/kota lain/wilayah lain (pemicu OR). Keseharian biasa wajah utuh; tepat 8 jam saja tidak memenuhi ambang. Jangan mengarang sanksi, detail wilayah/acara, durasi atau mekanisme pemakaian. Binding remaja dan P3 tetap terpisah. Baca `docs/062_TMU_ALL_AturanPemakaianTopengDewasa_27122026_1416.md`.

## Sanksi tanda wajah (063)
Sanksi paling ringan atas pelanggaran kewajiban topeng dewasa: tanda khusus menyerupai tato pada wajah, berciri motif khas template topeng masing-masing; semakin banyak pelanggaran, semakin penuh tanda wajah. Jumlah/tahap, lokasi/warna, permanensi, penghapusan, mekanisme pendeteksian, sanksi lebih berat dan pengecualian belum ditetapkan. Tidak otomatis menjadi ukuran moral atau berlaku pada remaja binding. Baca `docs/063_TMU_ALL_SanksiTandaWajah_27122026_1424.md`.
