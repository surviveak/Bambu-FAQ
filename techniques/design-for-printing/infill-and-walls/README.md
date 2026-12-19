---
title: "Infill and walls: where to put material for strength"
category: design-for-printing
printers: [any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2018-02-25-cnc-kitchen-infill-and-shells.md
  - ../../../sources/youtube/2018-07-27-cnc-kitchen-infill-patterns-compression.md
  - ../../../sources/youtube/2019-01-30-cnc-kitchen-smart-infill.md
  - ../../../sources/youtube/2020-01-11-cnc-kitchen-gradient-infill.md
updated: 2026-12-19
---

# Infill and walls: where to put material for strength

[← Techniques](../../README.md) · [Repo home](../../../README.md)

The usual reflex for a stronger part is to raise the infill percentage. CNC Kitchen's tests show that's usually the **least efficient** option. More walls, or more infill only where the part is stressed, do far better for the same weight.

![Animation: bending loads the surface, so put the material there](images/bending-animation.gif)

## Why walls beat infill

![Stress in a bent part, and two ways to add material](images/why-walls-win.svg)

Most real parts are bent or twisted, not just pulled. In bending, the **outer surfaces carry the load** (one side in tension, the other in compression), while the middle barely works. Walls also run **along** the part's outline, so their lines follow the load, while infill lines keep changing direction.

## The test: same weight, different strategy

![Failure load of a test hook with different reinforcement](images/walls-vs-infill-hook.svg)

On CNC Kitchen's PLA test hook (2019), every reinforced version had the same weight:

| Strategy | Failure load |
|---|---|
| 2 walls + 10% infill (baseline, lighter) | 49 kg |
| 2 walls + **42% infill** | 60 kg |
| **5 walls** + 10% infill | 73 kg (+20% for the same weight) |
| 2 walls + 10%, plus **100% infill only in high-stress zones** from FEA | 82–100 kg |

- In an earlier test, **6 walls with 15% infill** matched **2 walls with 100% infill**.
- Print time came out about the same, because walls print slower than infill.

## Wall and infill settings

**Rule of thumb (CNC Kitchen's strong-part default):** about **4 walls and up to 50% infill**. Raise **top and bottom shell layers** too, so the skin is the same thickness all the way around.

In Bambu Studio these live under **Process › Strength**: *Wall loops*, *Top/Bottom shell layers*, *Sparse infill density* and *Sparse infill pattern*.

- **Avoid 100% infill.** It wastes material, and even slight over-extrusion can cause print problems.
- **Don't push walls until the part is solid either.** The core adds little strength.

## Infill pattern: it matters less than you'd think

![Hook strength by infill pattern](images/infill-patterns-hook.svg)

At the same density, the strongest pattern beat the weakest by about a third on the hook test (60 vs 45 kg). Across 15–75% density, rectilinear and honeycomb were equally strong. Two things matter more than the pattern:

- **Slicer percentages aren't equal.** At "30%", triangular infill actually laid down about 45%. At "10%", 3D honeycomb weighed about twice as much as rectilinear. Compare patterns by weight, not by the number in the slicer.
- **Direction matters.** 2D patterns are much weaker when loaded from the side:

![Infill strength from the side vs from the top](images/infill-direction.svg)

| Pattern | Good for |
|---|---|
| **Gyroid / cubic** | Parts loaded in more than one direction. Same strength both ways, and gyroid's smooth curves print fast. |
| **Rectilinear / line** | Quick prints and cosmetic parts. Fast, and dense enough to support top layers well. |
| **Honeycomb** | Pure compression only. Slow, and shakes the printer with constant direction changes. |
| **3D honeycomb** | Skip it. Weaker sideways and heavier for the same percentage. |

## Advanced: infill only where it's needed

### Smart infill (FEA + modifier)

1. In CAD, run a **shape or topology optimization**, or a stress analysis, with your real supports and load direction. Fusion 360's shape optimization works for this.
2. Export the result as a mesh. It doesn't need to be clean.
3. In the slicer, add it to the part as a **modifier** and set **100% infill** inside it. Bambu Studio: right-click the part › *Add modifier* › *Load…*, then set the modifier's infill density.
4. The outside stays the same, and only the inside is reinforced where loads flow.

On the hook, an optimized modifier reached about **100 kg**, twice the baseline and 33% more than 5 walls at the same weight.

### Gradient infill

An experimental post-processor from CNC Kitchen (for Cura G-code) varies the infill flow, putting more plastic near the walls and less in the core. It needs a direct-drive extruder. A bending bar was about **30% stiffer at the same weight** and about **60% stiffer at the same print time**, but the hook showed no real gain. It isn't built into mainstream slicers, so treat it as an experiment.

## Quick reference

| Goal | Settings |
|---|---|
| Stronger in bending or torsion | More walls (3–5) and more top/bottom layers before more infill |
| Loaded from several directions | Gyroid or cubic infill |
| Fast or cosmetic | 2–3 walls, 10–20% rectilinear or line |
| Maximum strength per gram | Walls first, then FEA modifier zones at 100% |
| Pure compression | Honeycomb or gyroid |

These tests are from 2018–2020 in PLA. The physics (bending puts load at the surface) doesn't change, but newer slicers add patterns, like Lightning, that weren't tested. Lightning only supports top surfaces, so don't use it for strength.

## Sources

- [INFILL pattern and SHELLS (2018)](../../../sources/youtube/2018-02-25-cnc-kitchen-infill-and-shells.md)
- [Testing infill patterns for strength (2018)](../../../sources/youtube/2018-07-27-cnc-kitchen-infill-patterns-compression.md)
- [Smart Infill (2019)](../../../sources/youtube/2019-01-30-cnc-kitchen-smart-infill.md)
- [Gradient Infill (2020)](../../../sources/youtube/2020-01-11-cnc-kitchen-gradient-infill.md)

Charts, diagram and animation are original to this repo. The test data is from CNC Kitchen.
