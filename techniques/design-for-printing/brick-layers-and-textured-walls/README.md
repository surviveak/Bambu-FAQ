---
title: "Brick layers and textured walls: geometry tricks for stronger prints"
category: design-for-printing
printers: [H2C, H3C, any]
slicers: [OrcaSlicer, Bambu Studio, PrusaSlicer, IdeaMaker]
sources:
  - ../../../sources/youtube/2024-02-17-cnc-kitchen-brick-layers.md
  - ../../../sources/youtube/2025-05-31-cnc-kitchen-brick-layers-orcaslicer.md
  - ../../../sources/youtube/2021-04-24-cnc-kitchen-texturing-for-strength.md
updated: 2026-12-19
---

# Brick layers and textured walls: geometry tricks for stronger prints

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Two ways to get more strength from the same plastic by changing *where* it goes, not how much:

- **Brick layers** (staggered perimeters): every other wall is printed half a layer higher, so layers interlock instead of stacking in flat planes. In CNC Kitchen's tests this gave **+10–14%** with normal flow and up to **+29%** with extra flow.
- **Textured walls**: a pattern pressed into thin walls works like the beads on sheet metal. It makes thin parts stiffer and stops them warping.

![Animation: a crack follows a flat layer line in normal walls, but has to zig-zag through brick layers](images/brick-layers-crack.gif)

## Brick layers

### The idea

In a normal print, every wall in a layer sits at the same height. The boundary between two layers is one flat plane through the whole part, and that's where upright parts break (see [Layer adhesion](../../print-quality/layer-adhesion/README.md)).

Brick layers raise every other wall by half a layer height. The layer boundaries no longer line up, so a crack can't run straight across. It has to step up and down through the walls, which means breaking more bonded area.

![Diagram: aligned walls with straight layer lines vs staggered walls with offset layer lines](images/brick-layers-concept.svg)

### What the tests showed

**First test (2024).** CNC Kitchen built a proof of concept in Simplify3D and broke layer-adhesion samples at 0.25 mm layers with 4 walls, no infill and normal flow. PLA went from 944 N to 1072 N (+14%), and PETG gained about 10%. The fracture changed from a flat plane to a zig-zag.

![Chart: PLA 944 N vs 1072 N, PETG 950 N vs about +10%](images/brick-layers-2024.svg)

**Second test (2025).** The test was repeated with OrcaSlicer's staggered perimeters option on a larger tensile bar (5 walls, 0.2 mm layers, Prusament PLA). At normal flow, staggering gave **no gain** at all. The reason: extruded lines never pack perfectly, and offsetting the walls leaves gaps that 100% flow doesn't fill. Once he raised flow, the gains appeared.

![Chart: normal 1400 N; staggered 100% about 1400 N; normal 110% over 1700 N; staggered 105% 1670 N; staggered 110% over 1800 N](images/brick-layers-2025.svg)

![Schematic: gaps between beads in normal and staggered walls, filled with extra flow](images/brick-layers-voids.svg)

Two honest caveats from that test:

- **Extra flow alone does most of the work.** Normal walls at 110% flow reached over 1700 N (+23%), close to the staggered result. The difference is that over-extruded normal walls swelled the part about 3%, while staggered walls swelled only about 1.5%. So brick layers are mainly a way to pack in more plastic without losing as much accuracy.
- **Taller layers benefit more.** In the 2024 video, gains at 0.2–0.3 mm were small and inconsistent. Old, wet filament was the suspected cause, so treat those numbers as unclear.

### How to try it

