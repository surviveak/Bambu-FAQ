---
title: "Source notes: Extrusion Width - The magic parameter for strong 3D prints?"
source: https://www.youtube.com/watch?v=9YaJ0wSKKHA
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~15 min, published 2019-10-19; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, line-width, layer-height, nozzle-size, strength]
used_in: [../../techniques/slicer-settings/line-width-layer-height-nozzle/README.md]
---

# Source notes: Extrusion Width - The magic parameter for strong 3D prints?

[← Sources](../README.md) · Used in: [Line width, layer height and nozzle size guide](../../techniques/slicer-settings/line-width-layer-height-nozzle/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=9YaJ0wSKKHA

## Notes

- Extrusion width = line width (spacing between lines; flow scales to match) — not the same as extrusion multiplier. Slicer defaults ~100–120% of nozzle. Wider lines need more nozzle pressure, which also presses layers together.
- PrusaSlicer 2.1, 0.4 mm nozzle (E3D tip flat ≈1 mm), widths 90%–250% (0.36–1.0 mm), Prusa MK2S, SpoolWorks PLA 210 °C, 50% fan, 0.16 mm layers, 20 °C basement, sequential prints for constant layer time.
- Quality: Benchys look the same up to 140%; artifacts in overhangs from 160%; 250% oddly textured; ≥200% thin features vanish (too thin for 0.8 mm line). ~150% still reasonable. Thin areas suffer first (down force + drag). Wider = more material per second → needs cooling and hotend melt capacity.
- Layer adhesion (3 samples each, random order): rises from 90% to a max around 150%, then falls (rough surface/stress risers). Material ref ~60 MPa (no exact values given). Crack spans more layers at wider widths.
- Hooks (standing, 20% infill): 2 perimeters @100% ≈20 kg; 4 @100% 33 kg (scatter); 3 @133% 37 kg; 2 @200% 39 kg — ~2× baseline at the same print time (even slightly faster: thicker infill = fewer lines).
- Verdict: wider extrusions → stronger parts in the same time; check hotend flow and cooling. Similar to bigger nozzle without swapping.
