# KLONO EP01 - 047 Director Lock | Panel-to-shot
**Versi 02 | 27 Desember 2026 | 144 shot / 72 panel | 08:36.049 | 16:9 1080p / 25 fps**

Status: arahan teknis telah diaudit terhadap enam matriks asli; belum final render dan belum validasi ujaran bertimestamp. VO MP3 tetap persis sama. Timecode dari 046 tetap. Revisi ini adalah versi baru, bukan overwrite.

## 1. Kunci videografi wajib
- Panel yang ditentukan adalah acuan first-frame dan komposisi. Framing, arah pandang, screen direction, level kamera, prop, pencahayaan, dan siluet harus mengikuti panel. Jangan orbit, mirror, whip pan, rotasi, zoom snap, shakiness, atau mengarang angle tambahan.
- 1 shot = 1 arah kamera utama, 1 aksi karakter sederhana; parallax/latar kecil. Kamera LOCK, PUSH, PULL, TRACK sesuai panel; gerakan 0–6% kumulatif per render group, bukan setiap klip.
- 25 fps, 1920×1080 16:9 target. Cut frame absolut dibulatkan ke frame terdekat, akhir dibulatkan ke atas (video 516.08 s, padding akhir ~31 ms), MP3 516.049 s tak diubah.
- Semua karakter bermuka polos sebelum mask, no added mouth/eyes/lip-sync. Topeng adalah bentuk kaku, tidak berkedip, gigi/mata tidak bergerak. Mentor berbeda dari Arga.
- Tidak ada hard text, caption, logo atau watermark tambahan, efek baru, SFX/audio hasil I2V. Animasi senyap, original VO/SFX master dipasang satu kali dari nol.
- Jaga axis 180°; E05 menunjukkan Nara kiri/Arga kanan, E06 insert handover menjadi neutral bridge sebelum E07/E08 reverse dengan Nara kanan. Jangan mirror panel.
- Kepingan tunggal kaku; pouch kosong di B09, C11 diambil sekali, E06 diserahkan sekali, setelah E06 tetap bersama Nara. Jangan ulang action.
- D12 baru digunakan pada transisi dua warna (SYNC-070, estimasi) dan F06 di SYNC-111 setelah cue nama dipastikan. Tidak ada morph atau topeng sebelum F06.
- Matriks D (terutama D04/D05/D08/D10 dan E09 memori): cameo Ibu/Nara perlu koreksi canon melalui keyframe yang disetujui; jangan otomatis mengesahkan cameo. F01/F09 family staging perlu cek canon; F09 sebagai visual ingatan subjektif.
- Frame panel 480×270 approx. hanya reference; buat keyframe HD yang mempertahankan komposisi, jangan klaim upscale sebagai gambar baru.

## 2. Kebijakan render group (83 group)
Panel sama berurutan berarti kesinambungan, bukan potongan kamera fiktif. Clip berikutnya mulai dari last frame clip sebelumnya dengan camera progress kumulatif, pose dan lingkungan stabil. Jika tool tidak mendukung extension, render long take/hold dari keyframe dan bagi marker edit; jangan melakukan loop gestur atau reset. Gunakan handles dan trim tanpa mengubah durasi master.

## 3. Perubahan panel (timecode tetap)
| Shot | Panel lama | Panel baru | Alasan |
|---|---|---|---|
| SYNC-025 | B07 | B06 | Establish rainy market before Nara approaches |
| SYNC-029 | B11 | B10 | Listen to Nara before anger insert |
| SYNC-039 | C04 | C05 | Anger reaction after pointing |
| SYNC-047 | C10 | C09 | Questioning beat before surrender |
| SYNC-048 | C11 | C10 | Surrender and apology before retrieving fragment |
| SYNC-057 | D05 | D06 | Low-angle self-centering posture on Aku |
| SYNC-069 | D12 | D11 | No two rings yet on pride beat |
| SYNC-070 | E01 | D12 | Two rings first appear on transition to supernatural beat |

## 4. Shot-by-shot direction / prompt
Cue VO ditulis sebagai estimasi naskah berdasarkan waveform, bukan hasil ASR. Visual guide tidak boleh dinyatakan audio-sync terverifikasi sampai editor mendengar MP3.

### SYNC-001 | 00:00:00.000 - 00:00:03.160 | 3.160s | A01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 1, col 1; EXT-001.
- Framing: MCU seated / low angle. Composition: Arga center-left, knees foreground; slanted door frame left, rain behind.
- Cue VO (estimasi): Aku bukan orang jahat.
- Kamera: subtle digital push-in; scale change 0.00% → 3.00% over this segment, cumulative within RG-001 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One shallow inhale, shoulders settle, chin held; rain falls vertically beyond doorway; perform one gesture only across this render group, then hold.
- Guardrail: Keep both knees in frame, no head turn or eyes/mouth
- Continuity: RG-001 segment 1/1; approved independent 16:9 keyframe matching panel composition; OPEN on referenced panel.
- Frame range (25fps, exclusive out): 0 - 79.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A01 (MCU seated / low angle). Preserve exact composition: Arga center-left, knees foreground; slanted door frame left, rain behind. Camera: subtle digital push-in; scale change 0.00% → 3.00% over this segment, cumulative within RG-001 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One shallow inhale, shoulders settle, chin held; rain falls vertically beyond doorway; perform one gesture only across this render group, then hold. Panel constraints: Keep both knees in frame, no head turn or eyes/mouth. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.160 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-002 | 00:00:03.160 - 00:00:06.900 | 3.740s | A02
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 1, col 2; EXT-002.
- Framing: CU profile / eye level. Composition: Arga left looking screen-right at lit window; raised hand foreground right.
- Cue VO (estimasi): Setidaknya... dulu aku percaya begitu. Aku
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-002 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Fingers relax slightly; light through window remains warm; dust motes subtle; perform one gesture only across this render group, then hold.
- Guardrail: Do not turn to front or change hand pose abruptly
- Continuity: RG-002 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 79 - 172.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A02 (CU profile / eye level). Preserve exact composition: Arga left looking screen-right at lit window; raised hand foreground right. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-002 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Fingers relax slightly; light through window remains warm; dust motes subtle; perform one gesture only across this render group, then hold. Panel constraints: Do not turn to front or change hand pose abruptly. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.740 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-003 | 00:00:06.900 - 00:00:10.580 | 3.680s | A03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 1, col 3; EXT-003.
- Framing: MS two-shot / eye level. Composition: Arga screen-left, Nara screen-right under cloth above heads; wet lane extends behind.
- Cue VO (estimasi): selalu berpikir, orang baik adalah orang yang berani membela
- Kamera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 2.00% over this segment, cumulative within RG-003 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One slow shared walking cycle; cloth edges sway, rain remains outside cover; perform one gesture only across this render group, then hold.
- Guardrail: Hands remain supporting same cloth, no crossing or swapping sides
- Continuity: RG-003 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 172 - 264.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A03 (MS two-shot / eye level). Preserve exact composition: Arga screen-left, Nara screen-right under cloth above heads; wet lane extends behind. Camera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 2.00% over this segment, cumulative within RG-003 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One slow shared walking cycle; cloth edges sway, rain remains outside cover; perform one gesture only across this render group, then hold. Panel constraints: Hands remain supporting same cloth, no crossing or swapping sides. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.680 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-004 | 00:00:10.580 - 00:00:14.200 | 3.620s | A04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 2, col 1; EXT-004.
- Framing: OTS rear MCU / eye level. Composition: Back of Arga on left, street vanishing point center-right, distant pedestrians.
- Cue VO (estimasi): mereka yang disayanginya. Orang yang tidak tinggal diam ketika
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-004 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga angles head slightly toward street; rain and distant silhouettes move slowly; perform one gesture only across this render group, then hold.
- Guardrail: Do not cut to his face or invent an event in street
- Continuity: RG-004 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 264 - 355.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A04 (OTS rear MCU / eye level). Preserve exact composition: Back of Arga on left, street vanishing point center-right, distant pedestrians. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-004 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga angles head slightly toward street; rain and distant silhouettes move slowly; perform one gesture only across this render group, then hold. Panel constraints: Do not cut to his face or invent an event in street. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-005 | 00:00:14.200 - 00:00:17.820 | 3.620s | A04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 2, col 1; EXT-004.
- Framing: OTS rear MCU / eye level. Composition: Back of Arga on left, street vanishing point center-right, distant pedestrians.
- Cue VO (estimasi): melihat ketidakadilan. Dan aku...
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-004 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Do not cut to his face or invent an event in street
- Continuity: RG-004 segment 2/2; last approved frame of SYNC-004 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 355 - 446.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A04 (OTS rear MCU / eye level). Preserve exact composition: Back of Arga on left, street vanishing point center-right, distant pedestrians. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-004 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Do not cut to his face or invent an event in street. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-004 (same panel/layout).

### SYNC-006 | 00:00:17.820 - 00:00:21.480 | 3.660s | A05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 2, col 2; EXT-005.
- Framing: WS rear two-shot / eye level. Composition: Arga left taller and Nara right, both walking away toward warm house centered.
- Cue VO (estimasi): ingin menjadi orang seperti
- Kamera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 1.58% over this segment, cumulative within RG-005 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Walk away slowly; bag straps follow motion; rain/ground reflections continue; perform one gesture only across this render group, then hold.
- Guardrail: Do not reverse travel, do not cross character positions
- Continuity: RG-005 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 446 - 537.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A05 (WS rear two-shot / eye level). Preserve exact composition: Arga left taller and Nara right, both walking away toward warm house centered. Camera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 1.58% over this segment, cumulative within RG-005 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Walk away slowly; bag straps follow motion; rain/ground reflections continue; perform one gesture only across this render group, then hold. Panel constraints: Do not reverse travel, do not cross character positions. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.660 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-007 | 00:00:21.480 - 00:00:24.780 | 3.300s | A05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 2, col 2; EXT-005.
- Framing: WS rear two-shot / eye level. Composition: Arga left taller and Nara right, both walking away toward warm house centered.
- Cue VO (estimasi): itu. Terutama untuk keluargaku.
- Kamera: gentle forward tracking in existing direction, no orbit; frame travel 1.58% → 3.00% over this segment, cumulative within RG-005 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Do not reverse travel, do not cross character positions
- Continuity: RG-005 segment 2/2; last approved frame of SYNC-006 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 537 - 620.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A05 (WS rear two-shot / eye level). Preserve exact composition: Arga left taller and Nara right, both walking away toward warm house centered. Camera: gentle forward tracking in existing direction, no orbit; frame travel 1.58% → 3.00% over this segment, cumulative within RG-005 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Do not reverse travel, do not cross character positions. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.300 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-006 (same panel/layout).

### SYNC-008 | 00:00:24.780 - 00:00:28.620 | 3.840s | A06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 2, col 3; EXT-006.
- Framing: MS OTS / eye level. Composition: Arga back left seated, Ibu standing right by chair with open hand.
- Cue VO (estimasi): Ibu sering mengingatkanku untuk beristirahat.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-006 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Ibu gently lowers outstretched hand toward chair; Arga makes tiny shoulder shift; perform one gesture only across this render group, then hold.
- Guardrail: No talking mouth, no new utensil or hand contact
- Continuity: RG-006 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 620 - 716.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A06 (MS OTS / eye level). Preserve exact composition: Arga back left seated, Ibu standing right by chair with open hand. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-006 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Ibu gently lowers outstretched hand toward chair; Arga makes tiny shoulder shift; perform one gesture only across this render group, then hold. Panel constraints: No talking mouth, no new utensil or hand contact. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.840 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-009 | 00:00:28.620 - 00:00:32.200 | 3.580s | A07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 3, col 1; EXT-007.
- Framing: ECU insert / table height. Composition: Ibu cream/brown sleeve from right, resting hand on Arga hand at table.
- Cue VO (estimasi): Katanya, aku tidak harus selalu
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-007 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Ibu gives one tiny reassuring squeeze; Arga fingers soften; steam faint in background; perform one gesture only across this render group, then hold.
- Guardrail: Hands stay in contact, no finger morphing or extra fingers
- Continuity: RG-007 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 716 - 805.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A07 (ECU insert / table height). Preserve exact composition: Ibu cream/brown sleeve from right, resting hand on Arga hand at table. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-007 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Ibu gives one tiny reassuring squeeze; Arga fingers soften; steam faint in background; perform one gesture only across this render group, then hold. Panel constraints: Hands stay in contact, no finger morphing or extra fingers. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.580 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-010 | 00:00:32.200 - 00:00:36.200 | 4.000s | A07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 3, col 1; EXT-007.
- Framing: ECU insert / table height. Composition: Ibu cream/brown sleeve from right, resting hand on Arga hand at table.
- Cue VO (estimasi): memikirkan semuanya sendiri.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-007 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Hands stay in contact, no finger morphing or extra fingers
- Continuity: RG-007 segment 2/2; last approved frame of SYNC-009 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 805 - 905.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A07 (ECU insert / table height). Preserve exact composition: Ibu cream/brown sleeve from right, resting hand on Arga hand at table. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-007 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Hands stay in contact, no finger morphing or extra fingers. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-009 (same panel/layout).

### SYNC-011 | 00:00:36.200 - 00:00:39.840 | 3.640s | A08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 3, col 2; EXT-008.
- Framing: MCU over Ibu shoulder / eye level. Composition: Arga left facing Ibu right foreground, rice bowl bottom center.
- Cue VO (estimasi): Aku biasanya cuma tersenyum.
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-008 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga inclines head once, shoulders relax; bowl and table stationary; perform one gesture only across this render group, then hold.
- Guardrail: No mouth or smile drawn; emotion through posture
- Continuity: RG-008 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 905 - 996.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A08 (MCU over Ibu shoulder / eye level). Preserve exact composition: Arga left facing Ibu right foreground, rice bowl bottom center. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-008 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga inclines head once, shoulders relax; bowl and table stationary; perform one gesture only across this render group, then hold. Panel constraints: No mouth or smile drawn; emotion through posture. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.640 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-012 | 00:00:39.840 - 00:00:43.760 | 3.920s | A09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 3, col 3; EXT-009.
- Framing: MCU profile / seated eye level. Composition: Arga left seated knees raised, facing rain window at right.
- Cue VO (estimasi): Enggak apa-apa, Bu. Tapi sebenarnya, aku sering
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-009 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One slow exhale; shoulder settles; vertical rain behind glass; perform one gesture only across this render group, then hold.
- Guardrail: No weather/light change inside the shot
- Continuity: RG-009 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 996 - 1094.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A09 (MCU profile / seated eye level). Preserve exact composition: Arga left seated knees raised, facing rain window at right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-009 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One slow exhale; shoulder settles; vertical rain behind glass; perform one gesture only across this render group, then hold. Panel constraints: No weather/light change inside the shot. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.920 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-013 | 00:00:43.760 - 00:00:47.000 | 3.240s | A10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 4, col 1; EXT-010.
- Framing: ECU insert / sill height. Composition: Clenched hand left foreground, blurred Nara and Ibu deep right.
- Cue VO (estimasi): merasa khawatir. Aku takut suatu hari
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-010 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One slight knuckle tension then release halfway; background family stays blurred; perform one gesture only across this render group, then hold.
- Guardrail: Keep hand attached, no extra fingers; no focus reveal of background
- Continuity: RG-010 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 1094 - 1175.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A10 (ECU insert / sill height). Preserve exact composition: Clenched hand left foreground, blurred Nara and Ibu deep right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-010 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One slight knuckle tension then release halfway; background family stays blurred; perform one gesture only across this render group, then hold. Panel constraints: Keep hand attached, no extra fingers; no focus reveal of background. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.240 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-014 | 00:00:47.000 - 00:00:50.220 | 3.220s | A10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 4, col 1; EXT-010.
- Framing: ECU insert / sill height. Composition: Clenched hand left foreground, blurred Nara and Ibu deep right.
- Cue VO (estimasi): nanti, orang-orang yang kusayangi
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-010 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Keep hand attached, no extra fingers; no focus reveal of background
- Continuity: RG-010 segment 2/3; last approved frame of SYNC-013 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 1175 - 1256.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A10 (ECU insert / sill height). Preserve exact composition: Clenched hand left foreground, blurred Nara and Ibu deep right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-010 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Keep hand attached, no extra fingers; no focus reveal of background. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.220 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-013 (same panel/layout).

