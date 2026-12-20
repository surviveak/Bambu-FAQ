---
title: "Easy support removal"
category: slicer-settings
printers: [H2C, H3C, X1, P1, A1, any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-18-impressionado3d-easy-support-removal.md
  - ../../../sources/instagram/2026-12-19-whatsmanufacturing-asa-cf-supports.md
updated: 2026-12-19
---

# Easy support removal

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: how top Z distance changes removal and finish](images/support-z-distance-animation.gif)

## The problem

Supports that fuse to the part tear chunks out when you remove them. Supports that barely touch leave a droopy, stringy underside. A handful of settings decide where you land between those two.

![The parts of a support](images/support-anatomy.svg)

In Bambu Studio these are under **Process › Support**, mostly in the **Advanced** section. OrcaSlicer uses the same names.

## The four changes from the reel

The reel starts from default tree supports and changes four things. The defaults shown are from Bambu Studio's base process profile. Starting points are for PLA with 0.2 mm layers.

| Setting | Default | Reel | What it does |
|---|---|---|---|
| **Style** | Default | **Tree Hybrid** | Tree branches, with normal support blocks under large flat overhangs. |
| **Top Z distance** | 0.2 mm | **0.24 mm** | A larger gap between the support roof and the part. **This is the change that makes removal easier.** |
| **Top interface layers** | 2 | **3** | A thicker, flatter roof for the part to rest on. |
| **Top interface spacing** | 0.5 mm | **0.1 mm** | A much denser roof, so the underside comes out smoother. |

![Every setting is a trade-off](images/tradeoffs.svg)

**About the commenters' objection:** some said interface spacing should go *up* for easier removal, not down. That's true on its own: wider spacing lets go more easily. But the part's first layer then droops into the gaps. The reel tightens the spacing for a smoother underside and relies on the larger Z gap to keep removal easy. Both approaches are valid. Choose based on whether you care more about the underside or about removal.

![Interface spacing compared](images/interface-spacing.svg)

## A second recipe: ASA-CF with wide spacing

A shorter reel shows clean, tool-free support removal on a large ASA-CF (Polymaker) frame printed with tree supports. Its settings stay much closer to the defaults:

| Setting | Default | PLA reel (above) | ASA-CF reel |
|---|---|---|---|
| Top Z distance | 0.2 mm | 0.24 mm | **0.2 mm** |
| Top interface layers | 2 | 3 | **3** |
| Top interface spacing | 0.5 mm | 0.1 mm | **0.5 mm** |

So the only change from Bambu's defaults is one extra interface layer. The reel credits the rest to tuning the material itself, which it doesn't detail. Two takeaways:

- The two reels sit on opposite sides of the interface-spacing trade-off. The PLA recipe goes dense for a smoother underside and opens the Z gap to compensate. The ASA-CF recipe keeps the default wide spacing and the default gap. Both give clean removal; the dense roof gives the better underside.
- If the defaults already release cleanly with your filament, adding a third interface layer is the cheapest improvement to try first.

Carbon-fibre filaments need a hardened nozzle; the H2C and H3C ship with hardened steel (see [nozzle wear and cleaning](../../print-quality/nozzle-wear-and-cleaning/README.md)). ASA prints best in the heated chamber.

## If supports are still stuck, or the underside is rough

| Problem | Change | Step size |
|---|---|---|
| Supports fused to the part | Raise top Z distance | +0.05 mm at a time |
| Still hard to remove | Widen interface spacing, or use fewer top interface layers | +0.1 mm, or −1 layer |
| Rough, droopy underside | Lower top Z distance, or tighten interface spacing | −0.02 to −0.05 mm |
| Supports stuck to vertical walls | Raise XY distance | 0.3 → 0.35 mm |
| PETG (sticks more than PLA) | Top Z distance around 2× layer height | e.g. 0.4 mm at 0.2 mm layers |

Change one setting at a time. The quickest way to find your numbers is a Top Z distance test plate from MakerWorld: print it once, then try removing each support.

## Multi-material option (H2C, AMS)

![Printing the support roof in a different filament](images/support-material.svg)

On a printer that can switch filaments, print **only the support interface** in a material that doesn't bond to the part, such as PETG under PLA or Bambu Support for PLA. The rest of the support stays in the part's own filament. With a non-bonding interface, Bambu's wiki says top Z distance can go to **0**, which gives a near-perfect underside that still separates cleanly.

- In Bambu Studio: **Support › Filament for Supports › Support/raft interface**, then choose the second filament.
- When you pick a support filament, Bambu Studio offers to apply its recommended settings: 0 top Z distance, 0 interface spacing, concentric pattern, and independent support layer height off.
- Keep **Support/raft base** on the part's filament, so you only spend support filament on the few interface layers.
- On the H2C, give the interface filament its own Vortek hotend if you can, to cut down on purge waste.

## Quick start (PLA, 0.2 mm layers)

1. Support type: **Tree (auto)**, style **Tree Hybrid**.
2. Top Z distance **0.22–0.25 mm**.
3. Top interface layers **3**, top interface spacing **0.1–0.2 mm**.
4. Print a small test, try removing the supports, and adjust one setting at a time.

## See also

- [Bambu FAQ: Supports](../../../bambu-faq/supports.md), including Q104 on choosing the support filament

## Sources

- [Source notes: @impressionado3d, support removal reel](../../../sources/instagram/2026-12-18-impressionado3d-easy-support-removal.md)
- [Source notes: @whatsmanufacturing, ASA-CF support settings reel](../../../sources/instagram/2026-12-19-whatsmanufacturing-asa-cf-supports.md)
- [Bambu Studio base process profile (default support values)](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/process/fdm_process_common.json)
- [Bambu Lab wiki: Support](https://wiki.bambulab.com/en/software/bambu-studio/support)
- [OrcaSlicer wiki: Support advanced settings](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_advanced)
- [Polymaker wiki: Support structures](https://wiki.polymaker.com/the-basics/3d-slicers/support-structures)
- [Creality wiki: Support advanced settings](https://wiki.creality.com/en/software/update-released/Support/Advanced)
- [Tree vs Normal Support Z Distance Test (MakerWorld)](https://makerworld.com/models/1916452)

Diagrams and animation are original to this repo.
