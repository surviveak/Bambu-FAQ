---
title: "STEP vs STL, and what arc fitting really does"
category: slicer-settings
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-19-sovynx3d-step-vs-stl.md
  - ../../../sources/instagram/2026-12-20-sovynx3d-editing-stl-vs-step.md
updated: 2026-12-20
---

# STEP vs STL, and what arc fitting really does

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: a 20 mm hole drawn with 8 to 91 segments; the flats move closer to the true circle](images/tessellation.gif)

A popular reel says: stop exporting STL, export STEP instead, and Bambu Studio will print true arcs with smooth walls and a better bearing fit. **The advice is good, but the reason is mostly wrong.** Here's what actually happens.

## Every slicer slices triangles

![Diagram: STL is tessellated in CAD, STEP is tessellated by the slicer; both become a mesh, then toolpaths, then optional arc fitting](images/pipeline.png)

- An **STL** is a triangle mesh. Your CAD program decides how fine it is when you export.
- A **STEP** keeps the exact curves. But Bambu Studio **converts it to a triangle mesh on import** too, using OpenCASCADE. You can adjust how fine that mesh is with **linear deflection** and **angle deflection** in the import dialog.
- Bambu tessellates STEP files at a tolerance smaller than half of its default arc-fitting tolerance. The default *resolution* (which is also the arc-fitting tolerance) is 0.012 mm, so STEP imports land around **0.006 mm or finer**.

So STEP doesn't skip the triangles. It moves the tessellation into the slicer and makes it fine by default. That's where the real benefit comes from.

## Arcs come from a setting, not the file format

Bambu Studio's **Arc fitting** option (Process › Quality, in the Precision group, next to Resolution) turns runs of short segments into G2/G3 arc moves:

- It's based on ArcWelderLib, and its fitting tolerance equals the **resolution** setting.
- It can only fit arcs if the mesh is fine enough. That's why Bambu's own wiki recommends importing STEP files: the finer mesh "retains more detail" and lets **more arcs be fitted**.
- It's **off in Bambu Studio's base profile**. Some printer profiles turn it on.
- Newer firmware on some printers, including H2C beta firmware, uses **curve planning** instead. When it detects that, Bambu Studio may switch arc fitting off. Forum users report curve planning can print sparse infill noticeably slower, and that turning arc fitting back on is allowed.
- The printer still breaks every arc back into short moves internally. OrcaSlicer's documentation is blunt about it: arc fitting mainly changes how the toolpath is **encoded** (smaller G-code files), and it isn't a quality feature in itself. Bambu shows smoother, quieter high-speed printing with it, because fewer segment corners mean fewer sudden direction changes.

**Bottom line:** a fine STL plus arc fitting gives the same arcs as a STEP. A coarse STL gives faceted walls whatever the slicer does.

## How fine is fine enough?

![Bar chart: segments in a 20 mm hole at chord tolerances from 0.1 to 0.001 mm](images/segments-vs-tolerance.png)

The **chord tolerance** is how far a flat may sit inside the true curve. For a 20 mm hole (calculated, not measured):

| Chord tolerance | Segments | Across the flats |
|---|---|---|
| 0.1 mm (coarse) | 23 | 19.81 mm |
| 0.05 mm | 32 | 19.90 mm |
| 0.01 mm (fine) | 71 | 19.98 mm |
| 0.006 mm (Bambu STEP import) | 91 | 19.99 mm |

![Diagram: the flats of a faceted hole sit inside the circle by the sagitta](images/faceted-hole.png)

- **Faceting does make holes tight**, because the flats sit inside the circle. A coarse 0.1 mm mesh takes about 0.19 mm off a 20 mm hole across the flats, enough to matter for a bearing.
- **A fine mesh makes it negligible.** Below about 0.01 mm the error is a few hundredths of a millimetre, smaller than shrinkage, the elephant's foot and wall-to-wall variation. For fits, the [accurate holes guide](../../design-for-printing/accurate-holes/README.md) matters far more than the file format.

## Editing: where STEP really wins

![Diagram: stretching an STL turns every hole oval; changing one value in a solid widens only that hole](images/mesh-vs-solid-edit.png)

For printing, a fine STL and a STEP behave much the same. **For editing, they're very different.**

