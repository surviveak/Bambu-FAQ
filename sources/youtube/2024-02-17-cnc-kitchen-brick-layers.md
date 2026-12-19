---
title: "Source notes: Brick Layers: Why did no one do this before?"
source: https://www.youtube.com/watch?v=5hGm6cubFVs
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~11 min, published 2024-02-17; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, strength, brick-layers]
used_in: [../../techniques/design-for-printing/brick-layers-and-textured-walls/README.md]
---

# Source notes: Brick Layers: Why did no one do this before?

[← Sources](../README.md) · Used in: [Brick layers and textured walls guide](../../techniques/design-for-printing/brick-layers-and-textured-walls/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=5hGm6cubFVs

## Notes

- Problem: in normal FDM every wall sits in the same flat layer planes, so a crack can follow one flat layer boundary straight through the part.
- Idea: raise every other perimeter by half a layer height, like a brick wall, so the walls interlock and a crack has to zig-zag.
- Proof of concept in Simplify3D using four processes (two perimeters each plus infill); two processes got a 150% first layer so they stayed half a layer offset for the whole print.
- Print quality: a Benchy came out fine; sloped top surfaces were slightly under-extruded because the slicer misses the in-between layers. Under the microscope the walls interlock and touch diagonally.
- Test: his own layer-adhesion samples, 0.25 mm layers, 4 perimeters, no infill, 4 samples each, weights checked.
  - PLA: 944 N normal vs 1072 N brick layers (+14%).
  - PETG: 950 N normal, about +10% with brick layers; some samples cracked in several places.
  - Fracture changed from a flat plane to a zig-zag or cone shape.
- Works best with taller layers. Tests at 0.2 and 0.3 mm were inconsistent (he blamed old, wet filament) with a slight, not significant gain.
- He says he did not invent the idea (viewers and PrusaSlicer feature requests had suggested it) but believed he was first to implement and test it.
