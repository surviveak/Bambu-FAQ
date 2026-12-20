---
title: "Source notes: Stop Using Fuzzy Skin - I made something better!"
source: https://www.youtube.com/watch?v=rTBkjR7JvzI
creator: "CNC Kitchen, YouTube"
format: YouTube video, published 2026-04-04; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, textures, displacement, tools]
used_in: [../../techniques/print-quality/surface-textures-and-non-planar/README.md]
---

# Source notes: Stop Using Fuzzy Skin - I made something better!

[← Sources](../README.md) · Used in: [Surface textures and non-planar guide](../../techniques/print-quality/surface-textures-and-non-planar/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor and event segments are skipped.

Original: https://www.youtube.com/watch?v=rTBkjR7JvzI

## Notes

- Textures: looks, hide seams, grip, even strength. Options so far: slicer fuzzy skin (random noise; not top surfaces), IdeaMaker texturing (rarely used now), Materialise tools (thousands $), Formlabs PreForm (can't export textured STLs; web engine needs account), Blender (steep learning curve).
- BumpMesh (bumpmesh.com): free, open source, no account, runs locally in browser, OK for commercial prints. Made by CNC Kitchen with AI-assisted ("agentic") coding in ~1 week, ~$20 Copilot.
- Workflow: load STL/OBJ/3MF; place flat on a face; choose grayscale texture (black = no displacement, white = full) built-in or uploaded (tileable); texture smoothing (blur); projection mode: triplanar (default; blends 3 axis projections by surface normal), cylindrical (knobs, bottles), planar (flat faces); transition smoothing at projection borders (creates slight overlaps); depth (±2 mm slider, can type more; negative inverts); symmetric displacement option (50% grey = no move); 3D displacement preview; scale/offset/rotation (U/V separately); masking: angle mask (exclude bottom face and shallow overhangs; 0 disables) and surface masking (exclude or include-only; click faces, brush, bucket fill; shift removes). Double-click sliders to reset.
- Export: subdivide to max edge length (resolution slider), then decimate (default 750k triangles) to keep slicer-friendly. Keep tab in foreground (browsers throttle). Seconds to minutes.
- Examples: crystal texture sphere hides the seam; custom logo texture; vase cylinder with circumferential stripes nearly 10× stiffer; rotating 90° reduces warping; microphone handle grip via include-only mask — design sharp edges around the texture region so bucket fill selects it quickly (~30 s).
- Limits: one texture per pass (re-import for multiple); projection seams on complex shapes/deep pockets; possible overlapping geometry → run slicer mesh repair; FDM resolution: use ≥~0.3 mm amplitude for visibility with 0.4 nozzle; top surfaces capture detail worse (mask with angle tool); resin handles fine detail better.
