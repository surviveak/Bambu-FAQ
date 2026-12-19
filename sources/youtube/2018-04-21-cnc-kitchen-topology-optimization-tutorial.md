---
title: "Source notes: TUTORIAL: Topology Optimization in Fusion 360 – 3D printing filament spool holder"
source: https://www.youtube.com/watch?v=hAGFkWkqocI
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~24 min, published 2018-04-21; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, simulation, fea, topology-optimization]
used_in: [../../techniques/design-for-printing/simulation-and-topology-optimization/README.md]
---

# Source notes: TUTORIAL: Topology Optimization in Fusion 360 – 3D printing filament spool holder

[← Sources](../README.md) · Used in: [Simulation and topology optimization guide](../../techniques/design-for-printing/simulation-and-topology-optimization/README.md)

Paraphrased notes on the method and results. Not a verbatim transcript.

Original: https://www.youtube.com/watch?v=hAGFkWkqocI

## Notes

- Topology optimization: numerical method for the optimal material distribution in a design space for given loads/constraints. In ~99% of cases the result must be redrawn by hand, especially around boundary conditions. Easy to start, years to master. Fusion module is rudimentary; advanced tools: Altair OptiStruct, Tosca, Autodesk generative design.
- Example: wall-mounted filament spool holder. Design space 200 × 160 mm, 20 mm thick, sketched half + mirror; wall-bolt holes 8 mm; 25 mm hole for a 1-inch wooden bar at 140 mm from wall; slot to insert bar; combine bodies.
- Study "shape optimization" in Simulation. Constraints: fixed at upper hole; lower hole fixed except Y (statically determinate). Load 100 N (~10 kg) on bar surface.
- Preserve regions around constraints and load (realistic amount of material to keep).
- Mesh: default rough; set absolute size 3 mm. More elements = longer.
- Objective: maximize stiffness, mass target 30% of design-space volume; try other targets. Cloud solve, ~10–30 min (coarse mesh ~5 min).
- Result: density plot (blue = not needed, red = needed); slider threshold. Output is only a surface mesh; could export as STL but don't print it directly.
- Promote to model workspace; use as background; redraw with sketch circles/lines + splines, extrude 20 mm, add bolt holes, 2 mm lip to stop bar sliding out, fillets.
- Re-simulating the final part in Fusion is of limited use for FDM because it assumes a fully dense part (prints are shells + sparse infill).
- Slic3r PE: 3 perimeters, reduced infill.
