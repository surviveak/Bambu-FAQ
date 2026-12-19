---
title: "Layer adhesion: temperature, cooling, speed and chamber"
category: print-quality
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2020-12-19-cnc-kitchen-stronger-at-higher-temperatures.md
  - ../../../sources/youtube/2019-08-10-cnc-kitchen-less-cooling-stronger.md
  - ../../../sources/youtube/2023-04-01-cnc-kitchen-fast-printing-strength.md
  - ../../../sources/youtube/2023-10-21-cnc-kitchen-heated-chambers.md
  - ../../../sources/youtube/2022-09-10-cnc-kitchen-transparent-prints-stronger.md
  - ../../../sources/youtube/2017-05-02-cnc-kitchen-pla-at-265c.md
  - ../../../sources/youtube/2017-06-05-cnc-kitchen-petg-temperature-strength.md
updated: 2026-12-19
---

# Layer adhesion: temperature, cooling, speed and chamber

[← Techniques](../../README.md) · [Repo home](../../../README.md)

FDM parts are weakest **between layers**. In CNC Kitchen's tests, upright samples typically reached only **50–65%** of the strength of the same material printed flat. Four settings you already control move that number a lot. This guide pulls together seven of his tests.

![Animation: a new layer welding into the one below](images/layer-weld-animation.gif)

## The idea: every layer is a weld

![Every layer is a weld](images/layer-weld.svg)

A fresh bead has to re-melt the top of the layer below to bond with it. If that layer has already cooled, the result is like a cold solder joint: it sticks, but peels apart. Everything below works by keeping that interface **hotter for longer**.

## 1. Nozzle temperature: hotter, up to a point

![Layer strength vs nozzle temperature](images/strength-vs-temperature.svg)

- **PLA:** 190 °C gave 20 MPa (under-extruding). Strength rose to about **40 MPa at 210–230 °C**, then fell to 32 MPa at 270 °C.
- **PETG:** strength rose to **32 MPa at 245 °C**, just above the maker's range, then fell to 24 MPa at 260 °C. In an older 2017 test with a different PETG, the peak was around 220 °C.
- **Bulk strength barely changes with temperature.** The flat samples were nearly identical across the range, so temperature mostly affects the bond between layers.
- **Too hot hurts too.** Bubbles appear (usually moisture), along with stringing and drooping, and bond strength drops.

**Rule:** for looks, print at the low end of the filament's range. For strength, print at the high end or a little above, stopping before bubbles and stringing appear. Dry filament lets you go hotter cleanly.

## 2. Part cooling: less is stronger

![Layer strength vs fan speed](images/strength-vs-cooling.svg)

| Fan | PLA (% of flat) | PETG (% of flat) |
|---|---|---|
| 100% | 51% | 43% |
| 60% | 53% | ~53% |
| 20% | 64% | ~53% |
| **0%** | **81%** (48 MPa) | **84%** (~41 MPa) |

- **Turning the fan off** improved PLA layer adhesion by more than 50%.
- **The cost is print quality.** With the fan off, Benchys looked melted even with a 20-second minimum layer time. At 20%, PETG still looked nearly perfect, but PLA deformed on the side facing away from the fan.
- **PETG tolerates low fan much better** than PLA.
- **Method:** print a tower that steps down the fan, and use the lowest setting that still looks good. Keep minimum layer time or slow-down-for-cooling on, so small layers don't overheat.

## 3. Speed: stay within what the hotend can melt

![Layer strength vs extrusion rate](images/strength-vs-flow.svg)

Fast printers can move faster than their hotends can melt plastic. **Matte bands** on an otherwise glossy print are the giveaway: that's where flow went past the melt limit.

- **Stock Bambu X1 hotend (PLA):** clean to about 23 mm³/s in the flow test. Layer strength slipped from 36 MPa at 12 mm³/s to 31 MPa at 28 mm³/s. That drop was smaller than expected, but real parts printed at full default speed broke noticeably early.
- **High-flow CHT nozzle:** held 35–37 MPa at every rate and ran clean to about 34 mm³/s, roughly 50% more flow.
- **The fix:** lower the filament's **max volumetric speed** step by step until under-extrusion disappears and the layers bond well.

