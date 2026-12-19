---
title: "Source notes: INFILL pattern and SHELLS - How to get the maximum STRENGTH out of your 3D prints?"
source: https://www.youtube.com/watch?v=AmEaNAwFSfI
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~10 min, published 2018-02-25; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, infill, walls, strength]
used_in: [../../techniques/design-for-printing/infill-and-walls/README.md]
---

# Source notes: INFILL pattern and SHELLS - How to get the maximum STRENGTH out of your 3D prints?

[← Sources](../README.md) · Used in: [Infill and walls guide](../../techniques/design-for-printing/infill-and-walls/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=AmEaNAwFSfI

## Notes

- Test hook (tension + bending), PolyLite PLA, Simplify3D, 2 perimeters, 4 bottom/5 top, 0.2 mm layers, 30% infill.
- Print time: rectilinear 48.5 min, grid 50.5, triangular 53, full honeycomb 55, wiggle 56.5, fast honeycomb 56.5.
- Actual infill by weight ≈33% for most; triangular weighed more ≈45% (slicer % ≠ material %).
- Failure load: wiggle 45 kg, rectilinear 48, grid 52, fast & full honeycomb 57, triangular 60. Per weight: honeycombs best; triangular drops.
- Density sweep 15–75% (honeycomb vs rectilinear): strength about the same at same %; rectilinear much faster above 50%.
- Bending: outer material carries load, core barely. Shells 2–6 at 15% infill (top/bottom raised to match): more perimeters far more weight-efficient than more infill. 6 perimeters + 15% ≈ 2 perimeters + 100% infill. Perimeter strands follow load direction.
- Print time at equal strength similar (perimeters printed slower).
- Verdict: raise perimeters and top/bottom layers, not just infill. Avoid 100% infill (wasteful, over-extrusion problems). His strong-part default: ≤4 perimeters, ≤50% infill. Likes rectilinear (dense support for top layers).
