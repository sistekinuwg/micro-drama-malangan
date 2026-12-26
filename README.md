# TOPENG MALANGAN UNIVERSE
**WEALTH SPRING AI** | draft canon v1.0 | 26 Desember 2026
Universe fantasi urban berbasis katalog 76 topeng Malangan. Lima perspektif, satu timeline, 34 episode direncanakan. 10 screenplay Klono tersedia; EP1 adalah pilot 120 detik. Bukan dokumentasi ritual nyata.
## Start here
- [AGENTS.md](AGENTS.md), [SOUL.md](SOUL.md), [MEMORY.md](MEMORY.md), [SKILL.md](SKILL.md)
- [Canon registry](CANON_REGISTRY.md)
- [Master universe bible](docs/001_TMU_ALL_MasterUniverseBible_26122026.md)
- [Audit sumber](docs/002_TMU_ALL_SourceAudit_26122026.md), [Database 76 topeng](docs/003_TMU_ALL_CharacterDatabase76_26122026.md) ([JSON](db/masks.json), [CSV](db/masks.csv))
- [Timeline](docs/004_TMU_ALL_GlobalTimeline_26122026.md), [Evolusi](docs/005_TMU_ALL_MechanismEvolution_26122026.md), [Character & style lock](docs/006_TMU_ALL_CharacterAndStyleLock_26122026.md)
- [Rupa](serials/RUPA), [Klono](serials/KLONO), [Sekartaji](serials/SEK), [Bapang](serials/BAP), [Peralihan](serials/PER).
- [Pilot Klono](serials/KLONO/012_KLONO_EP01_Screenplay_26122026.md), [manifest agentic](production/KLONO_EP01/manifest.json)
- [Register referensi](docs/023_TMU_ALL_ReferenceRegister_26122026.md), [Referensi](references), [Aset asli](assets/original), [Arsip sumber](archive).
 
## Jalankan
Python 3.10+ (stdlib): `python scripts/validate.py`; `python scripts/seri.py next production/KLONO_EP01`.
Template dan data budaya bersumber dari file pengguna; © masing-masing pemegang hak. Jangan menganggap dokumen referensi dan foto memiliki lisensi terbuka. Mohon tinjau izin sebelum distribusi lebih lanjut. Artefak baru belum tersedia untuk VO atau video. Tidak ada MP4 di repository.

## Dashboard produksi & dialog
- [Dashboard offline](dashboard/index.html) — unduh HTML, buka di browser; snapshot tanpa server, filter dan ekspor dialog.
- [Dialog VO 11 episode](dialogs/) — Markdown berseri, [JSON](dialogs/dialogue.json), [CSV](dialogs/dialogue.csv); teks bersumber dari screenplay, bukan rekaman.
- Jalankan `python scripts/build_dashboard.py` setelah perubahan naskah / manifest, lalu buka `dashboard/index.html`. Tidak ada sinkronisasi runtime, tidak mengubah canon atau menandai media selesai.

### Produksi aktif · KLONO EP01 (27 Desember 2026)
- [Gemini TTS expressive](production/KLONO_EP01/revision_27122026/035_KLONO_EP01_GeminiTTS_Expressive_27122026.md)
- [Storyboard cinematic + prompt S01–S12](production/KLONO_EP01/revision_27122026/036_KLONO_EP01_StoryboardCinematic_27122026.md)
- [Visual contact sheet](production/KLONO_EP01/revision_27122026/037_KLONO_EP01_StoryboardContactSheet_27122026.png)
- [Input Gemini TTS JSON](production/KLONO_EP01/revision_27122026/gemini_tts_lines.json). Notasi angle bracket untuk arahan performa, bukan teks lisan. Audio belum direkam, frame individual belum dirender.