### SYNC-015 | 00:00:50.220 - 00:00:53.740 | 3.520s | A10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 4, col 1; EXT-010.
- Framing: ECU insert / sill height. Composition: Clenched hand left foreground, blurred Nara and Ibu deep right.
- Cue VO (estimasi): membutuhkan pertolongan... dan
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-010 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Keep hand attached, no extra fingers; no focus reveal of background
- Continuity: RG-010 segment 3/3; last approved frame of SYNC-014 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 1256 - 1344.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A10 (ECU insert / sill height). Preserve exact composition: Clenched hand left foreground, blurred Nara and Ibu deep right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-010 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Keep hand attached, no extra fingers; no focus reveal of background. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.520 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-014 (same panel/layout).

### SYNC-016 | 00:00:53.740 - 00:00:57.160 | 3.420s | A11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 4, col 2; EXT-011.
- Framing: WS rear / low seated eye level. Composition: Arga small centered, entire window frame creates symmetry.
- Cue VO (estimasi): aku tidak mampu berbuat apa-apa. Aku takut
- Kamera: subtle digital pull-back; scale change 0.00% → 3.00% over this segment, cumulative within RG-011 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga stays seated, breathing almost invisible; rain and soft reflection only; perform one gesture only across this render group, then hold.
- Guardrail: Do not enlarge silhouette or pan away from window
- Continuity: RG-011 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 1344 - 1429.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A11 (WS rear / low seated eye level). Preserve exact composition: Arga small centered, entire window frame creates symmetry. Camera: subtle digital pull-back; scale change 0.00% → 3.00% over this segment, cumulative within RG-011 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga stays seated, breathing almost invisible; rain and soft reflection only; perform one gesture only across this render group, then hold. Panel constraints: Do not enlarge silhouette or pan away from window. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.420 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-017 | 00:00:57.160 - 00:01:00.700 | 3.540s | A12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_A_001-012.png, row 4, col 3; EXT-012.
- Framing: MCU two-shot / seated eye level. Composition: Nara left with pouch held in both hands; Arga right leaning toward her.
- Cue VO (estimasi): mengecewakan mereka. Terutama
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-012 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Nara squeezes pouch slightly; Arga tips head toward her; perform one gesture only across this render group, then hold.
- Guardrail: The pouch remains with Nara, no cut to another angle
- Continuity: RG-012 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 1429 - 1518.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for A12 (MCU two-shot / seated eye level). Preserve exact composition: Nara left with pouch held in both hands; Arga right leaning toward her. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-012 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Nara squeezes pouch slightly; Arga tips head toward her; perform one gesture only across this render group, then hold. Panel constraints: The pouch remains with Nara, no cut to another angle. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.540 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-018 | 00:01:00.700 - 00:01:04.180 | 3.480s | B01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 1, col 1; EXT-013.
- Framing: MS two-shot / eye level. Composition: Arga left, Nara right on doorway step, knees drawn up.
- Cue VO (estimasi): Nara. Nara adalah adikku. Bagiku, menjadi
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-013 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Both breathe; Arga slightly shifts head toward Nara; Nara stays seated; perform one gesture only across this render group, then hold.
- Guardrail: No new gesture, no exchange of positions
- Continuity: RG-013 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 1518 - 1605.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B01 (MS two-shot / eye level). Preserve exact composition: Arga left, Nara right on doorway step, knees drawn up. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-013 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Both breathe; Arga slightly shifts head toward Nara; Nara stays seated; perform one gesture only across this render group, then hold. Panel constraints: No new gesture, no exchange of positions. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.480 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-019 | 00:01:04.180 - 00:01:07.500 | 3.320s | B02
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 1, col 2; EXT-014.
- Framing: ECU insert / chest height. Composition: Arga hands from left adjust Nara strap over blue sweater at right.
- Cue VO (estimasi): seorang kakak bukan sekadar tentang siapa
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-014 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One short strap adjustment then fingers rest, strap keeps shape; perform one gesture only across this render group, then hold.
- Guardrail: Do not change bag side or add fingers
- Continuity: RG-014 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 1605 - 1688.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B02 (ECU insert / chest height). Preserve exact composition: Arga hands from left adjust Nara strap over blue sweater at right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-014 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One short strap adjustment then fingers rest, strap keeps shape; perform one gesture only across this render group, then hold. Panel constraints: Do not change bag side or add fingers. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.320 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-020 | 00:01:07.500 - 00:01:11.400 | 3.900s | B03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 1, col 3; EXT-015.
- Framing: MLS front two-shot / eye level. Composition: Arga left with arm around Nara right, market corridor behind.
- Cue VO (estimasi): yang lebih tua. Aku ingin
- Kamera: gentle backward tracking along existing axis; frame travel 0.00% → 1.04% over this segment, cumulative within RG-015 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: They take slow synchronized steps toward camera, shoulder contact remains; perform one gesture only across this render group, then hold.
- Guardrail: Do not swap sides or remove Arga arm
- Continuity: RG-015 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 1688 - 1785.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B03 (MLS front two-shot / eye level). Preserve exact composition: Arga left with arm around Nara right, market corridor behind. Camera: gentle backward tracking along existing axis; frame travel 0.00% → 1.04% over this segment, cumulative within RG-015 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: They take slow synchronized steps toward camera, shoulder contact remains; perform one gesture only across this render group, then hold. Panel constraints: Do not swap sides or remove Arga arm. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.900 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-021 | 00:01:11.400 - 00:01:15.080 | 3.680s | B03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 1, col 3; EXT-015.
- Framing: MLS front two-shot / eye level. Composition: Arga left with arm around Nara right, market corridor behind.
- Cue VO (estimasi): dia merasa aman. Aku
- Kamera: gentle backward tracking along existing axis; frame travel 1.04% → 2.02% over this segment, cumulative within RG-015 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Do not swap sides or remove Arga arm
- Continuity: RG-015 segment 2/3; last approved frame of SYNC-020 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 1785 - 1877.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B03 (MLS front two-shot / eye level). Preserve exact composition: Arga left with arm around Nara right, market corridor behind. Camera: gentle backward tracking along existing axis; frame travel 1.04% → 2.02% over this segment, cumulative within RG-015 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Do not swap sides or remove Arga arm. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.680 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-020 (same panel/layout).

### SYNC-022 | 00:01:15.080 - 00:01:18.760 | 3.680s | B03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 1, col 3; EXT-015.
- Framing: MLS front two-shot / eye level. Composition: Arga left with arm around Nara right, market corridor behind.
- Cue VO (estimasi): ingin dia tahu bahwa ketika
- Kamera: gentle backward tracking along existing axis; frame travel 2.02% → 3.00% over this segment, cumulative within RG-015 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Do not swap sides or remove Arga arm
- Continuity: RG-015 segment 3/3; last approved frame of SYNC-021 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 1877 - 1969.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B03 (MLS front two-shot / eye level). Preserve exact composition: Arga left with arm around Nara right, market corridor behind. Camera: gentle backward tracking along existing axis; frame travel 2.02% → 3.00% over this segment, cumulative within RG-015 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Do not swap sides or remove Arga arm. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.680 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-021 (same panel/layout).

### SYNC-023 | 00:01:18.760 - 00:01:22.380 | 3.620s | B04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 2, col 1; EXT-016.
- Framing: FS lateral / eye level. Composition: Both travel screen-left; Arga left leading, Nara right holds sleeve/hand.
- Cue VO (estimasi): sesuatu terjadi, dia masih punya seseorang yang bisa
- Kamera: track left preserving leftward movement; frame travel 0.00% → 5.00% over this segment, cumulative within RG-016 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Two restrained steps left, Nara maintains grip; rain and ground splash subtle; perform one gesture only across this render group, then hold.
- Guardrail: Keep leftward direction, no rightward reversal or new bag
- Continuity: RG-016 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 1969 - 2060.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B04 (FS lateral / eye level). Preserve exact composition: Both travel screen-left; Arga left leading, Nara right holds sleeve/hand. Camera: track left preserving leftward movement; frame travel 0.00% → 5.00% over this segment, cumulative within RG-016 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Two restrained steps left, Nara maintains grip; rain and ground splash subtle; perform one gesture only across this render group, then hold. Panel constraints: Keep leftward direction, no rightward reversal or new bag. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-024 | 00:01:22.380 - 00:01:25.940 | 3.560s | B05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 2, col 2; EXT-017.
- Framing: MCU two-shot / eye level. Composition: Arga left and Nara right close under raised rain cloth.
- Cue VO (estimasi): diandalkan. Aku ingin menjadi orang
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-017 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Cloth edge flutters slightly; two bodies maintain protective lean; perform one gesture only across this render group, then hold.
- Guardrail: No replacing cloth with umbrella, no duplicate arms
- Continuity: RG-017 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2060 - 2148.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B05 (MCU two-shot / eye level). Preserve exact composition: Arga left and Nara right close under raised rain cloth. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-017 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Cloth edge flutters slightly; two bodies maintain protective lean; perform one gesture only across this render group, then hold. Panel constraints: No replacing cloth with umbrella, no duplicate arms. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.560 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-025 | 00:01:25.940 - 00:01:29.460 | 3.520s | B06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 2, col 3; EXT-018.
- Framing: EWS establishing / eye level. Composition: Empty bench right foreground, lamp left, arcade and people in depth.
- Cue VO (estimasi): itu. Sampai hari itu tiba. Nara datang
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-018 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Rain, two distant pedestrians drift steadily; bench stays empty; perform one gesture only across this render group, then hold.
- Guardrail: No Arga/Nara appearance in this establishing shot
- Continuity: RG-018 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2148 - 2236.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B06 (EWS establishing / eye level). Preserve exact composition: Empty bench right foreground, lamp left, arcade and people in depth. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-018 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Rain, two distant pedestrians drift steadily; bench stays empty; perform one gesture only across this render group, then hold. Panel constraints: No Arga/Nara appearance in this establishing shot. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.520 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-026 | 00:01:29.460 - 00:01:33.460 | 4.000s | B07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 3, col 1; EXT-019.
- Framing: OTS MS / seated eye level. Composition: Arga left foreground on bench, Nara approaches from right midground.
- Cue VO (estimasi): kepadaku. Wajahnya berbeda. Ada sesuatu yang
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-019 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Nara takes one cautious step toward Arga, hand holds strap; Arga turns a little; perform one gesture only across this render group, then hold.
- Guardrail: Keep bench, approach direction and bag unchanged
- Continuity: RG-019 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2236 - 2336.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B07 (OTS MS / seated eye level). Preserve exact composition: Arga left foreground on bench, Nara approaches from right midground. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-019 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Nara takes one cautious step toward Arga, hand holds strap; Arga turns a little; perform one gesture only across this render group, then hold. Panel constraints: Keep bench, approach direction and bag unchanged. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-027 | 00:01:33.460 - 00:01:37.380 | 3.920s | B08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 3, col 2; EXT-020.
- Framing: OTS MCU / eye level. Composition: Arga shoulder left, Nara centered-right head lowered, pouch open.
- Cue VO (estimasi): membuatnya begitu gelisah. Lalu dia
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-020 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Nara parts pouch flap once and pauses, shoulders droop; perform one gesture only across this render group, then hold.
- Guardrail: No fragment visible, do not change bag color
- Continuity: RG-020 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2336 - 2434.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B08 (OTS MCU / eye level). Preserve exact composition: Arga shoulder left, Nara centered-right head lowered, pouch open. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-020 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Nara parts pouch flap once and pauses, shoulders droop; perform one gesture only across this render group, then hold. Panel constraints: No fragment visible, do not change bag color. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.920 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-028 | 00:01:37.380 - 00:01:41.280 | 3.900s | B09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 3, col 3; EXT-021.
- Framing: ECU insert / slight high angle. Composition: Open empty pouch fills center, blue sleeves and two hands visible.
- Cue VO (estimasi): mengatakan bahwa kepingannya hilang. Aku bisa mendengar kecemasan
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-021 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Fingers hold rim; fabric creases naturally, no object appears; perform one gesture only across this render group, then hold.
- Guardrail: Empty interior remains empty, no extra hand or lens rotation
- Continuity: RG-021 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2434 - 2532.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B09 (ECU insert / slight high angle). Preserve exact composition: Open empty pouch fills center, blue sleeves and two hands visible. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-021 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Fingers hold rim; fabric creases naturally, no object appears; perform one gesture only across this render group, then hold. Panel constraints: Empty interior remains empty, no extra hand or lens rotation. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.900 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-029 | 00:01:41.280 - 00:01:45.280 | 4.000s | B10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 4, col 1; EXT-022.
- Framing: MS two-shot / seated eye level. Composition: Arga left leaning toward Nara right, Nara lowers face.
- Cue VO (estimasi): dalam suaranya. Dan entah kenapa, mendengarnya
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-022 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga inclines slightly as if listening, Nara grips pouch strap; perform one gesture only across this render group, then hold.
- Guardrail: No mouth animation, no aggressive gesture
- Continuity: RG-022 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2532 - 2632.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B10 (MS two-shot / seated eye level). Preserve exact composition: Arga left leaning toward Nara right, Nara lowers face. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-022 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga inclines slightly as if listening, Nara grips pouch strap; perform one gesture only across this render group, then hold. Panel constraints: No mouth animation, no aggressive gesture. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-030 | 00:01:45.280 - 00:01:49.260 | 3.980s | B11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 4, col 2; EXT-023.
- Framing: ECU insert / hip height. Composition: Arga maroon torso left, right-side visible clenched hand center, wet lane.
- Cue VO (estimasi): membuat dadaku terasa panas.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-023 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hand tightens once, wrist remains fixed; rain behind; perform one gesture only across this render group, then hold.
- Guardrail: No punch, no new object, no extreme deformation
- Continuity: RG-023 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2632 - 2732.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B11 (ECU insert / hip height). Preserve exact composition: Arga maroon torso left, right-side visible clenched hand center, wet lane. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-023 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hand tightens once, wrist remains fixed; rain behind; perform one gesture only across this render group, then hold. Panel constraints: No punch, no new object, no extreme deformation. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.980 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-031 | 00:01:49.260 - 00:01:52.640 | 3.380s | B12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_B_013-024.png, row 4, col 3; EXT-024.
- Framing: MS three-shot / eye level. Composition: Nara left behind Arga center, gray hood right foreground.
- Cue VO (estimasi): Aku tidak ingin melihatnya kecewa.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-024 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga shifts weight toward right, opens protective arm slightly; Nara stays behind; perform one gesture only across this render group, then hold.
- Guardrail: Keep hooded figure distant; no contact or attack
- Continuity: RG-024 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2732 - 2816.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for B12 (MS three-shot / eye level). Preserve exact composition: Nara left behind Arga center, gray hood right foreground. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-024 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga shifts weight toward right, opens protective arm slightly; Nara stays behind; perform one gesture only across this render group, then hold. Panel constraints: Keep hooded figure distant; no contact or attack. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.380 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-032 | 00:01:52.640 - 00:01:56.060 | 3.420s | C01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 1, col 1; EXT-025.
- Framing: OTS two-shot / eye level. Composition: Nara left edge, Arga foreground left/center, hooded person distant center-right.
- Cue VO (estimasi): Aku tidak ingin
- Kamera: subtle digital push-in; scale change 0.00% → 0.67% over this segment, cumulative within RG-025 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga leans toward vanishing point; hood moves away; Nara stays; perform one gesture only across this render group, then hold.
- Guardrail: No reverse axis, keep destination center-right
- Continuity: RG-025 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 2816 - 2902.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C01 (OTS two-shot / eye level). Preserve exact composition: Nara left edge, Arga foreground left/center, hooded person distant center-right. Camera: subtle digital push-in; scale change 0.00% → 0.67% over this segment, cumulative within RG-025 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga leans toward vanishing point; hood moves away; Nara stays; perform one gesture only across this render group, then hold. Panel constraints: No reverse axis, keep destination center-right. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.420 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-033 | 00:01:56.060 - 00:01:59.480 | 3.420s | C01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 1, col 1; EXT-025.
- Framing: OTS two-shot / eye level. Composition: Nara left edge, Arga foreground left/center, hooded person distant center-right.
- Cue VO (estimasi): dia merasa bahwa
- Kamera: subtle digital push-in; scale change 0.67% → 1.34% over this segment, cumulative within RG-025 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No reverse axis, keep destination center-right
- Continuity: RG-025 segment 2/3; last approved frame of SYNC-032 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 2902 - 2987.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C01 (OTS two-shot / eye level). Preserve exact composition: Nara left edge, Arga foreground left/center, hooded person distant center-right. Camera: subtle digital push-in; scale change 0.67% → 1.34% over this segment, cumulative within RG-025 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No reverse axis, keep destination center-right. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.420 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-032 (same panel/layout).

