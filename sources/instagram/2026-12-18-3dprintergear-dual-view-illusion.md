---
title: "Source notes: Dual-view illusion with Mesh Boolean"
source: https://www.instagram.com/reel/Dcs0u8_FHpc/
creator: "@3d.printer.gear (Instagram)"
format: Instagram reel, ~1:12, narrated with burned-in captions; slicer screen recording
captured: 2026-12-18
topic: [3d-printing, design, mesh-boolean, bambu-studio]
used_in: [../../techniques/design-for-printing/dual-view-illusion/README.md]
---

# Source notes: Dual-view illusion with Mesh Boolean

[← Sources](../README.md) · Used in: [Dual-view illusion guide](../../techniques/design-for-printing/dual-view-illusion/README.md)

Paraphrased notes from the reel by **@3d.printer.gear**. Not a verbatim transcript. The captions were read frame by frame.

Original: https://www.instagram.com/reel/Dcs0u8_FHpc/

## Timeline

| Time | What's said / shown |
|---|---|
| 0:00 | Presenter holds a print that shows a sneaker from one side and a brand name from the other, made entirely in the slicer. |
| 0:03 | Start with a flat silhouette-style model. The example is a sneaker outline downloaded from a model site. |
| 0:07 | In the slicer, rotate it 90° so it stands upright. |
| 0:11 | Open Scale. With uniform scaling on, set X to **100 mm**. |
| 0:18 | Turn uniform scaling off and set the thickness to about **30 mm**. |
| 0:23 | Add text with the Text tool and type the word. |
| 0:26 | Tighten the letter spacing so **the letters touch each other**. |
| 0:29 | Scale the text to exactly the same size as the silhouette (100 × 30), then **copy the Z height exactly** from the silhouette (60.84 mm in the video). |
| 0:42 | Position the text in the center of the silhouette by copying the silhouette's coordinates. Rounding them to simple numbers makes this easier, then fine-tune. |
| 0:55 | Select both objects (Ctrl+click), open **Mesh Boolean** from the top toolbar, choose **Intersection**, and click Execute without changing anything else. |
| 1:07 | The result is ready to print. |

## Comments worth noting

- Asked how to make the silhouette, the creator says you can convert an image to SVG, or download one as they did.
- The creator says the display piece is printed in PLA.

## Caveats

- The demo uses a branded sneaker and brand name. The guide uses an original example.
- The slicer appears to be Bambu Studio. OrcaSlicer and PrusaSlicer have the same Mesh Boolean tool.
