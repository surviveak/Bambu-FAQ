---
title: "Folded flat prints: boxes and vases with no layer lines"
category: design-for-printing
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/instagram/2026-12-20-dancrafted-folded-no-layer-line-box.md
updated: 2026-12-20
---

# Folded flat prints: boxes and vases with no layer lines

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: a flat strip of eight panels folds into an octagonal tube](images/fold-strip.gif)

The walls of a box or vase printed upright always show layer lines. The trick in this reel: **print the box as a flat net and fold it up.** Every outside face is then the side that lay on the build plate, smooth or carrying the plate's texture or pattern, with no layer lines at all.

![Diagram: an upright wall shows stacked layer edges; a flat panel's bottom face is smooth and becomes the outside](images/why-no-layer-lines.png)

## How it works

1. **Design the net:** the base plus its side panels, laid out flat.
2. **Print it face down.** The outside surfaces print against the plate, so choose your plate for the look you want:
   - smooth PEI for gloss,
   - textured PEI for a fine grain,
   - a patterned plate for designs like the swirls and waves in the reel.
3. **Fold it up** along the panel edges.
4. **Lock the seams.** The reel joins the edges with **rounded dovetails** that press together.

## From a box to an octagonal vase

![Diagram: star net about 272 mm across overflows a 256 mm plate; a strip net 240 × 172 mm fits](images/star-vs-strip-net.png)

- **Square box:** a square base with four side panels, like an unfolded cardboard box.
- **Octagonal box:** an octagon base with eight side panels. Laid out as a **star**, the net gets wide fast. In the example (30 mm sides, 100 mm tall) it's about 272 mm across, too wide for a 256 mm plate. The creator's tool showed it overflowing even when turned 22.5°.
- **Strip ("tube") net:** instead of radiating outward, line the side panels up **side by side** in a strip, with the base attached to one panel. The same box then needs only 240 × 172 mm, and the strip can be made **much taller**, since height runs along one plate axis only.
- **Add bevels:** extra angled panels between the sides give a faceted, bevelled vase shape.

## Make it stiff

A folded tube is a bit **flimsy**: it's only as stiff as its seams. In the reel, two steps fixed that:

1. **Another bevel row** adds folded structure, like corrugation.
2. **A cap with a cut-out** closes the top edge. A closed ring stops the walls flexing and also looks more finished.

## Closing the seam

![Diagram: rounded dovetail teeth on the free edge lock into matching sockets in the first panel](images/dovetail-seam.png)

The reel doesn't publish dimensions, so print a **test pair** of edges before a full net:

- **Clearance:** start around 0.1–0.2 mm per side, then adjust for your printer and material. See [Accurate holes](../accurate-holes/README.md) for why printed sockets come out tight.
- **Panel thickness:** thicker panels are stiffer but harder to fold, and fold lines need to be thin or grooved enough to bend without cracking. PETG and tough PLA blends crack less than standard PLA on a sharp fold.
- **Glue as a backup:** a drop of CA on the dovetails makes a permanent vase. Leave them dry if you want it to fold flat again for shipping.

## Why bother

- **Retail-quality outsides** with no sanding, in any pattern your plate has. This suits products you sell, such as gift boxes, vases and planter covers.
- **Fast:** thin flat panels print far quicker than tall walls, and many fit on one plate.
- **Flat-pack:** nets ship flat and fold at the destination.
- **No supports:** shapes with big overhangs print flat with none.

## Tools

The creator is building a web tool to generate these nets and offered early access by DM. There was no public link when this was written. Meanwhile, any CAD program works: model the panels flat with the fold edges touching. Sheet-metal tools in Fusion, Onshape and FreeCAD can unfold a 3D box into a net for you.

## Related

- [Surface textures and non-planar tricks](../../print-quality/surface-textures-and-non-planar/README.md): embossed build plates for patterned bottoms.
- [Splitting large models](../splitting-large-models/README.md): when a part is too big to print in one piece.
- [Easy support removal](../../slicer-settings/easy-support-removal/README.md)

## Sources

- [Source notes: @dancrafted_, no-layer-line box and vase](../../../sources/instagram/2026-12-20-dancrafted-folded-no-layer-line-box.md)

Diagrams and animation are original to this repo. Net sizes are calculated for the example dimensions.
