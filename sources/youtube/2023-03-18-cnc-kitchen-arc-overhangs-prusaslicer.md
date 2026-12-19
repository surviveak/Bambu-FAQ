---
title: "Source notes: Revolutionary Arc Overhangs are now in PrusaSlicer*"
source: https://www.youtube.com/watch?v=TGa_KvKLDR8
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~11 min, published 2023-03-18; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, overhangs, slicer]
used_in: [../../techniques/print-quality/arc-overhangs/README.md]
---

# Source notes: Revolutionary Arc Overhangs are now in PrusaSlicer*

[← Sources](../README.md) · Used in: [Arc overhangs guide](../../techniques/print-quality/arc-overhangs/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=TGa_KvKLDR8

## Notes

- Two months later, two implementations: (1) a developer in SuperPleccer (fork of SuperSlicer, alpha): automatic arc overhangs on horizontal surfaces; best with thick bridges off, no wiping, bridge speed 1–2 mm/s; no recursive arcs yet (planned); automatic small corner supports to fight warping; also wrongly used arcs in bridge infill areas (wastes time). (2) a community member's PrusaSlicer post-processing Python script (based on the original): install Python (add to PATH), put script + requirements in a folder with no spaces in path, pip install requirements, add python + script path to Output options > Post-processing scripts; arcs appear only after export.
- Warping fixes in the community script: Hilbert-curve infill on the layers above (short, multi-direction lines → less shrink stress; from a DMLS residual-stress paper vs checkerboard) and printing those layers with much less cooling so they sag back down under weight/softness to compensate. Or paint tiny supports at corners.
- Prusament Marble PLA used for demo.
- Outlook: won't replace supports (organic supports improving), but complement them: slow and need tuning, but little/no extra material and parts ready to use → good for overnight prints, series production, internal overhangs.
