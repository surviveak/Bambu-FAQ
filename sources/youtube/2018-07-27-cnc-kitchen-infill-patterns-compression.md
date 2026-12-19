---
title: "Source notes: TESTING 3D printed INFILL PATTERNS for their STRENGTH"
source: https://www.youtube.com/watch?v=upELI0HmzHc
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~9 min, published 2018-07-27; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, infill, walls, strength]
used_in: [../../techniques/design-for-printing/infill-and-walls/README.md]
---

# Source notes: TESTING 3D printed INFILL PATTERNS for their STRENGTH

[← Sources](../README.md) · Used in: [Infill and walls guide](../../techniques/design-for-printing/infill-and-walls/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=upELI0HmzHc

## Notes

- 22 mm cubes, 1 perimeter, 3 top/bottom, 0.15 mm layers (0.45 mm wall), ~10% infill adjusted so all weigh the same (3D honeycomb at "10%" weighed ~2× rectilinear). Formfutura Premium PLA, Prusa MK2S. Compression from top (Z) and side.
- Failure mode: wall buckling; curved structures (gyroid) act like ribs.
- Print time: most similar; honeycomb much slower (constant accel/decel, rattles printer); gyroid not much slower (smooth curves).
- Rectilinear: Z 309 kg, side 191 kg (≈40% less). Grid, triangle, line, honeycomb exceeded machine limit (~350 kg) in Z; their side strength 30–45% lower than Z.
- 3D patterns: similar in Z; cubic and gyroid same in both directions (isotropic as claimed); 3D honeycomb ~15% worse sideways.
- Verdict then: rectilinear/line for quick/aesthetic (dense top support; line even stronger + faster); honeycomb only for pure compression; triangle faster alternative; 3D honeycomb "dead"; gyroid for loaded parts (uniform strength).
