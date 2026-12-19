---
title: "Source notes: HELICOIL, Threaded Insert or Embedded Nut in 3D Prints?"
source: https://www.youtube.com/watch?v=2wRc1KbEAU8
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~16 min, published 2020-05-30; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, threads, heat-set-inserts, fasteners, strength]
used_in: [../../techniques/design-for-printing/threads-and-inserts/README.md]
---

# Source notes: HELICOIL, Threaded Insert or Embedded Nut in 3D Prints?

[← Sources](../README.md) · Used in: [Threads and heat-set inserts guide](../../techniques/design-for-printing/threads-and-inserts/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=2wRc1KbEAU8

## Notes

- M3, PETG (this time, not PLA), flat parts, 4 perimeters, 100% infill. Methods: direct screw into undersized hole, Ruthex heat-set insert, Helicoil (Böllhoff kit: drill, tap, install coil), nut slid into side pocket, nut seated from bottom.
- Torque-out (washer, bike torque wrench): direct 1 N·m (plastic threads shear); insert 3 N·m (insert spun in plastic); Helicoil 1 N·m (plastic threads sheared); side nut ~2 N·m; bottom nut ~2 N·m (nut digs into PETG, spins). Note: 1 N·m on M3 ≈ >1500 N preload, usually plenty.
- Pull-out (3 each): direct 118 kg; insert 119 kg; Helicoil 120 kg; side-pocket nut 86 kg (sheared cleanly through); bottom-seated nut 166 kg (strongest, big crater).
- PETG weaker than PLA here (more ductile).
- Hand calc: shear-out load ≈ shear area × (UTS/√3) [von Mises], PETG UTS ≈ 50 MPa; predicted ranking right, values a bit high (Tresca UTS/2 matched better). Direct screw ≈ Helicoil because shear area similar (bigger dia but shorter). Nut compression = nut face area × strength; bottom nut beat prediction (load spreads).
- Verdict: Helicoils add nothing over direct screwing in plastic; nuts fine if design allows (fiddly fit); heat-set inserts best for repeated assembly.
