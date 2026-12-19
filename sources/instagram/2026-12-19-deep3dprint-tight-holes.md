---
title: "Source notes: Printed holes coming out tight (Deep Fix #17)"
source: https://www.instagram.com/reel/DhI1E9sy8Fv/
creator: "@deep3dprint (Instagram)"
format: Instagram reel, ~2:26, labeled "AI content"; on-screen cards with cited sources
captured: 2026-12-19
topic: [3d-printing, dimensional-accuracy, holes, slicer-settings, design]
used_in: [../../techniques/design-for-printing/accurate-holes/README.md]
---

# Source notes: Printed holes coming out tight (Deep Fix #17)

[← Sources](../README.md) · Used in: [Accurate holes guide](../../techniques/design-for-printing/accurate-holes/README.md)

Paraphrased notes from the reel by **@deep3dprint**. Not a verbatim transcript. Read from the on-screen cards, which name a source for each claim.

Original: https://www.instagram.com/reel/DhI1E9sy8Fv/

## Timeline

| Time | What's shown | Source on screen |
|---|---|---|
| 0:00 | A 45 mm hole in PLA prints at 44.80 mm. After five rounds of tuning one setting (Cura's Hole Horizontal Expansion = **0.13 mm**), it measures 45.00 mm. | Grgić et al., *Processes* 2023 (PLA, Ender-3 Pro) |
| 0:21 | **Why 1, the STL:** a circle exported as flat facets has its flats inside the circle. A 5 mm hole with 16 segments is about 4.90 mm across the flats. A finer export reduces this to about 0.01 mm. | nophead 2011, Bambu forum, math checked |
| 0:33 | **Why 2, the bead:** the nozzle cuts the corner on a curve and plastic piles up on the inside of the drawn wall. Nophead calls it "the dominant effect" on his machines. | nophead 2011 |
| 0:45 | **Why 3, shrinkage is not the main cause:** PLA shrinks about 0.35% on big parts, which is only about 0.02 mm on a 5 mm hole. Yet insert holes measured clearly undersized. | CNC Kitchen: calibration cubes; CNC Kitchen: insert test |
| 0:59 | The error is systematic for a given printer, so you can measure and correct it. | |
| 1:05 | **Fix 1, measure your printer:** a tolerance test print, or drill bits used as gauges. | OrcaSlicer wiki tolerance test; CNC Kitchen |
| 1:15 | **Fix 2, hole-only compensation:** use half the diameter error (it acts on the radius), positive to make holes bigger. OrcaSlicer: X-Y hole compensation. | Slic3r manual; OrcaSlicer wiki |
| 1:31 | **Fix 3, PrusaSlicer:** there's no hole-only setting. XY Size Compensation affects the whole part, and the sign flips (negative makes holes bigger). | Slic3r manual |
| 1:44 | **Fix 4, polyholes for mixed sizes:** one offset can't fix every diameter (small holes loose, others tight). Nophead's polyhole rule instead. | Bambu forum; nophead 2011 |
| 1:59 | **Fix 5, fix the model:** an M3 insert hole drawn at 4.0 mm is tight. At 4.2 mm it's "just about perfect." | CNC Kitchen insert test |
| 2:11 | Recap of the five fixes. | |

## Caveats

- The post says each published test used a single printer. Measure your own.
- The post caption says the numbers and sources are in a pinned comment, which wasn't visible while signed out. The on-screen cards carry the same citations.
