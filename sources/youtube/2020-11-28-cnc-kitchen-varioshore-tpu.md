---
title: "Source notes: Super Soft TPU by FOAMING! - colorFabb varioShore TPU"
source: https://www.youtube.com/watch?v=PtYaaBtm3XQ
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~16 min, published 2020-11-28; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials]
used_in: [../../techniques/materials/flexible-filaments/README.md]
---

# Source notes: Super Soft TPU by FOAMING! - colorFabb varioShore TPU

[← Sources](../README.md) · Used in: [Flexible filaments guide](../../techniques/materials/flexible-filaments/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=PtYaaBtm3XQ

## Notes

- Foaming agent (e.g. baking soda → CO2) activated by heat; lower density = softer. Also lets Bowden/weak extruders print "soft" and print flexibles faster (more volume per mm fed). ~$50 per 700 g; natural & black; slightly rough matte filament, less sticky; printed even on an Ender-3 (slowly).
- Flow tuning by single walls over 3 iterations to hit 0.44 mm: extrusion multiplier 113% at 190 °C (no foam), 57% at 220 °C (max expansion ≈100%, i.e. double volume/half weight). Above 220 expansion smaller (bubbles may collapse).
- Quality: stringing/oozing on travel inevitable; bridges poor untuned; otherwise smooth matte, no visible layer lines, good overhangs.
- Shore D (two 3 mm plates stacked to meet 6 mm minimum, read after 15 s): PLA 78, ASA & PC Blend 73, PETG 70, cutting mat ~60, Extrudr medium TPU 46; VarioShore 190 °C 35, 200 °C 25, 210 °C 20, 220 °C 16 (softest), 230 °C 19, 240–250 ~19. Diabase X60 ~14 (needs special extruder, couldn't print on Prusa).
- Shore A: Extrudr medium 95; VarioShore 190 °C 92 → 220 °C 65 (softest), hotter ~70; Diabase X60 59.
- Indentation depth 0.21 mm unfoamed → 0.87 mm max foamed: >4× softer for 2× volume (non-linear foam scaling).
- Infill: Extrudr Medium TPU with rectilinear infill — hardness drops with infill, esp. 30%→10%, nearly as soft as foamed VarioShore/X60 (walls & orientation matter).
- Uses: very soft parts without special extruder; faster flexibles; matte paintable surface; vary temperature within part (soles, grips); density ~0.5–0.6 g/cm³ → buoyant.
- Water: submerged 14 h → foamed parts absorbed ~1% weight more; not a sponge (closed bubbles).
