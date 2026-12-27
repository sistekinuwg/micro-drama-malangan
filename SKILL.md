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
