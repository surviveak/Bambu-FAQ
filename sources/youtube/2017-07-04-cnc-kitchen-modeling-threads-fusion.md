---
title: "Source notes: 3D printed threads - 3 ways to model them in Fusion 360"
source: https://www.youtube.com/watch?v=1nhcKn7Kt8w
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~18 min, published 2017-07-04; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, cad, threads, gears]
used_in: [../../techniques/design-for-printing/printed-threads-and-gears/README.md]
---

# Source notes: 3D printed threads - 3 ways to model them in Fusion 360

[← Sources](../README.md) · Used in: [Printed threads and gears guide](../../techniques/design-for-printing/printed-threads-and-gears/README.md)

Paraphrased notes on the method and results. Not a verbatim transcript.

Original: https://www.youtube.com/watch?v=1nhcKn7Kt8w

## Notes

- Context: printed part threaded onto an outdoor faucet; G 3/4 pipe thread from Fusion's library fit first print.
- Method 1, Thread tool: cylinder → Create > Thread; Fusion suggests size (M10 → 1.5 mm coarse pitch); class 6g (looser) vs 4g6g (tighter); IMPORTANT tick "Modeled" or the STL exports a plain cylinder (thread is only cosmetic). Internal thread same way (nut: ~8 mm bore, 13 mm OD, 3 mm thick → M10x1.5 modeled).
- Section analysis shows built-in clearance; if not enough for your printer/material: Press-pull the nut's inner (minor) surface outward ~0.2 mm and one thread flank ~0.1–0.2 mm. Trial and error.
- Method 2, Coil tool: round thread (e.g., ball thread): 20 mm cylinder, coil dia 20, height & pitch, section dia 4 mm, pitch 6 mm, join; fillet 1.5 mm edges.
- Method 3, any profile: coil tool (triangular section, inside, new body) just to get helix edges; Project/Include 3D geometry to extract outer helix + inner helix; sketch custom profile on plane through the start points (outer line slightly beyond cylinder, e.g. 12.1 vs 12 mm; 45° flanks; 1 mm flat); Sweep with path + guide rail, profile scaling None, Cut; add chamfer at the start.
- Tips: bigger threads with coarser pitch are easier; print a short test section first; too tight → remove material, too loose → add; can chase with a normal tap; PLA easiest (overhangs, brittle so easy to rework); tight threads may need force for first passes to wear in; small threads need ≤0.1 mm layers; use variable layer height only in the threaded zone.