### SYNC-034 | 00:01:59.480 - 00:02:02.860 | 3.380s | C01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 1, col 1; EXT-025.
- Framing: OTS two-shot / eye level. Composition: Nara left edge, Arga foreground left/center, hooded person distant center-right.
- Cue VO (estimasi): mengambil hak orang lain adalah sesuatu yang harus diterima
- Kamera: subtle digital push-in; scale change 1.34% → 2.00% over this segment, cumulative within RG-025 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No reverse axis, keep destination center-right
- Continuity: RG-025 segment 3/3; last approved frame of SYNC-033 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 2987 - 3072.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C01 (OTS two-shot / eye level). Preserve exact composition: Nara left edge, Arga foreground left/center, hooded person distant center-right. Camera: subtle digital push-in; scale change 1.34% → 2.00% over this segment, cumulative within RG-025 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No reverse axis, keep destination center-right. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.380 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-033 (same panel/layout).

### SYNC-035 | 00:02:02.860 - 00:02:06.180 | 3.320s | C02
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 1, col 2; EXT-026.
- Framing: CU side profile / eye level. Composition: Arga angled screen-right, gripping strap at chest, market blurred.
- Cue VO (estimasi): begitu saja. Aku ingin membantunya.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-026 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One grip tightening; small forward lean and rain on hair; perform one gesture only across this render group, then hold.
- Guardrail: No face features, do not remove strap
- Continuity: RG-026 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 3072 - 3154.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C02 (CU side profile / eye level). Preserve exact composition: Arga angled screen-right, gripping strap at chest, market blurred. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-026 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One grip tightening; small forward lean and rain on hair; perform one gesture only across this render group, then hold. Panel constraints: No face features, do not remove strap. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.320 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-036 | 00:02:06.180 - 00:02:09.320 | 3.140s | C02
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 1, col 2; EXT-026.
- Framing: CU side profile / eye level. Composition: Arga angled screen-right, gripping strap at chest, market blurred.
- Cue VO (estimasi): Setidaknya... itulah yang kupikirkan saat itu.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-026 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No face features, do not remove strap
- Continuity: RG-026 segment 2/2; last approved frame of SYNC-035 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 3154 - 3233.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C02 (CU side profile / eye level). Preserve exact composition: Arga angled screen-right, gripping strap at chest, market blurred. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-026 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No face features, do not remove strap. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.140 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-035 (same panel/layout).

### SYNC-037 | 00:02:09.320 - 00:02:13.080 | 3.760s | C03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 1, col 3; EXT-027.
- Framing: WS tracking / low eye level. Composition: Arga left behind gray hooded figure right, both running screen-right.
- Cue VO (estimasi): Aku mengejar orang yang mengambil kepingan
- Kamera: track right preserving rightward movement; frame travel 0.00% → 6.00% over this segment, cumulative within RG-027 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One coordinated running cycle; both maintain distance, puddle splashes; perform one gesture only across this render group, then hold.
- Guardrail: Keep screen-right movement; no tackle, impact, or speed warp
- Continuity: RG-027 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 3233 - 3327.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C03 (WS tracking / low eye level). Preserve exact composition: Arga left behind gray hooded figure right, both running screen-right. Camera: track right preserving rightward movement; frame travel 0.00% → 6.00% over this segment, cumulative within RG-027 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One coordinated running cycle; both maintain distance, puddle splashes; perform one gesture only across this render group, then hold. Panel constraints: Keep screen-right movement; no tackle, impact, or speed warp. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.760 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-038 | 00:02:13.080 - 00:02:16.780 | 3.700s | C04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 2, col 1; EXT-028.
- Framing: MS low angle / rear three-quarter. Composition: Arga left pointing screen-right, open trailing hand left, market depth.
- Cue VO (estimasi): itu. Berhenti!
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-028 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arm extends once to held point; body stable; rain consistent; perform one gesture only across this render group, then hold.
- Guardrail: No sudden camera shake, no mouth or physical contact
- Continuity: RG-028 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 3327 - 3420.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C04 (MS low angle / rear three-quarter). Preserve exact composition: Arga left pointing screen-right, open trailing hand left, market depth. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-028 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arm extends once to held point; body stable; rain consistent; perform one gesture only across this render group, then hold. Panel constraints: No sudden camera shake, no mouth or physical contact. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.700 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-039 | 00:02:16.780 - 00:02:20.360 | 3.580s | C05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 2, col 2; EXT-029.
- Framing: MLS frontal / eye level. Composition: Arga center, arms spread, empty wet lane behind.
- Cue VO (estimasi): Itu bukan milikmu! Aku marah.
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-029 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Chest rises, both palms turn slightly upward; feet anchored; perform one gesture only across this render group, then hold.
- Guardrail: No violence, no new character entering
- Continuity: RG-029 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 3420 - 3509.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C05 (MLS frontal / eye level). Preserve exact composition: Arga center, arms spread, empty wet lane behind. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-029 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Chest rises, both palms turn slightly upward; feet anchored; perform one gesture only across this render group, then hold. Panel constraints: No violence, no new character entering. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.580 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-040 | 00:02:20.360 - 00:02:24.360 | 4.000s | C06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 2, col 3; EXT-030.
- Framing: OTS MS / eye level. Composition: Arga head left foreground, gray hood center-right facing away near shutters.
- Cue VO (estimasi): Bagaimana mungkin seseorang mengambil
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hooded figure takes one small step or settles; Arga foreground remains still; perform one gesture only across this render group, then hold.
- Guardrail: No change of hood orientation; preserve shutters right
- Continuity: RG-030 segment 1/4; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 3509 - 3609.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C06 (OTS MS / eye level). Preserve exact composition: Arga head left foreground, gray hood center-right facing away near shutters. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hooded figure takes one small step or settles; Arga foreground remains still; perform one gesture only across this render group, then hold. Panel constraints: No change of hood orientation; preserve shutters right. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-041 | 00:02:24.360 - 00:02:27.900 | 3.540s | C06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 2, col 3; EXT-030.
- Framing: OTS MS / eye level. Composition: Arga head left foreground, gray hood center-right facing away near shutters.
- Cue VO (estimasi): sesuatu yang bukan haknya,
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No change of hood orientation; preserve shutters right
- Continuity: RG-030 segment 2/4; last approved frame of SYNC-040 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 3609 - 3698.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C06 (OTS MS / eye level). Preserve exact composition: Arga head left foreground, gray hood center-right facing away near shutters. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No change of hood orientation; preserve shutters right. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.540 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-040 (same panel/layout).

### SYNC-042 | 00:02:27.900 - 00:02:31.320 | 3.420s | C06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 2, col 3; EXT-030.
- Framing: OTS MS / eye level. Composition: Arga head left foreground, gray hood center-right facing away near shutters.
- Cue VO (estimasi): lalu
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No change of hood orientation; preserve shutters right
- Continuity: RG-030 segment 3/4; last approved frame of SYNC-041 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 3698 - 3783.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C06 (OTS MS / eye level). Preserve exact composition: Arga head left foreground, gray hood center-right facing away near shutters. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No change of hood orientation; preserve shutters right. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.420 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-041 (same panel/layout).

### SYNC-043 | 00:02:31.320 - 00:02:34.740 | 3.420s | C06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 2, col 3; EXT-030.
- Framing: OTS MS / eye level. Composition: Arga head left foreground, gray hood center-right facing away near shutters.
- Cue VO (estimasi): pergi begitu saja? Semakin
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No change of hood orientation; preserve shutters right
- Continuity: RG-030 segment 4/4; last approved frame of SYNC-042 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 3783 - 3868.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C06 (OTS MS / eye level). Preserve exact composition: Arga head left foreground, gray hood center-right facing away near shutters. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-030 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No change of hood orientation; preserve shutters right. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.420 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-042 (same panel/layout).

### SYNC-044 | 00:02:34.740 - 00:02:38.200 | 3.460s | C07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 3, col 1; EXT-031.
- Framing: WS rear / eye level. Composition: Arga left pursuing hood center-right toward shutter-lined lane.
- Cue VO (estimasi): kupikirkan, semakin aku merasa bahwa
- Kamera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 1.50% over this segment, cumulative within RG-031 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga takes two measured forward steps; hood stays ahead; perform one gesture only across this render group, then hold.
- Guardrail: No overtaking, no physical contact, same direction
- Continuity: RG-031 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 3868 - 3955.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C07 (WS rear / eye level). Preserve exact composition: Arga left pursuing hood center-right toward shutter-lined lane. Camera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 1.50% over this segment, cumulative within RG-031 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga takes two measured forward steps; hood stays ahead; perform one gesture only across this render group, then hold. Panel constraints: No overtaking, no physical contact, same direction. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.460 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-045 | 00:02:38.200 - 00:02:41.660 | 3.460s | C07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 3, col 1; EXT-031.
- Framing: WS rear / eye level. Composition: Arga left pursuing hood center-right toward shutter-lined lane.
- Cue VO (estimasi): kemarahanku adalah sesuatu yang wajar. Aku membela
- Kamera: gentle forward tracking in existing direction, no orbit; frame travel 1.50% → 3.00% over this segment, cumulative within RG-031 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No overtaking, no physical contact, same direction
- Continuity: RG-031 segment 2/2; last approved frame of SYNC-044 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 3955 - 4042.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C07 (WS rear / eye level). Preserve exact composition: Arga left pursuing hood center-right toward shutter-lined lane. Camera: gentle forward tracking in existing direction, no orbit; frame travel 1.50% → 3.00% over this segment, cumulative within RG-031 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No overtaking, no physical contact, same direction. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.460 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-044 (same panel/layout).

