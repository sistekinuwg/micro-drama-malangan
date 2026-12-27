# KLONO EP01 · Extended audio-driven director lock V02
Tanggal: 27 Desember 2026, WIB. Jalur adaptasi monolog Arga, bukan penggantian baseline screenplay 120 detik.

## Artefak bertahap
- 045: naskah TTS extended 4:48 (target lama), 72 panel A–F; visual asli tersimpan di matrices.
- 046: MP3 pengguna 08:36.049, analisis aktivitas center stereo, 144 slot 3–4 detik, PDF visual; cue teks hanya estimasi, bukan transkripsi aktual.
- 047: audit panel, 8 remap, 72/72 panel terpakai, 83 render group dan 61 continuation marker; 144 interval lama dipertahankan. Prompt, negative prompt, framing, aksi dan continuity per shot. Target 16:9 1080p 25 fps; audio asli tidak diubah.
- 048: checkpoint repository, SHA-256 dan ukuran file; audio pengguna tersimpan di audio/; semua file PNG asli dipertahankan. Tidak ada video MP4, ZIP besar, API key, atau data identitas suara privat.

## Source of truth untuk produksi extended
Gunakan KLONO_EP01_DirectorLock_ShotManifest_v02.json setelah verifikasi cue VO. Jangan menggunakan timecode target 045 sebagai audio aktual. 046 tetap arsip rencana edit; 047 menjadi acuan videografi terbaru.
Jangan reset pose atau gerak kamera pada continuation, jangan mengulang handover, jangan mengubah axis atau karakter. Dua warna di D12/SYNC-070 dan topeng di F06/SYNC-111 perlu validasi dengar. Cameo keluarga matriks D dan adegan ingatan/staging keluarga perlu verifikasi canon; tidak otomatis disahkan. Jangan menandai render selesai saat hanya prompt dan referensi tersedia.
Jangan menjalankan Gemini/Sound lagi untuk menghasilkan VO ini. MP3 pengguna adalah master; silent I2V saja. No caption/hard text. Tidak ada keyframe HD atau video final baru.

## Verifikasi
Jalankan `python scripts/validate.py` dan `python production/KLONO_EP01/revision_27122026/extended/validate_extended.py` dari root. Data baseline, canon registry, dan sumber asli tidak diubah.
