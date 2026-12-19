---
title: "Source notes: WHY you NEED TO DRY your FILAMENTS!"
source: https://www.youtube.com/watch?v=FAXUjZZER5E
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, published 2018-08-11; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials, drying, storage]
used_in: [../../techniques/materials/drying-and-storing-filament/README.md]
---

# Source notes: WHY you NEED TO DRY your FILAMENTS!

[← Sources](../README.md) · Used in: [Drying and storing filament guide](../../techniques/materials/drying-and-storing-filament/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=FAXUjZZER5E

## Notes

- Signs: stringing, bubbles, oozing; on load: bubbly strand, keeps oozing after extruder stops, popping sounds; inconsistent outer walls.
- All polymers absorb water; worst nylon, flexibles, PC, PVA; also ABS/ASA, PETG/copolyesters; some PLAs.
- Mechanisms: foaming (steam bubbles → voids, inconsistent extrusion) and hydrolysis (water cuts polymer chains in the melt → brittle).
- Storage: all but PLA in IKEA boxes with lots of desiccant and foam-gasketed lid; nylon printed directly from dry box (bad within hours).
- Desiccant alone won't fully dry. Dry with oven, food dehydrator (his ran ~10 °C below dial), or filament dryer: heat lowers relative humidity. Temp below Tg with margin: PLA 45 °C, PETG 65 °C, ABS/nylon 80 °C. Check: leave a filament end sticking out; if it deforms, too hot. Mind spool material (PLA spool → max ~45 °C). 6–12 h; weight loss fast at first, still measurable after 12 h.
- Energy: dehydrator (set 65, real 55 °C) 1.2 kWh/12 h (~100 W); oven ~120 W at 65 °C; ~€0.30 per 12 h run.
- Test: Spoolworks EDGE (PETG-like copolyester), ~2-year-old roll: as stored, dried, dried then 3 days in open air, wet-conditioned (bag with wet paper towel). Same G-code.
  - Quality: wet horrible stringing; as-stored and 3-days-out a little stringy; dried excellent.
  - Flat hooks: about the same for all, all yielded.
  - Standing hook: wet ~40% weaker than others.
  - Impact (3 each): wet noticeably worse; others similar.
- PETG isn't known as moisture-critical; nylon/flexibles much worse.
