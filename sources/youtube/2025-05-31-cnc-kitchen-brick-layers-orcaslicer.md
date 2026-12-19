---
title: "Source notes: Exploring Brick Layers in OrcaSlicer"
source: https://www.youtube.com/watch?v=dDgA51zdfLc
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~14 min, published 2025-05-31; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, strength, brick-layers]
used_in: [../../techniques/design-for-printing/brick-layers-and-textured-walls/README.md]
---

# Source notes: Exploring Brick Layers in OrcaSlicer

[← Sources](../README.md) · Used in: [Brick layers and textured walls guide](../../techniques/design-for-printing/brick-layers-and-textured-walls/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=dDgA51zdfLc

## Notes

- Community tools since the first video: TenTech's post-processing scripts (they shift layers but keep the perimeter order, so the nozzle can drag through printed walls on complex parts), GeekDetour's improved script, Kiri:Moto's "interleave Z", and an OrcaSlicer build with a "staggered perimeters" option under Strength.
- Patent: someone patented the brick-layer idea in 2022 despite prior art; old Stratasys patents may count against it. He asks people to publish ideas somewhere searchable and archived (GitHub, blogs, videos), not only Discord, so prior art can be found.
- Test: large tensile bar, 5 perimeters, 0.2 mm layers, no infill (infill only at the grip lugs), Prusament PLA on a Prusa CORE One, 3 samples per set.
  - Normal walls, 100% flow: 1400 N.
  - Staggered, 100% flow: also about 1400 N, no gain, though the fracture was jagged.
  - Key point: extrusions are never fully dense. Staggering leaves more space to fill, so it needs more perimeter flow.
  - Staggered, 105% flow: 1670 N (+20%). Staggered, 110% flow: over 1800 N (+29%).
  - Normal walls, 110% flow: over 1700 N (+23%). That part swelled about 3%; the staggered part about 1.5%.
- Takeaway: over-extruded brick layers were best per gram, but simply over-extruding normal walls also helps a lot if you can live with the dimensional change.
- Wishes: bug fixes in the OrcaSlicer build and a separate perimeter flow setting.