- **An STL is a hollow skin of triangles.** Nothing in it says "this is a 7 mm hole". Widening one hole means moving dozens of triangles by hand. **Scaling** the part to make room stretches everything, so round holes become ovals and screw spacing changes.
- **A STEP is a real solid** with faces and edges. In any CAD program you can select the hole's face and push it out (direct editing), and the rest stays exact.
- **A parametric source file** (Fusion, Onshape, SolidWorks, FreeCAD, or a build123d script) goes one step further: it remembers the dimensions. Change one hole from 7 to 12 mm and the part rebuilds around it. A STEP doesn't carry that feature history, only the finished shape.

**When you only have an STL:**

1. Look for a STEP or source file first. Many designers on Printables and MakerWorld include one, or will share it if asked.
2. For a quick fix to holes and fits, use the slicer:
   - X-Y hole compensation (see [Accurate holes](../../design-for-printing/accurate-holes/README.md)).
   - A **negative part** (a cylinder subtracted from the model) to enlarge or add one hole.
3. For bigger changes, many CAD programs can convert a simple mesh into a solid, recognising flat faces and cylinders. Results vary with how clean the mesh is. Remodelling the feature on top of the mesh is often faster.
4. **Never scale non-uniformly** to make something fit around holes or threads. Scale only along an axis without holes, or edit the solid.

**For your own designs:** keep the parametric file, and export STEP or 3MF alongside the STL when you share or sell a model, so buyers can adjust fits.

## What to do

1. **Exporting STEP and dropping it into Bambu Studio is a fine habit.** You get a fine mesh by default, the assembly view keeps parts in place, and the files are often smaller than a high-resolution STL.
2. **If you export STL or 3MF, export it fine.** Use a chord (sag) tolerance around 0.01 mm and an angular tolerance of a few degrees. Most CAD programs offer these as custom export refinement settings. A CAD-exported 3MF is also a mesh, so the same settings apply.
3. **If a STEP import looks faceted**, lower the linear and angle deflection in the import dialog. Users report that some values interact oddly, so check the triangle count.
4. **Arc fitting:** turn it on if you want smaller G-code, or smoother motion on curved walls at high speed. If your printer now uses curve planning, compare print times before choosing.
5. **Don't rotate CAD parts in the slicer when exact faces matter.** Forum users report small precision changes after rotating in Bambu Studio. Orient them in CAD where you can.

## Related

- [Accurate holes](../../design-for-printing/accurate-holes/README.md)
- [Threads and inserts](../../design-for-printing/threads-and-inserts/README.md)
- [Flow rate and fast printing](../flow-rate-and-fast-printing/README.md)

## Sources

- [Source notes: @sovynx3d, "Stop exporting your 3D prints as STL files"](../../../sources/instagram/2026-12-19-sovynx3d-step-vs-stl.md)
- [Source notes: @sovynx3d, editing an STL vs a STEP](../../../sources/instagram/2026-12-20-sovynx3d-editing-stl-vs-step.md)
- Bambu Lab wiki, [STEP import](https://wiki.bambulab.com/en/software/bambu-studio/step), [Arc move](https://wiki.bambulab.com/en/software/bambu-studio/acr-move) and [High-speed print at quality](https://wiki.bambulab.com/en/software/bambu-studio/high-speed-print-at-quality).
- Bambu Studio [base process profile](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/process/fdm_process_common.json) (resolution 0.012 mm, arc fitting off).
- OrcaSlicer wiki, [Precision: arc fitting](https://orcaslicer.com/wiki/print_settings/quality/quality_settings_precision.html).
- [ArcWelderLib](https://GitHub.com/FormerLurker/ArcWelderLib)
- Bambu forum threads on [curve planning vs arc fitting](https://forum.bambulab.com/t/x2d-curve-planning-much-slower-compared-to-arc-fitting/252200), [STEP import parameters](https://forum.bambulab.com/t/bug-in-import-parameters-when-importing-a-step-file/261475) and [rotating in CAD](https://forum.bambulab.com/t/rotate-in-cad-program-not-in-bambu-studio/122427).

Diagrams, chart and animation are original to this repo. The segment counts use n = π / arccos(1 − t/r).
