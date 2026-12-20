---
title: "Source notes: Cleave, a Blender add-on for splitting models for 3D printing"
source: https://v4ss3ur.gumroad.com/l/cleave
creator: "v4ss3ur (Gumroad store)"
format: Product page, read 2026-12-20
captured: 2026-12-20
topic: [blender, add-on, splitting, connectors, large-prints]
used_in: [../../techniques/design-for-printing/splitting-large-models/README.md]
---

# Source notes: Cleave

[← Sources](../README.md) · Used in: [Splitting large models guide](../../techniques/design-for-printing/splitting-large-models/README.md)

Paraphrased from the product page. Not a copy of it.

Original: https://v4ss3ur.gumroad.com/l/cleave

## Product facts (as listed 2026-12-20)

- Blender add-on, version 1.8.0. Price €20 (about $22) standard, €25 "support the developer" tier. One-time purchase, free updates for 1.x. All sales final; the seller asks buyers to message the store first if a model won't cut.
- Blender 4.2 LTS and newer, installed as an extension; developed and tested on 4.2 LTS and 5.2 LTS. Windows, macOS, Linux. Pure Python with Blender's bundled numpy, no internet needed.
- Licence: GPL-3.0 or later, full Python source included. Covers the add-on, not your models or prints.
- Install: download the zip, drag it into Blender or use Preferences → Add-ons → Install from Disk, then open the Cleave tab in the 3D Viewport sidebar (N).

## What it does

- **Analyse:** Scan Model, then a Parts slider splits the model where it bends (neck, shoulders, knees). Or take parts from the model's materials (needs several materials).
- **Refine:** merge parts, repaint boundaries (brush, lasso, box), add a missed part, Subsplit a part, Snap To Creases.
- **Seam:** each boundary becomes an editable, previewable curve. Flatness pulls it toward a plane that glues well. Seams from a loop, a groove, drawn, or point by point (Seam from Points, new in 1.7).
- **Cut:** Cut Seam turns parts into pieces with connectors. Extrude turns a thin part into a printable plug. Leave Open keeps an edge loop for a hand-made joint, which Copy can mirror to the other side. Adjustable cut-surface gap.
- **Connect:** per-joint connectors in millimetres: peg (rectangle, round, D, dovetail), dowel (pins exported too), rod channel (gives rod length), magnet pockets (5×2 to 10×3 mm or custom), ball joint (ball on rod or double-ball pin), or none. Fill a cut with connectors, flip peg and socket, presets, warnings when a connector doesn't fit or pokes out (shown red).
- **Check & export:** Exploded View, Reassemble. Over 120 printer profiles or a custom build volume; pieces turn red if too big, green if they fit. Print View packs pieces onto plates. Export one STL per piece or one 3MF per plate, in millimetres, laid flat. Saved in the .blend.
- **AI meshes:** says it handles Meshy/Tripo-style fused meshes; checks if the mesh is solid and has a Make Manifold repair.
- Stops at the file: slicing, hollowing and supports stay in your slicer. Version 1.7 is described as up to 15× faster on dense models.

## Fact check

- Comparable free route: Bambu Studio's Cut tool (planar cut, or dovetail) with plug, dowel and snap connectors. A forum report on Bambu Studio 2.9.1 with an H2C says connectors were not generated when the model exceeded the build volume.
- The page states 1180 sales and a 4.6 rating from 14 ratings at the time of reading.
