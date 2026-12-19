---
title: "Source notes: SIMULATION in FUSION 360: Improve the strength of your 3D prints!"
source: https://www.youtube.com/watch?v=LBZAH5RMR2c
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~22 min, published 2018-09-16; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, simulation, fea, topology-optimization]
used_in: [../../techniques/design-for-printing/simulation-and-topology-optimization/README.md]
---

# Source notes: SIMULATION in FUSION 360: Improve the strength of your 3D prints!

[← Sources](../README.md) · Used in: [Simulation and topology optimization guide](../../techniques/design-for-printing/simulation-and-topology-optimization/README.md)

Paraphrased notes on the method and results. Not a verbatim transcript.

Original: https://www.youtube.com/watch?v=LBZAH5RMR2c

## Notes

- Case: Joel (3D Printing Nerd) filament-rack wall brackets; his tests showed two failure modes: high stress (break) and buckling. Most failed 200–400 N.
- Caveat: FDM parts are anisotropic and mostly hollow; Fusion assumes solid isotropic material → results indicate hot spots, not exact numbers. Used polystyrene material as PLA stand-in (similar Young's modulus).
- Static study: 300 N at strap location; fixed supports at screw holes. Mesh: at least 2 elements through thickness, at least 3 elements per 90° of a fillet; finer = more accurate but slower; proper work uses a mesh convergence study. Local or cloud solve.
- Don't trust safety factor (isotropic material data); look at von Mises stress. PLA in print direction ~50–70 MPa; probe showed ~50 MPa at radius near load → near failure.
- Stress at bolt was a boundary-condition artifact; added frictionless support on back to mimic wall → artifact gone; hot spot at radius by the load remains.
- Buckling study (cloud only in Fusion): load multipliers; negative = load in opposite direction (ignore); side mode constrained by wood in use; realistic mode factor ~1.9 → ~600 N.
- Joel's revised bracket: lower stress, later buckling (matches his tests).
- Optimization: deleted faces, press-pull lower member +5 mm (thickness doubled), moved holes (4.5 mm), added middle support strut, large fillets everywhere. Re-sim: first relevant buckling mode factor ~10 (side mode); max stress ~16 MPa (~4× lower than original).
- Print: his printer with a Titan Aero extruder (model name unclear in the transcript), 0.6 mm nozzle, yellow PLA, 0.3 mm layers, 4 top/bottom, 20% infill. Weights: Joel initial 59 g, Stefan optimized 67 g, Joel revised 71 g.
- Test (ratchet strap, scale): initial 45 kg (buckled lower member, as predicted); Joel revised 69 kg (side buckling, shattered); optimized 74 kg (failed at a spot hidden by his frictionless-support assumption).
- Lesson: bad assumptions/boundary conditions → worthless results; check effect of simplifications; always validate with tests. Re-sim without wall support shows the hot spot; moved middle hole up + bigger radius (untested).
