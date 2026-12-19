---
title: "Accurate holes (holes printing too small)"
category: design-for-printing
printers: [any]
slicers: [Bambu Studio, OrcaSlicer, Cura, PrusaSlicer]
sources:
  - ../../../sources/instagram/2026-12-19-deep3dprint-tight-holes.md
  - ../../../sources/youtube/2026-03-28-cnc-kitchen-heat-set-insert-hole-size.md
updated: 2026-12-19
---

# Accurate holes

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Vertical holes in FDM prints almost always come out **smaller than drawn**, usually by a couple of tenths of a millimeter. Screws bind, pins won't go in, and heat-set inserts won't pre-seat. The error is consistent for a given printer and material, so you can measure it and correct it.

![Animation: why a hole shrinks, and how compensation brings it back](images/holes-animation.gif)

## Why holes come out small

![Three causes of undersized holes](images/why-holes-shrink.svg)

1. **Flat facets.** STL files approximate circles with straight segments, and the flats sit inside the circle. A coarse export makes a 5 mm hole about 0.1 mm small. A fine export (more segments) mostly fixes this.
2. **The bead lands inside the path.** On a curve, the nozzle cuts the corner, and the squashed bead piles up toward the inside of the hole. Nophead, who invented polyholes, found this was the dominant effect.
3. **Shrinkage**, which matters less than people assume for small holes. PLA shrinks about 0.35% on big parts, which on a 5 mm hole is only about 0.02 mm.

How big is the error in practice? CNC Kitchen measured his printed holes at **about 0.25 mm under** the CAD size. A published study (Grgić et al., 2023) measured a 45 mm hole printing at 44.80 mm on an Ender-3 Pro.

## Fix 1: Measure your printer

Print a test, then measure. Don't guess.

- **[`examples/hole-test-plate.stl`](examples/hole-test-plate.stl)**: round holes (top row) and polyholes (bottom row) at 3, 4, 5, 6, 8 and 10 mm, 104 × 52 × 4 mm. The [script](examples/hole_test_plate.py) builds it in build123d if you want other sizes.
- OrcaSlicer also has a built-in **tolerance test** under Calibration.
- **Measure with drill bits as gauges**, CNC Kitchen's method. Calipers on a small hole tend to read high or low depending on how you hold them. A drill bit that slides in snugly tells you the real usable size.

Do this per printer and material. Your H2C with PLA may differ from PETG.

## Fix 2: Hole-only compensation in the slicer

![Compensation acts on the radius; the sign depends on the slicer](images/compensation.svg)

Modern slicers can grow holes without changing the outside of the part.

| Slicer | Setting | For a hole 0.20 mm too small |
|---|---|---|
| **Bambu Studio** | Process › Quality › **X-Y hole compensation** | **+0.10** |
| **OrcaSlicer** | Quality › Precision › **X-Y hole compensation** | **+0.10** |
| **Cura** | **Hole Horizontal Expansion** | **+0.10** |
| **PrusaSlicer** | No hole-only setting. **XY Size Compensation** affects the whole part. | **−0.10**, but the outside shrinks too |

- **Use half the diameter error.** The setting moves the wall, so it changes the radius. Bambu's wiki gives the same example: a hole 0.5 mm too small needs +0.25 mm.
- **Positive makes holes bigger** in Bambu Studio, OrcaSlicer and Cura.
- **It only works on closed holes.** A slot or a hole cut open to the edge isn't treated as a hole.
- **One value doesn't fit every size.** Small holes shrink proportionally more. If a part has very different hole sizes, some will end up loose and others tight. Use Fix 4 or Fix 5 for those.

## Fix 3: PrusaSlicer

PrusaSlicer has no hole-only compensation, so it's a forum feature request. **XY Size Compensation** grows or shrinks the whole outline, and its sign is reversed for holes: negative makes holes bigger but also makes the outside smaller. For parts where both the inside and outside matter, correct the model in CAD instead (Fix 5).

## Fix 4: Polyholes for mixed sizes

![Polyholes](images/polyholes.svg)

Nophead's polyhole (2011) replaces each circle with a polygon whose **flats touch the drawn diameter**:

- **Number of sides** n = max(round(2 × diameter), 3). For example, 3 mm gives 6 sides and 8 mm gives 16.
- **Corner radius** = r / cos(π / n), so the flats sit exactly at the nominal radius.

Fewer, longer sides give the nozzle straight runs to follow, so there's less corner-cutting. Because it's built into the geometry, it's right across sizes without a slicer offset. The bottom row of the test plate uses polyholes, so you can compare them on your printer.

## Fix 5: Fix the model in CAD

If you're designing the part, add your measured offset to the hole in CAD. It's per hole and the most predictable approach.

- **CNC Kitchen's rule of thumb:** add about **0.2–0.3 mm** to small hole diameters.
- **Heat-set inserts (M3):** the datasheet's 4.0 mm is the *actual* hole size you want. On his printer, drawing **4.2 mm** gave an easy pre-seat, no burr under the insert, and about **90% of maximum pull-out strength**. Drawing 4.0 mm was tight and left a burr, while larger holes lost strength fast.
- **Holes printed sideways** (horizontal) come out differently from vertical ones, often oval and with a sagging top. Test the orientation you'll actually print.

For choosing between inserts, nuts and printed threads, see [Threads and heat-set inserts](../threads-and-inserts/README.md).

## Quick reference

| Situation | Do this |
|---|---|
| First time with a printer and material | Print the test plate and measure with drill bits |
| Holes uniformly ~0.2 mm small (Bambu/Orca/Cura) | X-Y hole compensation **+0.10** |
| Mixed hole sizes in one part | Polyholes or per-hole CAD offsets |
| Heat-set inserts | Size so the insert just pre-seats. M3 at about 4.2 mm drawn, then adjust for your printer |
| PrusaSlicer | Fix in CAD; avoid whole-part XY compensation for holes |

## Sources

- [Source notes: @deep3dprint, Deep Fix #17](../../../sources/instagram/2026-12-19-deep3dprint-tight-holes.md)
- [Source notes: CNC Kitchen, Are Our Heat-Set Insert Datasheets Wrong?](../../../sources/youtube/2026-03-28-cnc-kitchen-heat-set-insert-hole-size.md)
- [Grgić et al. (2023), Accuracy of FDM PLA 3D Printing Based on Tolerance Fields, *Processes* 11, 2810](https://doi.org/10.3390/pr11102810)
- [Bambu Lab wiki: XY hole / contour compensation](https://wiki.bambulab.com/en/software/bambu-studio/xy-hole-contour-compensation)
- [OrcaSlicer wiki: Precision settings](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision)
- [OrcaSlicer wiki: Tolerance calibration](https://www.orcaslicer.com/wiki/calibration/tolerance_calib)
- [nophead (HydraRaptor blog, 2011): Polyholes](https://hydraraptor.blogspot.com/2011/02/polyholes.html)

Diagrams, animation and test plate are original to this repo.
