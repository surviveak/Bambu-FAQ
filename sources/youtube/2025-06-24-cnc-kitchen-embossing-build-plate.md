---
title: "Source notes: This Plate Embosses Your Logo Into Every 3D Print"
source: https://www.youtube.com/watch?v=hgOzJW-heT8
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~22 min, published 2025-06-24; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, build-plate, branding, uv-printing]
used_in: [../../techniques/print-quality/surface-textures-and-non-planar/README.md]
---

# Source notes: This Plate Embosses Your Logo Into Every 3D Print

[← Sources](../README.md) · Used in: [Surface textures and non-planar guide](../../techniques/print-quality/surface-textures-and-non-planar/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor and event segments are skipped.

Original: https://www.youtube.com/watch?v=hgOzJW-heT8

## Notes

- Commercial embossing plates exist (small maker sells in drops; they don't use UV printing for durability reasons, warned about ink temperature resistance).
- DIY: cheap PEI plates (<$10 each; black best contrast, gold better PLA adhesion), UV flatbed printer (CMYK + white + gloss; 2.5D relief up to 5 mm). Fume hood/ventilation because UV resin ink smells.
- Thin standard print: 3 min, ~no ink, colours need white base (inks transparent). PLA printed on it peeled off without damaging the design. Thin prints = visual only (timelapse), faint impression.
- PETG: 255 °C nozzle vs ~224 PLA, bed 70 vs 55 °C; bonds too strongly to PEI and randomly tore off parts of UV print → avoid PETG. Ink held on PEI up to ~90 °C, above that lost adhesion & brittle.
- Thicker: min "flat raised" 0.3 mm > 0.2 layer height, interfered with first layer (and a bed mesh probe point landed on the logo → uneven first layer). Thinner intermediate heights via grayscale height map on logo only; software inconsistency; workaround: include a gradient patch (dummy print on paper next to plate) for reproducible intermediate thickness — likely software bug.
- Durability: 20+ PLA discs removed hot and cold — minor corner lifting only; then 20 more on thicker logos — no chipping, nice embossing.
- MIRROR the artwork for embossing (like a stamp); timelapse-only graphics should NOT be mirrored.
- Anamorphic plate: photo from printer camera with square reference card, warp design via corner perspective transform so it looks straight in the timelapse.
- Smooth PEI worked; textured PEI needed thinner print (ink doesn't flow into valleys). PLA adhesion on ink areas ok but not perfect → leave bare plate area for reliable first layer.
- Cost: 1.5 h per plate, <2 ml ink, <$1 material. Software cloud-only, bugs (2025 Kickstarter).
