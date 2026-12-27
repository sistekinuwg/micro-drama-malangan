# TOPENG MALANGAN UNIVERSE
**WEALTH SPRING AI** | draft canon v1.0 | 26 Desember 2026
Universe fantasi urban berbasis katalog 76 topeng Malangan. Lima perspektif, satu timeline, 34 episode direncanakan. 10 screenplay Klono tersedia; EP1 adalah pilot 120 detik. Bukan dokumentasi ritual nyata.
## Start here
- **[Direktori cerita & episode](serials/README.md)** — mulai dari 5 serial / 34 episode; [story registry](db/story_directory.json), [aturan organisasi](docs/057_TMU_ALL_StoryDirectoryAudit_27122026.md).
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
Template dan data budaya bersumber dari file pengguna; © masing-masing pemegang hak. Jangan menganggap dokumen referensi dan foto memiliki lisensi terbuka. Mohon tinjau izin sebelum distribusi lebih lanjut. Empat VO pilot sudah dirender sebagai draft parsial (lihat checkpoint terbaru); video belum tersedia. Tidak ada MP4 di repository.

## Dashboard produksi & dialog
- [Dashboard offline](dashboard/index.html) — unduh HTML, buka di browser; snapshot tanpa server, filter dan ekspor dialog.
- [Dialog VO 11 episode](dialogs/) — Markdown berseri, [JSON](dialogs/dialogue.json), [CSV](dialogs/dialogue.csv); teks bersumber dari screenplay, bukan rekaman.
- Jalankan `python scripts/build_dashboard.py` setelah perubahan naskah / manifest, lalu buka `dashboard/index.html`. Tidak ada sinkronisasi runtime, tidak mengubah canon atau menandai media selesai.

### Produksi aktif · KLONO EP01 (27 Desember 2026)
- [Gemini TTS expressive](production/KLONO_EP01/revision_27122026/035_KLONO_EP01_GeminiTTS_Expressive_27122026.md)
- [Storyboard cinematic + prompt S01–S12](production/KLONO_EP01/revision_27122026/036_KLONO_EP01_StoryboardCinematic_27122026.md)
- [Visual contact sheet](production/KLONO_EP01/revision_27122026/037_KLONO_EP01_StoryboardContactSheet_27122026.png)
- [Input Gemini TTS JSON](production/KLONO_EP01/revision_27122026/gemini_tts_lines.json). Notasi angle bracket untuk arahan performa, bukan teks lisan. Pada baseline ini audio belum direkam; status terbaru ada di checkpoint berikut. Frame individual belum dirender.

### Checkpoint produksi audio dan monolog · 27 Desember 2026
- [039 — Timeline Sound VO (4/13)](production/KLONO_EP01/revision_27122026/039_KLONO_EP01_SoundVoiceover_Timeline_27122026.md)
- [040 — Monolog Arga alternatif (draft teks, 120 detik)](production/KLONO_EP01/revision_27122026/040_KLONO_EP01_ArgaMonologue_27122026_0606.md)
- [041 — Checkpoint produksi & QC](production/KLONO_EP01/revision_27122026/041_KLONO_EP01_ProductionCheckpoint_27122026_0606.md)
- [042 — Manifest checkpoint & SHA-256](production/KLONO_EP01/revision_27122026/042_KLONO_EP01_CheckpointManifest_27122026_0606.json)
- [Paket audio WAV/MP3 + master 120 detik (ZIP)](production/KLONO_EP01/revision_27122026/voiceover/KLONO_EP01_VO_DRAFT_4of13_27122026.zip) · [Timeline JSON](production/KLONO_EP01/revision_27122026/voiceover/KLONO_EP01_TIMELINE_120s.json)
- Status: 4/13 dialog canon dirender di Sound; 9 belum dirender, master parsial. Monolog Arga masih teks; Gemini API baru konsep, belum terintegrasi. Dashboard v1.1 merupakan snapshot baseline. Audio belum lulus pemeriksaan pendengaran; tidak ada video baru.

### Gemini API integration · 27 Desember 2026
- [043 — Integrasi Gemini API KLONO EP01](production/KLONO_EP01/revision_27122026/043_KLONO_EP01_GeminiAPIIntegration_27122026.md)
- [Panduan setup dan CLI](production/KLONO_EP01/revision_27122026/gemini_api/README.md) · [Voice registry](production/KLONO_EP01/revision_27122026/gemini_api/voice_registry.json)
- Adapter dan uji offline tersedia; API live belum diuji. Rencana 13 slot, 4 eligible dan 9 held dari blok Sound sebelumnya. Tidak ada audio Gemini baru. Master assembly memerlukan review dan menolak audio yang melampaui slot.

- [044 — Gemini live checkpoint](production/KLONO_EP01/revision_27122026/044_KLONO_EP01_GeminiLiveCheckpoint_27122026.md): model metadata HTTP 200; first eligible generation HTTP 403, zero Gemini audio, batch stopped without retry; no billing setup.

