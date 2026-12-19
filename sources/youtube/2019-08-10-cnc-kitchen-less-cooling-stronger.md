---
title: "Source notes: MUCH STRONGER 3D prints due to LESS COOLING! Testing PLA & PETG"
source: https://www.youtube.com/watch?v=Bl2ESvtBiLo
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~16 min, published 2019-08-10; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, layer-adhesion, strength]
used_in: [../../techniques/print-quality/layer-adhesion/README.md]
---

# Source notes: MUCH STRONGER 3D prints due to LESS COOLING! Testing PLA & PETG

[← Sources](../README.md) · Used in: [Layer adhesion guide](../../techniques/print-quality/layer-adhesion/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=Bl2ESvtBiLo

## Notes

- Upright coupons w/ half-sphere ends (spherical bearing reduces bending scatter). 3 samples × fan 0/20/40/60/100%. Prusa MK2.5, 0.15 mm layers, 2 perimeters, 100% infill, room 26–27 C.
- PLA (SpoolWorks): flat ref 59 MPa. Upright: 100% fan 30, 60% 31, 40% 33, 20% 38 (64%), 0% 48 (>80%). Less cooling → >50% more layer adhesion.
- PETG (PrintaMent/Aprintapro): flat 49. 100% fan 21 (42%), 20–60% ~26, 0% ~41 (<20% below ref). DasFilament PETG results random (unexplained) → prints unpredictable; QC needed for safety parts.
- Quality: 0% fan Benchys look melted even with 20 s min layer time. 20% fan: PETG near perfect; PLA deformed on the side away from the fan (Prusa shroud uneven). 100% looks perfect but scan shows overhang deformation.
- Note: printers whose heatsink fan also blows on the print (CR-10/Ender style shrouds) still cool at 0% part fan.
- Advice: find the lowest fan setting with acceptable quality; use slower prints / minimum layer time. PETG tolerates low fan better than PLA. Method: temp tower varying fan.
