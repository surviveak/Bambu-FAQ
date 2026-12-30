---
title: "Print orientation for strength"
category: design-for-printing
printers: [any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2025-10-26-cnc-kitchen-print-orientation.md
  - ../../../sources/instagram/2026-12-30-rawmechatronics-print-orientation-tool.md
updated: 2026-12-30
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

## Let a tool work it out: Print Orientation

A free browser tool, **[Print Orientation](https://rawmechatronics.com/tools/print-orientation/)** (open source, MIT, [code on GitHub](https://github.com/RawMechatronicsOrg/3d-printing-tools/tree/main/print-orientation)), does this trade-off for you. Nothing to install; your STL is processed in the browser.

1. **Open STL.** Or start with one of the examples: a wall hook, a sensor mount, a bar mount.
2. **Mark where it's held** (*Held*: e.g. the screw holes) and **where it's loaded** (*Pulled*), then set the force direction with the arrow.
3. **Let it run.** It tries about 1,400 ways to lay the part on the bed (every flat side plus 700 directions over a hemisphere, both ends of each). One run took 11–24 seconds on a desktop.
4. **Read the results:**
   - **Up to three options:** *strongest layers*, *fewest supports*, and one *in between* if there's a good one. Each shows how well the layers hold (relative to the strongest option) and an estimated support volume.
   - **A chart of every direction tried**, plus a heat map of where layers are pulled apart.
   - **By hand:** turn the part with its rings to try your own orientation.
5. **Download STL this way up**, import it into Bambu Studio, and **check it there**: supports, bed contact, seams.

![Chart: each orientation plotted by support volume against layer strength; the wall hook on its side holds 100% with 11.2 cm³ of supports, on its back 23% with 4.1 cm³](images/strength-vs-supports.svg)

**How it judges strength:** it runs a simple finite-element (voxel) stress model of your load, then measures how hard each layer is pulled apart across the build direction. The weakest layer decides. Supports are estimated under every surface that faces down and leans more than 50° from vertical.

**What it doesn't know** (from the author's own list):

- **The percentages come from a model.** No part designed with it has been tested to failure, and it doesn't predict the breaking load; it only compares orientations.
- **It treats the part as solid plastic.** Infill, walls and line direction inside a layer aren't modelled, and only pull across layers counts, not shear.
- **The support estimate is approximate.** Bambu Studio may generate more or less, and whether you can actually remove them is up to you.
- **Results within about 10% of each other are effectively equal.**

**On the H2C and H3C:** Bambu Studio's auto-orient aims for a stable, low-support placement, not strength. For a bracket, hook or clip that will carry load, run it through this tool first, then fine-tune the tilt and supports in the slicer.

**From the command line:** the same code runs in Python with `numpy`, `scipy` and `matplotlib` (`python orient.py part.stl --hold … --pull … --force …`), and takes setup files with several loads. The browser version can't read setup files. *This guide was written from the tool, its README and a trial of the built-in wall-hook example; I haven't run the Python version.*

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

- @rawmechatronics, *Print Orientation* (Instagram reel, 2026): [notes](../../../sources/instagram/2026-12-30-rawmechatronics-print-orientation-tool.md)
- Raw Mechatronics, [Print Orientation tool](https://rawmechatronics.com/tools/print-orientation/) and [README](https://github.com/RawMechatronicsOrg/3d-printing-tools/tree/main/print-orientation)
- [Source notes: CNC Kitchen, Stop Printing Flat](../../../sources/youtube/2025-10-26-cnc-kitchen-print-orientation.md)
- [CNC Kitchen video on YouTube](https://www.youtube.com/watch?v=7aJ4dDyyf20)

Chart, diagrams and animation are original to this repo. The test data is from CNC Kitchen.
