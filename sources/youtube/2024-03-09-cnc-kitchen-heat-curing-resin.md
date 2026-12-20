---
title: "Source notes: Why does Nobody Cure their Resin 3D Prints like this? (40% more strength)"
source: https://www.youtube.com/watch?v=886X2geCRrA
creator: "CNC Kitchen, YouTube"
format: YouTube video, published 2024-03-09; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, resin, msla, post-processing, strength]
used_in: [../../techniques/materials/resin-prints-curing-and-inserts/README.md]
---

# Source notes: Why does Nobody Cure their Resin 3D Prints like this? (40% more strength)

[← Sources](../README.md) · Used in: [Resin prints guide](../../techniques/materials/resin-prints-curing-and-inserts/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=886X2geCRrA

## Notes

- Resin: monomers + oligomers + photoinitiators; print cures partially; post-cure (sun or UV station) to finish. Composites practice: heat curing gives best strength/temperature resistance.
- Tough resin (a well-known "tough" blue resin). Resin prints ~isotropic → printed standing. Washed 3 min in 99% IPA, then second fresh IPA bath.
- Formlabs Form Cure goes to 80 °C; their datasheets cure at ≥60 °C.
- Test 1 (wash/cure station with heater only active during drying step; heater off during UV cure, temperature dropped): 15 min UV per datasheet. ~26 °C: 52 MPa (yielding, PETG-like, any orientation); preheated 42 °C: 54 MPa; ~54–58 °C: ~+10%.
- Test 2 (precision drying oven with UV lamp and battery turntable inside, steady temperature): no post-cure 46 MPa; ambient (door open) 48; 40 °C 56; 65 °C 64 (+1/3, rougher fracture, harder to remove supports); 80 °C 68 MPa (+41% vs ambient), minimal scatter, less ductile but not brittle. Parts soft when hot at 80 °C (risk of deformation on large parts), hard again after cooling; no measurable warping.
- Impact: slight reduction; still above PLA and PETG.
- Twist: parts UV-cured without heat, then 1 h at 80 °C in oven without UV (cooled) → almost the same strength as heat+UV. Mechanism: further crosslinking (different from FDM annealing). Formlabs gives thermal post-cure recommendations for some materials.
- Caveat: tested one resin; others may differ; miniatures may prefer toughness. Suggestion: heated post-cure chamber or oven after UV cure — could be a box on an FDM printer's heated bed.
