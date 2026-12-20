---
title: "Support fins: designed-in supports for 45° prints"
category: design-for-printing
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/youtube/2026-09-19-support-fins-printfins.md
updated: 2026-12-20
---

# Support fins: designed-in supports for 45° prints

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: a part printed on edge at 45° grows with a fin beside it, then the fin snaps off](images/fin-print.gif)

Tilting a part 45° often makes it much stronger, because the layer lines run across the load instead of along it (see [print orientation for strength](../print-orientation-strength/README.md)). The catch is support: slicer trees and grids waste plastic, scar the surface and can be hard to remove.

**Support fins** are an alternative, popularised by the print farm Slant 3D. Instead of slicer supports, you add a thin wall to the model itself. It holds the part up and snaps off cleanly afterwards.

## Anatomy

![Diagram: part at 45°, fin wall with a breakaway gap, tines bridging to the part, bed pad](images/fin-anatomy.png)

- **Fin wall:** a thin, solid wall under the overhanging face. It stands off from the part by a small breakaway gap.
- **Tines:** short teeth that bridge the gap and fuse to the part. They stop the part rocking or tipping as it gets taller. In the video's first cube test, a fin without tines failed; with tines it printed fine. Some parts (short, wide ones) get away without them.
- **Bed pad:** one thin layer under the part and fin. A part standing on an edge has almost no footprint, and without a pad it can be knocked off.

![Diagram: a horizontal one-layer tine bonds along its length; a vertical tine touches the part only in tiny spots](images/tine-orientation.png)

**Make tines horizontal.** Slant 3D's advice is to lay each tine in the layer plane: a one-layer tine prints as a continuous line fused to the part. A vertical tine touches the part in only a tiny spot per layer, so it breaks early and the part can shift.

## The easy way: printfins.com

A free, open-source browser tool, [printfins.com](https://printfins.com), adds fins automatically. Your file stays on your computer; nothing is uploaded.

1. **Import** an STL, 3MF, STEP or OBJ.
2. **Orient** the part. Overhangs show in red, and **Suggest** proposes an orientation. Rotate in 45° steps or lay a face flat.
3. **Add fins** automatically, or use **Draw** to add your own. Adjust the overhang angle (default 45°), tines, bed pad, and the number of fins and tines.
4. **Export** STL or 3MF. The 3MF keeps the fins as a separate part, so you can toggle them in the slicer to compare.
5. **Slice with supports off.** Otherwise the slicer adds trees as well.

Newer versions also offer sway braces for tall parts, anchor fins, and plugins for several slicers and CAD programs. Check the site for the current options.

## In CAD

The idea is simple to model by hand:

- Extrude a thin wall (a few line widths thick) from the bed up to the overhanging face, leaving a breakaway gap below the face.
- Add single-layer-thick horizontal tines across the gap every few millimetres of height.
- Add a one-layer pad tying the part and fin to the bed.

Make the gap and tine thickness multiples of your layer height so the slicer doesn't drop or merge them.

## Results from the video

![Bar chart: large bracket over 25 h with slicer supports vs about 10 h with fins](images/bracket-savings.png)

- **Small cube:** fins saved 3 g and 4 minutes over slicer supports, with a slightly better surface. There was a tiny mark where the tines touched.
- **Large flat bracket on edge:** from over 25 hours to about 10, saving about 325 g of filament.

These are the creator's own one-off comparisons, not controlled tests, but the trend makes sense: the bigger and flatter the overhang, the more support material a fin replaces.

## Tips

- **Use it where orientation matters for strength**, such as hooks, brackets and stakes, or for production parts you'll print many times. For a one-off decorative part, normal slicer supports are often fine.
- **Expect a small witness mark** where each tine touched. Put the fin on a face that doesn't show.
- **On the H2C/H3C**, there's no need for a separate support filament. Fins print in the part's own material, so there's no extra filament change or purge.
- **For production**, a fin is part of the model, so every copy gets identical support. That's more repeatable than slicer supports, which can change with slicer versions.

## Related

- [Print orientation for strength](../print-orientation-strength/README.md)
- [Easy support removal](../../slicer-settings/easy-support-removal/README.md): tuning slicer supports when you do use them.
- [Batch plates: clone, fill and arrange](../../slicer-settings/batch-plates-clone-and-arrange/README.md)

## Sources

- [Source notes: "Stop Using Tree Support for Your 3D Prints"](../../../sources/youtube/2026-09-19-support-fins-printfins.md)
- [printfins.com](https://printfins.com) and its [source on GitHub](https://github.com/gittrahan/support-fins).
- Hackaday: [Forget trees, add fins to your 3D prints instead](https://hackaday.com/2026/09/23/forget-trees-add-fins-to-your-3d-prints-instead/) (2026) and [An alternative orientation for 3D printed enclosures](https://hackaday.com/2024/02/02/an-alternative-orientation-for-3d-printed-enclosures) (2024, Slant 3D's fins).
- Slant 3D, *You Don't Use Fins Enough* (tine orientation), via a [summary](https://recapio.com/digest/you-don-t-use-fins-enough-by-slant-3d).

Diagrams, chart and animation are original to this repo.
