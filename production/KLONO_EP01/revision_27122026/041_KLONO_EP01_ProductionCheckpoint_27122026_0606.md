# KLONO EP01 — Checkpoint produksi 27 Desember 2026
## Artefak
- 035–038: dialog canon Gemini TTS, storyboard 12 scene, contact sheet konsep, manifest baseline (dipertahankan).
- 039: [Sound voiceover timeline](039_KLONO_EP01_SoundVoiceover_Timeline_27122026.md), 4/13 audio tersedia, 9 slot belum dirender.
- 040: [Monolog Arga alternatif](040_KLONO_EP01_ArgaMonologue_27122026_0606.md), teks 12 scene, durasi target 120 detik, belum dirender.
- [Manifest audio](voiceover/KLONO_EP01_TIMELINE_120s.json) dan [paket ekspor WAV/MP3](voiceover/KLONO_EP01_VO_DRAFT_4of13_27122026.zip): empat audio individual (dua format), master WAV tepat 120 detik, master MP3, Markdown, JSON.
## Status dan QC
- Sound: Ibu, Pengawas, Sistem, Mentor berhasil; tiga profil terblokir, sembilan dialog belum tersedia. Master parsial hening pada slot yang belum direkam. Tidak ada musik, SFX ataupun MP4.
- Uji teknis format/durasi/level telah diselesaikan; audit kata, pelafalan, akting dan benturan slot perlu dilakukan sebelum lock (lihat overrun di manifest).
- Identitas suara privat, ID provider, continuation state, credential tidak diterbitkan.
- Gemini TTS diinginkan kreator sebagai workflow masa depan. Rancangan konseptual: voice registry, dialogue manifest, TTS adapter untuk dialog baru yang diizinkan, konversi WAV/MP3, normalisasi, QC, dashboard, log berseri. Belum ada integrasi API atau hasil Gemini yang diuji. Jangan memakai penyedia lain untuk mengakali pemblokiran.
- Dashboard v1.1 dan manifest 038 adalah snapshot baseline, bukan status audio terbaru; gunakan manifest 039/JSON audio untuk checkpoint ini.
- Jangan menandai tugas rekaman, video atau final QC sebagai selesai. Pertahankan semua aset dan naskah sumber.
