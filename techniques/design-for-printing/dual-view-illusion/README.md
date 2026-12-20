---
title: "Dual-view illusion"
category: design-for-printing
printers: [any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/instagram/2026-12-18-3dprintergear-dual-view-illusion.md
  - ../../../sources/instagram/2026-12-20-codigoimpresso-car-name-illusion.md
updated: 2026-12-20
---

# Dual-view illusion

[← Techniques](../../README.md) · [Repo home](../../../README.md)

A single print that shows one thing from the front and something else from above, such as a shape on one side and a word on the other. You can make it entirely in the slicer.

![The example part turning from the fish view to the word view](images/dual-view-animation.gif)

## How it works

![Method: silhouette intersect text](images/method.svg)

Make two solids with the same bounding box. Extrude one front to back and the other top to bottom. Their **intersection** keeps only the material that's inside both. Looking from the front, you see the outline of the first shape. Looking from above, you see the outline of the second.

![The example part from the front, from above and at an angle](images/fish-example-views.png)

## In Bambu Studio (no CAD needed)

1. **Import a flat silhouette:** an STL of a 2D outline, or an SVG (Bambu Studio imports SVGs). Pick a solid shape with a flat bottom edge.
2. **Stand it upright:** rotate it 90° so it faces the front.
3. **Size it:** open Scale and set X to your width (e.g. **100 mm**). Then turn off uniform scaling and set the thickness, Y, to the depth you want the word to have (e.g. **30 mm**).
4. **Add the text:** use the Text tool, type your word and choose a bold font. Under **Advanced**, lower **Text Gap** until the letters just touch, so the word prints as one piece.
5. **Match the sizes:** scale the text to the same X and Y as the silhouette, and set its **Z to exactly the silhouette's Z height**.
6. **Line them up:** press **Ctrl+A** to select both, then use the Move tool's align-to-center option. Or copy the silhouette's X/Y position into the text's position fields. Rounding the numbers makes this easier.
7. **Intersect:** select both (Ctrl+A or Ctrl+click), open **Mesh Boolean** from the top toolbar, choose **Intersection**, and click **Execute**. Turn off **Keep original models** if you only want the result left on the plate; leave it on while you're still adjusting.
8. **Check both views** in the 3D view before slicing: front, then top.

**Worked example (car and a name).** A second reel makes a car that reads as a name from above:

| | X (length) | Y (depth) | Z (height) |
|---|---|---|---|
| Car silhouette, stood upright, uniform scale | **120 mm** | 40 mm | 37.47 mm |
| Name, uniform scale off, typed to match | **120 mm** | **40 mm** | **37.47 mm** |

Size the silhouette first with uniform scale on, read off its Y and Z, then type those exact values into the text's scale fields with uniform scale off. Small mismatches leave the ends of letters or the roof of the car cut off.

Bambu's wiki documents the tool. Some forum users find Mesh Boolean unreliable on complex or broken meshes, and it can crash or produce huge triangle counts. If it fails, repair the input meshes first, or use the CAD route below.

## In CAD (build123d)

[`examples/fish_dual_view.py`](examples/fish_dual_view.py) builds the fish example above. It's about 40 lines: a fish outline extruded front to back, the letters "FISH" extruded top to bottom, then intersected. It also trims a flat base so the part stands up. It exports [`fish-dual-view.stl`](examples/fish-dual-view.stl) and [`fish-dual-view.step`](examples/fish-dual-view.step), which are ready to print: 100 × 30 × 43 mm, one solid piece, no supports.

To make your own, change `LETTERS` and the silhouette sketch, keeping `W`, `D` and `H` the same for both shapes. The same script also works through the build123d MCP connection.

## Design tips

- **Letters must touch or overlap,** or the word prints as separate pieces.
- **The silhouette needs to be solid where the letters are.** Gaps or holes in the outline cut chunks out of the letters.
- **Use a flat bottom.** Print standing upright on it, with no supports. If the outline is curved underneath, like the fish, trim a flat strip off the bottom.
- **Use short words and bold fonts.** Four to six letters reads best. Thin strokes get lost.
- **Match the proportions.** A wide silhouette pairs best with a wide word. A tall, narrow shape leaves letters cut off.
- **Selling prints:** the reel's demo uses a brand's shoe and name. For anything you sell, use your own artwork and words, since logos and brand names are trademarked.

## Sources

- [Source notes: @3d.printer.gear, dual-view reel](../../../sources/instagram/2026-12-18-3dprintergear-dual-view-illusion.md)
- [Source notes: @codigoimpresso, car and name illusion reel](../../../sources/instagram/2026-12-20-codigoimpresso-car-name-illusion.md)
- [Bambu Lab wiki: Mesh Boolean](https://wiki.bambulab.com/en/software/bambu-studio/mesh-boolean)

Diagram, renders, animation and example model are original to this repo.
