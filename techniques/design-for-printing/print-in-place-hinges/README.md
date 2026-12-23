---
title: "Print-in-place hinges that move"
category: design-for-printing
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-23-printpal-print-in-place-contour-fix.md
updated: 2026-12-23
---

# Print-in-place hinges that move

[← Techniques](../../README.md)

A print-in-place hinge prints with its pin already inside the barrel. If the gap between them is too small, the plastic bridges it and the hinge comes off the plate as one solid piece. You can fix it in the slicer (quick) or in the model (better).

## The 10-second slicer fix

One reel fixes a fused hinge without touching the model:

1. Select the hinge, then open **Process › Quality › Precision** (per object, or globally).
2. Set **X-Y contour compensation** to **−0.2 mm** (default 0).
3. Reslice and print. The hinge comes off moving freely.

![Diagram: contour compensation −0.2 shrinks the pin and the outside of the knuckle but not the hole, doubling the gap; hole +0.1 with contour −0.1 gives the same gap with less change to the outside](images/contour-compensation-hinge.svg)

**What it actually does:** contour compensation moves every **outer** edge in each layer inward by that amount; **holes are left alone** (they have their own *X-Y hole compensation*). So the pin gets 0.2 mm smaller per side and the gap around it grows by 0.2 mm. But:

- **The whole part also shrinks** by 0.2 mm per side (0.4 mm overall), and thin leaves and tabs get thinner. Fine for a toy hinge; not for a part that must fit something else.
- **For gentler sizing, split it:** X-Y hole compensation **+0.1** and contour **−0.1** opens the same gap but changes the outside by half as much. This is the same trick as in [printed threads](../printed-threads-and-gears/README.md#or-fix-the-fit-in-the-slicer).
- **It only works in X-Y.** Gaps *above and below* the pin (between knuckles stacked in Z, or a pin roof that sags) aren't changed. If those are fusing, fix the model or the orientation.
- **The bottom layer is a separate problem.** If knuckles fuse only at the bed, that's elephant's foot. Check *Elephant foot compensation* (0.15 mm by default) and see [Elephant foot](../../print-quality/elephant-foot/README.md).

## Fix it properly in the model

| Joint | Clearance to start from |
|---|---|
| Pin in barrel (print-in-place) | **0.3–0.4 mm per side** (0.6–0.8 mm on diameter) |
| Sliding rail | 0.2–0.3 mm per side |
| Snap-fit latch face | 0.1–0.2 mm |

- Several guides give 0.3–0.4 mm as the starting clearance for print-in-place hinges with a 0.4 mm nozzle at 0.2 mm layers. Many downloadable hinges default to 0.5 mm so they work on almost any printer.
- **Make the gap bigger than one layer in Z and about one line width in X-Y.** Otherwise neighbouring walls weld together.
- **Print a clearance coupon** (the same hinge at 0.2 / 0.3 / 0.4 / 0.5 mm) in your filament and orientation, then design to the smallest gap that moves.
- **Orientation:** a pin standing vertically (along Z) is round in every layer and needs no supports; a horizontal pin has sagging overhangs above it. Use a teardrop or diamond-shaped pin and barrel for horizontal hinges (see [CAD rules for FDM](../cad-rules-for-fdm/README.md)).

## If it's still stuck

- **Freshly printed, slightly fused:** flex it firmly while still warm, or work it back and forth until the thin bridges break. Don't force a properly fused joint; it'll snap.
- **Calibrate flow and pressure advance.** Over-extrusion and corner blobs eat clearance; see [Calibration that matters](../../print-quality/calibration-that-matters/README.md#bulging-or-dented-corners-five-checks).
- **Move the seam** away from the moving surfaces; seam blobs make hinges gritty.
- **H2C and H3C:** fast, well-calibrated machines often get away with 0.3 mm. PETG and TPU fuse more readily than PLA, so start larger with those.

## Related

- [Printed threads and gears](../printed-threads-and-gears/README.md)
- [Accurate holes](../accurate-holes/README.md)
- [CAD rules for FDM](../cad-rules-for-fdm/README.md)

## Sources

- [Source notes: @printpal.makes, fused print-in-place hinge](../../../sources/instagram/2026-12-23-printpal-print-in-place-contour-fix.md)
- QIDI, [How to 3D print interlocking parts and assemblies](https://qidi3d.com/en-br/blogs/news/how-to-3d-print-interlocking-parts-and-assemblies) (clearance table)
- Adafruit, [print-in-place guidelines](https://learn.adafruit.com/elements/3142547/assets/120195/exhibit) (0.3–0.4 mm minimum clearance)
- MakerWorld, [Print-in-place hinge, 0.5 / 0.25 mm versions](https://makerworld.com/en/models/103892)
