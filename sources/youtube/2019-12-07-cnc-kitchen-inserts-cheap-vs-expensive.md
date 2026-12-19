---
title: "Source notes: Threaded Inserts for 3D Prints - Cheap VS Expensive"
source: https://www.youtube.com/watch?v=G-UF4tv3Hvc
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~12 min, published 2019-12-07; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, threads, heat-set-inserts, fasteners, strength]
used_in: [../../techniques/design-for-printing/threads-and-inserts/README.md]
---

# Source notes: Threaded Inserts for 3D Prints - Cheap VS Expensive

[← Sources](../README.md) · Used in: [Threads and heat-set inserts guide](../../techniques/design-for-printing/threads-and-inserts/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=G-UF4tv3Hvc

## Notes

- M3 inserts: cheap injection-molding inserts (~$0.03 each, vertical knurl only, no chamfer), Ruthex (~€0.18, opposed diagonal knurl, flange+chamfer; ships with hole spec), eBay inserts (~€0.25, horizontal+vertical knurl, chamfer). Not sponsored (he later co-founded CNC Kitchen's own insert line).
- Hole sizes: Ruthex 4.0 mm, eBay 4.1, cheap 4.5; direct screw 2.7 mm hole for M3. Calibrated hole offset with strips 4–5 mm in 0.1 steps + drill-bit gauges → his printer/Prusament: holes 0.1 mm small, so model 4.1 for 4.0 actual.
- Prusa MK2.5, Prusament PLA, 0.15 mm, 100% infill (so the part doesn't fail first). Installed at 210 °C with minimal force; chamfered inserts much easier, cheap ones curled material.
- Pull-out: Ruthex 181 kg, eBay 157 kg, cheap 39 kg (~4× weaker), screwed directly into 2.7 mm hole 142 kg (!).
- Torque-out: all inserts 3–4 N·m — the M3 bolt heads sheared, not the inserts. Direct screw ~1 N·m (plastic threads strip). In softer ASA, the shallow-knurl eBay insert spun.
- Verdict: quality chamfered inserts win (ease + strength); cheap OK for light loads/wear resistance; direct screwing viable for one-time assembly if not overtightened.
