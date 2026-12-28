---
title: "Source notes: calibrated with a document scanner"
source: https://www.instagram.com/reel/DhX6pGztL6b/
creator: "@rawmechatronics (Instagram); scripts: Raw Mechatronics, TrueToSize (MIT)"
format: Instagram reel, read from the caption and opening frames; project page and GitHub repo read in full
captured: 2026-12-28
topic: [3d-printing, calibration, klipper, scanner]
used_in: [../../techniques/print-quality/scanner-calibration/README.md]
---

# Source notes: calibrated with a document scanner

[← Sources](../README.md) · Used in: [Calibrating with a flatbed scanner](../../techniques/print-quality/scanner-calibration/README.md)

Paraphrased notes. Not a verbatim transcript.

## Reel

- Two Benchys from the same printer and filament, half a day apart, look very different.
- A document scanner showed the extruder slipping once per turn, then gave the numbers to fix it.
- The bridges were fixed by hand.
- Free scripts and a 3D view of the scan are on the creator's site.

## Project and scripts

- Project page: https://rawmechatronics.com/projects/truetosize/ ; code: https://github.com/RawMechatronicsOrg/TrueToSize (Python, MIT).
- Work in progress, tested on one Ender 3 with a Clockwork 2, Klipper, 0.5 mm nozzle and PETG.
- Results: feed ±8% → ±1% after cleaning and greasing; max flow limit 5.4 → 14 mm³/s; PA 0.05 → 0.023; flow 1.0 → 0.96; 0.09 mm beam sag; Y ringing at 33 Hz.
- Unproven: X resonance, input shaping, retraction (no clear best length), elephant foot (~0.26 mm per side, measured before the beam fix).

## Fact check

- 1200 dpi = 25.4 mm / 1200 ≈ 21 µm per pixel. ✓
- The G-code is Klipper-specific, so it's unsuitable for Bambu printers as-is.
- Scanner-based calibration has prior academic work (University of Twente, XY nozzle offsets).
- Scripts were read, not run, for this guide.
