---
title: "Source notes: Myth Busting: Color vs Strength in PLA"
source: https://www.youtube.com/watch?v=BMSp1WDqtpI
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, published 2023-01-31; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials, pla]
used_in: [../../techniques/materials/pla-variants/README.md]
---

# Source notes: Myth Busting: Color vs Strength in PLA

[← Sources](../README.md) · Used in: [PLA variants guide](../../techniques/materials/pla-variants/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=BMSp1WDqtpI

## Notes

- Pigment added via masterbatch (pigments, fillers, additives; carbon black, TiO2 white). Datasheets rarely color-specific. Papers found up to ~30% property differences by color.
- 10 dasFilament PLAs, same base pellets, only masterbatch differs: natural, black, white, matte black, blue, translucent (clear) blue, silver, red, green, yellow.
- Prints: Voron 2.4, same G-code for all, ~204 °C, 60% fan, 60 °C bed, doors open. 0.4 mm nozzle, 0.2 mm layers. Tensile flat 5 perimeters; upright 1 perimeter 100% infill; hooks 3 perimeters 30% cubic; impact 8 perimeters 100%; annealing part. White shows print inconsistencies most.
- Tensile flat (MPa): matte black 60, green 62, yellow 63, black 64, red/silver/blue/natural ~65, white & clear blue 68 (+15% vs matte black).
- Ductility (time after max load): red most brittle; matte black & yellow most ductile (>400% more yield than red).
- Upright (layer adhesion, MPa): silver 31 (~half), matte black 32, clear blue 35, yellow & green 38 (~60%), blue 40, natural 41, black 42, white 45, red 46 (~70%).
- Impact: red, clear blue, blue, black, white, natural, green ~5 kJ/m²; yellow & matte black ~6.5 (+40%); silver ~9 (≈2×).
- Hooks (kg): matte black 72, yellow 77, silver 79, natural/green/white/black/clear blue 80–81, red 82, blue 83 (+17% vs matte black... he said red 15%, blue 17%).
- Annealing 100 °C 30 min: he said annealing lifts PLA's heat resistance from about 60 °C to over 170 °C; that is near PLA's melting point and higher than datasheets show (see guide). Warping explained by printing stresses (squished in z, stretched in xy) releasing: shrink in x/y, grow in z. Deformation: silver, white, clear blue 4–7%; others ≥10%; natural worst 19% in z.
- Conclusion: color matters; matte/specialty finishes weaker; no overall winner (clear blue best tensile but poor layer adhesion; red best layer adhesion but brittle). Try another color/brand if problems; avoid specialty finishes for mechanical parts.
