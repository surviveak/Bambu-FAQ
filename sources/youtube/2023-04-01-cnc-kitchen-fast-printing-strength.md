---
title: "Source notes: Fast 3D printing is bad for Strength! (and how to fix it!)"
source: https://www.youtube.com/watch?v=qBvTWFEd7rk
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~15 min, published 2023-04-01; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, layer-adhesion, strength]
used_in: [../../techniques/print-quality/layer-adhesion/README.md]
---

# Source notes: Fast 3D printing is bad for Strength! (and how to fix it!)

[← Sources](../README.md) · Used in: [Layer adhesion guide](../../techniques/print-quality/layer-adhesion/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=qBvTWFEd7rk

## Notes

- Glossy vs matte bands on fast prints track volumetric flow: matte = printer at its melt limit (transition ~10 mm³/s on X1 with Voxel PLA 220 °C).
- Real-world: PETG hooks broke early at default fast profile; ASA RatRig parts weak; fixed by lowering filament "max volumetric speed" step by step until no under-extrusion and good adhesion.
- Long hotends (Volcano-length, Bambu stock) reliable ~15–20 mm³/s; Bambu default infill ~25 mm³/s; slicer caps flow (e.g. 12 generic PLA, 21 Bambu PLA). Bambu profiles run temps high to melt faster.
- Flow test (Orca built-in max volumetric speed test), Voxel PLA 220 °C: stock 0.4 hotend good to 23 mm³/s; 3rd-party hotend steel nozzle ~24; CHT nozzle first issues at 34 (≈+50%), runs to 50; Bondtech CHT ~32.
- Speed conversion at 0.2 mm layer, 0.4 nozzle: 5 mm³/s≈60 mm/s, 12≈140, 20≈240, 28≈330 mm/s.
- Layer adhesion coupons (upright, Voxel PLA 220 °C, accel 13000, job times equalized ~1 h): stock 5→34 MPa, 12→36, 20→33, 28→31. CHT: 35–37 MPa across all. Effect smaller than expected in coupons; real parts (RatRig) felt clearly stronger with CHT.
- Advice: for loaded parts lower max volumetric speed; reduce part cooling (Bambu profiles cool even ABS/ASA); raise temp 10–30 °C if material allows; optional high-flow (CHT) nozzle.
