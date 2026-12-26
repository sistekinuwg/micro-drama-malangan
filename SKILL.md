---
name: topeng-malangan-universe
description: Produksi agentic micro-drama Topeng Malangan dengan canon, 76 mask, timeline, dan continuity ledger.
---
# Workflow
Baca AGENTS.md, SOUL.md, MEMORY.md, CANON_REGISTRY.md; cari mask ID di db/masks.json, event di docs/004, host di docs/006. Pilih episode hanya jika dependensi canon valid. Jalankan python scripts/validate.py. Untuk produksi pilot lanjutkan manifest pada production/KLONO_EP01. Gunakan scripts/seri.py untuk refresh/mark done (dengan hasil nyata). Buat file serial baru tanpa overwrite nomor lama, masukkan dialog master, shots dengan urutan waktu, prompt Inggris per shot, reference frame identity, rencana audio, cek kontinuitas, catat status. Hasil media hanya done bila file aktual dan QC ada. Jika layanan generasi tidak tersedia, keluarkan prompt dan catat blocker. Catat perubahan canon dalam MEMORY dan registry; minta persetujuan untuk perubahan penting.