### SYNC-046 | 00:02:41.660 - 00:02:45.520 | 3.860s | C08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 3, col 2; EXT-032.
- Framing: MCU frontal / eye level. Composition: Arga centered, fist held to chest, shoulder strap visible.
- Cue VO (estimasi): adikku. Aku membela sesuatu yang
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-032 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One breath, fist lifts no more than a few centimeters then holds; perform one gesture only across this render group, then hold.
- Guardrail: No punch or mouth animation
- Continuity: RG-032 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4042 - 4138.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C08 (MCU frontal / eye level). Preserve exact composition: Arga centered, fist held to chest, shoulder strap visible. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-032 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One breath, fist lifts no more than a few centimeters then holds; perform one gesture only across this render group, then hold. Panel constraints: No punch or mouth animation. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.860 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-047 | 00:02:45.520 - 00:02:49.200 | 3.680s | C09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 3, col 3; EXT-033.
- Framing: MLS frontal / eye level. Composition: Arga centered-left, open palms below waist, empty lane to right.
- Cue VO (estimasi): benar. Bukankah begitu? Akhirnya, dia menyerah.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-033 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Chin lifts gently then holds, palms stay open; perform one gesture only across this render group, then hold.
- Guardrail: No new character, no anger escalation
- Continuity: RG-033 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4138 - 4230.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C09 (MLS frontal / eye level). Preserve exact composition: Arga centered-left, open palms below waist, empty lane to right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-033 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Chin lifts gently then holds, palms stay open; perform one gesture only across this render group, then hold. Panel constraints: No new character, no anger escalation. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.680 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-048 | 00:02:49.200 - 00:02:53.040 | 3.840s | C10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 4, col 1; EXT-034.
- Framing: OTS MS / eye level. Composition: Arga shoulder left foreground, hooded figure center with open palms.
- Cue VO (estimasi): Dia meminta maaf. Kepingan itu bisa
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-034 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hooded figure lowers chin and holds both palms open; no contact; perform one gesture only across this render group, then hold.
- Guardrail: No face reveal under hood, no kneeling invented
- Continuity: RG-034 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4230 - 4326.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C10 (OTS MS / eye level). Preserve exact composition: Arga shoulder left foreground, hooded figure center with open palms. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-034 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hooded figure lowers chin and holds both palms open; no contact; perform one gesture only across this render group, then hold. Panel constraints: No face reveal under hood, no kneeling invented. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.840 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-049 | 00:02:53.040 - 00:02:56.220 | 3.180s | C11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 4, col 2; EXT-035.
- Framing: ECU ground insert / high angle. Composition: Maroon sleeve and reaching hand upper-left; wooden fragment center on wet paving.
- Cue VO (estimasi): kembali kepada Nara. Seharusnya semuanya
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-035 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hand reaches, picks fragment once near end; ripple rings remain spatially stable; perform one gesture only across this render group, then hold.
- Guardrail: Single rigid original fragment, no glowing or duplication
- Continuity: RG-035 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4326 - 4406.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C11 (ECU ground insert / high angle). Preserve exact composition: Maroon sleeve and reaching hand upper-left; wooden fragment center on wet paving. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-035 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hand reaches, picks fragment once near end; ripple rings remain spatially stable; perform one gesture only across this render group, then hold. Panel constraints: Single rigid original fragment, no glowing or duplication. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.180 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-050 | 00:02:56.220 - 00:02:59.480 | 3.260s | C12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_C_025-036.png, row 4, col 3; EXT-036.
- Framing: OTS MS / eye level. Composition: Arga left holding recovered fragment upright; gray figure right head lowered.
- Cue VO (estimasi): selesai. Tapi...
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-036 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga holds fragment at same height, slight breath; hood remains bowed; perform one gesture only across this render group, then hold.
- Guardrail: No returning object to Nara yet, no contact
- Continuity: RG-036 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4406 - 4487.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for C12 (OTS MS / eye level). Preserve exact composition: Arga left holding recovered fragment upright; gray figure right head lowered. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-036 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga holds fragment at same height, slight breath; hood remains bowed; perform one gesture only across this render group, then hold. Panel constraints: No returning object to Nara yet, no contact. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.260 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-051 | 00:02:59.480 - 00:03:02.700 | 3.220s | D01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 1, col 1; EXT-037.
- Framing: MCU / eye level. Composition: Arga foreground left studies fragment, crowd blurred behind.
- Cue VO (estimasi): Ada sesuatu
- Kamera: subtle digital push-in; scale change 0.00% → 0.99% over this segment, cumulative within RG-037 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga turns wrist a few degrees; background crowd minimally shifts; perform one gesture only across this render group, then hold.
- Guardrail: Keep fragment rigid; generic crowd only after review
- Continuity: RG-037 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4487 - 4568.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D01 (MCU / eye level). Preserve exact composition: Arga foreground left studies fragment, crowd blurred behind. Camera: subtle digital push-in; scale change 0.00% → 0.99% over this segment, cumulative within RG-037 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga turns wrist a few degrees; background crowd minimally shifts; perform one gesture only across this render group, then hold. Panel constraints: Keep fragment rigid; generic crowd only after review. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.220 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-052 | 00:03:02.700 - 00:03:06.000 | 3.300s | D01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 1, col 1; EXT-037.
- Framing: MCU / eye level. Composition: Arga foreground left studies fragment, crowd blurred behind.
- Cue VO (estimasi): dalam diriku yang belum merasa
- Kamera: subtle digital push-in; scale change 0.99% → 2.00% over this segment, cumulative within RG-037 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Keep fragment rigid; generic crowd only after review
- Continuity: RG-037 segment 2/2; last approved frame of SYNC-051 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 4568 - 4650.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D01 (MCU / eye level). Preserve exact composition: Arga foreground left studies fragment, crowd blurred behind. Camera: subtle digital push-in; scale change 0.99% → 2.00% over this segment, cumulative within RG-037 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Keep fragment rigid; generic crowd only after review. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.300 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-051 (same panel/layout).

### SYNC-053 | 00:03:06.000 - 00:03:09.860 | 3.860s | D02
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 1, col 2; EXT-038.
- Framing: OTS WS / eye level. Composition: Arga foreground left with fragment; hooded person right midground, wet square.
- Cue VO (estimasi): puas. Saat itu, aku tidak hanya ingin mengembalikan kepingan Nara.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-038 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga keeps fragment in sight, hood bows minimally; perform one gesture only across this render group, then hold.
- Guardrail: No approach, no distance collapse
- Continuity: RG-038 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4650 - 4746.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D02 (OTS WS / eye level). Preserve exact composition: Arga foreground left with fragment; hooded person right midground, wet square. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-038 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga keeps fragment in sight, hood bows minimally; perform one gesture only across this render group, then hold. Panel constraints: No approach, no distance collapse. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.860 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-054 | 00:03:09.860 - 00:03:13.320 | 3.460s | D03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 1, col 3; EXT-039.
- Framing: MS low angle / OTS witness. Composition: Arga center raises fragment; witness left foreground; crowd behind.
- Cue VO (estimasi): Aku ingin orang lain tahu apa yang telah
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-039 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One controlled open-arm gesture, fragment held steady; perform one gesture only across this render group, then hold.
- Guardrail: No crowd celebration or new recognizable family members
- Continuity: RG-039 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4746 - 4833.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D03 (MS low angle / OTS witness). Preserve exact composition: Arga center raises fragment; witness left foreground; crowd behind. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-039 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One controlled open-arm gesture, fragment held steady; perform one gesture only across this render group, then hold. Panel constraints: No crowd celebration or new recognizable family members. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.460 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-055 | 00:03:13.320 - 00:03:16.760 | 3.440s | D04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 2, col 1; EXT-040.
- Framing: MS profile / eye level. Composition: Arga center-left pointing right at bowed hood, witness left foreground.
- Cue VO (estimasi): terjadi. Aku ingin mereka melihat siapa yang bersalah.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-040 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Pointing arm holds; hooded figure remains bowed, witnesses quiet; perform one gesture only across this render group, then hold.
- Guardrail: Canon review: replace recognizable Ibu/Nara cameos with generic bystanders before render; do not alter Arga pose
- Continuity: RG-040 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4833 - 4919.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D04 (MS profile / eye level). Preserve exact composition: Arga center-left pointing right at bowed hood, witness left foreground. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-040 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Pointing arm holds; hooded figure remains bowed, witnesses quiet; perform one gesture only across this render group, then hold. Panel constraints: Canon review: replace recognizable Ibu/Nara cameos with generic bystanders before render; do not alter Arga pose. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.440 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-056 | 00:03:16.760 - 00:03:20.160 | 3.400s | D05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 2, col 2; EXT-041.
- Framing: ECU insert / hand height. Composition: Arga hand enters left, fingers lowered center; crowd blurred behind.
- Cue VO (estimasi): Dan mungkin... Aku juga ingin mereka melihat
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-041 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Fingers gradually lower and relax once; crowd remains out of focus; perform one gesture only across this render group, then hold.
- Guardrail: Canon review: blur or replace recognizable Ibu/Nara in approved new keyframe; no repeat pointing
- Continuity: RG-041 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 4919 - 5004.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D05 (ECU insert / hand height). Preserve exact composition: Arga hand enters left, fingers lowered center; crowd blurred behind. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-041 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Fingers gradually lower and relax once; crowd remains out of focus; perform one gesture only across this render group, then hold. Panel constraints: Canon review: blur or replace recognizable Ibu/Nara in approved new keyframe; no repeat pointing. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.400 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-057 | 00:03:20.160 - 00:03:23.160 | 3.000s | D06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 2, col 3; EXT-042.
- Framing: FS extreme low angle. Composition: Arga centered full-body with spread arms, spectators frame sides.
- Cue VO (estimasi): siapa yang berhasil menangkapnya. Aku.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-042 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Maintain stance, one slow breath, witnesses stationary; perform one gesture only across this render group, then hold.
- Guardrail: No heroic camera orbit or cheering
- Continuity: RG-042 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 5004 - 5079.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D06 (FS extreme low angle). Preserve exact composition: Arga centered full-body with spread arms, spectators frame sides. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-042 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Maintain stance, one slow breath, witnesses stationary; perform one gesture only across this render group, then hold. Panel constraints: No heroic camera orbit or cheering. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.000 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-058 | 00:03:23.160 - 00:03:26.760 | 3.600s | D07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 1; EXT-043.
- Framing: Reverse OTS EWS / eye level. Composition: Hooded back left foreground; small Arga centered across crowd circle.
- Cue VO (estimasi): Aku mempermalukannya
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-043 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hood remains bowed, Arga distant holds pose, crowd maintains circle; perform one gesture only across this render group, then hold.
- Guardrail: Keep geometric distance, no violence; generic crowd review
- Continuity: RG-043 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 5079 - 5169.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D07 (Reverse OTS EWS / eye level). Preserve exact composition: Hooded back left foreground; small Arga centered across crowd circle. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-043 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hood remains bowed, Arga distant holds pose, crowd maintains circle; perform one gesture only across this render group, then hold. Panel constraints: Keep geometric distance, no violence; generic crowd review. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.600 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-059 | 00:03:26.760 - 00:03:30.380 | 3.620s | D07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 1; EXT-043.
- Framing: Reverse OTS EWS / eye level. Composition: Hooded back left foreground; small Arga centered across crowd circle.
- Cue VO (estimasi): di hadapan orang lain. Aku
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-043 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Keep geometric distance, no violence; generic crowd review
- Continuity: RG-043 segment 2/2; last approved frame of SYNC-058 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 5169 - 5260.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D07 (Reverse OTS EWS / eye level). Preserve exact composition: Hooded back left foreground; small Arga centered across crowd circle. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-043 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Keep geometric distance, no violence; generic crowd review. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-058 (same panel/layout).

### SYNC-060 | 00:03:30.380 - 00:03:33.660 | 3.280s | D08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 2; EXT-044.
- Framing: MS low angle. Composition: Arga center raises fragment overhead, silhouettes behind.
- Cue VO (estimasi): membenarkan
- Kamera: subtle digital push-in; scale change 0.00% → 0.46% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hold already-raised fragment; subtle breathing, no repeated raising; perform one gesture only across this render group, then hold.
- Guardrail: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first
- Continuity: RG-044 segment 1/4; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 5260 - 5342.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D08 (MS low angle). Preserve exact composition: Arga center raises fragment overhead, silhouettes behind. Camera: subtle digital push-in; scale change 0.00% → 0.46% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hold already-raised fragment; subtle breathing, no repeated raising; perform one gesture only across this render group, then hold. Panel constraints: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.280 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-061 | 00:03:33.660 - 00:03:36.960 | 3.300s | D08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 2; EXT-044.
- Framing: MS low angle. Composition: Arga center raises fragment overhead, silhouettes behind.
- Cue VO (estimasi): setiap tindakanku
- Kamera: subtle digital push-in; scale change 0.46% → 0.93% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first
- Continuity: RG-044 segment 2/4; last approved frame of SYNC-060 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 5342 - 5424.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D08 (MS low angle). Preserve exact composition: Arga center raises fragment overhead, silhouettes behind. Camera: subtle digital push-in; scale change 0.46% → 0.93% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.300 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-060 (same panel/layout).

### SYNC-062 | 00:03:36.960 - 00:03:40.760 | 3.800s | D08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 2; EXT-044.
- Framing: MS low angle. Composition: Arga center raises fragment overhead, silhouettes behind.
- Cue VO (estimasi): karena aku yakin
- Kamera: subtle digital push-in; scale change 0.93% → 1.46% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first
- Continuity: RG-044 segment 3/4; last approved frame of SYNC-061 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 5424 - 5519.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D08 (MS low angle). Preserve exact composition: Arga center raises fragment overhead, silhouettes behind. Camera: subtle digital push-in; scale change 0.93% → 1.46% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.800 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-061 (same panel/layout).

### SYNC-063 | 00:03:40.760 - 00:03:44.560 | 3.800s | D08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 2; EXT-044.
- Framing: MS low angle. Composition: Arga center raises fragment overhead, silhouettes behind.
- Cue VO (estimasi): sedang membela
- Kamera: subtle digital push-in; scale change 1.46% → 2.00% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first
- Continuity: RG-044 segment 4/4; last approved frame of SYNC-062 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 5519 - 5614.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D08 (MS low angle). Preserve exact composition: Arga center raises fragment overhead, silhouettes behind. Camera: subtle digital push-in; scale change 1.46% → 2.00% over this segment, cumulative within RG-044 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Canon review: identifiable Nara/Ibu replace with approved generic bystanders first. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.800 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-062 (same panel/layout).

### SYNC-064 | 00:03:44.560 - 00:03:48.320 | 3.760s | D09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 3; EXT-045.
- Framing: MCU / eye level. Composition: Hooded figure centered head down, two open palms, out-of-focus crowd.
- Cue VO (estimasi): kebenaran. Dia memang telah melakukan
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-045 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Palms lower slightly and settle; hood masks face; perform one gesture only across this render group, then hold.
- Guardrail: No face reveal, no begging gestures beyond panel
- Continuity: RG-045 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 5614 - 5708.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D09 (MCU / eye level). Preserve exact composition: Hooded figure centered head down, two open palms, out-of-focus crowd. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-045 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Palms lower slightly and settle; hood masks face; perform one gesture only across this render group, then hold. Panel constraints: No face reveal, no begging gestures beyond panel. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.760 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-065 | 00:03:48.320 - 00:03:52.100 | 3.780s | D09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 3; EXT-045.
- Framing: MCU / eye level. Composition: Hooded figure centered head down, two open palms, out-of-focus crowd.
- Cue VO (estimasi): kesalahan. Tapi apakah kesalahannya
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-045 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No face reveal, no begging gestures beyond panel
- Continuity: RG-045 segment 2/3; last approved frame of SYNC-064 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 5708 - 5802.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D09 (MCU / eye level). Preserve exact composition: Hooded figure centered head down, two open palms, out-of-focus crowd. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-045 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No face reveal, no begging gestures beyond panel. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.780 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-064 (same panel/layout).

### SYNC-066 | 00:03:52.100 - 00:03:55.840 | 3.740s | D09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 3, col 3; EXT-045.
- Framing: MCU / eye level. Composition: Hooded figure centered head down, two open palms, out-of-focus crowd.
- Cue VO (estimasi): memberiku hak untuk memperlakukannya sesuka hati?
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-045 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No face reveal, no begging gestures beyond panel
- Continuity: RG-045 segment 3/3; last approved frame of SYNC-065 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 5802 - 5896.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D09 (MCU / eye level). Preserve exact composition: Hooded figure centered head down, two open palms, out-of-focus crowd. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-045 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No face reveal, no begging gestures beyond panel. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.740 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-065 (same panel/layout).

