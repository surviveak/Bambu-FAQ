---
title: "Source notes: Mastering Heat-Set Inserts in Resin 3D Prints"
source: https://www.youtube.com/watch?v=4nbvU2kGzxc
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~15 min, published 2022-10-29; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, resin, msla, post-processing, strength]
used_in: [../../techniques/materials/resin-prints-curing-and-inserts/README.md]
---

# Source notes: Mastering Heat-Set Inserts in Resin 3D Prints

[← Sources](../README.md) · Used in: [Resin prints guide](../../techniques/materials/resin-prints-curing-and-inserts/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=4nbvU2kGzxc

## Notes

- Inspired by another maker who glued inserts into resin parts of an extruder design.
- Resins: a translucent standard resin and a dark grey "tough" resin, MSLA printer. M3, plates as long as the insert so same thread engagement.
- Methods: screw into undersized hole; tap the hole; model threads in CAD (+~0.05 mm offset for M3, depends on resin, orientation, washing); heat-set insert glued with resin (pushed into uncured-washed part, then UV cure) or thick CA (+ accelerator) in cured part. Melting inserts into thermoset resin doesn't work: nothing happens, then it crumbles.
- PLA reference: melted insert 205 kg (ripped out, part intact, low scatter); tapped PLA 163 kg (thread shear).
- Failure modes: thread shear, thread jumping (radial component stretches hole; soft material/thin wall), total destruction (resin parts often).
- Tough dark resin: screwed 44 kg (jumping); tapped 55 kg (exploded) — notch sensitive; printed threads 106 kg; resin-glued insert 6 kg (resin didn't cure — no UV through dark part; low viscosity didn't fill gaps); CA-glued insert 52 kg.
- Translucent resin: screwed 98; tapped 104; printed threads 121 kg; resin-glued insert better but unreliable (uncured resin on knurls); CA-glued 56 kg.
- Optimized hole following insert's stepped shape (push in with minimal force, end stop): tough resin CA 56, epoxy 59 kg (epoxy bonded poorly); translucent CA 82, 2-part epoxy >100 kg (matching direct screwing, more reliable). Recommend thick CA for ease; hole dimensions on CNC Kitchen website.
- Takeaway: printed threads strongest single-use; glued inserts for repeated assembly.
