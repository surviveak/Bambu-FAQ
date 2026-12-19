---
title: "Source notes: How fast can your hotend print?"
source: https://www.youtube.com/watch?v=0xRtypDjNvI
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, published 2020-03-07; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, flow, speed, pressure-advance]
used_in: [../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md]
---

# Source notes: How fast can your hotend print?

[← Sources](../README.md) · Used in: [Flow rate and fast printing guide](../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=0xRtypDjNvI

## Notes

- Volumetric flow (mm³/s) = line width × layer height × speed; PrusaSlicer can show it. 0.4 nozzle usually single digits; bigger nozzles/layers raise it. Volcano = longer melt zone.
- Test: precise scale + consistent filament (RedLine purple PLA), 215 °C; G-code primes 20 mm, pause to remove string, then extrudes 0.5 m of filament at a set flow into the air onto the bed (coiling piles); weigh each pile.
- Prusa MK3S, E3D V6, Bondtech dual gears. 3 mm³/s steps from 3 (≈0.4 nozzle, 0.12 mm, 50 mm/s). Skipping started at 15 mm³/s (≈0.4 nozzle, 0.3 mm, 100 mm/s).
- Weight drops with flow even before skipping: filament deforms in gears/slips with back pressure: ~3% under-extrusion at 9 mm³/s; big drop once skipping. → flow-dependent extrusion multiplier would help; flow calibrated on fast infill may over-extrude slow perimeters by a few %. Single-gear extruders slip more.
- Limit for V6 + Bondtech at 215 °C ≈10–15 mm³/s.
- Temperature at fixed 15 mm³/s, 185–275 °C (15 K steps): hotter = less slip; 185–215 skipped; at 275 °C essentially no slip at 15 mm³/s (as good as 215 °C at 3 mm³/s). Advice: try +10 °C before upgrading hotend.
- E3D hardened steel nozzle: only below ~200 °C a noticeable difference vs brass → no temp increase needed with quality steel nozzle unless printing cold. (Contrast: 2021 PC Blend layer adhesion finding.)
- G-code and graphs on his website.