### SYNC-067 | 00:03:55.840 - 00:03:59.040 | 3.200s | D10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 4, col 1; EXT-046.
- Framing: MCU / eye level. Composition: Arga left looks down into open hand; blurred crowd right.
- Cue VO (estimasi): Pertanyaan itu tidak muncul saat itu. Saat itu,
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-046 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Fingers uncurl gently; head remains lowered; perform one gesture only across this render group, then hold.
- Guardrail: Canon review: recognizable family in background; do not introduce fragment in open hand
- Continuity: RG-046 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 5896 - 5976.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D10 (MCU / eye level). Preserve exact composition: Arga left looks down into open hand; blurred crowd right. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-046 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Fingers uncurl gently; head remains lowered; perform one gesture only across this render group, then hold. Panel constraints: Canon review: recognizable family in background; do not introduce fragment in open hand. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.200 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-068 | 00:03:59.040 - 00:04:02.580 | 3.540s | D11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 4, col 2; EXT-047.
- Framing: MCU low angle. Composition: Arga center against sky, market crowd silhouetted behind.
- Cue VO (estimasi): aku hanya merasa menang. Aku merasa
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-047 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hold upright posture; chest rises one breath; background sky unchanged; perform one gesture only across this render group, then hold.
- Guardrail: No rings yet, no mask or celebratory action
- Continuity: RG-047 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 5976 - 6064.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D11 (MCU low angle). Preserve exact composition: Arga center against sky, market crowd silhouetted behind. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-047 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hold upright posture; chest rises one breath; background sky unchanged; perform one gesture only across this render group, then hold. Panel constraints: No rings yet, no mask or celebratory action. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.540 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-069 | 00:04:02.580 - 00:04:06.080 | 3.500s | D11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 4, col 2; EXT-047.
- Framing: MCU low angle. Composition: Arga center against sky, market crowd silhouetted behind.
- Cue VO (estimasi): benar. Dan perasaan itu... ternyata menyenangkan. Lalu
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-047 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No rings yet, no mask or celebratory action
- Continuity: RG-047 segment 2/2; last approved frame of SYNC-068 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 6064 - 6152.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for D11 (MCU low angle). Preserve exact composition: Arga center against sky, market crowd silhouetted behind. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-047 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No rings yet, no mask or celebratory action. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.500 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-068 (same panel/layout).

### SYNC-070 | 00:04:06.080 - 00:04:09.160 | 3.080s | D12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_D_037-048.png, row 4, col 3; EXT-048.
- Framing: MCU low angle. Composition: Arga centered with fragment, blue-gold ring left and maroon ring right.
- Cue VO (estimasi): sesuatu
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-048 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Two already-visible rings rotate/pulse very softly; keep shape and relative positions; perform one gesture only across this render group, then hold.
- Guardrail: Do not use before first two-color reveal line is confirmed; no mask, no third ring
- Continuity: RG-048 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 6152 - 6229.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required; VERIFY first two-color cue before render
- I2V prompt: Animate only the approved keyframe for D12 (MCU low angle). Preserve exact composition: Arga centered with fragment, blue-gold ring left and maroon ring right. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-048 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Two already-visible rings rotate/pulse very softly; keep shape and relative positions; perform one gesture only across this render group, then hold. Panel constraints: Do not use before first two-color reveal line is confirmed; no mask, no third ring. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.080 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-071 | 00:04:09.160 - 00:04:12.220 | 3.060s | E01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 1, col 1; EXT-049.
- Framing: MCU frontal symmetric. Composition: Unmasked Arga centered, blue-gold left and maroon right against symbolic backdrop.
- Cue VO (estimasi): terjadi. Dua warna
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-049 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Two rings gently pulse independently, Arga holds neutral body; perform one gesture only across this render group, then hold.
- Guardrail: No swapping colors, no adding mask, no 3D camera orbit
- Continuity: RG-049 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 6229 - 6306.
- QC: REVIEW VO timestamp; composition locked to original panel; VERIFY first two-color cue before render
- I2V prompt: Animate only the approved keyframe for E01 (MCU frontal symmetric). Preserve exact composition: Unmasked Arga centered, blue-gold left and maroon right against symbolic backdrop. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-049 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Two rings gently pulse independently, Arga holds neutral body; perform one gesture only across this render group, then hold. Panel constraints: No swapping colors, no adding mask, no 3D camera orbit. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.060 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-072 | 00:04:12.220 - 00:04:15.900 | 3.680s | E02
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 1, col 2; EXT-050.
- Framing: MCU low angle. Composition: Arga head tipped up, both open hands lower frame, rings left/right.
- Cue VO (estimasi): muncul. Aku terdiam. Dua warna? Kenapa dua
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-050 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Head tilts slightly up; palms open and remain; ring glow restrained; perform one gesture only across this render group, then hold.
- Guardrail: No mask, no ring overlap, no sudden magical burst
- Continuity: RG-050 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 6306 - 6398.
- QC: REVIEW VO timestamp; composition locked to original panel; VERIFY first two-color cue before render
- I2V prompt: Animate only the approved keyframe for E02 (MCU low angle). Preserve exact composition: Arga head tipped up, both open hands lower frame, rings left/right. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-050 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Head tilts slightly up; palms open and remain; ring glow restrained; perform one gesture only across this render group, then hold. Panel constraints: No mask, no ring overlap, no sudden magical burst. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.680 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-073 | 00:04:15.900 - 00:04:19.560 | 3.660s | E03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 1, col 3; EXT-051.
- Framing: CU profile / eye level. Composition: Arga left facing screen-right toward fragment, shoulder catches blue light.
- Cue VO (estimasi): warna? Aku mencoba memahami apa yang sedang kulihat.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-051 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One shallow breath; hand remains holding wood; blue reflection soft; perform one gesture only across this render group, then hold.
- Guardrail: No moving fragment into face, no ring added outside panel
- Continuity: RG-051 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 6398 - 6489.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E03 (CU profile / eye level). Preserve exact composition: Arga left facing screen-right toward fragment, shoulder catches blue light. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-051 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One shallow breath; hand remains holding wood; blue reflection soft; perform one gesture only across this render group, then hold. Panel constraints: No moving fragment into face, no ring added outside panel. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.660 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-074 | 00:04:19.560 - 00:04:22.580 | 3.020s | E03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 1, col 3; EXT-051.
- Framing: CU profile / eye level. Composition: Arga left facing screen-right toward fragment, shoulder catches blue light.
- Cue VO (estimasi): Bukankah aku membela
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-051 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No moving fragment into face, no ring added outside panel
- Continuity: RG-051 segment 2/3; last approved frame of SYNC-073 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 6489 - 6564.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E03 (CU profile / eye level). Preserve exact composition: Arga left facing screen-right toward fragment, shoulder catches blue light. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-051 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No moving fragment into face, no ring added outside panel. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.020 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-073 (same panel/layout).

### SYNC-075 | 00:04:22.580 - 00:04:26.060 | 3.480s | E03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 1, col 3; EXT-051.
- Framing: CU profile / eye level. Composition: Arga left facing screen-right toward fragment, shoulder catches blue light.
- Cue VO (estimasi): seseorang yang kehilangan
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-051 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No moving fragment into face, no ring added outside panel
- Continuity: RG-051 segment 3/3; last approved frame of SYNC-074 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 6564 - 6652.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E03 (CU profile / eye level). Preserve exact composition: Arga left facing screen-right toward fragment, shoulder catches blue light. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-051 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No moving fragment into face, no ring added outside panel. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.480 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-074 (same panel/layout).

### SYNC-076 | 00:04:26.060 - 00:04:29.480 | 3.420s | E04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 1; EXT-052.
- Framing: MCU slight high angle. Composition: Arga left/center bows over fragment near chest; rings diffuse behind.
- Cue VO (estimasi): haknya? Bukankah aku
- Kamera: subtle digital push-in; scale change 0.00% → 0.49% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Head lowers subtly and grip settles; ring glow softens; perform one gesture only across this render group, then hold.
- Guardrail: Fragment remains in hand, no mask or new light source
- Continuity: RG-052 segment 1/4; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 6652 - 6737.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E04 (MCU slight high angle). Preserve exact composition: Arga left/center bows over fragment near chest; rings diffuse behind. Camera: subtle digital push-in; scale change 0.00% → 0.49% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Head lowers subtly and grip settles; ring glow softens; perform one gesture only across this render group, then hold. Panel constraints: Fragment remains in hand, no mask or new light source. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.420 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-077 | 00:04:29.480 - 00:04:32.920 | 3.440s | E04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 1; EXT-052.
- Framing: MCU slight high angle. Composition: Arga left/center bows over fragment near chest; rings diffuse behind.
- Cue VO (estimasi): berani melakukan sesuatu ketika orang lain
- Kamera: subtle digital push-in; scale change 0.49% → 0.99% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Fragment remains in hand, no mask or new light source
- Continuity: RG-052 segment 2/4; last approved frame of SYNC-076 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 6737 - 6823.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E04 (MCU slight high angle). Preserve exact composition: Arga left/center bows over fragment near chest; rings diffuse behind. Camera: subtle digital push-in; scale change 0.49% → 0.99% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Fragment remains in hand, no mask or new light source. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.440 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-076 (same panel/layout).

### SYNC-078 | 00:04:32.920 - 00:04:36.480 | 3.560s | E04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 1; EXT-052.
- Framing: MCU slight high angle. Composition: Arga left/center bows over fragment near chest; rings diffuse behind.
- Cue VO (estimasi): mungkin memilih diam? Lalu... mengapa aku justru mulai
- Kamera: subtle digital push-in; scale change 0.99% → 1.51% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Fragment remains in hand, no mask or new light source
- Continuity: RG-052 segment 3/4; last approved frame of SYNC-077 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 6823 - 6912.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E04 (MCU slight high angle). Preserve exact composition: Arga left/center bows over fragment near chest; rings diffuse behind. Camera: subtle digital push-in; scale change 0.99% → 1.51% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Fragment remains in hand, no mask or new light source. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.560 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-077 (same panel/layout).

### SYNC-079 | 00:04:36.480 - 00:04:39.880 | 3.400s | E04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 1; EXT-052.
- Framing: MCU slight high angle. Composition: Arga left/center bows over fragment near chest; rings diffuse behind.
- Cue VO (estimasi): meragukan diriku sendiri? Aku menatap Nara.
- Kamera: subtle digital push-in; scale change 1.51% → 2.00% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Fragment remains in hand, no mask or new light source
- Continuity: RG-052 segment 4/4; last approved frame of SYNC-078 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 6912 - 6997.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E04 (MCU slight high angle). Preserve exact composition: Arga left/center bows over fragment near chest; rings diffuse behind. Camera: subtle digital push-in; scale change 1.51% → 2.00% over this segment, cumulative within RG-052 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Fragment remains in hand, no mask or new light source. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.400 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-078 (same panel/layout).

### SYNC-080 | 00:04:39.880 - 00:04:43.240 | 3.360s | E05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 2; EXT-053.
- Framing: WS two-shot / seated eye level. Composition: Nara left and Arga right across kitchen table, bowl/jug centered.
- Cue VO (estimasi): Tidak ada kebanggaan seperti yang kubayangkan.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-053 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Nara lowers head slightly; Arga remains seated; table props fixed; perform one gesture only across this render group, then hold.
- Guardrail: Establish table axis; no handover yet, no mirrored image
- Continuity: RG-053 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 6997 - 7081.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E05 (WS two-shot / seated eye level). Preserve exact composition: Nara left and Arga right across kitchen table, bowl/jug centered. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-053 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Nara lowers head slightly; Arga remains seated; table props fixed; perform one gesture only across this render group, then hold. Panel constraints: Establish table axis; no handover yet, no mirrored image. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.360 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-081 | 00:04:43.240 - 00:04:46.740 | 3.500s | E05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 2; EXT-053.
- Framing: WS two-shot / seated eye level. Composition: Nara left and Arga right across kitchen table, bowl/jug centered.
- Cue VO (estimasi): Dia hanya mengatakan sesuatu yang sangat
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-053 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Establish table axis; no handover yet, no mirrored image
- Continuity: RG-053 segment 2/2; last approved frame of SYNC-080 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 7081 - 7168.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E05 (WS two-shot / seated eye level). Preserve exact composition: Nara left and Arga right across kitchen table, bowl/jug centered. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-053 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Establish table axis; no handover yet, no mirrored image. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.500 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-080 (same panel/layout).

### SYNC-082 | 00:04:46.740 - 00:04:50.260 | 3.520s | E06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 3; EXT-054.
- Framing: ECU insert / table height. Composition: Blue-sleeved palms from left below; Arga hand enters upper-right holding fragment.
- Cue VO (estimasi): sederhana. Dia cuma ingin
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-054 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Place fragment once into Nara palms; release and hold the result; perform one gesture only across this render group, then hold.
- Guardrail: One handover only; rigid fragment, no duplication
- Continuity: RG-054 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 7168 - 7256.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E06 (ECU insert / table height). Preserve exact composition: Blue-sleeved palms from left below; Arga hand enters upper-right holding fragment. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-054 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Place fragment once into Nara palms; release and hold the result; perform one gesture only across this render group, then hold. Panel constraints: One handover only; rigid fragment, no duplication. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.520 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-083 | 00:04:50.260 - 00:04:53.880 | 3.620s | E06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 2, col 3; EXT-054.
- Framing: ECU insert / table height. Composition: Blue-sleeved palms from left below; Arga hand enters upper-right holding fragment.
- Cue VO (estimasi): kepingannya kembali. Sesederhana itu. Tidak ada
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-054 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: One handover only; rigid fragment, no duplication
- Continuity: RG-054 segment 2/2; last approved frame of SYNC-082 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 7256 - 7347.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E06 (ECU insert / table height). Preserve exact composition: Blue-sleeved palms from left below; Arga hand enters upper-right holding fragment. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-054 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: One handover only; rigid fragment, no duplication. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-082 (same panel/layout).

