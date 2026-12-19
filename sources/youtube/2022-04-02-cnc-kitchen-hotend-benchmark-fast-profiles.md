---
title: "Source notes: Easy Hotend Benchmark for FAST PRINTING Profiles"
source: https://www.youtube.com/watch?v=lBi0-NotcP0
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~16 min, published 2022-04-02; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, flow, speed, pressure-advance]
used_in: [../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md]
---

# Source notes: Easy Hotend Benchmark for FAST PRINTING Profiles

[← Sources](../README.md) · Used in: [Flow rate and fast printing guide](../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=lBi0-NotcP0

## Notes

- Fast printing = finishing the part quickly at OK quality; two extremes: fast motion + thin layers + small nozzle (needs light stiff hardware) vs thick layers + big nozzle (lose detail). Limit for both: max flow rate of extrusion system.
- Ender-3 Pro, RedLine PLA, 200 °C: flow constant to 4 mm³/s, ~5% under at 6, plummets above.
- Automated benchmark: printer purges, then extrudes blobs each from 200 mm of filament at increasing flow across the bed; weigh each blob on a mg scale; plot vs feedrate. Generator in Excel/VBA (web app planned); G-codes for common printers on Printables. Error bars possible; each column can use a different temperature.
- CHEP's Cura Extra Fast profile for Ender-3: ~9 mm³/s infill/inner walls, ~6 mm³/s outer wall → Ender at 200 °C can't; gaps.
- Temperature: usable flow 6 mm³/s at 200 °C, 8 at 220 °C, ~12 at 240 °C. More flow multiplier won't fix physical limit. Hot printing costs stringing, blobs, emissions, maybe degradation. Matte surface = too cold (tip).
- PrusaSlicer draft profile on Ender-3 for a Voron part: start 0.2 mm, 3 walls, 30% infill = 2 h 12 min. 0.3 mm layers + fewer top/bottom layers (same thickness) → 1 h 33. Extrusion width 0.6 mm on 0.4 nozzle + 2 walls instead of 3 → 1 h 12. Speeds up (≥60 mm/s; perimeters a bit slower) → 1 h 03 but over-extruded corners and blobs (Bowden keeps extruding while decelerating; no linear advance on stock Ender). Fix: raise jerk 8 → 20 mm/s (emit to G-code in PrusaSlicer; Cura accel/jerk control) → better quality, minor ringing, 51 min (vs Cura profile). Raise nozzle to 220–240 °C (used 230). Result >2× faster. Prusa MK3 (direct, better hotend) prints nicer at same settings.
- Bonus: tune G-code resolution if many small segments.
