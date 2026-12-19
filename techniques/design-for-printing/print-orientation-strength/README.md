---
title: "Print orientation for strength"
category: design-for-printing
printers: [any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2025-10-26-cnc-kitchen-print-orientation.md
updated: 2026-12-19
---

# Print orientation for strength

[← Techniques](../../README.md) · [Repo home](../../../README.md)

How you place a part on the bed can halve its strength or nearly double it. The slicer's auto-orient picks the face with the most bed contact and the least support, not the strongest orientation.

![Animation: strength changes as the print angle changes](images/orientation-animation.gif)

## Why orientation matters

FDM parts are **anisotropic**: they're much weaker when a load pulls the layers apart than when it runs along them. Each new layer only partly fuses to the one below.

![Layer lines vs load direction](images/layer-lines-vs-load.svg)

CNC Kitchen's tensile tests (PLA, 0.2 mm layers) show how big the gap is:

![Tensile strength vs print angle](images/strength-vs-angle.svg)

| Print angle | Strength |
|---|---|
| 0° (flat) | 63 MPa |
| 30° | 44 MPa |
| 45° | 40 MPa, about 27% stronger than upright |
| 60° | 36 MPa |
| 90° (upright) | 31 MPa |

Two takeaways:

- **Layer adhesion is roughly half the in-plane strength.** That varies by material. ABS with heavy cooling can be much worse.
- **The curve is S-shaped.** Tilting a few degrees from upright barely helps, so if you tilt, go to **45° or more**.

## Choosing an orientation

1. **Find the load.** Where will the part be pulled, bent or screwed? Put layer lines **along** that load, not across it.
2. **Find the stress points.** Corners, holes and sudden thickness changes. Don't let a layer boundary sit right on one.
3. **Check what's left.** If one orientation fixes one weak spot but creates another, like a corner bracket where one arm always points up, try **tilting the part about 45°** to balance them.
4. **Then consider supports, surface and accuracy.** You're trading these against strength.

### Worked examples from the video

| Part | Flat | Upright | Chosen |
|---|---|---|---|
| Simple bracket | Layers at the bend, so it breaks there | n/a | **On its side**, so the load runs along the lines. Watch for warping at the ends, and for countersunk screws splitting it. |
| Corner bracket | One arm always weak | One arm always weak | **On its tip, tilted**: the weakest arm gets stronger, the others lose a little |
| Vacuum hose adapter | Most support, can split | Layers across the load at the stress point | **45°**: about 30% stronger layers, not aligned with the stress points |

## Getting a tilted part to print

![Cutting a flat and adding a brim](images/tilted-print-tricks.svg)

- **Make a flat to stand on.** In Bambu Studio, rotate the part, then use the **Cut** tool to slice a small flat off the corner that touches the bed. Add a **brim**.
- **Be careful with supports.** In CNC Kitchen's tests, every tilted sample that used supports failed. The part warped, the loosely attached supports let go, and the nozzle crashed into it. If you need supports, design ones attached at a few rigid points, or lower the support/object **XY distance** so they hold the part firmly. They'll be harder to remove (see [Easy support removal](../../slicer-settings/easy-support-removal/README.md) for the trade-offs).
- **Design it in.** If you're drawing the part yourself, add the flat and chamfers in CAD rather than cutting in the slicer.

## Bonus: better surfaces

- **Every face looks alike.** At an angle, all faces are built from perimeters, with no distinct top or bottom skin.
- **Organic shapes get smoother.** Tilting a terrain or relief model removes stair-stepping on shallow slopes. Keep slopes within about 45° of vertical, or the perimeters start printing over air.
- **Shrink lines fade.** The notch where a thin wall meets a big solid layer, like the line on a Benchy hull, almost disappears when that layer is spread over many layers.

## It's not a magic bullet

- Tilting can just **move** the failure. A tilted hook held no more than an upright one.
- Fit still matters. A too-tight tilted part split along its 45° layers when it was installed.
- Overhangs on tilted parts can curl.
- Sometimes redesign wins instead. Multiboard parts print as two halves joined by a thin hinge and fold together after printing.

## When sharing models

Export the STL **in the orientation it should be printed**, so people who download it don't have to guess.

## Sources

- [Source notes: CNC Kitchen, Stop Printing Flat](../../../sources/youtube/2025-10-26-cnc-kitchen-print-orientation.md)
- [CNC Kitchen video on YouTube](https://www.youtube.com/watch?v=7aJ4dDyyf20)

Chart, diagrams and animation are original to this repo. The test data is from CNC Kitchen.
