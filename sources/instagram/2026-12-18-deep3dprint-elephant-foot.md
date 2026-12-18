---
title: "Source notes: Elephant foot (Deep Fix #10)"
source: https://www.instagram.com/reel/Dg3LvRNBQVH/
creator: "@deep3dprint (Instagram)"
format: Instagram reel, ~1:58, burned-in captions, labeled "AI content" by Instagram
captured: 2026-12-18
topic: [3d-printing, first-layer, elephant-foot, PLA, slicer-settings]
used_in: [../../techniques/print-quality/elephant-foot/README.md]
---

# Source notes: Elephant foot (Deep Fix #10)

[← Sources](../README.md) · Used in: [Elephant foot guide](../../techniques/print-quality/elephant-foot/README.md)

Timestamped notes from the reel by **@deep3dprint**, written as paraphrase rather than a verbatim transcript.
Captions and on-screen cards were read frame by frame. Every value is listed as it appeared on screen.
The creator says these are **makers' published starting points, not lab-tested results**.

Original: https://www.instagram.com/reel/Dg3LvRNBQVH/

## Timeline

| Time | What's said / shown |
|---|---|
| 0:00 | Hook: Prusa recommends printing PLA on a 60 °C bed, yet Prusa's own guide says PLA softens and deforms above 60 °C. Card: **BED 60 °C**, **SOFT OVER 60 °C** (source: Prusa guide). |
| 0:08 | Cross-section of a print base: the first lines get flattened and bulge out past the walls above, leaving a lip at the bottom. That lip is **elephant foot**. |
| 0:14 | **Causes, per makers' guides** (on-screen card): first layer squished against the hot bed (Prusa); nozzle too close (Polymaker, Creality); bed too hot (Polymaker); weight of upper layers (OrcaSlicer, Bambu Lab), tagged **NOT MEASURED**. Nobody has published data on how much the weight actually matters. |
| 0:29 | Title: Deep Fix #10, elephant foot. Five fixes, all makers' values; no one has published before/after tests. Card: **MAKERS' VALUES, NOT TESTS**. |
| 0:37 | **Fix 1: Z-offset.** Raise the nozzle. Creality suggests raising Z-offset by **+0.05 to 0.1 mm**, in small steps. Card: **INDICATIVE**. |
| 0:47 | **Fix 2: Slicer compensation.** Let the slicer pull the first layer inward. |
| 0:49 | Bambu Studio, 0.2 mm profiles: **0.15 mm** on X1 and P1, **0.075 mm** on A1, **0 mm** on A1 mini. |
| 0:58 | PrusaSlicer: about **0.2 mm** (Prusa guide). |
| 1:01 | OrcaSlicer: default **0 mm**; can spread the compensation over several layers (OrcaSlicer wiki). |
| 1:04 | Cura: setting is **Initial Layer Horizontal Expansion**, and the value goes **negative** (Ultimaker Cura). |
| 1:08 | If the brim doesn't touch the part, Prusa says the compensation is probably set too high. (On-screen: BRIM graphic.) |
| 1:12 | **Fix 3: Bed temperature (PLA).** Bambu's profile: **55 °C**. Prusa: **60 °C**, right at its own softening line. Polymaker: **no hotter than 60 °C**. If it still bulges, Creality says lower the bed **5 °C at a time**. |
| 1:25 | **Fix 4: Part-cooling fan.** Bambu Studio's PLA profile leaves the fan **off on layer 1**. Creality says turn it on **from layer 2 or 3** so the base sets sooner. |
| 1:34 | **Fix 5: The model.** Add a **45° chamfer**, **a few tenths of a millimetre**, on the bottom edge. The base starts smaller, and the squash pushes it back out to size. The creator notes this is geometry, not a test result. |
| 1:45 | **Recap card:** 1. Raise the nozzle (Z-offset +0.05–0.1 mm). 2. Set the compensation (X1/P1 0.15 mm; PrusaSlicer ~0.2 mm). 3. Bed at 60 °C or under (PLA; lower 5 °C at a time). 4. Fan on after layer 1 (from layer 2–3). 5. Chamfer the edge (45°, a few tenths of a mm). |
| 1:52 | Outro: share it with anyone who keeps sanding the bottoms of their prints; follow for the next fix. |

## Values at a glance

| Fix | Setting | Value | Source cited in video |
|---|---|---|---|
| 1 | Z-offset | +0.05 to 0.1 mm (indicative, small steps) | Creality |
| 2 | Elephant foot compensation | 0.15 mm (X1/P1), 0.075 mm (A1), 0 mm (A1 mini), 0.2 mm profiles | Bambu Studio |
| 2 | Elephant foot compensation | ~0.2 mm | Prusa guide |
| 2 | Elephant foot compensation | 0 mm default, can span several layers | OrcaSlicer wiki |
| 2 | Initial Layer Horizontal Expansion | Negative value | Ultimaker Cura |
| 3 | Bed temp, PLA | 55 °C | Bambu Studio |
| 3 | Bed temp, PLA | 60 °C | Prusa |
| 3 | Bed temp, PLA | ≤ 60 °C; lower 5 °C at a time if still bulging | Polymaker; Creality |
| 4 | Part-cooling fan | Off on layer 1, on from layer 2–3 | Bambu Studio; Creality |
| 5 | Bottom-edge chamfer | 45°, a few tenths of a mm | (geometry) |

## Caveats

- The post caption says a compensation table is in a pinned comment. I couldn't see it while signed out. The values above come from the video's own on-screen cards.
- Instagram labels the post as AI content. Check values against the makers' current docs before relying on them.
