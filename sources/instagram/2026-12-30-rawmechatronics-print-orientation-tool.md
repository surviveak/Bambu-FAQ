---
title: "Source notes: drop an STL in and it tries 1,400 orientations"
source: https://www.instagram.com/reels/DhhNA6GtOmJ/
creator: "@rawmechatronics (Instagram); tool: Raw Mechatronics, Print Orientation (MIT)"
format: Instagram reel, read from the caption; tool tried in the browser; README read in full
captured: 2026-12-30
topic: [3d-printing, orientation, strength, supports]
used_in: [../../techniques/design-for-printing/print-orientation-strength/README.md]
---

# Source notes: Print Orientation tool

[← Sources](../README.md) · Used in: [Print orientation for strength](../../techniques/design-for-printing/print-orientation-strength/README.md)

Paraphrased notes. Not a verbatim transcript.

## Reel

- Drop any STL into a web page and it tries about 1,400 ways to lay it on the bed.
- For each, you see how well the layers hold and how much support it needs.
- It's a calculation, so check the result in your slicer. Free, nothing to install; on the creator's site under Digital Tools.

## Tool (tried with the built-in wall-hook example)

- Panel: Held / Pulled / Print; options *Strongest layers* and *Fewest supports* (*In between* when there's a good one), plus *By hand*; a chart of every direction tried; a layer-pull heat map; *Download STL this way up*.
- Wall hook (42 × 56 × 80 mm): strongest 100% with 11 cm³ of supports; fewest supports 21% with 4.1 cm³ (the README's CLI run gives 23%).
- Method (README): voxel linear-elastic stress model; pull across layers n·S·n; the worst layer decides; supports under faces leaning more than 50°; flat sides plus 700 hemisphere directions.
- Limits (README): model only, not tested to failure; solid isotropic plastic; no shear; support volume is an estimate; results within 10% are equal.

## Fact check

- Claims match the tool and its open-source code (MIT).
- The browser figure differs slightly from the CLI figure (21% vs 23%), consistent with the README's note on voxel-size sensitivity.
