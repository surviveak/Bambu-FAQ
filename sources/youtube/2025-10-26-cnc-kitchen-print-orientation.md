---
title: "Source notes: Stop Printing Flat, the 45° secret for stronger parts"
source: https://www.youtube.com/watch?v=7aJ4dDyyf20
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, 17:04, published 2025-10-26; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, print-orientation, strength, anisotropy, surface-quality]
used_in: [../../techniques/design-for-printing/print-orientation-strength/README.md]
---

# Source notes: Stop Printing Flat (CNC Kitchen)

[← Sources](../README.md) · Used in: [Print orientation for strength guide](../../techniques/design-for-printing/print-orientation-strength/README.md)

Paraphrased, timestamped notes. Not a verbatim transcript. The sponsor segment (3:04–5:20) is skipped.

Original: https://www.youtube.com/watch?v=7aJ4dDyyf20

## Timeline

| Time | Chapter | Notes |
|---|---|---|
| 0:00 | Introduction | Example: a vacuum hose adapter for a belt sander under constant strain. Should it print flat, upright, or in between? Slicer auto-orient optimizes for bed contact and support, not strength. |
| 1:22 | Simple bracket | Printed on its large face, it has layer boundaries right at the point of highest stress, which is where it breaks. |
| 1:49 | Layer adhesion problem | FDM prints are **anisotropic**: much weaker when the layers are pulled apart. Test: PLA, 0.2 mm layers, Prusa CORE One. **Flat samples 63 MPa, upright samples 31 MPa**, about half. Each new layer only partly melts into the one below, and the polymer chains line up in the print plane. |
| 5:22 | Simple bracket 2 | Layer adhesion is typically around 50% of in-plane strength. It can be higher in some materials, or much lower (e.g. ABS with lots of cooling). Printing the bracket on its side aligns the load with the lines, but it can warp at the ends, and a countersunk screw can split it along the layers. |
| 6:32 | Corner bracket | No orientation is ideal: one arm always points up and is weak. |
| 7:04 | Tilted prints | Samples at 30°, 45° and 60°: **30° = 44 MPa, 45° = 40 MPa, 60° = 36 MPa**. 45° is 27% stronger than upright. Strength follows an S-shaped curve (matching orthotropic theory): small tilts from upright barely help, so **aim for at least 45°**. |
| 8:46 | Printing tilted parts | Printing the corner bracket on its tip strengthens the weakest arm. Trick for minimal bed contact: rotate the part, then use the slicer's cut tool to slice off a small flat, and add a brim. **Warning:** his supported angled samples all failed. The part warps, tension builds until the loosely attached supports let go, the part springs up and the nozzle hits it. Fixes: custom supports rigidly attached at a few points, or a smaller support/object XY distance (harder to remove). |
| 10:27 | Surface quality | Printed at an angle, all faces are made of perimeters and look alike. Example: a Mount Fuji relief tilted 90° on its side prints smooth at 0.2 mm, with no stair-stepping on shallow slopes. Limit: slopes need to stay within about 45°. |
| 11:40 | Shrink lines | The notch on a Benchy hull at deck level is a shrink line: thin walls get pulled inward when a large solid layer starts and shrinks. Tilting spreads that layer over many layers, which almost removes the notch. |
| 12:52 | Hose adapter | Flat needs the most support and can split. Upright puts layer boundaries perpendicular to the load at the stress concentration. **Printed at 45°**: about 30% more layer strength, and the layers no longer line up with the stress points. It lasted through a full renovation. |
| 14:06 | Advice | Rethink the default orientation of downloaded models. Think about orientation from the first sketch: how the part is loaded, how to avoid supports, which faces need to be precise. When sharing a model, export the STL in the intended print orientation. |
| 14:44 | No magic bullet | Tilting can make things worse or just move the failure. A tilted corner bracket's overhangs curl. The first tilted adapter split at 45° because it was too tight. A tilted hook held no more than an upright one. Alternative: Multiboard parts print as two halves joined by a thin hinge and folded after printing. |
| 16:08 | Verdict | There's no single best orientation, only trade-offs between strength, quality, accuracy and supports. |

## Data

| Print angle | Tensile strength (PLA, 0.2 mm) |
|---|---|
| 0° (flat) | 63 MPa |
| 30° | 44 MPa |
| 45° | 40 MPa |
| 60° | 36 MPa |
| 90° (upright) | 31 MPa |
