---
title: "Source notes: Transparent FDM 3D Prints are Clearly Stronger!"
source: https://www.youtube.com/watch?v=9qb25Gi4Jv0
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~18 min, published 2022-09-10; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, layer-adhesion, strength]
used_in: [../../techniques/print-quality/layer-adhesion/README.md]
---

# Source notes: Transparent FDM 3D Prints are Clearly Stronger!

[← Sources](../README.md) · Used in: [Layer adhesion guide](../../techniques/print-quality/layer-adhesion/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=9qb25Gi4Jv0

## Notes

- Based on Rygar1432 (Printables). PrusaSlicer, 0.12 mm layers, 0.50 mm extrusion width all features, 1 perimeter, aligned rectilinear infill at 0°, 0 top/bottom, 15 mm/s, fan off. dasFilament PETG (also PCTG — PCTG freshly dried gave best clarity).
- One-at-a-time sweeps: flow 91–105% → clearer with more flow, great just above 100%; over → swollen/rough tops. Temp 215–250 → best 220 for that PETG; hotter = milky microbubbles (moisture) and browning. Fan 0/20/50/100: 0 clearest; some fan only slightly milky but better bridges/overhangs. Speed 5–60: 5–10 milky (bubbles, too long in melt zone), 15 best, faster not much worse.
- Why clear: every air/plastic interface refracts; need 100% dense + fully fused extrusions. Dry filament matters (results degraded as spool sat out). Glue-stick bed = matte bottom.
- Strength (transparent params: 230 °C, 0.12, 102% flow, no fan) vs standard PrusaSlicer 100% infill:
  - Standard: flat 52 MPa, upright 34 (65%).
  - Transparent: flat 59 (yields), upright 44 (+30%, 75%); transparent + 30% fan: >80% (fewer print defects).
  - Larger ISO dogbone flat 59; larger round layer-adhesion samples 54 MPa = 93%.
  - Impact: transparent better flat (scatter) and upright, but upright still below flat (chains oriented in plane).
- Slow: small sample 50 min, Benchy 5.5 h. Works poorly on complex geometry. Also good for gas/water tightness, light pipes.
