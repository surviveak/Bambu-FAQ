---
title: "Source notes: moving parts not moving, fix in 10 seconds"
source: https://www.instagram.com/reel/DhQLES2J0ft/
creator: "@printpal.makes (Instagram)"
format: Instagram reel, about 20 s, no narration in the caption; read from on-screen video frames
captured: 2026-12-23
topic: [3d-printing, print-in-place, bambu-studio]
used_in: [../../techniques/design-for-printing/print-in-place-hinges/README.md]
---

# Source notes: moving parts not moving

[← Sources](../README.md) · Used in: [Print-in-place hinges](../../techniques/design-for-printing/print-in-place-hinges/README.md)

Paraphrased notes. Not a verbatim transcript. The caption only promotes the account's tool library, so these notes come from the video frames.

## Notes

- Opening text: moving parts not moving (fix in 10 seconds). A print-in-place hinge comes off fused.
- In Bambu Studio, the hinge is selected and the Process › Quality › Precision group is opened.
- X-Y contour compensation is changed from 0 to −0.2 mm. Elephant foot compensation stays at 0.15 mm.
- The reprint's hinge swings freely.
- One commenter says it was the tip they needed for their first print-in-place hinges.

## Fact check

- Bambu Studio's tooltip says negative values make contours smaller. Contour compensation affects outer contours, not holes, so the whole part shrinks too.
- It works for X-Y gaps only; Z gaps and first-layer fusion need other fixes.
- Design guides suggest 0.3–0.4 mm per side for print-in-place hinges.
