---
title: "Source notes: Conical Slicing: A different angle of 3D printing"
source: https://www.youtube.com/watch?v=1i-1TEdByZY
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~15 min, published 2022-11-12; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, non-planar, overhangs, slicer]
used_in: [../../techniques/print-quality/surface-textures-and-non-planar/README.md]
---

# Source notes: Conical Slicing: A different angle of 3D printing

[← Sources](../README.md) · Used in: [Surface textures and non-planar guide](../../techniques/print-quality/surface-textures-and-non-planar/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor and event segments are skipped.

Original: https://www.youtube.com/watch?v=1i-1TEdByZY

## Notes

- Current slicers are 2.5D: stack planar layers; no simultaneous 3-axis moves. Causes stair-stepping on slopes, supports for overhangs. Arachne the only recent evolution.
- Non-planar: tilt layers slightly so only the outermost perimeter is in mid-air, supported by its neighbour. Conical: tilt layers around a central axis (cone) — from the RotBot 4-axis project at ZHAW (Winterthur). Works on 3-axis printers too.
- Below ~10–15° from horizontal, plastic droops into air.
- Nozzle clearance: in non-planar printing parts of the print are above the current move → max slope angle limited by cooling duct / probe. Prusa Mini small parts ~20°. Fixes: long nozzle (airbrush or volcano) — move the endstop; cooling worse with long nozzle.
- Process: script 1 pre-deforms STL into reverse cone (move vertices up by distance from axis × tan(angle)); slice in any slicer (bed origin at center, part's cone axis at origin; SuperSlicer can export empty layers); script 2 back-transforms G-code Z. Open source from ZHAW; CNC Kitchen fork with fixes; sample G-code on Printables; written guide on website.
- Slicers repositioning parts (not keeping STL coordinates) is a pain point.
- Limits: outward overhangs only (or inward cone separately); both at same height = no solution; need automatic sectioning and variable angles (field interpolation) in future. Hardware: nozzle clearance, nozzle tip flat size (ironing vs squish), Z axis wears with constant motion, cooling.