| Slicer | Status (checked December 2026) |
|---|---|
| OrcaSlicer | A staggered perimeters option is in development (pull request [#8181](https://github.com/OrcaSlicer/OrcaSlicer/pull/8181), still open and described as alpha). CNC Kitchen tested a build of it. Check your version's **Strength** tab. |
| Bambu Studio, PrusaSlicer, OrcaSlicer | Community post-processing scripts, such as the BrickLayers script, add it to the G-code after slicing. |
| Kiri:Moto | Has it as "interleave Z". |

Settings that worked or were suggested:

1. **Raise wall flow 5–10%.** 105% gave +20% and 110% gave +29% in CNC Kitchen's test. One tester on the OrcaSlicer pull request found 105% best and 110% too much, so start at 105% and print a test.
2. **Use more walls.** The effect only applies to walls, so parts with many walls and little infill gain the most.
3. **Keep first-layer height equal to layer height, and turn off adaptive layers**, per the pull-request notes.
4. **Check dimensions.** Extra flow makes parts slightly larger. Re-check fits on holes and pegs (see [Accurate holes](../accurate-holes/README.md)).
5. **Check the preview.** Scrub the layer view to make sure alternate walls really are offset, and watch sloped top surfaces, which can come out slightly under- or over-extruded.

> **Patents.** Someone patented the brick-layer idea in 2022, even though earlier versions existed, including old Stratasys patents. The video's advice to the community: publish ideas somewhere searchable and archived, like GitHub, a blog or a video, so prior art can be found. This guide isn't legal advice.

## Textured walls

### Why thin walls warp

Each new layer goes down hot, shrinks as it cools, and pulls on the layer below. In a thick part that stress has nowhere to go. In a thin wall or a vase-mode print, the wall buckles. PLA barely shows it, but PETG and ABS can deform badly. A heated chamber reduces the stress; a pattern in the wall is another fix.

### Bead patterns, borrowed from sheet metal

Washing machines and car panels are stiffened with pressed ribs, or beads. A flat sheet's bending stiffness grows with the **cube** of its thickness, so a small fold that makes the section "taller" adds a lot of stiffness. Fold a sheet of paper a few times and it can carry far more load.

Texturing tools in slicers (IdeaMaker was first; you can also model the pattern in CAD) push the outer wall in and out to make the same kind of bead.

![Diagram: six wall patterns and how much a thin PETG box warped with each](images/textured-walls-warping.svg)

What the test showed on a vase-mode PETG box (judged by eye, not measured):

- **Smooth:** badly warped.
- **Hex:** much better, sides still slightly dented.
- **Horizontal ribs** (like a tin can): stiffer, but the sides still bowed.
- **Vertical ribs:** the best. They let the wall flex slightly like an accordion in the direction layers shrink, so less stress builds up, while stiffening the other direction.
- **Waffle and 45° waffle:** warping almost gone.

For **stiffness under load** it's different. On a smooth cylinder, a hex pattern helped a little, while horizontal ribs made it much stiffer for the load tested. Pick the rib direction to suit the load, because the wrong one can make a part floppier.

### Tips

- Use **tileable** patterns so the seams don't show.
- Use vertical ribs or a waffle to stop warping; orient ribs across the bending direction for stiffness.
- Texturing works on normal prints, not just vase mode.
- On the H2C, a warmed chamber also reduces warping on large PETG and ABS shells; the two fixes stack.

## Related

- [Layer adhesion](../../print-quality/layer-adhesion/README.md): temperature, cooling and chamber, which brick layers build on.
- [Infill and walls](../infill-and-walls/README.md): why extra walls beat extra infill.
- [Print orientation for strength](../print-orientation-strength/README.md)

## Sources

- CNC Kitchen, *Brick Layers: Why did no one do this before?* (2024): [notes](../../../sources/youtube/2024-02-17-cnc-kitchen-brick-layers.md)
- CNC Kitchen, *Exploring Brick Layers in OrcaSlicer* (2025): [notes](../../../sources/youtube/2025-05-31-cnc-kitchen-brick-layers-orcaslicer.md)
- CNC Kitchen, *Texturing 3D Prints for Strength!* (2021): [notes](../../../sources/youtube/2021-04-24-cnc-kitchen-texturing-for-strength.md)
- OrcaSlicer pull request [#8181](https://github.com/OrcaSlicer/OrcaSlicer/pull/8181), Brick Layers / Staggered Perimeter implementation.
- Hackaday, [Testing Brick Layers In OrcaSlicer With Staggered Perimeters](https://hackaday.com/2025/06/01/testing-brick-layers-in-orcaslicer-with-staggered-perimeters/) (2025).