### SYNC-084 | 00:04:53.880 - 00:04:57.680 | 3.800s | E07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 3, col 1; EXT-055.
- Framing: OTS MCU / seated eye level. Composition: Arga shoulder left foreground, Nara center-right clutching fragment.
- Cue VO (estimasi): permintaan untuk
- Kamera: subtle digital push-in; scale change 0.00% → 0.50% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Nara cups fragment gently and bows head; Arga foreground still; perform one gesture only across this render group, then hold.
- Guardrail: Fragment with Nara, no smile drawn; insert E06 bridges axis
- Continuity: RG-055 segment 1/4; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 7347 - 7442.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E07 (OTS MCU / seated eye level). Preserve exact composition: Arga shoulder left foreground, Nara center-right clutching fragment. Camera: subtle digital push-in; scale change 0.00% → 0.50% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Nara cups fragment gently and bows head; Arga foreground still; perform one gesture only across this render group, then hold. Panel constraints: Fragment with Nara, no smile drawn; insert E06 bridges axis. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.800 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-085 | 00:04:57.680 - 00:05:01.480 | 3.800s | E07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 3, col 1; EXT-055.
- Framing: OTS MCU / seated eye level. Composition: Arga shoulder left foreground, Nara center-right clutching fragment.
- Cue VO (estimasi): mempermalukan siapa pun. Tidak ada permintaan
- Kamera: subtle digital push-in; scale change 0.50% → 1.01% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Fragment with Nara, no smile drawn; insert E06 bridges axis
- Continuity: RG-055 segment 2/4; last approved frame of SYNC-084 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 7442 - 7537.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E07 (OTS MCU / seated eye level). Preserve exact composition: Arga shoulder left foreground, Nara center-right clutching fragment. Camera: subtle digital push-in; scale change 0.50% → 1.01% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Fragment with Nara, no smile drawn; insert E06 bridges axis. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.800 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-084 (same panel/layout).

### SYNC-086 | 00:05:01.480 - 00:05:05.280 | 3.800s | E07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 3, col 1; EXT-055.
- Framing: OTS MCU / seated eye level. Composition: Arga shoulder left foreground, Nara center-right clutching fragment.
- Cue VO (estimasi): agar aku membuktikan bahwa aku
- Kamera: subtle digital push-in; scale change 1.01% → 1.51% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Fragment with Nara, no smile drawn; insert E06 bridges axis
- Continuity: RG-055 segment 3/4; last approved frame of SYNC-085 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 7537 - 7632.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E07 (OTS MCU / seated eye level). Preserve exact composition: Arga shoulder left foreground, Nara center-right clutching fragment. Camera: subtle digital push-in; scale change 1.01% → 1.51% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Fragment with Nara, no smile drawn; insert E06 bridges axis. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.800 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-085 (same panel/layout).

### SYNC-087 | 00:05:05.280 - 00:05:09.000 | 3.720s | E07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 3, col 1; EXT-055.
- Framing: OTS MCU / seated eye level. Composition: Arga shoulder left foreground, Nara center-right clutching fragment.
- Cue VO (estimasi): lebih kuat. Tidak ada permintaan agar aku menjadi seorang
- Kamera: subtle digital push-in; scale change 1.51% → 2.00% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Fragment with Nara, no smile drawn; insert E06 bridges axis
- Continuity: RG-055 segment 4/4; last approved frame of SYNC-086 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 7632 - 7725.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E07 (OTS MCU / seated eye level). Preserve exact composition: Arga shoulder left foreground, Nara center-right clutching fragment. Camera: subtle digital push-in; scale change 1.51% → 2.00% over this segment, cumulative within RG-055 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Fragment with Nara, no smile drawn; insert E06 bridges axis. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.720 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-086 (same panel/layout).

### SYNC-088 | 00:05:09.000 - 00:05:12.640 | 3.640s | E08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 3, col 2; EXT-056.
- Framing: MS two-shot / seated eye level. Composition: Arga left extends empty palm; Nara right holds fragment; jug/bowl between.
- Cue VO (estimasi): pahlawan. Dia hanya menginginkan
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-056 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga reaches slightly then stops; Nara keeps fragment close; perform one gesture only across this render group, then hold.
- Guardrail: Respect Nara ownership; no touching, no reversal of screen side
- Continuity: RG-056 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 7725 - 7816.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E08 (MS two-shot / seated eye level). Preserve exact composition: Arga left extends empty palm; Nara right holds fragment; jug/bowl between. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-056 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga reaches slightly then stops; Nara keeps fragment close; perform one gesture only across this render group, then hold. Panel constraints: Respect Nara ownership; no touching, no reversal of screen side. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.640 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-089 | 00:05:12.640 - 00:05:16.260 | 3.620s | E08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 3, col 2; EXT-056.
- Framing: MS two-shot / seated eye level. Composition: Arga left extends empty palm; Nara right holds fragment; jug/bowl between.
- Cue VO (estimasi): apa yang menjadi haknya. Dan aku...
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-056 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Respect Nara ownership; no touching, no reversal of screen side
- Continuity: RG-056 segment 2/2; last approved frame of SYNC-088 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 7816 - 7906.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E08 (MS two-shot / seated eye level). Preserve exact composition: Arga left extends empty palm; Nara right holds fragment; jug/bowl between. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-056 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Respect Nara ownership; no touching, no reversal of screen side. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-088 (same panel/layout).

### SYNC-090 | 00:05:16.260 - 00:05:19.820 | 3.560s | E09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 3, col 3; EXT-057.
- Framing: OTS reflection / eye level. Composition: Arga left foreground, rainy window right shows crowd memory.
- Cue VO (estimasi): Telah menjadikan masalahnya sebagai panggung untuk membuktikan
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-057 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Rain streaks drift on glass; memory stays softly translucent; Arga still; perform one gesture only across this render group, then hold.
- Guardrail: Memory is reflection only, no literal crowd inside room
- Continuity: RG-057 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 7906 - 7996.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW background recognizable family cameo, and use approved generic-crowd keyframe if required
- I2V prompt: Animate only the approved keyframe for E09 (OTS reflection / eye level). Preserve exact composition: Arga left foreground, rainy window right shows crowd memory. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-057 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Rain streaks drift on glass; memory stays softly translucent; Arga still; perform one gesture only across this render group, then hold. Panel constraints: Memory is reflection only, no literal crowd inside room. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.560 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-091 | 00:05:19.820 - 00:05:23.340 | 3.520s | E10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 1; EXT-058.
- Framing: MLS seated / eye level. Composition: Arga centered on stool, elbows on thighs, both open hands, window left.
- Cue VO (estimasi): diriku sendiri. Untuk pertama kalinya, aku
- Kamera: subtle digital pull-back; scale change 0.00% → 0.67% over this segment, cumulative within RG-058 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Small shoulder drop and sustained bowed posture; perform one gesture only across this render group, then hold.
- Guardrail: No new prop, no actor leaving stool
- Continuity: RG-058 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 7996 - 8083.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E10 (MLS seated / eye level). Preserve exact composition: Arga centered on stool, elbows on thighs, both open hands, window left. Camera: subtle digital pull-back; scale change 0.00% → 0.67% over this segment, cumulative within RG-058 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Small shoulder drop and sustained bowed posture; perform one gesture only across this render group, then hold. Panel constraints: No new prop, no actor leaving stool. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.520 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-092 | 00:05:23.340 - 00:05:26.840 | 3.500s | E10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 1; EXT-058.
- Framing: MLS seated / eye level. Composition: Arga centered on stool, elbows on thighs, both open hands, window left.
- Cue VO (estimasi): merasa malu. Bukan karena
- Kamera: subtle digital pull-back; scale change 0.67% → 1.33% over this segment, cumulative within RG-058 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No new prop, no actor leaving stool
- Continuity: RG-058 segment 2/3; last approved frame of SYNC-091 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 8083 - 8171.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E10 (MLS seated / eye level). Preserve exact composition: Arga centered on stool, elbows on thighs, both open hands, window left. Camera: subtle digital pull-back; scale change 0.67% → 1.33% over this segment, cumulative within RG-058 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No new prop, no actor leaving stool. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.500 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-091 (same panel/layout).

### SYNC-093 | 00:05:26.840 - 00:05:30.340 | 3.500s | E10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 1; EXT-058.
- Framing: MLS seated / eye level. Composition: Arga centered on stool, elbows on thighs, both open hands, window left.
- Cue VO (estimasi): aku kalah. Tapi
- Kamera: subtle digital pull-back; scale change 1.33% → 2.00% over this segment, cumulative within RG-058 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No new prop, no actor leaving stool
- Continuity: RG-058 segment 3/3; last approved frame of SYNC-092 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 8171 - 8258.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E10 (MLS seated / eye level). Preserve exact composition: Arga centered on stool, elbows on thighs, both open hands, window left. Camera: subtle digital pull-back; scale change 1.33% → 2.00% over this segment, cumulative within RG-058 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No new prop, no actor leaving stool. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.500 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-092 (same panel/layout).

### SYNC-094 | 00:05:30.340 - 00:05:34.280 | 3.940s | E11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 2; EXT-059.
- Framing: OTS WS / seated eye level. Composition: Arga left foreground, empty stool right, rain window behind.
- Cue VO (estimasi): karena aku mulai memahami bahwa kemenangan yang
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-059 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Rain moves behind window; Arga stays still, stool remains empty; perform one gesture only across this render group, then hold.
- Guardrail: No Nara enters; preserve negative space
- Continuity: RG-059 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 8258 - 8357.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E11 (OTS WS / seated eye level). Preserve exact composition: Arga left foreground, empty stool right, rain window behind. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-059 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Rain moves behind window; Arga stays still, stool remains empty; perform one gesture only across this render group, then hold. Panel constraints: No Nara enters; preserve negative space. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.940 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-095 | 00:05:34.280 - 00:05:38.280 | 4.000s | E11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 2; EXT-059.
- Framing: OTS WS / seated eye level. Composition: Arga left foreground, empty stool right, rain window behind.
- Cue VO (estimasi): kurasakan mungkin telah menyakiti orang lain.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-059 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No Nara enters; preserve negative space
- Continuity: RG-059 segment 2/2; last approved frame of SYNC-094 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 8357 - 8457.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E11 (OTS WS / seated eye level). Preserve exact composition: Arga left foreground, empty stool right, rain window behind. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-059 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No Nara enters; preserve negative space. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-094 (same panel/layout).

### SYNC-096 | 00:05:38.280 - 00:05:41.820 | 3.540s | E12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 3; EXT-060.
- Framing: MS two-shot / seated eye level. Composition: Arga left, Nara right holding fragment, bowl and jug center.
- Cue VO (estimasi): Aku bahkan tidak pernah bertanya
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-060 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga head lowers; Nara quietly holds fragment, no transfer again; perform one gesture only across this render group, then hold.
- Guardrail: Match E08 axis and prop placement, no additional gestures
- Continuity: RG-060 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 8457 - 8546.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E12 (MS two-shot / seated eye level). Preserve exact composition: Arga left, Nara right holding fragment, bowl and jug center. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-060 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga head lowers; Nara quietly holds fragment, no transfer again; perform one gesture only across this render group, then hold. Panel constraints: Match E08 axis and prop placement, no additional gestures. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.540 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-097 | 00:05:41.820 - 00:05:45.820 | 4.000s | E12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 3; EXT-060.
- Framing: MS two-shot / seated eye level. Composition: Arga left, Nara right holding fragment, bowl and jug center.
- Cue VO (estimasi): kepada Nara tentang apa yang sebenarnya dia
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-060 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Match E08 axis and prop placement, no additional gestures
- Continuity: RG-060 segment 2/3; last approved frame of SYNC-096 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 8546 - 8646.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E12 (MS two-shot / seated eye level). Preserve exact composition: Arga left, Nara right holding fragment, bowl and jug center. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-060 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Match E08 axis and prop placement, no additional gestures. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-096 (same panel/layout).

### SYNC-098 | 00:05:45.820 - 00:05:49.540 | 3.720s | E12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_E_049-060.png, row 4, col 3; EXT-060.
- Framing: MS two-shot / seated eye level. Composition: Arga left, Nara right holding fragment, bowl and jug center.
- Cue VO (estimasi): inginkan. Aku langsung memutuskan semuanya untuknya.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-060 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Match E08 axis and prop placement, no additional gestures
- Continuity: RG-060 segment 3/3; last approved frame of SYNC-097 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 8646 - 8738.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for E12 (MS two-shot / seated eye level). Preserve exact composition: Arga left, Nara right holding fragment, bowl and jug center. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-060 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Match E08 axis and prop placement, no additional gestures. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.720 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-097 (same panel/layout).

### SYNC-099 | 00:05:49.540 - 00:05:53.540 | 4.000s | F01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 1; EXT-061.
- Framing: MLS rear three-quarter / eye level. Composition: Arga left foreground facing Nara and Ibu right beside house/courtyard.
- Cue VO (estimasi): Aku menyebutnya perlindungan. Padahal... mungkin aku sedang
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-061 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga turns head a few degrees toward family; Nara/Ibu stay together; perform one gesture only across this render group, then hold.
- Guardrail: Do not add mask; family in this panel intentional subject to canon review
- Continuity: RG-061 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 8738 - 8838.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW family staging/framing as memory or actual scene
- I2V prompt: Animate only the approved keyframe for F01 (MLS rear three-quarter / eye level). Preserve exact composition: Arga left foreground facing Nara and Ibu right beside house/courtyard. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-061 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga turns head a few degrees toward family; Nara/Ibu stay together; perform one gesture only across this render group, then hold. Panel constraints: Do not add mask; family in this panel intentional subject to canon review. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-100 | 00:05:53.540 - 00:05:57.220 | 3.680s | F01
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 1; EXT-061.
- Framing: MLS rear three-quarter / eye level. Composition: Arga left foreground facing Nara and Ibu right beside house/courtyard.
- Cue VO (estimasi): memaksakan kehendakku sendiri. Ketika
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-061 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Do not add mask; family in this panel intentional subject to canon review
- Continuity: RG-061 segment 2/2; last approved frame of SYNC-099 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 8838 - 8930.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW family staging/framing as memory or actual scene
- I2V prompt: Animate only the approved keyframe for F01 (MLS rear three-quarter / eye level). Preserve exact composition: Arga left foreground facing Nara and Ibu right beside house/courtyard. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-061 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Do not add mask; family in this panel intentional subject to canon review. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.680 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-099 (same panel/layout).

