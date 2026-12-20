---
title: "Source notes: Stop exporting your 3D prints as STL files"
source: https://www.instagram.com/reel/DhINzTEA9kt/
creator: "@sovynx3d (Instagram)"
format: Instagram reel, ~36 s, animated explainer with on-screen captions; read from the post caption and video frames
captured: 2026-12-19
topic: [3d-printing, cad, file-formats, bambu-studio, arc-fitting]
used_in: [../../techniques/slicer-settings/step-vs-stl-and-arc-fitting/README.md]
---

# Source notes: Stop exporting your 3D prints as STL files

[← Sources](../README.md) · Used in: [STEP vs STL and arc fitting guide](../../techniques/slicer-settings/step-vs-stl-and-arc-fitting/README.md)

Paraphrased notes from the reel by **@sovynx3d**. Not a verbatim transcript.

Original: https://www.instagram.com/reel/DhINzTEA9kt/

## Claims in the reel

- An STL stores a model as flat triangles. An animated pillow-block bearing housing is labelled with about 45,700 triangles.
- A 20 mm bearing hole becomes many short straight segments, so the nozzle "stutters" at every corner and the wall gets flat spots.
- Export the same part as STEP and open it directly in Bambu Studio. STEP keeps exact curves, so the slicer produces true G2/G3 arc moves, giving smooth walls and a snug bearing fit.

## Comments worth noting

- One commenter points out that the slicer converts a STEP into triangles itself, using the same kind of tolerance settings a CAD program uses for STL export; the main benefit they see is smaller files.
- Others ask whether 3MF is just as good.

## Fact check

- **Partly right.** Bambu Studio does convert STEP to a triangle mesh on import, at a tolerance below half its default arc-fitting tolerance, and the import precision can be adjusted. Bambu's own wiki recommends STEP import because the finer mesh lets more arcs be fitted.
- **Arc moves aren't automatic.** G2/G3 output depends on the "Arc fitting" option (off in Bambu Studio's base profile; some printer profiles and firmware handle it differently), not on the file format. A fine enough STL fits arcs just as well.
- **Fit:** a coarse mesh makes holes slightly undersize across the flats. At typical export tolerances this is tens of microns, smaller than the usual shrinkage and first-layer effects.
- 3MF from a CAD program is also a mesh, so it behaves like an STL at the same tolerance.
