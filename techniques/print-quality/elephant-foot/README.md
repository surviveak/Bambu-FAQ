---
title: "Elephant foot"
category: print-quality
printers: [H2C, X1, P1, A1, A1 mini, Prusa]
slicers: [Bambu Studio, PrusaSlicer, OrcaSlicer, Cura]
sources:
  - ../../../sources/instagram/2026-12-18-deep3dprint-elephant-foot.md
updated: 2026-12-18
---

# Elephant foot

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: the same part printed with no fix and with compensation](images/elephant-foot-animation.gif)

## The problem

Elephant foot is a lip around the bottom of a print. The first layer, and sometimes the next one or two, spread out wider than the walls above them. It throws off dimensions, keeps parts from fitting flush, and usually ends with someone sanding the base.

![Side view of a wall with a flared base](images/cross-section.svg)

## Why it happens

![Four common causes](images/causes.svg)

The first layer is squished on purpose so it sticks to the plate. Elephant foot is what happens when that squish goes too far, or when the bottom layers stay soft long enough to slump. Weight from the layers above is often blamed too, but no maker publishes a measurement of how much it matters.

## Fixes

Work through these in order. The first three fix the cause. The last two compensate for whatever is left.

### 1. Raise the nozzle (Z-offset)

If the nozzle sits too close, the first layer gets pressed thin and wide. Creality suggests raising the Z-offset by about **+0.05 to 0.1 mm**, in small steps. On Bambu printers, auto bed leveling usually handles this, so try the other fixes first unless the first layer looks over-squished across the whole plate.

### 2. Turn on elephant foot compensation

The slicer shrinks the first layer inward, and the squish fills it back out to the true edge.

![How compensation works](images/compensation.svg)

| Slicer | Where it is | Starting value |
|---|---|---|
| Bambu Studio | Process › Quality › Elephant foot compensation | 0.15 mm on X1 and P1, 0.075 mm on A1, 0 on A1 mini. Check what your H2C profile uses. |
| PrusaSlicer | Print Settings › Advanced (Advanced or Expert mode) | About 0.2 mm for a 0.4 mm nozzle |
| OrcaSlicer | Quality › Precision: compensation plus number of layers | Default 0. Can taper the compensation over several layers. |
| Cura | Initial Layer Horizontal Expansion | Use a negative value |

**Check with a brim:** if the brim prints but no longer touches the part, the compensation is probably set too high. Bambu Studio's preview also shows a gap between the brim and a compensated part. That gap is expected.

### 3. Lower the bed temperature (PLA)

![Bed temperature scale for PLA](images/bed-temperature.svg)

Bambu's PLA profile uses **55 °C**. Prusa's default is **60 °C**, and Polymaker says to stay **at or below 60 °C**. PLA starts to soften right around 60 °C, so a hot bed keeps the bottom layers soft. If you still see a lip, lower the bed **5 °C at a time** and watch adhesion.

### 4. Turn on the part-cooling fan early

Bambu Studio's PLA profile keeps the fan **off on the first layer** for adhesion. Turning it on from **layer 2 or 3** cools the base sooner, so it has less time to spread.

### 5. Chamfer the bottom edge in CAD

![Chamfer before and after printing](images/chamfer.svg)

A **45° chamfer** a few tenths of a millimetre tall on the bottom edge gives the squish somewhere to go. The base starts slightly smaller, and the flattened first layers fill it back out to a square edge. This is the most reliable fix for parts that need to fit, because it doesn't depend on slicer settings. It's also easy to add as a final step in build123d or any CAD tool.

## Quick reference

| # | Fix | Starting point |
|---|---|---|
| 1 | Raise Z-offset | +0.05 to 0.1 mm, small steps |
| 2 | Elephant foot compensation | Bambu 0.15 mm (X1/P1) · PrusaSlicer ~0.2 mm · Cura negative |
| 3 | Bed temp, PLA | 55–60 °C; drop 5 °C at a time |
| 4 | Part-cooling fan | Off on layer 1, on from layer 2–3 |
| 5 | Bottom chamfer | 45°, a few tenths of a mm |

These are makers' starting points, not tested results. Print a small test piece, measure the base with calipers, and adjust.

## Sources

- [Source notes: @deep3dprint, Deep Fix #10](../../../sources/instagram/2026-12-18-deep3dprint-elephant-foot.md)
- [Bambu Lab wiki: Elephant foot compensation](https://wiki.bambulab.com/en/software/bambu-studio/parameter/elephant-foot)
- [Bambu Studio 1.8.4 release notes (per-printer defaults)](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-1-8-4)
- [Prusa Knowledge Base: Elephant foot compensation](https://help.prusa3d.com/article/elephant-foot-compensation_114492)
- [OrcaSlicer wiki: Precision settings](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_precision)

Diagrams and animation are original to this repo.
