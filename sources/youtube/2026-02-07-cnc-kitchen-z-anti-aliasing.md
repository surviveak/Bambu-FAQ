---
title: "Source notes: Anti-Aliasing for FDM 3D Printing Is Finally Here (Micro-Non-Planar Printing)"
source: https://www.youtube.com/watch?v=0Hi9lBjZGIM
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~17 min, published 2026-02-07; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, non-planar, surface-finish, slicer]
used_in: [../../techniques/print-quality/surface-textures-and-non-planar/README.md]
---

# Source notes: Anti-Aliasing for FDM 3D Printing Is Finally Here (Micro-Non-Planar Printing)

[← Sources](../README.md) · Used in: [Surface textures and non-planar guide](../../techniques/print-quality/surface-textures-and-non-planar/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor and event segments are skipped.

Original: https://www.youtube.com/watch?v=0Hi9lBjZGIM

## Notes

- Most prints are 2.5D (planar layers) → stair-stepping. Non-planar printing isn't mainstream: complex algorithms with many edge cases, and collision risk with cooling shrouds (special hotends needed).
- Z anti-aliasing (ZAA): like graphics anti-aliasing; only up-facing outer (top) surfaces; projects toolpaths onto true geometry, varying Z within a small margin (sub-layer). Idea from a 2017 French paper; an OrcaSlicer post-processing script by a community developer; a special Bambu Studio fork adds a ZAA checkbox under Quality.
- Measured Ra (arithmetical mean roughness): wedges 5–25° at 0.2 mm PLA: shallow slope ~80 µm conventional vs ~25 µm ZAA (>3×); ZAA consistently low; curves converge at ~25° (step length < line width, no effect beyond).
- Post-processing: dome (helmet-like) Ra 50 µm conventional vs 21 µm ZAA; after filler+sanding twice, conventional only reached ZAA's as-printed level.
- Layer height: 0.2 mm + ZAA ≈ 0.1 mm conventional; 0.3 mm + ZAA roughly same as 0.2 ZAA → up to 3× layer height for same top roughness; ~50% time saving realistic for some parts (melt-rate-limited printers benefit less). Better than variable layer height (adds layers; any shallow section forces whole layer thin).
- Challenges: nozzle's flat tip can collide with already printed lines when filling high→low (Z-only adjustment of planar paths) → rougher patches on complex parts; fixes: pointy nozzles, or the paper's approach (split paths by height, print low→high, optimize travel/seams). Bugs: z not reset (gaps between layers), stepwise flow changes missing on some slopes → gaps. Proof of concept, could reach mainstream slicers.