### SYNC-101 | 00:05:57.220 - 00:06:00.840 | 3.620s | F02
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 2; EXT-062.
- Framing: EWS centered / eye level. Composition: Symmetrical pavilion, participants in two rows, open central path.
- Cue VO (estimasi): penutupan Batch dimulai, suasana terasa berbeda.
- Kamera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 3.00% over this segment, cumulative within RG-062 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Banners move softly; rows remain still; very slow forward drift; perform one gesture only across this render group, then hold.
- Guardrail: No marching, crowd cloning, or horizon tilt
- Continuity: RG-062 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 8930 - 9021.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F02 (EWS centered / eye level). Preserve exact composition: Symmetrical pavilion, participants in two rows, open central path. Camera: gentle forward tracking in existing direction, no orbit; frame travel 0.00% → 3.00% over this segment, cumulative within RG-062 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Banners move softly; rows remain still; very slow forward drift; perform one gesture only across this render group, then hold. Panel constraints: No marching, crowd cloning, or horizon tilt. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-102 | 00:06:00.840 - 00:06:04.580 | 3.740s | F03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 3; EXT-063.
- Framing: MLS frontal / low angle. Composition: Unmasked Arga center before pavilion, palms open, rings upper left/right.
- Cue VO (estimasi): Aku berusaha terlihat tenang. Namun di dalam diriku,
- Kamera: subtle digital push-in; scale change 0.00% → 0.40% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: One slow inhale, arms held open; rings pulse softly; perform one gesture only across this render group, then hold.
- Guardrail: No mask or rise into air; keep architecture and ring sides
- Continuity: RG-063 segment 1/5; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 9021 - 9114.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F03 (MLS frontal / low angle). Preserve exact composition: Unmasked Arga center before pavilion, palms open, rings upper left/right. Camera: subtle digital push-in; scale change 0.00% → 0.40% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: One slow inhale, arms held open; rings pulse softly; perform one gesture only across this render group, then hold. Panel constraints: No mask or rise into air; keep architecture and ring sides. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.740 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-103 | 00:06:04.580 - 00:06:08.500 | 3.920s | F03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 3; EXT-063.
- Framing: MLS frontal / low angle. Composition: Unmasked Arga center before pavilion, palms open, rings upper left/right.
- Cue VO (estimasi): berbagai pertanyaan terus bermunculan.
- Kamera: subtle digital push-in; scale change 0.40% → 0.83% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No mask or rise into air; keep architecture and ring sides
- Continuity: RG-063 segment 2/5; last approved frame of SYNC-102 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 9114 - 9212.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F03 (MLS frontal / low angle). Preserve exact composition: Unmasked Arga center before pavilion, palms open, rings upper left/right. Camera: subtle digital push-in; scale change 0.40% → 0.83% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No mask or rise into air; keep architecture and ring sides. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.920 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-102 (same panel/layout).

### SYNC-104 | 00:06:08.500 - 00:06:12.380 | 3.880s | F03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 3; EXT-063.
- Framing: MLS frontal / low angle. Composition: Unmasked Arga center before pavilion, palms open, rings upper left/right.
- Cue VO (estimasi): Bagaimana jika selama ini
- Kamera: subtle digital push-in; scale change 0.83% → 1.25% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No mask or rise into air; keep architecture and ring sides
- Continuity: RG-063 segment 3/5; last approved frame of SYNC-103 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 9212 - 9310.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F03 (MLS frontal / low angle). Preserve exact composition: Unmasked Arga center before pavilion, palms open, rings upper left/right. Camera: subtle digital push-in; scale change 0.83% → 1.25% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No mask or rise into air; keep architecture and ring sides. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.880 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-103 (same panel/layout).

### SYNC-105 | 00:06:12.380 - 00:06:15.920 | 3.540s | F03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 3; EXT-063.
- Framing: MLS frontal / low angle. Composition: Unmasked Arga center before pavilion, palms open, rings upper left/right.
- Cue VO (estimasi): aku salah memahami
- Kamera: subtle digital push-in; scale change 1.25% → 1.63% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No mask or rise into air; keep architecture and ring sides
- Continuity: RG-063 segment 4/5; last approved frame of SYNC-104 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 9310 - 9398.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F03 (MLS frontal / low angle). Preserve exact composition: Unmasked Arga center before pavilion, palms open, rings upper left/right. Camera: subtle digital push-in; scale change 1.25% → 1.63% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No mask or rise into air; keep architecture and ring sides. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.540 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-104 (same panel/layout).

### SYNC-106 | 00:06:15.920 - 00:06:19.340 | 3.420s | F03
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 1, col 3; EXT-063.
- Framing: MLS frontal / low angle. Composition: Unmasked Arga center before pavilion, palms open, rings upper left/right.
- Cue VO (estimasi): keberanian?
- Kamera: subtle digital push-in; scale change 1.63% → 2.00% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No mask or rise into air; keep architecture and ring sides
- Continuity: RG-063 segment 5/5; last approved frame of SYNC-105 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 9398 - 9484.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F03 (MLS frontal / low angle). Preserve exact composition: Unmasked Arga center before pavilion, palms open, rings upper left/right. Camera: subtle digital push-in; scale change 1.63% → 2.00% over this segment, cumulative within RG-063 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No mask or rise into air; keep architecture and ring sides. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.420 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-105 (same panel/layout).

### SYNC-107 | 00:06:19.340 - 00:06:22.800 | 3.460s | F04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 2, col 1; EXT-064.
- Framing: MLS side profile / eye level. Composition: Arga left facing right, participant rows right midground, courtyard.
- Cue VO (estimasi): Bagaimana jika niat baik tidak selalu
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-064 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga maintains profile, slow breath, distant fabric sway; perform one gesture only across this render group, then hold.
- Guardrail: No orbit or turning into another angle; no mask
- Continuity: RG-064 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 9484 - 9570.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F04 (MLS side profile / eye level). Preserve exact composition: Arga left facing right, participant rows right midground, courtyard. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-064 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga maintains profile, slow breath, distant fabric sway; perform one gesture only across this render group, then hold. Panel constraints: No orbit or turning into another angle; no mask. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.460 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-108 | 00:06:22.800 - 00:06:26.260 | 3.460s | F04
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 2, col 1; EXT-064.
- Framing: MLS side profile / eye level. Composition: Arga left facing right, participant rows right midground, courtyard.
- Cue VO (estimasi): menghasilkan tindakan yang baik? Bagaimana
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-064 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No orbit or turning into another angle; no mask
- Continuity: RG-064 segment 2/2; last approved frame of SYNC-107 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 9570 - 9656.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F04 (MLS side profile / eye level). Preserve exact composition: Arga left facing right, participant rows right midground, courtyard. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-064 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No orbit or turning into another angle; no mask. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.460 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-107 (same panel/layout).

### SYNC-109 | 00:06:26.260 - 00:06:30.180 | 3.920s | F05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 2, col 2; EXT-065.
- Framing: MCU low angle. Composition: Arga center chin up, open palms lower frame, two rings overhead.
- Cue VO (estimasi): jika sesuatu yang selama ini kuanggap sebagai kekuatanku...
- Kamera: subtle digital push-in; scale change 0.00% → 0.99% over this segment, cumulative within RG-065 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Slight chin lift, rings shimmer softly, fixed arms; perform one gesture only across this render group, then hold.
- Guardrail: No morph or mask reveal in F05
- Continuity: RG-065 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 9656 - 9754.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F05 (MCU low angle). Preserve exact composition: Arga center chin up, open palms lower frame, two rings overhead. Camera: subtle digital push-in; scale change 0.00% → 0.99% over this segment, cumulative within RG-065 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Slight chin lift, rings shimmer softly, fixed arms; perform one gesture only across this render group, then hold. Panel constraints: No morph or mask reveal in F05. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.920 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-110 | 00:06:30.180 - 00:06:34.180 | 4.000s | F05
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 2, col 2; EXT-065.
- Framing: MCU low angle. Composition: Arga center chin up, open palms lower frame, two rings overhead.
- Cue VO (estimasi): Justru merupakan kelemahanku? Kemudian sebuah nama terdengar. Klono
- Kamera: subtle digital push-in; scale change 0.99% → 2.00% over this segment, cumulative within RG-065 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: No morph or mask reveal in F05
- Continuity: RG-065 segment 2/2; last approved frame of SYNC-109 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 9754 - 9854.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F05 (MCU low angle). Preserve exact composition: Arga center chin up, open palms lower frame, two rings overhead. Camera: subtle digital push-in; scale change 0.99% → 2.00% over this segment, cumulative within RG-065 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: No morph or mask reveal in F05. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-109 (same panel/layout).

### SYNC-111 | 00:06:34.180 - 00:06:38.180 | 4.000s | F06
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 2, col 3; EXT-066.
- Framing: MCU three-quarter / low angle. Composition: First masked Arga centered, red/gold mask and old maroon shirt, pavilion roof left.
- Cue VO (estimasi): Sewandono. Klono. Nama itu kini melekat pada
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-066 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Already-revealed mask remains rigid; gentle breathing in shoulders, leaves move; perform one gesture only across this render group, then hold.
- Guardrail: Cut to this keyframe at verified name; no visible mask morph; no mouth/eye movement
- Continuity: RG-066 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 9854 - 9954.
- QC: REVIEW VO timestamp; composition locked to original panel; VERIFY exact first Klono Sewandono name cue before render
- I2V prompt: Animate only the approved keyframe for F06 (MCU three-quarter / low angle). Preserve exact composition: First masked Arga centered, red/gold mask and old maroon shirt, pavilion roof left. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-066 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Already-revealed mask remains rigid; gentle breathing in shoulders, leaves move; perform one gesture only across this render group, then hold. Panel constraints: Cut to this keyframe at verified name; no visible mask morph; no mouth/eye movement. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-112 | 00:06:38.180 - 00:06:42.120 | 3.940s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): diriku. Aku tidak langsung memahami maknanya. Aku hanya
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-067 segment 1/4; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 9954 - 10053.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.940 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-113 | 00:06:42.120 - 00:06:46.060 | 3.940s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): merasakan sesuatu yang sulit kujelaskan. Seolah-olah aku sedang
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-067 segment 2/4; last approved frame of SYNC-112 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 10053 - 10152.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.940 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-112 (same panel/layout).

### SYNC-114 | 00:06:46.060 - 00:06:49.760 | 3.700s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): berhadapan dengan bagian dari diriku
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-067 segment 3/4; last approved frame of SYNC-113 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 10152 - 10244.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.700 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-113 (same panel/layout).

### SYNC-115 | 00:06:49.760 - 00:06:53.420 | 3.660s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): sendiri yang selama ini tidak
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-067 segment 4/4; last approved frame of SYNC-114 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 10244 - 10336.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-067 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.660 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-114 (same panel/layout).

### SYNC-116 | 00:06:53.420 - 00:06:57.040 | 3.620s | F09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 3; EXT-069.
- Framing: MCU three-quarter / eye level. Composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau.
- Cue VO (estimasi): ingin kulihat. Aku masih ingin melindungi keluargaku.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-068 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga gently rests palm; family held still, subtle soft light; perform one gesture only across this render group, then hold.
- Guardrail: Do not make family interact or approach; no forced canon event, treat as subjective visual
- Continuity: RG-068 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 10336 - 10426.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW family staging/framing as memory or actual scene
- I2V prompt: Animate only the approved keyframe for F09 (MCU three-quarter / eye level). Preserve exact composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-068 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga gently rests palm; family held still, subtle soft light; perform one gesture only across this render group, then hold. Panel constraints: Do not make family interact or approach; no forced canon event, treat as subjective visual. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-117 | 00:06:57.040 - 00:07:00.620 | 3.580s | F09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 3; EXT-069.
- Framing: MCU three-quarter / eye level. Composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau.
- Cue VO (estimasi): Aku masih ingin menjadi kakak yang bisa diandalkan oleh
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-068 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Do not make family interact or approach; no forced canon event, treat as subjective visual
- Continuity: RG-068 segment 2/2; last approved frame of SYNC-116 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 10426 - 10516.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW family staging/framing as memory or actual scene
- I2V prompt: Animate only the approved keyframe for F09 (MCU three-quarter / eye level). Preserve exact composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-068 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Do not make family interact or approach; no forced canon event, treat as subjective visual. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.580 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-116 (same panel/layout).

### SYNC-118 | 00:07:00.620 - 00:07:03.900 | 3.280s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): Nara. Keinginan itu tidak berubah.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-069 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-069 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 10516 - 10598.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-069 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.280 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-119 | 00:07:03.900 - 00:07:07.440 | 3.540s | F10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 1; EXT-070.
- Framing: OTS MLS / eye level. Composition: Back of young masked Arga left foreground; older Mentor centered on stairs.
- Cue VO (estimasi): Tapi mungkin caraku memahaminya yang harus berubah.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-070 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold.
- Guardrail: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either
- Continuity: RG-070 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 10598 - 10686.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F10 (OTS MLS / eye level). Preserve exact composition: Back of young masked Arga left foreground; older Mentor centered on stairs. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-070 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold. Panel constraints: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.540 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-120 | 00:07:07.440 - 00:07:11.060 | 3.620s | F09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 3; EXT-069.
- Framing: MCU three-quarter / eye level. Composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau.
- Cue VO (estimasi): Melindungi seseorang tidak
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-071 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga gently rests palm; family held still, subtle soft light; perform one gesture only across this render group, then hold.
- Guardrail: Do not make family interact or approach; no forced canon event, treat as subjective visual
- Continuity: RG-071 segment 1/2; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 10686 - 10776.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW family staging/framing as memory or actual scene
- I2V prompt: Animate only the approved keyframe for F09 (MCU three-quarter / eye level). Preserve exact composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-071 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga gently rests palm; family held still, subtle soft light; perform one gesture only across this render group, then hold. Panel constraints: Do not make family interact or approach; no forced canon event, treat as subjective visual. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-121 | 00:07:11.060 - 00:07:14.380 | 3.320s | F09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 3; EXT-069.
- Framing: MCU three-quarter / eye level. Composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau.
- Cue VO (estimasi): berarti mengambil alih semua keputusannya. Membela
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-071 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Do not make family interact or approach; no forced canon event, treat as subjective visual
- Continuity: RG-071 segment 2/2; last approved frame of SYNC-120 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 10776 - 10860.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW family staging/framing as memory or actual scene
- I2V prompt: Animate only the approved keyframe for F09 (MCU three-quarter / eye level). Preserve exact composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-071 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Do not make family interact or approach; no forced canon event, treat as subjective visual. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.320 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-120 (same panel/layout).

### SYNC-122 | 00:07:14.380 - 00:07:17.660 | 3.280s | F10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 1; EXT-070.
- Framing: OTS MLS / eye level. Composition: Back of young masked Arga left foreground; older Mentor centered on stairs.
- Cue VO (estimasi): kebenaran tidak berarti aku boleh merendahkan
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-072 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold.
- Guardrail: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either
- Continuity: RG-072 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 10860 - 10942.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F10 (OTS MLS / eye level). Preserve exact composition: Back of young masked Arga left foreground; older Mentor centered on stairs. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-072 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold. Panel constraints: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.280 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-123 | 00:07:17.660 - 00:07:21.440 | 3.780s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): orang lain. Dan keberanian... Mungkin keberanian
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-073 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-073 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 10942 - 11036.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-073 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.780 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-124 | 00:07:21.440 - 00:07:24.640 | 3.200s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): juga berarti berani mengakui
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-073 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-073 segment 2/3; last approved frame of SYNC-123 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 11036 - 11116.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-073 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.200 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-123 (same panel/layout).

