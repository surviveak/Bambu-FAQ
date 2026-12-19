---
title: "Source notes: Calibration Cubes: More Harm Than Good?"
source: https://www.youtube.com/watch?v=H7OsnMLDIMw
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~16 min, published 2024-01-27; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, calibration, print-quality]
used_in: [../../techniques/print-quality/calibration-that-matters/README.md]
---

# Source notes: Calibration Cubes: More Harm Than Good?

[← Sources](../README.md) · Used in: [Calibration that matters guide](../../techniques/print-quality/calibration-that-matters/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=H7OsnMLDIMw

## Notes

- Story: new RatRig V-Core 3 electronics housing lid didn't fit base → forgot size/skew calibration.
- Cube problems: elephant foot / bulging corners corrupt outer measurement; outer dimension depends on over/under-extrusion; measurement error 0.1 mm = 0.5% on 20 mm (0.1% on 100 mm); says nothing about skew.
- Dimensions depend on motion accuracy, extrusion squish/width, and thermal shrinkage.
- Skew: X and Y not perpendicular (tolerances, assembly, uneven belt tension) → boxes and lids don't fit. Check by measuring diagonals of a square.
- CaliFlower (Vector3D, Adam; paid; spreadsheet computes corrections): 100 and 50 mm nominal; measure on flat faces with stops; chamfers top/bottom avoid elephant foot; each dimension as outer and inner → average cancels over/under extrusion; 10 dimensions × 3 measurements (~5 min). Tune filament first (temp, flow, retraction, PA). Use good calipers (Mitutoyo thumb wheel for consistent pressure), keep parallel.
- RatRig: X/Y off 0.3–0.4%, skew 0.4° (why lid didn't fit). Klipper skew correction via config + commands + start/end G-code; RRF/Marlin commands in spreadsheet. Bambu/Prusa firmware can't easily: OctoPrint plugins or G-code post-processing scripts, or square the machine mechanically.
- Controversial: don't change steps/mm unless you print only one material; use per-material shrink/scale: RatRig PLA 0.35%, PETG 0.4%, ABS/ASA ~0.7%. Cura and OrcaSlicer have a material shrinkage setting; else scale parts.
- Recheck after correcting; one cycle cuts error ~10×; <0.1 mm usually enough.
- Printer survey (VoxelPLA): all parts undersized (thermal contraction), 0–0.4% smaller depending on printer; X and Y errors not always equal (belt tension?) → per-axis scaling may be needed. Skew: RatRig after cal ~0; A1 Mini, P1S, MK3 (auto skew via bed points), A1, Artillery Hornet, Prusa XL, one X1, QIDI X-Max 3 insignificant; MK4 ~0.05°; other X1 ~0.1°; Snapmaker J1S >0.3°; pre-production transparent A1 Mini 0.55° (≈1.7 mm across bed); retail A1 Mini fine.
- <0.1° skew normal. Calibration cube still useful for visual quality checks (surfaces, PA corners, top surface extrusion, letters for cooling/overhangs).
