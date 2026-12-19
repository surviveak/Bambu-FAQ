---
title: "Source notes: Everything about Extruder Pre-Tension!"
source: https://www.youtube.com/watch?v=5UEUFDP8M30
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~15 min, published 2022-05-07; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, calibration, print-quality]
used_in: [../../techniques/print-quality/calibration-that-matters/README.md]
---

# Source notes: Everything about Extruder Pre-Tension!

[← Sources](../README.md) · Used in: [Calibration that matters guide](../../techniques/print-quality/calibration-that-matters/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=5UEUFDP8M30

## Notes

- Single drive + idler vs dual drive (half force per side). Spring + screw sets pretension.
- Too little: teeth barely bite → friction drive → grinding grooves. Too much: crushes filament, wastes motor torque, more bearing friction, can break idler arm, harder to feed.
- Failure modes: grinding (slip/shave; also when strong extruder meets a jam), skipping (motor loses steps — mark a line on motor shaft to see), buckling (flexibles). Prefer skip over grind (skips can recover; grinding clogs gears and loses grip).
- Flexibles: lower tension as fail-safe — limits force so it slips/under-extrudes before buckling.
- Flow tests with DasFilament PLA across tension range:
  - Prusa MK3S (Bondtech BMG gears; M3 screw, 0 to 8 turns = 4 mm): lowest setting constant only to 8 mm³/s then grinding; 2 turns better; all higher settings same → robust once teeth bite.
  - E3D Hemera and OmniaDrop: similar; slightly worse at lowest, constant once slightly increased.
  - Bondtech LGX (fixed gear gap, positions 1–5): 1 (PLA/rigid) very consistent until skipping; 2 OK; more = devastating (gears chop filament, ABS whitening; torque wasted deforming).
  - Ender-3 (V2 style, cap screw): similar across range until skipping; at high flow more under-extrusion with higher tension; removing cap (even lower) improved → sometimes lowering helps.
- TPU (Fiberlogy 30D): Ender poor (unconstrained path), slightly better at low tension (grinds before buckling); Prusa: buckled at 9 mm³/s regardless, slightly better at lowest.
- Advice: if no problems, leave it. 95% of extrusion problems are after the extruder: Bowden tube, worn/dirty gears, blocked nozzle, hotend fan/heat creep, temperature too low, exceeding flow limit, wrong filament. Check filament imprint: no/barely marks → increase; severe deformation → reduce. Soft ABS/ASA/nylon a bit less; PLA and fiber-filled a bit more; flexibles less. Skips → reduce a little; grinds → increase. Not touchy (no quarter turns). Feel feed force by hand. Test G-codes on Printables.
