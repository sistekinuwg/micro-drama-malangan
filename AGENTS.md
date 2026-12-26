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
