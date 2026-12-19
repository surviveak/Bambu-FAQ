---
title: "Source notes: Gradient Infill - NEW efficient infill for 3D prints!"
source: https://www.youtube.com/watch?v=hq53gsYREHU
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~14 min, published 2020-01-11; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, infill, walls, strength]
used_in: [../../techniques/design-for-printing/infill-and-walls/README.md]
---

# Source notes: Gradient Infill - NEW efficient infill for 3D prints!

[← Sources](../README.md) · Used in: [Infill and walls guide](../../techniques/design-for-printing/infill-and-walls/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=hq53gsYREHU

## Notes

- Idea: bending/torsion stress is highest at the surface; put more infill material near walls, less in core. Uses variable extrusion width/flow: Python post-processor on Cura G-code adjusts E per infill segment by distance to nearest perimeter (e.g. 300% → 25–50% over 3–10 mm gradient).
- Needs direct extruder; Cura only (section comments), perimeters before infill, relative extrusion. Open source on his GitHub.
- 3-point bending bar (30% rectilinear base, 25–300%, 4 mm gradient): gradient parts weighed 30% more. Stiffness at same weight ≈+30% vs 46% plain infill; at same print time ≈+60% vs 30% plain.
- Hook test: no significant improvement over raising infill (material added where not needed; small part).
- Alternatives mentioned: his Smart Infill (FEA + modifier meshes), Cura gradual infill (for top surfaces), KISSlicer dynamic infill (paid).