### Produksi extended Arga · Director Lock V02 (27 Desember 2026)
- [Jalur produksi extended](production/KLONO_EP01/revision_27122026/extended/) · [048 checkpoint](production/KLONO_EP01/revision_27122026/extended/048_KLONO_EP01_ExtendedCheckpoint_27122026_0738.md). MP3 pengguna 08:36.049 asli, berbeda dari master parsial 120 detik; 144 slot, 72 panel, 83 render group.
- [047 Director Lock](production/KLONO_EP01/revision_27122026/extended/047_KLONO_EP01_DirectorLock_Videography_27122026.md) · [PDF visual](production/KLONO_EP01/revision_27122026/extended/KLONO_EP01_DirectorLock_VisualStoryboard_v02.pdf) · [Current manifest](production/KLONO_EP01/revision_27122026/extended/KLONO_EP01_DirectorLock_ShotManifest_v02.json). 8 remap panel; timing 046 tetap. Cue ujaran belum ASR/dengar terverifikasi, cameo/canon perlu review, keyframe HD/klip belum dirender. Baseline 120 detik tetap historis dan tidak diubah.

### Revisi cerita extended KLONO EP01–EP02 · V05 (27 Desember 2026)
- [Portal, transformasi paksa, penolakan dan cliffhanger](production/KLONO_EP01/revision_27122026/extended/rejection_arc/) — dokumen 049–054, 9 PNG asli generasi, patch V03/V04/V05; 18 shot / 63 s usulan klimaks.
- [EP01: penutup Arga pingsan](production/KLONO_EP01/revision_27122026/extended/rejection_arc/051_KLONO_EP01_Cliffhanger_Rejection_V05_27122026.md) · [EP02: Topeng yang Tak Bisa Dilepas](production/KLONO_EP01/revision_27122026/extended/rejection_arc/052_KLONO_EP02_TopengYangTakBisaDilepas_27122026.md) · [draft Gemini TTS](production/KLONO_EP01/revision_27122026/extended/rejection_arc/053_KLONO_EP01_EP02_GeminiTTS_ClosingDraft_27122026.md).
- Arah cerita terbaru; V02 dan MP3 asli tetap referensi audio historis. Timing V05 belum sinkron, belum ada audio/SFX baru; HD keyframes, QC dan keputusan penomoran episode menunggu review. Baseline canon dan sumber asli tidak ditimpa.

### Ground truth budaya Klono · 27 Desember 2026
- [055 — Klono cultural ground truth](docs/055_TMU_KLONO_CulturalGroundTruth_27122026.md) · [JSON](db/klono_cultural_ground_truth.json). Katalog Malangan adalah sumber utama; Reog, Cirebon, Yogyakarta dan Surakarta pembanding. Antagonis adalah peran lakon, bukan nasib moral Arga. V05 tetap berlaku.

### Psychological Character Bible · KLONO
- [056 — Psychological Character Bible Arga](docs/056_KLONO_CHAR003_PsychologicalCharacterBible_27122026.md) · [JSON](db/klono_psychological_character_bible.json). Interpretasi naratif, bukan diagnosis atau perubahan canon. V05, 055, aset, dan VO tetap.

## Ketetapan kreator terbaru (27 Desember 2026)
- [058 — System, usaha, rapalan pengharapan, filosofi wajah](docs/058_TMU_ALL_SystemPengharapanFilosofiWajah_27122026_1337.md)
- [059 — Character sheets Arga, Nara, Ibu](serials/KLONO/characters/059_KLONO_ALL_CharacterSheetRevisi_27122026_1337.md)
- [Registry visual](db/character_visual_revisions.json) · [Canon registry](db/canon_registry.json).

- [060 — Dewi Kili Suci #019: ground truth sejarah, lakon, dan visual](docs/060_TMU_MASK019_DewiKiliSuciGroundTruth_27122026_1352.md) · [data ground truth](db/dewi_kili_suci_ground_truth.json).

## 061 — Canon lock Ibu Arga
CHAR-007 = MASK-019 Dewi Kili Suci, keputusan kreator 27 Desember 2026. Wajah dewasa normal utuh, bukan topeng fisik. Sumber keputusan: `serials/KLONO/characters/061_KLONO_CHAR007_DewiKiliSuciCanonLock_27122026_1406.md`. Tidak mengunci nama pribadi/masa lalu/rapalan/kemampuan baru.

- [062 — Aturan pakaian topeng dewasa](docs/062_TMU_ALL_AturanPemakaianTopengDewasa_27122026_1416.md) · [registry machine-readable](db/adult_mask_usage.json).

- [063 — Sanksi akumulasi tanda wajah](docs/063_TMU_ALL_SanksiTandaWajah_27122026_1424.md) · [registry machine-readable](db/adult_mask_usage.json).
