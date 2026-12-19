---
title: "Source notes: BIG nozzles - HOW they (can) make your 3D prints STRONGER"
source: https://www.youtube.com/watch?v=QfASQ8VgAbk
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~13 min, published 2019-11-23; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, line-width, layer-height, nozzle-size, strength]
used_in: [../../techniques/slicer-settings/line-width-layer-height-nozzle/README.md]
---

# Source notes: BIG nozzles - HOW they (can) make your 3D prints STRONGER

[← Sources](../README.md) · Used in: [Line width, layer height and nozzle size guide](../../techniques/slicer-settings/line-width-layer-height-nozzle/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=QfASQ8VgAbk

## Notes

- Question: are big-nozzle prints stronger due to better layer bonding or just more material?
- Prusa MK3S, SpoolWorks PLA, standing hooks, NO infill (to avoid infill reinforcing the shell), flow capped at 3 mm³/s (no melt limits), 3 samples per setting, parts weighed.
- Matrix: 0.4 mm nozzle @105% width (2 or 4 perimeters); 0.4 @210% width (emulated 0.8); 0.8 mm nozzle 1 or 2 perimeters; some 0.8 at 0.3 mm layers. Same wall thickness pairs: 0.84 mm and 1.68 mm. Flat reference hooks for each wall thickness.
- Quality: 0.8 mm nozzle at 0.15 mm layers looked poor (don't go below ~¼ nozzle diameter without tuning); at 0.3 mm gorgeous. Emulated wide lines looked same except top surfaces.
- Results (23 hooks, 116–808 N): grouped by wall thickness, strength nearly identical regardless of nozzle or emulation. 0.84 mm walls: flat reference 330 N, >2× standing. 1.68 mm walls: all standing ~50% below flat reference. Per weight barely changes → strength ∝ material/wall thickness, no extra bonding from big nozzle.
- Advantage is time: 0.8 nozzle at 2× width and 2× layer height extrudes 4× material per time → strength per print time "by factors" higher.
- Can emulate: e.g. 0.4 nozzle with wider lines + thicker layers ≈ 0.6 nozzle; within hotend flow limits. Make a "fast and strong" profile.
