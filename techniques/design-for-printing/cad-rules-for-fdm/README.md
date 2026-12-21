---
title: "CAD rules for FDM: fix prints before you slice"
category: design-for-printing
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/instagram/2026-12-20-sovynx3d-solidworks-print-fixes.md
updated: 2026-12-20
---

# CAD rules for FDM: fix prints before you slice

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: a round hole prints its top over air; a teardrop hole closes with 45° steps](images/teardrop-layers.gif)

Many print problems are designed in, and no slicer setting fully fixes them. This is a checklist of the rules that matter most, from a SolidWorks tips reel. They apply equally in Fusion, Onshape, FreeCAD or build123d.

## 1. Chamfer bottom edges, don't fillet them

![Diagram: layers of a bottom fillet step out several mm at first; a 45° chamfer steps out 1 mm per mm](images/fillet-vs-chamfer.png)

A fillet on the edge that touches the bed starts almost **flat**. The first few layers each overhang the one below by several millimetres, so they curl up and droop. A **45° chamfer** steps out by the same amount every layer, which prints cleanly.

- Use **fillets on vertical edges and top edges**, where they print fine.
- A small 45° chamfer (0.3–0.5 mm) on the bottom edge also hides **elephant's foot**. See [Elephant's foot](../../print-quality/elephant-foot/README.md).

## 2. Make horizontal holes teardrops

![Diagram: the top of a round hole is a flat ceiling; a teardrop replaces it with two 45° lines](images/teardrop-hole.png)

The top of a round hole that runs sideways is a nearly flat ceiling. It sags, or needs support inside the hole, which is hard to remove. Replace the top of the circle with **two 45° lines** that meet in a point.

- The bolt or pin still sits on the round lower part, so the fit doesn't change.
- **Point the tip in the print's +Z direction.** If you're not sure how the part will be oriented, decide that before drawing the holes.
- For large holes, a **flat-topped** version (the teardrop cut off at the hole's diameter) bridges a short span instead. See [Bridging](../../print-quality/bridging/README.md).

## 3. Design in clearance

A printed hole comes out **smaller** than modelled, and a peg slightly bigger. A 10 mm peg won't go into a 10 mm printed hole.

- **Start with about 0.2 mm clearance per side** for a sliding fit, then adjust.
- **Print a test strip of holes once per printer and material**, and note what fits. This is faster and more reliable than any rule of thumb.
- Details and a test procedure are in [Accurate holes](../accurate-holes/README.md). For threads, see [Printed threads and gears](../printed-threads-and-gears/README.md).

## 4. Export fine meshes, or STEP

Coarse STL export turns circles into visible flats. That makes holes undersize and leaves facets on curved walls.

- **SolidWorks:** Save As › STL › **Options** › Resolution **Custom**, then lower the **deviation** and **angle**.
- **Other CAD:** look for the export refinement or tolerance setting (chord / sag tolerance and angle).
- **Or export STEP** and let Bambu Studio make a fine mesh on import.

How fine is fine enough is covered in [STEP vs STL](../../slicer-settings/step-vs-stl-and-arc-fitting/README.md).

## 5. Check overhangs before printing

Faces that point downward at more than about 45° from vertical will need support.

- **SolidWorks:** *Draft Analysis* (Evaluate tab) colours faces by their angle to a direction. Set that direction along the print's Z axis and the angle to 45°. The faces flagged as beyond the draft angle on the downward side are your overhangs. The colour meaning depends on which way you point the direction, so check it once on a simple test shape.
- **Slicer:** Bambu Studio's support-painting tool can highlight overhang areas, and the sliced preview shows where supports will go.
- **Fixing overhangs:** chamfer instead of fillet, re-orient the part, add a [support fin](../support-fins/README.md), or split the part (see [Splitting large models](../splitting-large-models/README.md)).

## Quick checklist

| Check | Rule |
|---|---|
| Bottom edges | 45° chamfer, not fillet |
| Horizontal holes | Teardrop (tip up) or flat-topped |
| Mating parts | About 0.2 mm per side to start, tuned with a test strip |
| Export | Fine STL settings, or STEP |
| Overhangs | Nothing beyond 45° without a plan |
| Orientation | Decide it while designing (see [Print orientation for strength](../print-orientation-strength/README.md)) |

## Sources

- [Source notes: @sovynx3d, four SolidWorks fixes](../../../sources/instagram/2026-12-20-sovynx3d-solidworks-print-fixes.md)

Diagrams and animation are original to this repo.
