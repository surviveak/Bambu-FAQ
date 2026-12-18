---
title: "Source notes: Clear PETG that looks like glass"
source: https://www.instagram.com/reel/Dgr4Dp8OJL-/
creator: "@sovynx3d (Instagram)"
format: Instagram reel, ~1:06, narrated; on-screen cards only, no captions for the narration
captured: 2026-12-18
topic: [3d-printing, PETG, transparency, slicer-settings]
used_in: [../../techniques/materials/clear-petg/README.md]
---

# Source notes: Clear PETG that looks like glass

[← Sources](../README.md) · Used in: [Clear PETG guide](../../techniques/materials/clear-petg/README.md)

Paraphrased notes from the reel by **@sovynx3d**. Not a verbatim transcript.
**The spoken narration wasn't captured.** The reel has no captions, and audio can't be read from the page. These notes come from the on-screen cards and the post's own caption, which together lay out the full method.

Original: https://www.instagram.com/reel/Dgr4Dp8OJL-/

## Timeline (on-screen cards)

| Time | What's shown |
|---|---|
| 0:00 | Before/after: a frosted, cloudy cube with standard settings next to a clear cube using "4 rules". Label: same filament, different slicer settings. |
| 0:06 | Title: clear PETG prints look like frosted ice unless you break four slicer rules. |
| 0:11 | **Why it's cloudy:** extruded lines are rounded, so tiny triangular air pockets get trapped at every seam between them. |
| 0:17 | Light rays enter the print and bounce around inside those pockets. Gauge shows light transmission falling (30% → 18%), labeled chaotic internal reflection. These numbers are illustrative, not measured. |
| 0:28 | **Rule 1: Part-cooling fan to 0%** (from 60%), so the lines fuse before they freeze. |
| 0:39 | **Rule 2: Print speed ~20 mm/s** (from ~100 mm/s). The slow nozzle's heat welds each pass to the last. |
| 0:44 | **Rule 3: 100% infill, all lines in one direction, 0 top/bottom shells.** Card: one parallel direction, zero crisscross. |
| 0:50 | **Rule 4: Hotter and slightly over-extruded.** Nozzle +25 °C hotter (~254–255 °C shown), flow 100% → **101%**, to squeeze the voids shut. |
| 0:56 | The voids close up into one solid slab. |
| 1:01 | Result card: light passes straight through; "optical clarity 96%" (illustrative). Credit on screen: method from Rygar1432 on Printables and CNC Kitchen. |

## Settings from the post caption

| Setting | Value |
|---|---|
| Part-cooling fan | 0% |
| Print speed | ~20 mm/s |
| Infill | 100%, aligned rectilinear (one direction) |
| Top/bottom shells | 0 |
| Nozzle temperature | ~250–260 °C, slightly hotter than normal |
| Flow | 101% |

## Caveats

- The before/after cubes are polished renders, not photos of actual prints. The gauge percentages are illustrative.
- Commenters on the post were skeptical. Several said it didn't work for them or asked whether the part was polished.
- The method itself is well documented (see the guide's sources). In practice it gives the best results on flat, simple parts, and clarity varies a lot by filament brand.
