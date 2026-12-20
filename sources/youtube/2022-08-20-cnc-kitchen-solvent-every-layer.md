---
title: "Source notes: Perfect Layer Adhesion if you Brush Solvent onto every Layer of your Print?"
source: https://www.youtube.com/watch?v=YzZqJtEOWjE
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~14 min, published 2022-08-20; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, post-processing, solvents, strength]
used_in: [../../techniques/finishing/smoothing-solvents-and-coatings/README.md]
---

# Source notes: Perfect Layer Adhesion if you Brush Solvent onto every Layer of your Print?

[← Sources](../README.md) · Used in: [Smoothing, solvents and coatings guide](../../techniques/finishing/smoothing-solvents-and-coatings/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=YzZqJtEOWjE

## Notes

- Idea: acetone glues ABS (like fixing Lego); brush acetone on each layer before the next.
- References ABS: flat dog-bone (6 perimeters) 41 MPa; upright layer adhesion samples (100% infill, 1 perimeter) 19 MPa (warm office ~30 °C may have helped); hooks (2 perimeters, 30% cubic) flat 35 kg, standing 6 kg.
- Single bond (broken samples glued with acetone, dried 24 h at 60 °C in dehydrator): 2 of 3 broke beside the bond; average 17 MPa, within scatter of layer adhesion.
- Layer-by-layer: custom layer-change G-code with pause (M0) and head parked; acetone boils off warm layers, or soaks in and foams under the next hot layer → full part cooling fan and flow reduced to 80–85%; 2–3 h brushing 130 layers per set; nozzle sometimes dug through swollen material.
- Result ABS: 6 MPa (~15% of flat reference, worse than plain layer adhesion 19); hooks 6 kg = no change.
- PolySmooth (PVB) with IPA: reference flat 42 MPa, very ductile; layer adhesion ~45% of flat. IPA layer bonding printed better (draft shield gave time to evaporate) but parts soft; 48 h dehydrator. Glued samples weaker than reference, broke at seam; layer-bonded somewhat stronger than glued but below reference.
- Verdict: doesn't work as is; tedious; flammable solvents near hot parts = safety hazard. Negative result published.
