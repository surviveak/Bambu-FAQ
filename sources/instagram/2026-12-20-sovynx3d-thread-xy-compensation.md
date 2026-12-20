---
title: "Source notes: printed screw won't thread into the nut"
source: https://www.instagram.com/reel/DhLF4WpAVdq/
creator: "@sovynx3d (Instagram)"
format: Instagram reel; read from the post caption
captured: 2026-12-20
topic: [3d-printing, threads, bambu-studio, xy-compensation]
used_in: [../../techniques/design-for-printing/printed-threads-and-gears/README.md]
---

# Source notes: printed screw won't thread into the nut

[← Sources](../README.md) · Used in: [Printed threads and gears guide](../../techniques/design-for-printing/printed-threads-and-gears/README.md)

Paraphrased notes. Not a verbatim transcript.

Original: https://www.instagram.com/reel/DhLF4WpAVdq/

## Notes

- Problem: a printed screw won't go into its printed nut. Usually the file is fine.
- Cause given: extruded filament spreads slightly wider than the line, so walls bulge outward on both parts and the threads lock up.
- Fix in Bambu Studio, Quality › Precision:
  - X-Y hole compensation 0.1 mm, so internal walls open up.
  - X-Y contour compensation −0.1 mm, so outer perimeters move inward.
- Re-slice the same file with the same filament; the nut should run down without force.

## Fact check

- Bambu's wiki: hole compensation changes only closed holes, per layer; contour compensation changes only the outer outline; positive = larger. Its example (+0.1 mm contour turns 5 × 6 mm into 5.2 × 6.2 mm) shows the value is per side, so the reel's pair adds about 0.4 mm of diametral clearance.
- Bambu's wiki gives material dragged toward the hole centre as the main reason holes print small, rather than outward bulge.
- These are process settings, so they change every part on the plate unless set per object.
