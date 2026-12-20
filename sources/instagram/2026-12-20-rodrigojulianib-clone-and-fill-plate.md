---
title: "Source notes: cloning objects in the slicer"
source: https://www.instagram.com/reel/DfdLHQ6u1-P/
creator: "@rodrigojulianib (Instagram)"
format: Instagram reel in Portuguese, ~83 s, phone recording of Bambu Studio with burned-in captions; read from the captions and video frames
captured: 2026-12-20
topic: [3d-printing, bambu-studio, production, arrange, clone]
used_in: [../../techniques/slicer-settings/batch-plates-clone-and-arrange/README.md]
---

# Source notes: cloning objects in the slicer

[← Sources](../README.md) · Used in: [Batch plates guide](../../techniques/slicer-settings/batch-plates-clone-and-arrange/README.md)

Paraphrased and translated from Portuguese. Not a verbatim transcript. On-screen title: "Clonando objetos no fatiador" (cloning objects in the slicer). Post caption, roughly: "Now there's no excuse not to scale up production."

Original: https://www.instagram.com/reel/DfdLHQ6u1-P/

## Notes

- For when you need to print more than one of something. Demo part: a small figurine on a base.
- **Method 1, fill the plate:** delete extras so one model is left, right-click it, choose **Fill bed with copies**. Result in the demo: 101 copies.
- **Method 2, a set number:** select one model, right-click, **Clone**, and type the number of extra copies. For 30 in total, type 29 (30 minus the original). The slicer adds them one by one.
- **Problem:** cloned copies came out very close together, which would cause trouble when printing.
- **Fix:** open the **Arrange** tool's settings. Spacing was about 5.30 mm (0 means automatic); set it to 10 mm. Options shown: auto rotation for arrangement, allow multiple materials on the same plate (on), align to Y axis. Then select all and arrange (Shift+A / A); it re-lays the copies with the new spacing.
- Top comments mostly ask for the model file. One asks for settings that "guarantee" a full-plate print succeeds; another says a plate that full takes forever.

## Fact check

- Bambu's wiki documents the arrange spacing, auto-rotate (tries 0, 45, 90, 135°) and multi-material options, and the A / Shift+A shortcuts.
- "Fill bed with copies" and "Clone" are both on the right-click menu in current Bambu Studio.