On your printer, run the max flow (volumetric speed) calibration for each filament, then set that filament's max volumetric speed a little below the result for structural parts.

## 4. Chamber temperature: for ABS, ASA, PC and nylon

![Layer strength vs chamber temperature](images/strength-vs-chamber.svg)

| Chamber | ABS (% of flat) | PC Blend (% of flat) |
|---|---|---|
| Open (≤26 °C) | 54% | 65% |
| Enclosed, bed-heated (~50 °C) | 59% | 72% |
| **Actively heated to 65 °C** | **74%** | **77%** |

- **Why it helps:** the layer below is already warm and the new layer cools more slowly, so they weld more deeply. A warm chamber also reduces warping, lets stretched extrudate relax and stops ABS from cracking between layers. Fracture surfaces went from flat and clean to torn through several layers.
- **The H2C heats its chamber to 65 °C**, the same setting that was tested. Use it for ABS, ASA, PC and nylon.
- **Not for PLA, and usually not PETG.** A hot chamber makes PLA curl and can cause **heat creep** (the filament softens before the hotend and jams). Leave the chamber unheated and vented for PLA.

## Going further: fully dense prints

The [clear PETG](../../materials/clear-petg/README.md) recipe has these properties: slow, hot, no fan, 100% aligned infill and about 102% flow. It isn't only good for clarity. In the tests it took PETG layer strength from **65% to 75%** of flat, and over **80%** with 30% fan to reduce print defects. Larger samples reached **93%**, nearly isotropic. The catch is that it's very slow and only practical for simple shapes.

## Recipe for strong functional parts

| Material | Nozzle | Fan | Speed | Chamber |
|---|---|---|---|---|
| PLA | Upper end of range (e.g. 215–230 °C) | As low as looks allow (20–40%) | Below the max-flow limit | Cool, vented |
| PETG | Upper end (e.g. 240–250 °C) | Low (0–30%) | Below the max-flow limit | Cool, vented |
| ABS / ASA | Upper end | Minimal | Below the max-flow limit | **Heated, 65 °C** |
| PC / PC blends | Upper end | Minimal | Below the max-flow limit | **Heated, 65 °C** |

Temperatures in the table come from CNC Kitchen's tests. Stay inside the range where your own filament still prints cleanly, since one PETG peaked at 245 °C and another at 220 °C.

Combine this with [print orientation](../../design-for-printing/print-orientation-strength/README.md), so the load runs along the layers where you can, and **dry your filament**. Wet PETG gave noticeably weaker parts on a humid day.

## Caveats

- Every result is from one printer and one spool per material. Brands differ, so watch the trends rather than the exact numbers.
- Two of these videos are from 2017. The trends still hold, but today's filaments and hotends are better.
- One PETG batch gave random results for no clear reason. Prints aren't fully predictable, so test parts that matter.

## Sources

- [Stronger prints at higher temperatures? (2020)](../../../sources/youtube/2020-12-19-cnc-kitchen-stronger-at-higher-temperatures.md)
- [Much stronger prints due to less cooling (2019)](../../../sources/youtube/2019-08-10-cnc-kitchen-less-cooling-stronger.md)
- [Fast 3D printing is bad for strength (2023)](../../../sources/youtube/2023-04-01-cnc-kitchen-fast-printing-strength.md)
- [Heated chambers (2023, sponsored by QIDI)](../../../sources/youtube/2023-10-21-cnc-kitchen-heated-chambers.md)
- [Transparent FDM prints are clearly stronger (2022)](../../../sources/youtube/2022-09-10-cnc-kitchen-transparent-prints-stronger.md)
- [Printing PLA at 265 °C? (2017)](../../../sources/youtube/2017-05-02-cnc-kitchen-pla-at-265c.md)
- [PETG printing temperature vs strength (2017)](../../../sources/youtube/2017-06-05-cnc-kitchen-petg-temperature-strength.md)
- [Bambu Lab H2C: 65 °C active chamber heating (Bambu blog)](https://blog.bambulab.com/bambu-lab-h2c-where-multi-material-vortek-system-meets-engineering-precision)

Charts, diagram and animation are original to this repo. The test data is from CNC Kitchen.
