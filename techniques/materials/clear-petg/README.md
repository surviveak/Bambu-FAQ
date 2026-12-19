---
title: "Clear PETG"
category: materials
printers: [H2C, X1, P1, A1]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/instagram/2026-12-18-sovynx3d-clear-petg.md
updated: 2026-12-18
---

# Clear PETG

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: air gaps closing as each setting is applied](images/clear-petg-animation.gif)

## The problem

Clear PETG usually prints frosted or milky, even though the filament on the spool is see-through. The plastic itself is clear. The haze comes from the way it's laid down.

![Why clear filament prints cloudy](images/air-gaps.svg)

Every extruded line has a rounded cross-section. Wherever lines meet, a tiny pocket of air is left in the seam. Light crossing from plastic to air and back bends at every pocket, so it scatters instead of passing straight through. The fix is to print a part with no air pockets inside and as few line crossings as possible.

## Settings

The method comes from Rygar1432's "How to Print Glass" guide on Printables. Bambu Lab's wiki recommends the same approach. Values differ between sources, so treat these as a range to test, not one right answer.

| Setting | Why | Instagram reel | Other sources |
|---|---|---|---|
| **Part-cooling fan** | Lines stay soft long enough to merge | 0% | Bambu wiki: all fans off |
| **Print speed** | Slow passes reheat and weld the line below | ~20 mm/s | 15–20 mm/s in community profiles |
| **Infill** | No voids, no crisscross | 100%, aligned rectilinear | Bambu wiki: 100% linear, fixed 0° or 90° direction |
| **Top/bottom shells** | Shells run in a different direction than infill | 0 | Bambu wiki: 0 |
| **Walls** | Fewer seams | n/a | Bambu wiki: 1 wall |
| **Nozzle temperature** | Better flow and fusion | ~250–260 °C | Bambu wiki: raise it (no value given). Community results range from 230 to 265 °C. |
| **Flow ratio** | Slight over-extrusion squeezes gaps shut | 101% | Bambu wiki: increase it. 102% is common. |
| **Layer height / line width** | Thinner layers fuse more evenly | n/a | Bambu wiki: 0.1 mm layers, 0.5 mm line width |
| **Nozzle** | Fewer, wider lines mean fewer interfaces | n/a | Bambu wiki: 0.8 mm recommended |

![Infill direction, seen from above](images/infill-direction.svg)

**Before you print:**
- **Dry the filament.** Bambu suggests at least 8 hours. Moisture causes bubbles, and bubbles show up in a clear part.
- **Use a smooth build plate** if the bottom face needs to be clear. A textured plate imprints its texture.
- **Start from a known-good profile.** Bambu's wiki has a demo 3MF, and MakerWorld has "Printing glass (transparent PETG)" profiles for Bambu printers. Copy their process and filament settings onto your part.

## What to expect

![Clarity depends on shape and viewing angle](images/geometry.svg)

The reel calls the result "crystal-clear glass." Many people who tried it got hazy results, and the commenters on the reel were skeptical. In practice:

- **Flat parts work best.** Windows, lenses, display covers and nameplates, viewed through the flat face.
- **Complex shapes are hard.** Bambu's wiki says clarity depends heavily on geometry. Curves, holes and changing walls all add seams.
- **Filament brand matters a lot.** Overture Transparent PETG comes up most often in successful results. Some "translucent" filaments never get truly clear.
- **Polishing helps.** Sanding up through fine grits and then polishing the viewing faces makes a big difference. Many of the clearest photos online are polished.
- **It's slow.** 100% infill at ~20 mm/s means long prints, even for small parts.

## Bonus: it's also much stronger

CNC Kitchen tested this recipe for strength. PETG layer adhesion rose from 65% to 75% of flat strength, over 80% with 30% fan, and 93% on larger samples. See [Layer adhesion](../../print-quality/layer-adhesion/README.md#going-further-fully-dense-prints).

## Quick start

1. Dry the PETG.
2. Fan 0%, ~20 mm/s, 100% aligned infill at a fixed angle, 0 top/bottom shells, 1 wall.
3. Nozzle about 20–25 °C above your usual PETG temperature, flow 101–102%.
4. Print a small flat test plate on a smooth plate, and look through the flat face.
5. Change one thing at a time: temperature, then flow, then speed.

## Sources

- [Source notes: CNC Kitchen, Transparent FDM prints are clearly stronger](../../../sources/youtube/2022-09-10-cnc-kitchen-transparent-prints-stronger.md)

- [Source notes: @sovynx3d, clear PETG reel](../../../sources/instagram/2026-12-18-sovynx3d-clear-petg.md)
- [Bambu Lab wiki: Transparent PETG](https://wiki.bambulab.com/en/knowledge-sharing/transparent-petg)
- [Rygar1432: How to Print Glass (Printables)](https://www.printables.com/model/15310-how-to-print-glass)
- [Test model for transparent PETG printing (Printables)](https://www.printables.com/model/273948-test-model-for-transparent-petg-printing)
- [Printing glass (transparent PETG) profiles for Bambu printers (MakerWorld)](https://makerworld.com/models/40303)

Diagrams and animation are original to this repo.
