---
title: "Line width, layer height and nozzle size"
category: slicer-settings
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2019-10-19-cnc-kitchen-extrusion-width.md
  - ../../../sources/youtube/2019-05-04-cnc-kitchen-layer-height-strength.md
  - ../../../sources/youtube/2019-11-23-cnc-kitchen-big-nozzles.md
updated: 2026-12-19
---

# Line width, layer height and nozzle size

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Three settings decide how big each extruded line is. CNC Kitchen tested all three in 2019 for strength. The short version:

- **Layer height:** stay at or below **half the nozzle size**.
- **Line width:** going **wider** is a cheap way to get stronger parts in the same time.
- **Nozzle size:** **bigger nozzles** aren't stronger per gram, only per hour.

![Animation: wider lines push more plastic into the layer below](images/line-width-animation.gif)

## Layer height: ≤ ½ the nozzle diameter

![Layer height cross-sections with a 0.4 mm nozzle](images/layer-height.svg)

PLA test hooks printed with a 0.4 mm nozzle at 0.05 to 0.40 mm layers:

- **0.05–0.20 mm were all about equally strong**, both lying flat (about 80 kg) and standing. **0.15 mm was the strongest** standing, and also gave the best overhangs and bridges.
- **0.30 mm** held about **half** as much standing, and was clearly weaker even lying flat.
- **0.40 mm** barely held at all. Taller layers leave gaps between lines, so the part is also less dense.
- **Very thin layers didn't bond any better.** 0.05 mm took far longer and showed uneven color, but wasn't weaker.

**Rule:** for strength, keep layer height **≤ ½ nozzle diameter**: ≤ 0.2 mm on 0.4, ≤ 0.3 mm on 0.6, ≤ 0.4 mm on 0.8. For good print quality, don't go below about **¼** of the nozzle size without tuning. An 0.8 mm nozzle at 0.15 mm layers printed badly, while at 0.3 mm it looked great.

## Line width: wider is stronger in the same time

![What line width means](images/line-width-explained.svg)

Line width (Bambu Studio: **Process › Quality › Line width**, with separate values per feature) is how wide each line is laid down. The flat face around the nozzle hole lets a 0.4 mm nozzle lay lines much wider than 0.4 mm. The extra pressure also **presses each layer into the one below**.

![Hook strength vs line width at the same print time](images/line-width-hooks.svg)

- **Layer bonding** improved from 90% up to about **150%** of the nozzle size, then fell off again as the surface got rough.
- **On the hook, 2 walls at 200% width** (1.6 mm wall) held **39 kg** vs about 20 kg at normal width, in the **same print time**. It even beat 4 normal-width walls (33 kg) of the same thickness.
- **Quality held up to about 140–150%.** Overhang artifacts showed from about 160%, and thin features disappear once they're narrower than one line.
- **More plastic per second** needs hotend melt capacity and cooling. Watch the [max volumetric speed](../../print-quality/layer-adhesion/README.md#3-speed-stay-within-what-the-hotend-can-melt).

**Practical:** for a "strong and fast" profile on a 0.4 mm nozzle, try **0.5–0.6 mm** line widths for walls and infill, which is about 125–150%.

## Nozzle size: more plastic, not better plastic

![Material laid down per second by nozzle size](images/nozzle-throughput.svg)

CNC Kitchen printed hooks with a 0.4 mm nozzle (2 or 4 walls), a 0.8 mm nozzle (1 or 2 walls) and an "emulated" 0.8 mm nozzle (0.4 mm nozzle at 210% width), with no infill.

- **At the same wall thickness, all three were equally strong**, even per gram. A bigger nozzle doesn't bond layers better. Its parts are stronger only because the walls get thicker when you keep the same wall count.
- **The real advantage is time.** A 0.8 mm nozzle at double the width and double the layer height puts down about **4×** the plastic per second, so you get much more strength **per hour**.
- **Emulating a bigger nozzle with wider lines works too**, within your hotend's flow limit. The suggestion: emulate a 0.6 mm nozzle with a 0.4 mm one for a fast, strong profile.

**On the H2C**, the swappable Vortek hotends come in 0.2, 0.4, 0.6 and 0.8 mm, so switching nozzle size is easy. For big functional parts, a **0.6 mm hotend at 0.3 mm layers** is a sweet spot. Use 0.4 mm with wide lines when you need fine detail in the same print.

## How these two tests fit together

The line-width test found **wider lines bonded slightly better** and beat more normal-width walls of the same thickness. The nozzle test found **no difference** at equal wall thickness. Both used PLA hooks, but the nozzle test used no infill and capped flow very low. The safe conclusion: **wall thickness drives strength**, and wide lines are at least as good as more narrow walls, while printing faster.

## Quick reference (0.4 mm nozzle unless noted)

These starting points apply these rules (layer ≤ ½ nozzle, wider lines for strength). They are not values that were tested directly.

| Goal | Layer height | Line width |
|---|---|---|
| Fine detail | 0.10–0.12 mm | 0.40–0.42 mm |
| Balanced (default) | 0.16–0.20 mm | 0.42–0.45 mm |
| Strong and fast | 0.20 mm | 0.50–0.60 mm |
| Big functional parts | 0.6 mm nozzle at 0.30 mm | 0.62–0.70 mm |
| Bulk or draft | 0.8 mm nozzle at 0.40 mm | 0.82–1.0 mm |

These tests are from 2019 in PLA. The geometry rules still hold. Today's printers move faster, so flow limits matter more. See [layer adhesion](../../print-quality/layer-adhesion/README.md).

## Sources

- [Extrusion width: the magic parameter? (2019)](../../../sources/youtube/2019-10-19-cnc-kitchen-extrusion-width.md)
- [Which layer height is strongest? (2019)](../../../sources/youtube/2019-05-04-cnc-kitchen-layer-height-strength.md)
- [Big nozzles: how they can make prints stronger (2019)](../../../sources/youtube/2019-11-23-cnc-kitchen-big-nozzles.md)
- [Bambu Lab H2C nozzle sizes (Bambu blog)](https://blog.bambulab.com/bambu-lab-h2c-where-multi-material-vortek-system-meets-engineering-precision)

Charts, diagrams and animation are original to this repo. The test data is from CNC Kitchen.
