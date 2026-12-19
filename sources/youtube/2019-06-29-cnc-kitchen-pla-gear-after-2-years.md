---
title: "Source notes: 3D Printed PLA Gear after 2 Years? - Spur Gear Tool in Fusion360"
source: https://www.youtube.com/watch?v=vuJmWKsCYcU
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~22 min, published 2019-06-29; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, cad, threads, gears]
used_in: [../../techniques/design-for-printing/printed-threads-and-gears/README.md]
---

# Source notes: 3D Printed PLA Gear after 2 Years? - Spur Gear Tool in Fusion360

[← Sources](../README.md) · Used in: [Printed threads and gears guide](../../techniques/design-for-printing/printed-threads-and-gears/README.md)

Paraphrased notes on the method and results. Not a verbatim transcript.

Original: https://www.youtube.com/watch?v=vuJmWKsCYcU

## Notes

- 2 years earlier: PLA replacement small gear for a salad spinner gearbox (rough sketch, not proper involute). Used almost daily. Result: looks like new, all teeth intact, barely any wear. Reason: few cycles (seconds per use); original failure was likely static overload (something jammed); PLA is very strong at room temp. He'd have preferred nylon (low friction, more impact resistant).
- Rattle was a broken stud, fixed later: drilled 2.5 mm, tapped M3, stainless screw + superglue.
- Measuring a gear (metric): need pressure angle, module, teeth count, backlash, root fillet radius, thickness, bore. Module (imperial: diametral pitch) and pressure angle must match between mating gears.
  - Module from centre distance: a = m(z1+z2)/2 → got 0.99 and 0.98.
  - Module from outside diameter: da = m(z+2) → 0.99 (medium gear), 0.96/0.98 (small; larger gears give less error). Round to standard: 1.0.
  - Pressure angle: hard to measure; common values few; smaller angle = more efficient, larger = stronger; used reference photo to compare.
- Fusion: Utilities/Scripts and Add-ins → SpurGear script. Big gear: metric, PA 14.5°, module 1, 18 teeth, backlash 0, root fillet 0.5 mm, 5 mm thick, 3 mm bore. Small: 12 teeth, 11 mm thick. Insert > Canvas reference photo, calibrate with known 19.5 mm dimension, overlay.
- Trick: generator models one tooth then circular pattern → add 0.5 mm chamfer to the single tooth and include the chamfer faces in the pattern feature → all teeth chamfered.
- Combine bodies; pockets 5.5 mm; 1.25 mm chamfer at the internal step to print without supports; 0.3 mm chamfer around bottom (elephant-foot compensation, 0.5 didn't fit).
- Print: unfilled PA (nylon) filament samples sent by a filament maker (brand unclear in the transcript), dried, 280 °C, flow limited to 2 mm³/s for layer adhesion, 80 °C bed with Magigoo PA, Prusa MK2.5, 3 perimeters, 30% infill, ~30 min. No warping.
- Iteration: measured, adjusted teeth thickness (in the single-tooth sub-component), chamfers, bore offsets. Second version with 0.25 mm nozzle, 0.1 mm layers, ~1 h: much crisper details — small mechanical parts benefit from small nozzles.
- Pliers test: couldn't break the nylon gear. Wants future wear tests of filaments for gears.
