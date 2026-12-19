---
title: "Arc overhangs: printing flat overhangs without supports"
category: print-quality
printers: [H2C, H3C, any]
slicers: [PrusaSlicer, OrcaSlicer, SuperSlicer forks]
sources:
  - ../../../sources/youtube/2022-12-10-cnc-kitchen-arc-overhangs.md
  - ../../../sources/youtube/2023-03-18-cnc-kitchen-arc-overhangs-prusaslicer.md
updated: 2026-12-19
---

# Arc overhangs: printing flat overhangs without supports

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Normally a horizontal overhang needs support, because a line printed into air just droops. **Arc overhangs** get around that by printing the overhang as rings of arcs. Each new arc slightly overlaps the previous one and fuses to it, so the layer grows outward from the supported edge like a crystal. CNC Kitchen covered the idea from the original proof-of-concept script (2022) to the first slicer versions (2023).

![Animation: arcs filling an overhang layer outward from the supported edge](images/arc-overhangs.gif)

## How it works

![Top view of an arc-filled overhang layer with several arc families](images/arc-overhangs-topview.png)

1. Find the overhang area on a layer, and the edge where it still touches printed material.
2. Print concentric arcs outward from that edge. A set of arcs stops when it reaches the edge of the area.
3. Fill corners the big set can't reach with new, smaller sets that start from already-printed arcs.
4. Print **very slowly with full cooling**, so each arc freezes before the next one leans on it. The tests used **2–5 mm/s** for PLA, and 1–2 mm/s for bridges in the slicer version.
5. Carry on printing normal layers on top.

Everything stays in one flat layer, so arc overhangs need **no special hardware or nozzle clearance**, unlike conical or non-planar slicing. On simple shapes you can get a similar effect by giving the overhang layer around 100 perimeters and printing it very slowly, but that fails on complex outlines.

The demo images were made with a short greedy arc-fill script ([`examples/arc_fill_demo.py`](examples/arc_fill_demo.py)). It's an illustration, not slicer code.

## The catches

- **It's slow.** Slow arcs can add a lot of print time. Compare that with the time to print supports, the material they use, and the labour to remove them, especially internal supports you can't reach. Then it often comes out ahead.
- **The underside is rough**: a crystal-like texture rather than a smooth surface.
- **Warping.** The arc layer prints flat, then curls when the layers above cool and shrink on top of it. The thin arc layer is flexible and bends like a bimetal strip.

![Side views: warping, plus three fixes: corner pillars, Hilbert infill above, less cooling above](images/arc-overhang-warping.svg)

Fixes the community came up with:

1. **Tiny corner supports** under the overhang's outer corners. SuperPleccer placed these automatically; in any slicer you can paint small supports on the critical corners.
2. **Hilbert-curve infill on the layers just above.** Its short, constantly turning segments shrink less in any one direction. (The idea came from a metal laser-sintering paper on residual stress.)
3. **Less fan on the layers above**, so they sag slightly under their own weight and cancel the upward curl. This takes tuning.

## Can I use it in my slicer?

- **In the 2023 video:** SuperPleccer (a SuperSlicer fork) had automatic arc overhangs. Use it with thick bridges off and no wiping. A community Python post-processing script added them to PrusaSlicer exports; you set Python and the script in *Output options → Post-processing scripts*, and the arcs only appear after export.
- **Today:** PrusaSlicer and OrcaSlicer both have an experimental **"Extra perimeters on overhangs"** option that builds rings of perimeters over unsupported areas, a related approach. It's worth testing on a sample part first. Bambu Studio users have open feature requests for arc overhangs; check your current version.
- **On the H2C:** OrcaSlicer supports Bambu printers, so you can try "Extra perimeters on overhangs" there. Pair it with low overhang speeds and full part cooling. The H2C's strong part fans suit this method.

**Where it makes sense:** overnight prints, repeat production parts where you can tune once, and parts with internal overhangs that supports would make hard to finish. CNC Kitchen's view is that it complements supports rather than replacing them; tree and organic supports keep improving too.

## Related

- [Easy support removal](../../slicer-settings/easy-support-removal/README.md)
- [Print orientation for strength](../../design-for-printing/print-orientation-strength/README.md): sometimes the better fix is a different orientation.

## Sources

- CNC Kitchen, *Arc overhangs make supports obsolete!* (2022): [notes](../../../sources/youtube/2022-12-10-cnc-kitchen-arc-overhangs.md)
- CNC Kitchen, *Revolutionary arc overhangs are now in PrusaSlicer** (2023): [notes](../../../sources/youtube/2023-03-18-cnc-kitchen-arc-overhangs-prusaslicer.md)
- OrcaSlicer documentation, [overhang quality settings](https://www.orcaslicer.com/wiki/quality_settings_overhangs) ("Extra perimeters on overhangs").
