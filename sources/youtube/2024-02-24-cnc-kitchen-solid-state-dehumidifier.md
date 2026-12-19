---
title: "Source notes: Solid-State Dehumidifier: The Ultimate Filament Dry Box"
source: https://www.youtube.com/watch?v=n7EWexck8NE
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~17 min, published 2024-02-24; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials, drying, storage]
used_in: [../../techniques/materials/drying-and-storing-filament/README.md]
---

# Source notes: Solid-State Dehumidifier: The Ultimate Filament Dry Box

[← Sources](../README.md) · Used in: [Drying and storing filament guide](../../techniques/materials/drying-and-storing-filament/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=n7EWexck8NE

## Notes

- Electrolytic membrane (made in Japan, distributor Rohsal): splits moisture inside by electrolysis; protons cross membrane and form water vapor outside. No draining, no consumables. Intended for electronics enclosures; removal from mg/day up to 5–30 g/day; mW to a few W.
- Installed biggest unit in Bambu X1C AMS lid (PETG housing, TPU gasket, barrel plug, regulated supply 3.0–3.1 V at terminals).
- AMS previously with 3 refillable silica containers (~200 g), hygrometers reading 15–25%.
- Empty test (~27 h): used silica → ~25% RH; new silica → 9%; membrane → 8% (overtook silica at low RH).
- Earlier small unit + spool in single-spool box took a month 50% → 10%: air and spool equilibrate; drying air also slowly dries filament (much slower/less than heat).
- Moisture amounts: half spool Prusament PLA, a year at 50% RH office → lost 3.7 g in dryer (~2 g from spool itself, mostly cardboard core) ≈100× the water in the box air; half spool kept 3 months in dry box lost only 0.6 g. Lesson: put filament into dry boxes already dried.
- Full test (PLA, PETG, cardboard-spool PLA from open air, 6 days/140 h, studio 40%): used silica 31% (barely changed), fresh silica ~19%, membrane 13% (fastest). RH rises when warmer.
- Membrane box ~0.5 °C warmer; power humidity-dependent, ~4 W average. 24/7 ≈35 kWh/yr (~€10). Drying two PLA spools used >1 kWh in 12 h.
- Cost: big unit €169 (no PSU), small ~$36. Downsides: fragile, degrade faster near certain materials, let humidity in when unpowered, oxygen accumulation (fire-risk assessment), needs some convection (choked when a spool sat right next to it).
- Verdict: great for storage, not initial drying; he'll put one in a big IKEA Samla box.
