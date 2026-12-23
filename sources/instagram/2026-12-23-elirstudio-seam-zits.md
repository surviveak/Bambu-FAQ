---
title: "Source notes: zits at the seam"
source: https://www.instagram.com/reel/DhTDag0oYQu/
creator: "@elir.studio (Instagram)"
format: Instagram reel, labelled AI content; read from the post caption
captured: 2026-12-23
topic: [3d-printing, print-quality, seam]
used_in: [../../techniques/print-quality/scarf-seams-and-ironing/README.md]
---

# Source notes: zits at the seam

[← Sources](../README.md) · Used in: [Scarf seams and ironing](../../techniques/print-quality/scarf-seams-and-ironing/README.md)

Paraphrased notes. Not a verbatim transcript.

## Notes

- Zits are small bumps at the seam. When the nozzle brakes for the end of a loop, pressure in the melt keeps it flowing, so plastic lands late and piles up.
- Fix order:
  1. Calibrate pressure (linear) advance for every filament.
  2. Place the seam: rear, aligned, or painted into a corner. Random scatters zits (150 layers, 150 zits).
  3. Wipe inward at the end of the outer wall and leave a seam gap of about 10% of the nozzle.
  4. Halve the outer-wall speed.
- Random bumps with popping, steam or fuzzy walls usually mean wet filament; dry it first.

## Fact check

- Bambu's wiki agrees: random seams cause zits, and the seam gap stops extrusion early to absorb excess. Seam position options are Nearest, Aligned, Back and Random.
- Wipe on loops is an OrcaSlicer option.
- Ideal seam gap varies; some Bambu users get their best results at 0% after pressure advance calibration.
