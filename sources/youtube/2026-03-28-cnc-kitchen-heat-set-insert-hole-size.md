---
title: "Source notes: Are Our Heat-Set Insert Datasheets Wrong?"
source: https://www.youtube.com/watch?v=B5g7R53hcH4
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, 18:29, published 2026-03-28; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, heat-set-inserts, holes, dimensional-accuracy, strength]
used_in: [../../techniques/design-for-printing/accurate-holes/README.md, ../../techniques/design-for-printing/threads-and-inserts/README.md]
---

# Source notes: Are Our Heat-Set Insert Datasheets Wrong? (CNC Kitchen)

[← Sources](../README.md) · Used in: [Accurate holes guide](../../techniques/design-for-printing/accurate-holes/README.md) · [Threads and heat-set inserts guide](../../techniques/design-for-printing/threads-and-inserts/README.md)

Paraphrased, timestamped notes. Not a verbatim transcript. The sponsor segment (7:13–8:45) is skipped. CNC Kitchen sells the inserts tested.

Original: https://www.youtube.com/watch?v=B5g7R53hcH4

## Timeline

| Time | Chapter | Notes |
|---|---|---|
| 0:01 | Introduction | At the hole size on the packaging, inserts often won't pre-seat and push out excess plastic. Make the hole too big and the knurling has nothing to grip. Is there a sweet spot? |
| 1:08 | The insert | Brass, with knurling cut in opposite directions (pull-out plus torque) and slightly tapered. The pilot end exists only to pre-seat the insert. |
| 2:02 | The problem | 3D-printed holes almost always come out smaller than designed, by amounts that vary with printer and material. |
| 3:03 | Test setup | M3 inserts, datasheet hole **4.0 mm**. Holes from **3.6 to 4.6 mm**, three samples each, printed on a CORE One L in PolySonic PLA with plenty of walls and infill. Causes of shrinking holes: material shrinkage, segmented curves and the way beads are laid down. Measured with drill bits as gauges, **his printed holes came out about 0.25 mm smaller than designed**. A second set was drilled to exact size for comparison. Inserts installed at 240 °C, and pressed flush with a flat tool. |
| 8:46 | Ease of installation | As printed: a heavy burr under the insert up to 4.0 mm, slightly too much material at 4.1, **4.2 mm "just about perfect"**. Drilled: fine at 4.0 mm and above. So an **actual** 4.0 mm hole is right, which on his printer means drawing **4.2 mm in CAD**. |
| 9:57 | Strength, as printed | Smaller holes are strongest, at about 1400 N average pull-out for M3 with his setup. Strength falls slowly as holes get bigger, then drops sharply. At 4.2 mm it's still about **90%** of the maximum, which he calls the sweet spot. |
| 11:47 | High-speed footage | The plastic doesn't stick to the brass. It locks mechanically into the knurling, so a hole that's too big loses grip. Enough heat helps the plastic flow into the grooves. |
| 14:04 | Strength, drilled | Same curve shifted. The big drop is between 4.1 and 4.2 mm drilled, which confirms 4.0 mm actual as a good nominal size. |
| 14:35 | Design advice | Aim for a hole where the insert just pre-seats with slight resistance. Slightly larger holes are easier to install and more tolerant of calibration differences, at some cost in strength. He made calibration parts with horizontal, vertical and angled holes. **For small inserts he typically adds 0.2–0.3 mm to the diameter.** Drilling holes to size works too, but he considers it unnecessary once you know your machine. |
| 17:01 | Verdict | The datasheet sizes stay as nominal (actual) hole sizes. You compensate for your own printer by measuring or using the test parts. |
