---
title: "Easy support removal"
category: slicer-settings
printers: [H2C, H3C, X1, P1, A1, any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-18-impressionado3d-easy-support-removal.md
  - ../../../sources/instagram/2026-12-19-whatsmanufacturing-asa-cf-supports.md
  - ../../../sources/instagram/2026-12-20-deep3dprint-support-gap-fixes.md
  - ../../../sources/instagram/2026-12-20-sovynx3d-woven-support-roof.md
updated: 2026-12-20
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

## A third recipe: a woven roof (interlaced interface)

Another reel uses auto **tree** supports and four changes aimed at a stiff, "woven" roof that snaps off in one piece:

| Setting | Default | PLA reel | ASA-CF reel | Woven-roof reel |
|---|---|---|---|---|
| Top Z distance | 0.2 mm | 0.24 mm | 0.2 mm | **0.16 mm** |
| Top interface layers | 2 | 3 | 3 | **5** |
| Top interface spacing | 0.5 mm | 0.1 mm | 0.5 mm | **0.35 mm** |
| Interface pattern | Default | – | – | **Rectilinear Interlaced** |

![Diagram: rectilinear interface layers all run one way; interlaced layers alternate 90°](images/interface-interlaced.svg)

- **Why it can work:** Rectilinear Interlaced turns each interface layer 90°. Five crossed layers make a stiff, flat roof even at medium spacing, so the part's underside is well supported. The whole roof then peels away as one sheet instead of in strands.
- **The catch is the gap.** 0.16 mm is *smaller* than one 0.2 mm layer, which risks fusing, especially with PETG. With "independent support layer height" off, the slicer has to fit the gap to layer heights, so what prints may differ from what you typed. Check the sliced preview.
- **Known quirks:** forum users report Interlaced falling back to plain Rectilinear with *Normal* supports in some Bambu Studio versions; it works with *Tree*. Others find Interlaced scars more than Rectilinear on their filament.

**For PETG** (asked in the reel's comments): don't use 0.16 mm. Start at about **2× layer height** (0.4 mm at 0.2 mm layers), as in the table below. Or use PETG with a PLA interface or a dedicated support filament (see the multi-material option).

**Easiest of all** (another commenter's point): if you can re-orient the part so the overhang disappears, do that first. See [CAD rules for FDM](../../design-for-printing/cad-rules-for-fdm/README.md) and [Support fins](../../design-for-printing/support-fins/README.md).

## If supports are still stuck, or the underside is rough

| Problem | Change | Step size |
|---|---|---|
| Supports fused to the part | Raise top Z distance | +0.05 mm at a time |
| Still hard to remove | Widen interface spacing, or use fewer top interface layers | +0.1 mm, or −1 layer |
| Rough, droopy underside | Lower top Z distance, or tighten interface spacing | −0.02 to −0.05 mm |
| Supports stuck to vertical walls | Raise XY distance | 0.3 → 0.35 mm |
| PETG (sticks more than PLA) | Top Z distance around 2× layer height | e.g. 0.4 mm at 0.2 mm layers |

Change one setting at a time. The quickest way to find your numbers is a Top Z distance test plate from MakerWorld: print it once, then try removing each support.

## What the evidence says about the gap

A third reel (an AI-produced explainer) pulls the advice together around research and slicer documentation. Its five fixes: **gap, trees, interface, material, removal**.

![Bar chart: roughness 139.5 µm at 0.08 mm gap vs 86.5 µm at 0.14 mm with 90% support; 178 vs 177 µm at 70%](images/gap-roughness-study.svg)

1. **Gap: a bigger gap can mean a *smoother* underside.** This sounds backwards, but in a 2021 peer-reviewed study (PLA, 0.8 mm nozzle, 0.2 mm layers), a 0.14 mm top gap left a smoother underside than 0.08 mm under dense support. A gap that's too small partly fuses, and the strands tear off and scar the surface. At lower support density the gap made no difference. That study was mainly about compressive strength on one printer, so treat it as a hint, not a rule. Slicer guidance agrees on the direction:
   - OrcaSlicer reserves a 0 mm gap for soluble supports.
   - Prusa's guide suggests 50–75% of a layer.
   - Many profiles use one full layer.
2. **Trees: allow a bigger gap.** Tree tips touch the part in small patches, so profiles often use more gap (around 0.25–0.4 mm across slicers). A third-party G-code check reported that Bambu Studio's default *Tree* style may print the gap as a whole layer, whatever you type, while *Normal* and *Tree Slim* follow the setting. Check the sliced preview before trusting the number.
3. **Interface and density together.** More interface layers give a flatter roof but, in OrcaSlicer's words, are "harder to peel off". Tune interface spacing and support density alongside the gap, not on their own.
4. **Material: an interface that won't stick** (next section). The reel quotes a pull test where PLA on PLA held about 20 MPa and PLA on PETG about 0.55 MPa, tens of times weaker.
5. **Removal: blade and glasses.** Prusa's guide notes that stuck supports can be "violently ejected" in a random direction when they let go. Wear eye protection, cut away from your hand, and use flush cutters or a deburring blade rather than prying with a knife toward your fingers.

## Multi-material option (H2C, AMS)

![Printing the support roof in a different filament](images/support-material.svg)

On a printer that can switch filaments, print **only the support interface** in a material that doesn't bond to the part, such as PETG under PLA or Bambu Support for PLA. The rest of the support stays in the part's own filament. With a non-bonding interface, Bambu's wiki says top Z distance can go to **0**, which gives a near-perfect underside that still separates cleanly.

- In Bambu Studio: **Support › Filament for Supports › Support/raft interface**, then choose the second filament.
- When you pick a support filament, Bambu Studio offers to apply its recommended settings: 0 top Z distance, 0 interface spacing, concentric pattern, and independent support layer height off.
- Keep **Support/raft base** on the part's filament, so you only spend support filament on the few interface layers.
- On the H2C, give the interface filament its own Vortek hotend if you can, to cut down on purge waste.
- **PLA and PETG don't always separate easily.** Most testing (and Bambu's own PETG-for-PLA advice) finds them weakly bonded, but a 2025 study measured PLA–PETG bonds close to the materials' own strength under its print conditions. Print a small test before trusting it on a big part. Bambu's dedicated support filaments are the safer choice.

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
- [Source notes: @deep3dprint, five fixes for supports that won't come off](../../../sources/instagram/2026-12-20-deep3dprint-support-gap-fixes.md)
- Feng et al., *Analysis of the Influencing Factors of FDM-Supported Positions for the Compressive Strength of Printing Components*, [Materials 2021, 14(14), 4008](https://www.mdpi.com/1996-1944/14/14/4008).
- Richter & Wu, *Interfacial adhesion between dissimilar thermoplastics fabricated via material extrusion-based multi-material additive manufacturing*, Materials & Design 252 (2025) 113688.
- [Source notes: @sovynx3d, woven support roof](../../../sources/instagram/2026-12-20-sovynx3d-woven-support-roof.md)
- Bambu forum: [Rectilinear Interlaced with Normal supports](https://forum.bambulab.com/t/rectilinear-interlaced-broken-for-normal-supports-or-misunderstanding/259214), [interface pattern mix-ups](https://forum.bambulab.com/t/support-interface-option-bugged/35202)
- [Bambu Lab wiki: Support](https://wiki.bambulab.com/en/software/bambu-studio/support)
- [OrcaSlicer wiki: Support advanced settings](https://www.orcaslicer.com/wiki/print_settings/support/support_settings_advanced)
- [Polymaker wiki: Support structures](https://wiki.polymaker.com/the-basics/3d-slicers/support-structures)
- [Creality wiki: Support advanced settings](https://wiki.creality.com/en/software/update-released/Support/Advanced)
- [Tree vs Normal Support Z Distance Test (MakerWorld)](https://makerworld.com/models/1916452)

Diagrams and animation are original to this repo.
