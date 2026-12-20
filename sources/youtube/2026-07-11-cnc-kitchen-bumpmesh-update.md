---
title: "Source notes: Half a Million Views Later… BumpMesh Is Way Better"
source: https://www.youtube.com/watch?v=Y_vkCFwDIBY
creator: "CNC Kitchen, YouTube"
format: YouTube video, ~9 min, published 2026-07-11; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, textures, displacement, tools]
used_in: [../../techniques/print-quality/surface-textures-and-non-planar/README.md]
---

# Source notes: Half a Million Views Later… BumpMesh Is Way Better

[← Sources](../README.md) · Used in: [Surface textures and non-planar guide](../../techniques/print-quality/surface-textures-and-non-planar/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor and event segments are skipped.

Original: https://www.youtube.com/watch?v=Y_vkCFwDIBY

## Notes

- Local in-browser processing, nothing uploaded; open source AGPL, can run locally. Community contributions.
- New: update notes window; save project (incl. model) or settings only; more languages; undo/redo; reset all; double-click slider reset; mouse-wheel fine tuning in value fields; perspective/orthographic toggle; mesh check on import with warning (common with Tinkercad meshes; repair in slicer or online tool); better orientation tools; STEP import coming (custom open-source STEP mesher tuned for post-processing).
- Smooth blend between textured and untextured area (community contribution). Cylindrical mapping: scale snaps to seamless value, place the projection cylinder.
- Remeshing (beta, on by default): near-equal, near-equilateral triangles → fewer artifacts from sliver/needle triangles.
- Option to prevent downward displacement (move only in XY) to avoid tiny islands on overhangs like 45°.
- Texture baking: apply current texture then add another (multiple textures without export/reload).
- Export: resolution slider reversed (right = more detail), recommendation for resolution and triangle count; 3MF export (compressed, smaller); ~5× faster export, memory optimizations allow bigger models.
- Planned: multiple textures in one go, multi-colour textures.
