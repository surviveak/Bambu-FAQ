---
title: "Source notes: 3D Printing with PETG - How does the printing temperature affect strength?"
source: https://www.youtube.com/watch?v=qif070PErNU
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~8 min, published 2017-06-05; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, layer-adhesion, strength]
used_in: [../../techniques/print-quality/layer-adhesion/README.md]
---

# Source notes: 3D Printing with PETG - How does the printing temperature affect strength?

[← Sources](../README.md) · Used in: [Layer adhesion guide](../../techniques/print-quality/layer-adhesion/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.
An older video (2017). The trends still hold, but filaments and printers have changed since.

Original: https://www.youtube.com/watch?v=qif070PErNU

## Notes

- Tuning: calibrate extruder steps/mm per material group (PETG bites deeper into gear than PLA): mark 60 mm, extrude 50 mm slowly, multiplier = desired/actual; then fine-tune extrusion multiplier; PETG likes slight under-extrusion.
- Temp tower 205–280: bubbles from 250, stringing rises, bridging bad >250, details squish >235 → usable 205–235.
- Tensile 205–265, fan 50%: flat roughly unchanged; layer adhesion peak at 220 °C then gradually falls (a true sweet spot for strength + quality on that PETG).
- Fan off on one set → >25% better layer adhesion, but details/stringing worse.
- Humid day prints significantly weaker than dry day → PETG moisture-sensitive, inconsistent.
- PETG ductile in slow tension along strands, but shatters on impact (rate-dependent).
