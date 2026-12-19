---
title: "Source notes: 3D Printed Gear Repair with Fusion 360"
source: https://www.youtube.com/watch?v=rHim8AVU9qw
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~19 min, published 2017-04-07; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, cad, threads, gears]
used_in: [../../techniques/design-for-printing/printed-threads-and-gears/README.md]
---

# Source notes: 3D Printed Gear Repair with Fusion 360

[← Sources](../README.md) · Used in: [Printed threads and gears guide](../../techniques/design-for-printing/printed-threads-and-gears/README.md)

Paraphrased notes on the method and results. Not a verbatim transcript.

Original: https://www.youtube.com/watch?v=rHim8AVU9qw

## Notes

- Salad spinner gearbox: one small gear lost about half its teeth; bearing stud broken (CA-glued). Warning: wear goggles, coil spring inside.
- Unknown original plastic: acetone no effect (not ABS); soldering-iron test softened ~150 °C; maybe PA, unproven.
- Fusion: revolve an L-shaped profile (flange 5 mm, small dia 9.7 mm), revolve-cut bore (3 mm and 5.4 mm, 7.3 mm deep). Teeth sketched roughly (not proper involute, "fine for this"): symmetric constraints, root dia 13.4 mm etc.; extrude-join one tooth, circular pattern ×12 (feature pattern). Second tooth ring similarly. 5.3 mm groove 0.6 mm deep. 0.5 mm chamfers on teeth.
- Section analysis to find overhangs in the print orientation; added 1.2 mm chamfer on a non-functional overhang to avoid supports. Export STL (medium refinement fine for FDM).
- Screw cover plugs: single revolved sketch, tapered sides for press fit, solid (no need for constant wall thickness as in injection molding), 30° chamfer lead-in.
- Material reasoning: nylon ideal (didn't have). PETG had layer-adhesion problems with his brand — torque goes through shear between layers → bad. ABS medium strength, good ductility, poorer quality. PLA best quality and highest strength incl. between layers, but brittle; moisture unknown.
- Print: 50% infill, 4 perimeters, 0.15 mm layers. Advice: 100% infill rarely needed; max stress at the outside → add perimeters; don't go above ~50% infill without reason; 100% hurts tolerances for little strength.
- Printed in ABS (mixed results) and PLA; used PLA. First fits rarely work — iterate fast. Fit and worked.
