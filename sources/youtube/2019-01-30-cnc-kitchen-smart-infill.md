---
title: "Source notes: Load dependent Infill placement: Smart Infill for FDM 3D prints!"
source: https://www.youtube.com/watch?v=q0YsC53mFvY
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~18 min, published 2019-01-30; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, infill, walls, strength]
used_in: [../../techniques/design-for-printing/infill-and-walls/README.md]
---

# Source notes: Load dependent Infill placement: Smart Infill for FDM 3D prints!

[← Sources](../README.md) · Used in: [Infill and walls guide](../../techniques/design-for-printing/infill-and-walls/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=q0YsC53mFvY

## Notes

- Idea: run FEA, export where material/stress is needed, import as a slicer modifier mesh that raises infill only there (outer shape unchanged). Inspired by Adrian Bowyer's "virtual fibers".
- Workflow: Fusion 360 shape optimization (fixed support, load direction, fine mesh, target ~30% material, cloud solve, promote → mesh, export OBJ/STL). Alternative: Ansys equivalent-stress iso-surface (scale undeformed!) exported as STL. PrusaSlicer: load modifier, set 100% rectilinear (concentric left gaps).
- Hooks, Prusa MK2.5, Prusament silver PLA; all reinforced hooks equal weight.
  - 2 perimeters + 10% infill (baseline): 49 kg
  - 2 perimeters + 42% infill: 60 kg
  - 5 perimeters + 10%: 73 kg (+20% vs more infill at same weight)
  - Smart infill from max-stress region: 82 kg
  - Smart infill concentric: 86 kg
  - Topology-optimized core only: 92 kg
  - Topology-optimized whole part: ~100 kg (+33% vs 5 perimeters; vs baseline 42% heavier, ~2× strong). Stiffness same ranking.
- Infill failed gradually (steps in force curve) before final break.
