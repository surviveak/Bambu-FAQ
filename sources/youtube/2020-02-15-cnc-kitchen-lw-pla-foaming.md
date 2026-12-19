---
title: "Source notes: A 4th dimension for 3D prints - ColorFabb Light-Weight, foaming PLA"
source: https://www.youtube.com/watch?v=2tmgzwgi2UI
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~17 min, published 2020-02-15; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials, pla]
used_in: [../../techniques/materials/pla-variants/README.md]
---

# Source notes: A 4th dimension for 3D prints - ColorFabb Light-Weight, foaming PLA

[← Sources](../README.md) · Used in: [PLA variants guide](../../techniques/materials/pla-variants/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=2tmgzwgi2UI

## Notes

- Blowing agent decomposes in the hot nozzle → microscopic bubbles; filament extruded below decomposition temperature. (Polymaker PolyWood also uses foaming.) Claimed up to ~3× volume.
- PLA density ~1.3 g/cm³ (he says; typical 1.24).
- Single-wall test 200–280 °C: like PLA up to 210; bubbles from 215; fully foamed ~250 °C. Reduce flow as it foams (measure wall thickness, iterate; also depends on speed/flow). Foaming starts ~215, max ~240–250. Got >2× volume → ~44% density.
- Stringing on travels (easy to remove); more retraction helps but too much clogs; max ~2.5 mm on MK3S.
- Tests at 205 °C (unfoamed), 225 °C (67% density), 250 °C (44%); weight proportional to flow.
- Tensile flat: 49 MPa (yielded like tough PLA), 24 MPa, 12 MPa. Non-linear vs density (Gibson–Ashby scaling).
- Upright: unfoamed 2/3 of flat (~33 MPa), 67%: 13 MPa, 44%: 4.3 MPa.
- Hooks: 59 kg, 30 kg, 17 kg. Annealed (100 °C 1 h): upright hooks deformed (grow in z), strength about unchanged.
- Bending modulus: 3200, 1600, 900 MPa.
- Impact: flat like tough PLA, drops with foaming; upright specimens all similar energy.
- Use: RC planes (3DLabPrint Bf 109 wing half, Eclipson designs w/ carbon rods); temperature-varied sandwich; dream: multi-nozzle with LW skin + regular core.
