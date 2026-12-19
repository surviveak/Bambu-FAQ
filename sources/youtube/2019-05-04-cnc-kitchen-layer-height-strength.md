---
title: "Source notes: Which LAYER HEIGHT gives you the STRONGEST 3D prints?"
source: https://www.youtube.com/watch?v=fbSQvJJjw2Q
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~14 min, published 2019-05-04; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, line-width, layer-height, nozzle-size, strength]
used_in: [../../techniques/slicer-settings/line-width-layer-height-nozzle/README.md]
---

# Source notes: Which LAYER HEIGHT gives you the STRONGEST 3D prints?

[← Sources](../README.md) · Used in: [Line width, layer height and nozzle size guide](../../techniques/slicer-settings/line-width-layer-height-nozzle/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=fbSQvJJjw2Q

## Notes

- Test hooks, Prusa MK2.5, Prusament PLA, hardened steel nozzle, 0.15 mm preset, 3 perimeters, top/bottom scaled for equal wall; layer heights 0.05, 0.10, 0.15, 0.20, 0.30, 0.40 mm (0.4 nozzle). Standing printed 3 at a time.
- Thicker layers = lighter parts (more gaps, less dense). Print time ∝ 1/layer height.
- Quality: sweet spot 0.15 mm (best overhangs/bridges); 0.05 mm color irregular (long melt time) but no strength loss.
- Lying hooks: 0.05–0.20 all ≈80 kg; 0.30 clearly weaker; 0.40 much weaker (even per weight). Fracture: thick layers show gaps; thin looks injection-molded.
- Standing (layer adhesion): 0.05–0.20 best, 0.15 strongest; 0.30 ≈ half; 0.40 "basically nothing". All standing ≥50% lower than lying. Thin layers didn't bond better than 0.15.
- Rule: layer height ≤ ½ nozzle diameter (nozzle/layer ratio ≥2) for strength → ≤0.2 mm on 0.4 nozzle.
- Arguments discussed: thin layers squish more but stay molten longer; thick layers tolerate Z error better; fewer layers = fewer weak links (statistical size effect).
