# 057 — Audit dan tata direktori berdasarkan cerita
Tanggal: 27 Desember 2026 WIB. Perubahan organisasi, bukan perubahan canon.

## Temuan dan keputusan
- Lima serial (RUPA, KLONO, SEK, BAP, PER), 34 episode dari lima Series Bible. 11 memiliki screenplay dan dialog baseline; 23 masih rencana.
- Screenplay, dialog master, dan produksi lama sudah dirujuk dashboard, manifest, checkpoint, serta dokumen bernomor. Pertahankan lokasi fisik baseline dan arsip agar rujukan, checksum, serta versi tidak rusak; jangan salin ulang.
- Pintu masuk fisik baru: `serials/<ID>/README.md` → `episodes/EPxx/README.md`. Setiap episode memiliki indeks status dan tautan lokal ke sumber yang benar; `db/story_directory.json` adalah registry rute untuk agent.
- Semua output **baru** spesifik cerita masuk ke `serials/<ID>/episodes/EPxx/<kategori>/` (atau `serials/<ID>/<kategori>/` untuk aset/riset lintas episode satu cerita). Kategori: screenplay, dialog, audio, storyboard, production, qc, characters, research. Jangan buat folder kosong tanpa kebutuhan. Catat path dan status. Dokumen bernomor tetap menggunakan aturan AGENTS.
- Sumber bersama (76 topeng, timeline, mekanisme evolusi, canon, referensi, aset asli) tetap terpusat di docs/db/assets/references/archive; jangan duplikasi. Dokumen silang episode dirujuk dari kedua indeks, hanya satu master.
- V05 adalah arah cerita terbaru Klono EP01/02; V02 adalah director lock historis dan MP3 asli; baseline pilot 120 detik tidak ditimpa. EP02 “Warisan Merah” ditunda tanpa renumber. Tidak mengubah timing atau membuat audio baru.
- Dashboard dan generator tetap baseline v1.1; indeks cerita baru tidak mengubah status media historis. Gunakan registry untuk status produksi yang lebih baru.

## Validasi
`python scripts/validate.py` memeriksa 76 topeng, sumber asli, manifest lama, dan struktur story-first. `python scripts/validate_story_directory.py` memeriksa kelengkapan seluruh episode, kecocokan bible, rute dan tautan relatif, status V05, serta file screenplay/dialog baseline terdaftar.
