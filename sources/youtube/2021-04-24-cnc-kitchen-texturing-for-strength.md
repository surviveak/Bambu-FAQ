---
title: "Source notes: Texturing 3D Prints for Strength!"
source: https://www.youtube.com/watch?v=3-ygdNQThAs
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~10 min, published 2021-04-24; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, strength, brick-layers]
used_in: [../../techniques/design-for-printing/brick-layers-and-textured-walls/README.md]
---

# Source notes: Texturing 3D Prints for Strength!

[← Sources](../README.md) · Used in: [Brick layers and textured walls guide](../../techniques/design-for-printing/brick-layers-and-textured-walls/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=3-ygdNQThAs

## Notes

- IdeaMaker 4.1.1 added texturing: a greyscale image wrapped around the part pushes the outer walls in and out.
- Sheet-metal analogy: bead patterns stiffen thin panels. Bending stiffness of a section grows with the cube of its height, so small folds give big gains (folded paper demo).
- Thin walls and vase-mode parts are floppy and warp. Each new layer shrinks as it cools and pulls on the one below (pre-stretched tape demo), until thin walls buckle. Worse in PETG and ABS than PLA; a heated chamber reduces the stress.
- PETG rounded-cube vase test:
  - Hex pattern: much better, sides still slightly dented.
  - Horizontal lines (like a tin can): stiffer, sides still bowed.
  - Vertical lines: best. They act like an accordion in the shrink direction, so less stress builds up, while stiffening the other direction.
  - Waffle and 45-degree waffle: warping almost gone.
- Smooth cylinder is very compliant; hex helps a bit; horizontal ribs make it much stiffer for the load he showed.
- Pattern and orientation matter; the wrong one can even reduce stiffness. Texturing works on normal prints, not only vase mode.
