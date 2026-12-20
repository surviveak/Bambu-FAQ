---
title: "Source notes: PC-Core ABS - WARP-FREE annealing with Ingenious Dual-Material Filament"
source: https://www.youtube.com/watch?v=z3aUGmfnmIg
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~16 min, published 2020-07-18; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, annealing, post-processing, strength]
used_in: [../../techniques/finishing/annealing-and-remelting/README.md]
---

# Source notes: PC-Core ABS - WARP-FREE annealing with Ingenious Dual-Material Filament

[← Sources](../README.md) · Used in: [Annealing and remelting guide](../../techniques/finishing/annealing-and-remelting/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=z3aUGmfnmIg

## Notes

- Idea from a research paper (military-backed): filament with polycarbonate core (star shape) + ABS shell; laminar flow keeps core continuous in the print. Anneal above ABS Tg (~100 °C) but below PC Tg (~140 °C) → PC skeleton prevents warping while ABS layers supposedly fuse; paper treated 3–7 days at ~135 °C.
- Home-made filament: printed filament spirals on a tool-changer (separate nozzles avoid contamination), ABS 245 °C / PC 280 °C, ratio ABS:PC 64:36; ABS slurry (ABS in acetone) as adhesion to avoid contaminating residues. Printed the dual filament at 260 °C on a bedslinger, slightly higher flow. Cut section confirmed core survives the nozzle.
- Heat test to pick temperature: ABS failed at 115 °C, PC held to 165 °C (heat deflection, not Tg) → annealed at 130 °C for 4.5 days (112 h) on flat glass; cooled overnight. Sweet rubbery smell first 2 days.
- Dimensions: ABS unusable (+20% Z, −5–10% XY). PC and PC-core ABS 0–2% (within measuring noise); PC-core parts only tiny sag.
- Tensile as-printed: ABS ~35 MPa flat, ~half standing; PC ~2× ABS, standing 80% of flat; PC-core ABS a bit stronger than ABS, standing 60% of flat.
- Annealed: ABS same (distorted), no adhesion gain; PC up to ~75 MPa, ratio still ~80%, less ductile; PC-core small axial gain, adhesion improved by same small amount → no layer fusing.
- Impact (notched): standing far lower for all; PC-core ABS best as printed (better than either alone), then ABS, then PC. After annealing: PC slightly more brittle; PC-core unchanged (held together by a thread).
- Verdict: PC core prevents warping; no layer fusion with this recipe.
