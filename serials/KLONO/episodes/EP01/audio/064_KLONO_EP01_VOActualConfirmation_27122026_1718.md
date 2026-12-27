# 064 — KLONO EP01 · Konfirmasi VO aktual

**27 Desember 2026, 17.18 WIB · Status: sumber VO dikonfirmasi kreator; sinkronisasi V05 dan QA ujaran belum selesai.**

Kreator mengirim MP3 dan mengidentifikasi: “ini adalah voice over EP1”. Pemeriksaan berkas sumber dan Git blob pada main `19bbf8bb7ba7ed10c3eadd5e0b27dd07dd79c468` menunjukkan byte identik dengan MP3 yang sudah diarsipkan dalam jalur extended (048). Berkas tidak digandakan atau diubah.

| Parameter | Nilai |
|---|---|
| Berkas | `arga_klono_vo_sfx_full.mp3` |
| Path sumber | `production/KLONO_EP01/revision_27122026/extended/audio/arga_klono_vo_sfx_full.mp3` |
| Durasi aktual | 516.048980 s (08:36.049) |
| Format | MP3, stereo, 44.100 Hz, 192.010 kbps |
| Ukuran | 12.385.846 byte |
| SHA-256 | `3d9b40cf2d52e2502f61d88dd353c80def1c1efb4851cad0dec1b7342088ed70` |
| Git blob SHA | `fafe0c7d75aba5179a0392b7d8c0470abb247898` |

## Guardrail produksi
- Gunakan MP3 tersebut sebagai sumber VO aktual EP01, bukan master pilot Sound 4/13 atau klaim output Gemini.
- Durasi baseline 120 detik tetap historis. V02 (144 slot/72 panel) adalah referensi visual dan timing estimatif, bukan ASR terverifikasi.
- V05 tetap arah cerita terkini; belum sinkron dengan audio. Konfirmasi sumber bukan persetujuan final edit, publikasi, transcript, cue, musik/SFX, atau keyframe.
- Lanjutkan audit dengar/ASR dan pemetaan adegan terhadap akhir EP01 V05 (Arga pingsan); jangan memotong/mengubah audio atau membuat dialog baru tanpa persetujuan kreator. Tidak ada MP4 atau aset baru.
