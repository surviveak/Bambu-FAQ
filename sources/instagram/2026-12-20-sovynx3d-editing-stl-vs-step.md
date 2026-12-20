---
title: "Source notes: why an STL tears apart when you edit it"
source: https://www.instagram.com/reel/DhLF65Tgy2o/
creator: "@sovynx3d (Instagram)"
format: Instagram reel; read from the post caption
captured: 2026-12-20
topic: [3d-printing, cad, file-formats, editing]
used_in: [../../techniques/slicer-settings/step-vs-stl-and-arc-fitting/README.md]
---

# Source notes: why an STL tears apart when you edit it

[← Sources](../README.md) · Used in: [STEP vs STL and arc fitting guide](../../techniques/slicer-settings/step-vs-stl-and-arc-fitting/README.md)

Paraphrased notes. Not a verbatim transcript.

Original: https://www.instagram.com/reel/DhLF65Tgy2o/

## Notes

- Situation: you download an STL, try to widen one hole, and the mesh tears apart.
- An STL is only a hollow skin of flat triangles; it can't tell a hole from a wall. Stretching the part to resize it warps every screw hole into an oval.
- A STEP is a real solid that knows its faces and edges, so you can push one wall and the geometry stays clean.
- A parametric model goes further and remembers its dimensions: change one hole from 7 mm to 12 mm and the whole bracket rebuilds.

## Fact check

- Accurate. One nuance: a STEP holds the solid's faces and edges but not the parametric feature history; changing a STEP is direct editing unless you have the original CAD file.
