---
title: "Source notes: High Speed Printing: Hot End, Temperatures, Silicone Sock and Materials"
source: https://www.youtube.com/watch?v=hSWjlf5aNIU
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~15 min, published 2021-05-15; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, flow, speed, pressure-advance]
used_in: [../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md]
---

# Source notes: High Speed Printing: Hot End, Temperatures, Silicone Sock and Materials

[← Sources](../README.md) · Used in: [Flow rate and fast printing guide](../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=hSWjlf5aNIU

## Notes

- Goal: sub-10-min Benchy on Voron 0 (Albert/247printing did <9 min). Side: CF-PA parts creeping; annealed at 160 °C for 2 h, no deformation after hours of hot printing (creep test underway).
- Benchy per SpeedBoatRace rules in ABS ≈9 g → 14 mm³/s average for 10 min; peaks need ≥2× (accel/decel/travel). V6 ≈10–15 mm³/s (with higher temp).
- Slice Engineering Mosquito (standard) vs Magnum (longer melt zone) on Voron 0, Extrudr DuraPro ABS:
  - Standard: first big drop ~15 mm³/s at 210 °C, ~20 at 240 °C.
  - Magnum: ~30% more (melt zone +30–40%). At 280 °C: standard dips at 25 mm³/s; Magnum still only 10–15% under at 35 mm³/s. Magnum extrusion amount declines gradually rather than staying flat.
  - Normal-speed quality same; Magnum slightly more stringing (same retraction).
- Moving printer to 15 °C basement → thermal runaway during fast prints: melting energy at speed up to ~20 W vs <5 W normally, of a 40 W heater, plus convection & fan losses; PID tuned only for heating, not melting load.
- Fix: silicone sock (cast from Thingiverse mold with 2-part high-temp silicone). No more runaway. Extrusion test 240 °C: without sock flow gradually drops; with sock level up to 20 mm³/s, then dips (more uniform block temperature).
- Materials at 280 °C (Magnum): eSun ABS+, Extrudr ABS, RedLine PLA, DasFilament PETG, Tiamet3D NanoDiamond PLA. Most ~10% under at 35 mm³/s; ABS+ slightly better than ABS; PETG & PLA similar; NanoDiamond PLA nearly perfect up to 30 mm³/s. Die swell indicates high viscosity/stress. Cooling/solidification also matters.
- Printhead collet slipped under high back pressure; extruder tension tests postponed.
- Summary: high-flow hotend + higher temps needed for real speed; sock improves temp stability and flow; material choice matters.
