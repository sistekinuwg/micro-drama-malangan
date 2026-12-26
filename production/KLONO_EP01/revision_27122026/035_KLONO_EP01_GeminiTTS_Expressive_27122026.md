# 035 KLONO EP01 — Gemini TTS Expressive Production
**Tanggal:** 27 Desember 2026 WIB · **Status:** siap rekam (teks), belum ada audio · **Canon:** EVT-002/003, 4 tahun sebelum T0.

## Master direction
```text
You are a cinematic Indonesian dialogue director for Topeng Malangan Universe. Speak natural Indonesian as a human actor: believable breath, varied phrasing, meaningful pauses, and restrained emotion, with epic weight earned by subtext. Maintain each voice identity across clips. Never read angle-bracket directives, character names, IDs or timestamps aloud; use them as performance direction only. Speak only the exact quoted dialogue, no added words, no music, no imitation of a real person. If the interface separates style and text, place the angle-bracket content in Style instructions and only the dialogue in Text. Each speaker is generated separately; do not merge speakers into one voice.
```

Notasi `< >` adalah arahan performa, bukan jaminan tag native Gemini. Slot adalah perkiraan relatif terhadap klip, bukan timing rekaman. Efek, musik, label speaker dan arahan tidak boleh ikut terbaca.


## S01 | 000–010 detik
### KLONO-01-S01-L01 · Nara · 1.5–4.5 detik relatif
**Subteks:** Quiet, adolescent curiosity with underlying dread.
```text
<soft, anxious, intimate; slight breath before Mas; natural rising question; no melodrama>
Mas, besok terakhir, ya?
```
**Input teks bersih:** Mas, besok terakhir, ya?


## S02 | 010–020 detik
### KLONO-01-S02-L01 · Ibu · 2.0–4.8 detik relatif
**Subteks:** She is worried about her son, not lecturing.
```text
<warm, maternal, concerned; slow gentle delivery; tender on Le; tiny pause after istirahat>
Jangan lupa istirahat, Le.
```
**Input teks bersih:** Jangan lupa istirahat, Le.

### KLONO-01-S02-L02 · Arga · 5.2–7.7 detik relatif
**Subteks:** A young voice hiding fatigue, not a heroic declaration.
```text
<gentle reassurance, tired but sincere; small breath; lightly soften Bu; conversational>
Enggak apa-apa, Bu.
```
**Input teks bersih:** Enggak apa-apa, Bu.


## S03 | 020–030 detik
### KLONO-01-S03-L01 · Nara · 2.6–6.0 detik relatif
**Subteks:** The loss is real; make the realization gradual.
```text
<whispered shock; catch breath before Mas; hesitant pause; voice trembles slightly, controlled>
Mas... kepinganku hilang.
```
**Input teks bersih:** Mas... kepinganku hilang.


## S04 | 030–040 detik
### KLONO-01-S04-L01 · Arga · 2.0–5.5 detik relatif
**Subteks:** Chasing but no threat beyond the canon line.
```text
<urgent, breathless, sharply projected; stop after Berhenti; firm emphasis on bukan milikmu; not a scream>
Berhenti! Itu bukan milikmu!
```
**Input teks bersih:** Berhenti! Itu bukan milikmu!


## S05 | 040–050 detik
### KLONO-01-S05-L01 · Pelaku · 3.0–6.0 detik relatif
**Subteks:** The culprit is surrendering.
```text
<nervous, remorseful; voice lowered; small breath, pause after Mas; apology sincere>
Aku nyerah, Mas. Maaf.
```
**Input teks bersih:** Aku nyerah, Mas. Maaf.


## S06 | 050–060 detik
### KLONO-01-S06-L01 · Arga · 2.2–6.6 detik relatif
**Subteks:** Arga feels justified; avoid caricature or sadism.
```text
<indignant, public address; firm projecting voice; short pause after Lihat; restrained self-righteousness>
Lihat! Ini orang yang mengambil hak adikku.
```
**Input teks bersih:** Lihat! Ini orang yang mengambil hak adikku.


## S07 | 060–070 detik
### KLONO-01-S07-L01 · Arga · 3.2–5.7 detik relatif
**Subteks:** Confidence collapses into uncertainty.
```text
<confused, breath softens; slight disbelief; genuine rising question; almost to oneself>
Kenapa dua warna?
```
**Input teks bersih:** Kenapa dua warna?


## S08 | 070–080 detik
### KLONO-01-S08-L01 · Nara · 2.4–6.2 detik relatif
**Subteks:** Nara is grateful but unsettled by what he did.
```text
<hurt, affectionate, almost whispering; pause after Mas; gently emphasize cuma; no sobbing>
Mas... aku cuma ingin kepinganku kembali.
```
**Input teks bersih:** Mas... aku cuma ingin kepinganku kembali.


## S09 | 080–090 detik
### KLONO-01-S09-L01 · Pengawas · 3.0–5.8 detik relatif
**Subteks:** A routine ceremony, not a prophecy.
```text
<formal, clear, measured; distant public announcement; neutral authority>
Penutupan Batch dimulai.
```
**Input teks bersih:** Penutupan Batch dimulai.


## S10 | 090–100 detik
### KLONO-01-S10-L01 · Sistem · 4.0–6.2 detik relatif
**Subteks:** Name announcement; music-free and intelligible.
```text
<calm, neutral system voice; clean pronunciation; deliberate, subtle resonance; no vocal emotion>
Klono Sewandono.
```
**Input teks bersih:** Klono Sewandono.


## S11 | 100–110 detik
### KLONO-01-S11-L01 · Arga · 3.0–6.2 detik relatif
**Subteks:** Vulnerability after social rejection.
```text
<wounded, sincere, low; tiny breath at start; emphasize melindungi; let the last word soften>
Aku cuma ingin melindungi keluargaku.
```
**Input teks bersih:** Aku cuma ingin melindungi keluargaku.


## S12 | 110–120 detik
### KLONO-01-S12-L01 · Mentor · 1.7–8.0 detik relatif
**Subteks:** Epic through silence and restraint, not shouting.
```text
<deep, composed, solemn; pause after Arga; warm firmness on Berani itu baik; measured weight on tidak; humane, not villainous>
Arga. Berani itu baik. Merasa selalu benar, tidak.
```
**Input teks bersih:** Arga. Berani itu baik. Merasa selalu benar, tidak.


## QC rekaman
- Rekam terpisah per speaker dan baris. Simpan WAV/MP3 dengan ID baris; ukur durasi aktual.
- Uji apakah engine mengabaikan bracket; bila tidak, masukkan arahan di style instruction, teks literal di field Text.
- Jangan menambah dialog atau mengubah fakta canon. Jangan paksa durasi tanpa mendengar hasil.
- Master suara: target natural; level dialog konsisten, SFX sebagai lapisan terpisah.
