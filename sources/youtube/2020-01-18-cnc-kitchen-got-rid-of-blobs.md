---
title: "Source notes: (How) I finally got rid of these blobs!"
source: https://www.youtube.com/watch?v=Hvw3DrVAeTA
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~8 min, published 2020-01-18; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, calibration, print-quality]
used_in: [../../techniques/print-quality/calibration-that-matters/README.md]
---

# Source notes: (How) I finally got rid of these blobs!

[← Sources](../README.md) · Used in: [Calibration that matters guide](../../techniques/print-quality/calibration-that-matters/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=Hvw3DrVAeTA

## Notes

- Alfawise U30 Pro: random blobs ("zits") even in vase mode (no retractions). Usual seam blobs: pressure at end of perimeter → coasting, wipe, retraction.
- Cause here: head stuttered because many tiny linear moves (each mesh facet) — board can't read/process commands fast enough → slows → Bowden pressure pushes extra plastic. (Same with OctoPrint streaming gyroid, or CNC routers.) Ender 3 printed same G-code fine.
- Fix: slicer resolution (Cura: Mesh fixes → Maximum resolution & Maximum deviation): merges segments shorter than resolution unless deviation exceeds limit. Ender profile 0.05 mm both (at 60 mm/s up to 1200 commands/s for 8-bit boards); Ultimaker 3 uses 0.5 mm, UM S5 0.7 mm.
- Histogram of move lengths (Buddy model, ~10k lines): 0.05 mm resolution peak ~0.16 mm (plus wipe 0.4 mm peak); at 0.5 mm resolution peak moved to 0.5 mm; smaller file; vase smooth, blobs gone. Don't go too high (dimensional change), esp. deviation. PrusaSlicer: G-code resolution.
