---
title: "Source notes: Supports that come off easily (Portuguese)"
source: https://www.instagram.com/reel/Dg_MCgeRpHL/
creator: "@impressionado3d (Instagram)"
format: Instagram reel, ~0:54, Portuguese narration; slicer screen recording with presenter inset; no captions for the narration
captured: 2026-12-18
topic: [3d-printing, supports, slicer-settings]
used_in: [../../techniques/slicer-settings/easy-support-removal/README.md]
---

# Source notes: Supports that come off easily

[← Sources](../README.md) · Used in: [Easy support removal guide](../../techniques/slicer-settings/easy-support-removal/README.md)

Paraphrased notes from the reel by **@impressionado3d** (Brazil). Not a verbatim transcript.
**The Portuguese narration wasn't captured.** There are no captions. The settings below come from the slicer screen shown in the video: a Bambu-Studio-style slicer with a Flashforge profile ("0.20mm Standard @FF C5"), with the interface in Portuguese. Setting names are translated to their English Bambu Studio / OrcaSlicer equivalents.

Original: https://www.instagram.com/reel/Dg_MCgeRpHL/
Post caption (Portuguese): roughly, "No more unbearable supports."

## Timeline

| Time | What's shown |
|---|---|
| 0:00 | Presenter holds a printed Christmas tree with supports. On-screen text: support that comes off "like butter". |
| 0:05 | Slicer, Support tab. Supports on, type Tree (auto), style Default, threshold angle 30°, first layer density 90%, first layer expansion 2 mm. |
| 0:09 | Opens the Style menu: Default, Tree Slim, Tree Strong, **Tree Hybrid**, Organic. |
| 0:14 | Advanced section, starting values: top Z distance 0.2 mm, bottom Z distance 0.2 mm, support wall loops 0, base pattern Default, base pattern spacing 2.5 mm. |
| 0:23 | **Top Z distance 0.2 → 0.24 mm.** |
| 0:27 | Top interface layers shown at 2; bottom interface layers 0; top interface spacing 0.2 mm; bottom interface spacing 0.5 mm. |
| 0:32 | **Top interface layers 2 → 3.** |
| 0:37 | **Top interface spacing 0.2 → 0.1 mm** (a denser interface). |
| 0:39 | Unchanged: XY distance 0.3 mm, first-layer gap 0.2 mm, max bridge length 10 mm, independent support layer height on. "Ignore small overhangs" is on. |
| 0:42 | Back at the top: **Style changed to Tree Hybrid.** |
| 0:44 | Presenter shows the printed tree with the supports coming off cleanly. |

## Settings changed

| Setting | Before | After |
|---|---|---|
| Support style | Default | Tree Hybrid |
| Top Z distance | 0.2 mm | 0.24 mm |
| Top interface layers | 2 | 3 |
| Top interface spacing | 0.2 mm | 0.1 mm |

## Caveats

- Several commenters said the demo model (a tree) barely needs supports. Others said interface spacing should go **up**, not down, for easier removal. Both points are covered in the guide: a denser interface gives a smoother underside, and the larger Z gap is what makes removal easier.
- One commenter reported good PLA results with top Z distance 0.25 mm and 2 interface layers, and suggested testing on a small part first.
- The profile is for a Flashforge printer. The same settings exist in Bambu Studio and OrcaSlicer.