### SYNC-125 | 00:07:24.640 - 00:07:28.000 | 3.360s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): bahwa diriku bisa salah. Mentorku pernah
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-073 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-073 segment 3/3; last approved frame of SYNC-124 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 11116 - 11200.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-073 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.360 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-124 (same panel/layout).

### SYNC-126 | 00:07:28.000 - 00:07:31.200 | 3.200s | F11
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 2; EXT-071.
- Framing: OTS MS / eye level. Composition: Arga left foreground, Mentor center-right extends open palm on pavilion stairs.
- Cue VO (estimasi): berkata... Berani itu baik. Merasa selalu
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-074 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Mentor makes one small open-palm emphasis then holds; Arga remains still; perform one gesture only across this render group, then hold.
- Guardrail: No lip-sync, no new movements, retain distinct outfits/masks
- Continuity: RG-074 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 11200 - 11280.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F11 (OTS MS / eye level). Preserve exact composition: Arga left foreground, Mentor center-right extends open palm on pavilion stairs. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-074 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Mentor makes one small open-palm emphasis then holds; Arga remains still; perform one gesture only across this render group, then hold. Panel constraints: No lip-sync, no new movements, retain distinct outfits/masks. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.200 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-127 | 00:07:31.200 - 00:07:34.800 | 3.600s | F10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 1; EXT-070.
- Framing: OTS MLS / eye level. Composition: Back of young masked Arga left foreground; older Mentor centered on stairs.
- Cue VO (estimasi): benar... tidak. Kalimat yang sederhana. Tapi semakin
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-075 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold.
- Guardrail: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either
- Continuity: RG-075 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 11280 - 11370.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F10 (OTS MLS / eye level). Preserve exact composition: Back of young masked Arga left foreground; older Mentor centered on stairs. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-075 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold. Panel constraints: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.600 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-128 | 00:07:34.800 - 00:07:38.120 | 3.320s | F07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 1; EXT-067.
- Framing: CU frontal / eye level. Composition: Fixed mask fills center; gold wings fully readable, blurred warm foliage.
- Cue VO (estimasi): kupikirkan, semakin berat maknanya. Karena
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-076 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hold mask as carved material; a few existing leaves drift; perform one gesture only across this render group, then hold.
- Guardrail: No blinking, no moving mask teeth, no expression change
- Continuity: RG-076 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 11370 - 11453.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F07 (CU frontal / eye level). Preserve exact composition: Fixed mask fills center; gold wings fully readable, blurred warm foliage. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-076 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hold mask as carved material; a few existing leaves drift; perform one gesture only across this render group, then hold. Panel constraints: No blinking, no moving mask teeth, no expression change. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.320 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-129 | 00:07:38.120 - 00:07:41.740 | 3.620s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): mengalahkan orang lain mungkin tidak sesulit
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-077 segment 1/4; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 11453 - 11544.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.620 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-130 | 00:07:41.740 - 00:07:45.640 | 3.900s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): mengalahkan kesombongan dalam diri sendiri.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-077 segment 2/4; last approved frame of SYNC-129 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 11544 - 11641.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.900 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-129 (same panel/layout).

### SYNC-131 | 00:07:45.640 - 00:07:48.840 | 3.200s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): Aku belum menjadi seseorang yang lebih baik.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-077 segment 3/4; last approved frame of SYNC-130 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 11641 - 11721.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.200 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-130 (same panel/layout).

### SYNC-132 | 00:07:48.840 - 00:07:52.020 | 3.180s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): Aku masih belajar. Aku
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-077 segment 4/4; last approved frame of SYNC-131 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 11721 - 11800.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-077 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.180 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-131 (same panel/layout).

### SYNC-133 | 00:07:52.020 - 00:07:55.860 | 3.840s | F07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 1; EXT-067.
- Framing: CU frontal / eye level. Composition: Fixed mask fills center; gold wings fully readable, blurred warm foliage.
- Cue VO (estimasi): masih bisa marah. Masih bisa takut. Masih bisa salah. Namun
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-078 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hold mask as carved material; a few existing leaves drift; perform one gesture only across this render group, then hold.
- Guardrail: No blinking, no moving mask teeth, no expression change
- Continuity: RG-078 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 11800 - 11896.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F07 (CU frontal / eye level). Preserve exact composition: Fixed mask fills center; gold wings fully readable, blurred warm foliage. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-078 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hold mask as carved material; a few existing leaves drift; perform one gesture only across this render group, then hold. Panel constraints: No blinking, no moving mask teeth, no expression change. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.840 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-134 | 00:07:55.860 - 00:07:59.580 | 3.720s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): sekarang, aku tahu bahwa musuh
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-079 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-079 segment 1/3; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 11896 - 11990.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-079 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Slow shoulder breath; rings shimmer, no turning or moving face; perform one gesture only across this render group, then hold. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.720 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-135 | 00:07:59.580 - 00:08:02.880 | 3.300s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): terbesarku mungkin bukan selalu orang yang
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-079 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-079 segment 2/3; last approved frame of SYNC-134 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 11990 - 12072.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-079 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.300 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-134 (same panel/layout).

### SYNC-136 | 00:08:02.880 - 00:08:06.220 | 3.340s | F08
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 2; EXT-068.
- Framing: MCU profile / low angle. Composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right.
- Cue VO (estimasi): berdiri di hadapanku. Mungkin... Dia adalah
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-079 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles.
- Guardrail: Lock mask silhouette, ring order blue-gold then maroon
- Continuity: RG-079 segment 3/3; last approved frame of SYNC-135 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 12072 - 12156.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F08 (MCU profile / low angle). Preserve exact composition: Masked Arga left looking screen-right/up; rings upper right area, roof bottom right. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-079 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Panel constraints: Lock mask silhouette, ring order blue-gold then maroon. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.340 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-135 (same panel/layout).

### SYNC-137 | 00:08:06.220 - 00:08:09.660 | 3.440s | F07
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 1; EXT-067.
- Framing: CU frontal / eye level. Composition: Fixed mask fills center; gold wings fully readable, blurred warm foliage.
- Cue VO (estimasi): bagian dari diriku sendiri. Namaku Arga.
- Kamera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-080 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hold mask as carved material; a few existing leaves drift; perform one gesture only across this render group, then hold.
- Guardrail: No blinking, no moving mask teeth, no expression change
- Continuity: RG-080 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 12156 - 12242.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F07 (CU frontal / eye level). Preserve exact composition: Fixed mask fills center; gold wings fully readable, blurred warm foliage. Camera: subtle digital push-in; scale change 0.00% → 2.00% over this segment, cumulative within RG-080 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hold mask as carved material; a few existing leaves drift; perform one gesture only across this render group, then hold. Panel constraints: No blinking, no moving mask teeth, no expression change. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.440 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-138 | 00:08:09.660 - 00:08:13.120 | 3.460s | F09
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 3, col 3; EXT-069.
- Framing: MCU three-quarter / eye level. Composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau.
- Cue VO (estimasi): Aku hanya ingin melindungi orang-orang yang kucintai.
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-081 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga gently rests palm; family held still, subtle soft light; perform one gesture only across this render group, then hold.
- Guardrail: Do not make family interact or approach; no forced canon event, treat as subjective visual
- Continuity: RG-081 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 12242 - 12328.
- QC: REVIEW VO timestamp; composition locked to original panel; REVIEW family staging/framing as memory or actual scene
- I2V prompt: Animate only the approved keyframe for F09 (MCU three-quarter / eye level). Preserve exact composition: Masked Arga front-left hand on chest; Nara and Ibu behind right as memory tableau. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-081 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga gently rests palm; family held still, subtle soft light; perform one gesture only across this render group, then hold. Panel constraints: Do not make family interact or approach; no forced canon event, treat as subjective visual. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.460 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-139 | 00:08:13.120 - 00:08:16.460 | 3.340s | F10
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 1; EXT-070.
- Framing: OTS MLS / eye level. Composition: Back of young masked Arga left foreground; older Mentor centered on stairs.
- Cue VO (estimasi): Tapi perjalanan ini akan mengajarkanku...
- Kamera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-082 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold.
- Guardrail: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either
- Continuity: RG-082 segment 1/1; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 12328 - 12412.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F10 (OTS MLS / eye level). Preserve exact composition: Back of young masked Arga left foreground; older Mentor centered on stairs. Camera: locked tripod, no camera motion; movement 0.00% → 0.00% over this segment, cumulative within RG-082 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Mentor posture steady hands clasped, Arga listens quietly; perform one gesture only across this render group, then hold. Panel constraints: Two distinct characters, preserve mentor cloak vs Arga maroon; do not transform either. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.340 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-140 | 00:08:16.460 - 00:08:20.460 | 4.000s | F12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 3; EXT-072.
- Framing: EWS rear centered / eye level. Composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage.
- Cue VO (estimasi): Bahwa kekuatan tanpa kebijaksanaan bisa berubah menjadi
- Kamera: subtle digital pull-back; scale change 0.00% → 0.61% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Arga stays grounded; rings fade slowly only in final tail; sunset wind barely moves leaves; perform one gesture only across this render group, then hold. Maintain ring visibility and slow breathing until final segment; no early fade.
- Guardrail: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated
- Continuity: RG-083 segment 1/5; approved independent 16:9 keyframe matching panel composition; HARD CUT to referenced panel.
- Frame range (25fps, exclusive out): 12412 - 12512.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F12 (EWS rear centered / eye level). Preserve exact composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage. Camera: subtle digital pull-back; scale change 0.00% → 0.61% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Arga stays grounded; rings fade slowly only in final tail; sunset wind barely moves leaves; perform one gesture only across this render group, then hold. Maintain ring visibility and slow breathing until final segment; no early fade. Panel constraints: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 4.000 seconds at 25 fps, 16:9; silent video only. approved independent 16:9 keyframe matching panel composition.

### SYNC-141 | 00:08:20.460 - 00:08:24.300 | 3.840s | F12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 3; EXT-072.
- Framing: EWS rear centered / eye level. Composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage.
- Cue VO (estimasi): sesuatu yang berbahaya. Dan inilah
- Kamera: subtle digital pull-back; scale change 0.61% → 1.20% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Maintain ring visibility and slow breathing until final segment; no early fade.
- Guardrail: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated
- Continuity: RG-083 segment 2/5; last approved frame of SYNC-140 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 12512 - 12608.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F12 (EWS rear centered / eye level). Preserve exact composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage. Camera: subtle digital pull-back; scale change 0.61% → 1.20% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Maintain ring visibility and slow breathing until final segment; no early fade. Panel constraints: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.840 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-140 (same panel/layout).

### SYNC-142 | 00:08:24.300 - 00:08:28.200 | 3.900s | F12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 3; EXT-072.
- Framing: EWS rear centered / eye level. Composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage.
- Cue VO (estimasi): awal kisahku. Sebagai...
- Kamera: subtle digital pull-back; scale change 1.20% → 1.80% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Maintain ring visibility and slow breathing until final segment; no early fade.
- Guardrail: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated
- Continuity: RG-083 segment 3/5; last approved frame of SYNC-141 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 12608 - 12705.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F12 (EWS rear centered / eye level). Preserve exact composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage. Camera: subtle digital pull-back; scale change 1.20% → 1.80% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Maintain ring visibility and slow breathing until final segment; no early fade. Panel constraints: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.900 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-141 (same panel/layout).

### SYNC-143 | 00:08:28.200 - 00:08:32.120 | 3.920s | F12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 3; EXT-072.
- Framing: EWS rear centered / eye level. Composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage.
- Cue VO (estimasi): Klono Sewandono.
- Kamera: subtle digital pull-back; scale change 1.80% → 2.40% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Maintain ring visibility and slow breathing until final segment; no early fade.
- Guardrail: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated
- Continuity: RG-083 segment 4/5; last approved frame of SYNC-142 (same panel/layout); CONTINUATION; no visible cut/reset; overlap handles trim to existing timecode.
- Frame range (25fps, exclusive out): 12705 - 12803.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F12 (EWS rear centered / eye level). Preserve exact composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage. Camera: subtle digital pull-back; scale change 1.80% → 2.40% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Continue preceding end pose and movement, do not replay opening/gesture/hand-over. Preserve momentum and environmental loops, allow only small breathing or ambient motion after action settles. Maintain ring visibility and slow breathing until final segment; no early fade. Panel constraints: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.920 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-142 (same panel/layout).

### SYNC-144 | 00:08:32.120 - 00:08:36.049 | 3.929s | F12
- Panel source: matrices/KLONO_EP01_EXT_Matrix_F_061-072.png, row 4, col 3; EXT-072.
- Framing: EWS rear centered / eye level. Composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage.
- Cue VO (estimasi): [Ekor audio / fade — indikatif]
- Kamera: subtle digital pull-back; scale change 2.40% → 3.00% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect.
- Action: Hold final silhouette and composition. Quiet ambient motion; fade picture to black in last ~2 seconds in editor while original audio tail completes. No title or text.
- Guardrail: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated
- Continuity: RG-083 segment 5/5; last approved frame of SYNC-143 (same panel/layout); CONTINUATION + editorial fade to black.
- Frame range (25fps, exclusive out): 12803 - 12902.
- QC: REVIEW VO timestamp; composition locked to original panel
- I2V prompt: Animate only the approved keyframe for F12 (EWS rear centered / eye level). Preserve exact composition: Small Arga back centered before pavilion, rings upper frame, sunset foliage. Camera: subtle digital pull-back; scale change 2.40% → 3.00% over this segment, cumulative within RG-083 (not per clip). Apply only the incremental difference to the input keyframe; do not reapply cumulative scale or travel. Keep panel axis, focal point and aspect. Action: Hold final silhouette and composition. Quiet ambient motion; fade picture to black in last ~2 seconds in editor while original audio tail completes. No title or text. Panel constraints: Keep silhouette and architecture, no turn or new text; final fade editorial, not generated. Hand-drawn cinematic 2D cel illustration, restrained natural motion, consistent linework, colors, lighting, scale and screen direction. 3.929 seconds at 25 fps, 16:9; silent video only. last approved frame of SYNC-143 (same panel/layout).

## 5. Negative prompt global
No new angle/orbit/reverse/whip pan/handheld shake, no zoom snap, no facial features or lip-sync on faceless people, no animated mask eyes/teeth, no morphing, extra limbs/fingers, costume swap, character duplication, flicker, new characters/props, text/subtitles/logos/watermarks, 3D style, or generated audio.

## 6. Gate sebelum produksi
1. Validasi cue dengan MP3, geser marker hanya bila editor menyetujui. 2. Buat keyframe 16:9 per panel setelah canon review. 3. Render pendek per group dan lakukan check frame pertama/terakhir. 4. Assembly 144 marker, audio asli. 5. Review visual, arah gerak, prop, mask, fade.