---
title: "Source notes: (HOW) I fixed the Ugly Layers on my 3D Printer"
source: https://www.youtube.com/watch?v=a3oQy6v3MrA
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, published 2021-10-09; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, calibration, print-quality]
used_in: [../../techniques/print-quality/calibration-that-matters/README.md]
---

# Source notes: (HOW) I fixed the Ugly Layers on my 3D Printer

[← Sources](../README.md) · Used in: [Calibration that matters guide](../../techniques/print-quality/calibration-that-matters/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=a3oQy6v3MrA

## Notes

- Cetus MK3 (from Tiertime): rough, inconsistent layers for 2 years; board swap (Mellow FLY E3, RRF) didn't fix it.
- Systematic causes: (1) inconsistent layer height — binding Z, z-wobble (regular pattern), bad bed heater PID (z-wobble-like), "magic layer heights" (multiples of full steps; no difference for him; TMC2209 fine; Z accuracy <0.01 mm by dial gauge). (2) Play — loose pulley grub screws (layer shifts), loose hotend/nozzle. (3) Inconsistent flow — filament diameter variation, accel/decel lag (check by printing very slowly; PA/LA), slipping/stripping extruder, Bowden drag.
- Cause found: extruder drive gear bore off-centre → gear wobbles → effective radius changes each rotation → periodic over/under extrusion. Spotted by running extruder fast via G-code and watching.
- Fix: removed glued gear (blowtorch + screwdrivers), fitted common 11 mm gear (stock 10 mm), designed new idler with pre-tension spring (PLA softened from motor heat; PETG works). Prints now near perfect. Files linked.
- Advice: check extruder gear concentricity if layers look strange.
