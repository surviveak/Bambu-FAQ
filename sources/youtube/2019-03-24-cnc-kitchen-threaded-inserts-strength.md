---
title: "Source notes: Threaded Inserts in 3D Prints - How strong are they?"
source: https://www.youtube.com/watch?v=iR6OBlSzp7I
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~12 min, published 2019-03-24; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, threads, heat-set-inserts, fasteners, strength]
used_in: [../../techniques/design-for-printing/threads-and-inserts/README.md]
---

# Source notes: Threaded Inserts in 3D Prints - How strong are they?

[← Sources](../README.md) · Used in: [Threads and heat-set inserts guide](../../techniques/design-for-printing/threads-and-inserts/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=iR6OBlSzp7I

## Notes

- M5, 8 mm thread length, Prusa MK2.5, Prusament PLA, 0.15 mm layers, 4 perimeters; vertical + horizontal print orientation, 3 samples each (~50 tests).
- Methods: screw directly into undersized hole (4.5 mm minor dia), tap the hole (4.5 mm), modeled/printed threads (Fusion 360, no offset; even M3 worked), heat-set brass insert (200 °C iron; hole = groove dia, slightly small, some excess).
- Pull-out: direct, tapped, modeled all just under ~2000 N (~200 kg); failure = whole threaded plug shearing out of surrounding plastic, not the threads. Modeled-horizontal weaker. Inserts best, up to ~3000 N (bigger shear diameter); horizontal-printed strongest.
- Torque-out (oiled, washer): plastic threads 3–4 N·m (M5 bolt typical tightening ~6 N·m); modeled-horizontal worst (0.4 nozzle not precise enough). Inserts ~10 N·m (~3×), and the brass insert itself failed before torquing out.
- Inserts also don't wear with repeated assembly.
- Don't screw directly into plastic: hoop stress can split the part (use plastic-specific screws).
- Modeled threads: big STL, same print time.
- Tip: locally add perimeters around inserts with a modifier mesh (cylinders). Slic3r at the time left seams; Cura worked cleanly.
