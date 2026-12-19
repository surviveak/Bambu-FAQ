---
title: "Source notes: Arc Overhangs make Supports Obsolete!"
source: https://www.youtube.com/watch?v=B0yo-o47688
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~9 min, published 2022-12-10; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, overhangs, slicer]
used_in: [../../techniques/print-quality/arc-overhangs/README.md]
---

# Source notes: Arc Overhangs make Supports Obsolete!

[← Sources](../README.md) · Used in: [Arc overhangs guide](../../techniques/print-quality/arc-overhangs/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=B0yo-o47688

## Notes

- Inspired by FullControl.XYZ challenge (hand-crafted G-code printing loops in mid-air). The method's originator found that spiral discs printed in air are self-supporting; stacked discs → large unsupported overhangs.
- Arc Overhangs algorithm: fills an overhanging surface with concentric arcs that start where the layer is still supported and grow outward (getting smaller), branching around corners. All arcs in the same layer; adjacent tracks overlap slightly and fuse. Slow printing + lots of cooling solidify each arc before it droops. Uses arcs rather than full overlapping circles → crystal-like ("nip") surface.
- Similar effect on simple shapes: set ~100 perimeters on the overhang layer and print very slowly, but fails on complex shapes.
- Then continue printing normally on top.
- Availability (Dec 2022): proof-of-concept Python script on the originator's GitHub; CNC Kitchen forked with improvements; for big demo he extracted overhang coordinates by hand and pasted generated G-code into a normally sliced file. Sample G-codes linked. Purely planar, no special hardware/clearance (unlike conical/rotational slicing) → works on Voron, Prusa MK3, etc.
- Speed: PLA at 2–5 mm/s for arcs → slow, but may beat support time + material + removal labour (esp. internal supports).
- Quality: bottom surfaces not smooth; warping appears when subsequent layers cool and contract (arcs are flexible); parameters not optimized.
- Open publishing prevents patents.
