---
title: "Surface textures and non-planar tricks"
category: print-quality
printers: [H2C, H3C, any]
slicers: [OrcaSlicer, Bambu Studio, PrusaSlicer, any]
sources:
  - ../../../sources/youtube/2026-02-07-cnc-kitchen-z-anti-aliasing.md
  - ../../../sources/youtube/2026-04-04-cnc-kitchen-bumpmesh-textures.md
  - ../../../sources/youtube/2026-07-11-cnc-kitchen-bumpmesh-update.md
  - ../../../sources/youtube/2025-06-24-cnc-kitchen-embossing-build-plate.md
  - ../../../sources/youtube/2022-11-12-cnc-kitchen-conical-slicing.md
updated: 2026-12-19
---

# Surface textures and non-planar tricks

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Normal slicers are really "2.5D". They cut the part into flat layers and stack them, so the nozzle almost never moves in X, Y and Z at the same time. That's simple and reliable, but it causes two familiar problems: **stair-stepping** on shallow slopes, and **supports** under overhangs. This guide covers four tricks from CNC Kitchen's tests that get around the flat-layer limits, plus texturing a model before it ever reaches the slicer.

| Trick | What it fixes | Needs |
|---|---|---|
| [Z anti-aliasing (ZAA)](#z-anti-aliasing-smoother-top-surfaces) | Stair steps on shallow top surfaces | A slicer with ZAA / "Z contouring" |
| [Displacement textures](#displacement-textures-better-than-fuzzy-skin) | Bland surfaces, visible seams, slippery grips | A texturing tool (e.g. BumpMesh), then any slicer |
| [Embossed build plates](#embossed-build-plates) | Branding the underside of every print | A spare PEI sheet and a UV flatbed printer |
| [Conical slicing](#conical-slicing-overhangs-without-supports) | Outward overhangs that need supports | Python scripts and enough nozzle clearance |

## Z anti-aliasing: smoother top surfaces

![Animation: planar layers leave steps on a dome while Z anti-aliasing follows the curve](images/zaa-layers.gif)

ZAA (also called **micro non-planar printing** or **Z contouring**) borrows the idea of anti-aliasing from computer graphics. The walls and infill stay flat. Only the **up-facing outer surfaces** get special treatment: their toolpaths are projected onto the real model surface, so each line rises and falls a little *within one layer's height*. The steps blend into a smooth slope.

![Cross-section: planar layers vs Z anti-aliasing on a shallow dome](images/zaa-staircase.png)

Because the nozzle only moves up and down by a fraction of a layer, collision risk is much lower than with full non-planar printing. The idea comes from a 2016–2017 research paper on sub-layer deposition ([Anti-aliasing for fused filament deposition](https://arxiv.org/abs/1609.03032)).

### What the tests showed

CNC Kitchen measured surface roughness (Ra) with a contact roughness tester on PLA wedges sloped 5–25°, and on a dome shape.

![Bar chart: Ra planar 80 vs ZAA 25 µm on the shallowest wedge; 50 vs 21 µm on a dome](images/zaa-roughness.png)

- **Shallow slopes improve the most.** On the shallowest wedge, roughness fell from about 80 µm to about 25 µm, better than 3× smoother. ZAA stayed low across all angles.
- **The benefit fades with steepness.** By about 25° the two methods measured the same. On steep walls each step is shorter than a line width, so there's nothing left to smooth.
- **Less sanding.** On the dome (50 vs 21 µm), the planar print needed two rounds of filler and sanding to reach the roughness the ZAA print had straight off the bed.
- **Thicker layers, same finish.** 0.2 mm layers with ZAA matched 0.1 mm without it, and 0.3 mm with ZAA came out about as smooth as 0.2 mm with ZAA. That can save around half the print time on some parts. The saving is smaller on printers limited by how fast the hotend can melt plastic.
- **Better than variable layer height for this job.** Variable layer height adds layers, and one shallow area forces the whole layer thin across the part.

### Limitations

- **Top surfaces only.** Downward-facing curves aren't contoured.
- **The nozzle's flat tip can scrape.** When a path runs from high to low, the nozzle face can drag over lines it has just laid, leaving rougher patches on complex parts. Pointier nozzles help. The original paper avoids it by splitting paths by height and printing low to high.
- **Early versions had bugs**, such as gaps between layers or missing flow changes on some slopes. Check a test part before trusting it on a big print.

### Where to find it

- **OrcaSlicer 2.4 and later** has it as **Z contouring** under *Print settings → Quality* (Expert mode). The related settings set the minimum local layer height, how much top-surface walls are lowered on slopes (default 35°), and whether fill direction alternates.
- **Bambu Studio** had a community fork with a ZAA checkbox when the video came out (early 2026). Official Bambu Studio doesn't list it as of December 2026; check the release notes for your version.
- **H2C / H3C:** if your OrcaSlicer version has a profile for your printer, try Z contouring on a shallow test dome first. Pair it with a fine top-surface pattern. Keep ironing off at first so you can see what ZAA does on its own.

## Displacement textures: better than fuzzy skin

Textures do more than look good. They **hide the Z seam**, add **grip**, hide layer lines, and can even **stiffen** thin parts. Fuzzy skin in the slicer can only add random noise to walls, and not to top surfaces. Displacement texturing moves the actual mesh surface according to a grayscale image, so you can apply wood grain, knurling, stone or a logo.

![Diagram: grayscale texture strip and the displaced surface, default and symmetric modes](images/displacement-mapping.png)

CNC Kitchen released **[BumpMesh](https://bumpmesh.com/)** in April 2026. It's a free, open-source (AGPL) browser tool. It needs no account, runs entirely on your own computer, and allows commercial use. The alternatives tested were all limited: one slicer's built-in texturing is rarely used now, professional texturing software costs thousands, a resin-printer vendor's tool can't export textured STLs, and Blender has a steep learning curve.

### Workflow

1. **Load** an STL, OBJ or 3MF. STEP import was announced in July 2026. A mesh check warns about broken meshes, which are common from simple online modelers. Repair those in your slicer first.
2. **Lay it flat** on a face if it came from CAD at an odd angle.
3. **Pick a texture**, built in or your own. Use a **tileable** grayscale image: black = no displacement, white = full depth. A smoothing slider blurs the map for a softer look.
4. **Choose a projection:**
   - *Triplanar* (default) blends three projections by surface direction and wraps most parts with no seams.
   - *Cylindrical* suits knobs and bottles. The scale can snap to a value that leaves no seam.
   - *Planar* suits flat faces.
   - *Transition smoothing* softens the borders where projections meet.
5. **Set depth.** The slider covers ±2 mm, and you can type a larger value. Negative depth inverts the texture. By default everything pushes **outward**, so the part grows. *Symmetric* mode keeps 50% gray in place, so the part stays the same size on average.
6. **Mask:**
   - The **angle mask** keeps the bottom face and shallow overhangs smooth, so the part still sits flat on the bed.
   - The **surface mask** paints areas to exclude, or "include only". You can click faces, brush, or bucket fill.
   - **Design tip:** if you know a region will be textured, give it sharp edges in CAD. Bucket fill then selects it in one click.
7. **Export.** The tool first subdivides the mesh into small triangles, which the resolution slider controls, then simplifies flat areas. The default output is about 750k triangles, which slicers handle. 3MF export makes much smaller files than STL. Keep the browser tab in front while it runs, because browsers slow down background tabs.

The July 2026 update added undo/redo, saved projects, remeshing into even triangles (fewer artifacts on CAD meshes), texture **baking** (several textures, one after another), a recommended export resolution, and about 5× faster export.

### Results worth copying

- **Seam hiding:** even a subtle texture all over a sphere made the seam disappear.
- **Grips:** texture only the handle area with "include only" masking. It looks better and feels much better.
- **Stiffer vase-mode prints:** rings of beads around a vase-mode cylinder made it **almost 10× stiffer**, the same principle as beads pressed into sheet metal. Turning the pattern 90° reduced warping.

### Print-side rules

- **Amplitude ≥ about 0.3 mm** if you want to see or feel the texture with a 0.4 mm nozzle. Finer textures survive slicing but disappear in plastic. Resin printers hold fine detail better.
- **Top surfaces show texture poorly** in FDM. Mask them with the angle tool if they look wrong.
- **On overhangs**, a texture pushed straight out can create tiny islands that are hard to print. BumpMesh has an option that moves points only sideways (XY), which prevents this.
- Displacement can create **overlapping or self-intersecting geometry**. If a model won't slice cleanly, run the slicer's mesh repair.
- **Bambu Studio** (2.2 and later) can **paint fuzzy skin** onto selected walls. It's a quick option when random noise is all you need.

## Embossed build plates

Some makers sell PEI build plates that press a logo or pattern into the bottom of every print. CNC Kitchen made custom ones by UV-printing onto cheap spare PEI sheets (under $10 each). It worked well for PLA, with some important catches.

![Diagram: mirrored artwork on the plate reads correctly on the print; unmirrored comes out backwards](images/emboss-mirror.png)

- **Thin ink = looks only.** A single thin UV layer looks good in timelapses but leaves almost no mark on the print. **Embossing needs thicker ink.** The software's minimum raised height of 0.3 mm turned out *thicker* than a 0.2 mm first layer and interfered with it. Intermediate heights came from a grayscale height map applied to the logo only.
- **Mirror the artwork** for embossing, like a rubber stamp. Graphics meant only for the timelapse camera should *not* be mirrored.
- **PLA: durable.** More than 40 PLA prints, removed both hot and cold, caused only minor corner lifting and no chipping.
- **PETG: avoid.** It bonds so strongly to PEI that it tore pieces of the ink off. The ink also lost adhesion and turned brittle above about 90 °C, so keep away from high bed temperatures.
- **First layer:** PLA sticks to the ink areas reasonably but not perfectly. Leave plenty of bare PEI. Watch for **bed-probing points** landing on a raised logo; in the test one did, and the first layer came out uneven.
- **Textured PEI** needs thinner ink, because it doesn't flow into the valleys the way it does on smooth PEI.
- **Black sheets** give the best contrast. Gold-coloured PEI grips PLA a little better.
- **Bonus: anamorphic plates.** Photograph the plate from the printer's timelapse camera with a square card on it. Then warp your design with a corner (perspective) transform so it looks straight from the camera angle.
- **Cost:** about 1.5 h per plate and under 2 ml of ink (under $1). UV resin ink smells like resin printing, so ventilate.

**On the H2C / H3C:** keep any raised design thin, and stay clear of the areas the printer probes during bed leveling. Avoid PETG and other high-bed-temperature materials on a UV-printed sheet.

## Conical slicing: overhangs without supports

![Diagram: original part, pre-deformed mesh, sliced flat, back-transformed into conical layers](images/conical-slicing.png)

FDM printers handle steep slopes, but below about 10–15° from horizontal the plastic droops into air. Conical slicing **tilts every layer into a shallow cone** around a central axis. Each new layer then reaches only slightly past the one below it, so only the outermost line is ever unsupported, and it leans on its neighbour. The method comes from a 4-axis research printer at ZHAW (Switzerland), but it also works on a normal 3-axis machine.

How to trick an ordinary slicer:

1. Put the cone's axis at the bed origin, using a printer profile with the origin at the bed centre.
2. Run a script that **pre-deforms the STL**: each point is raised in proportion to its distance from the axis.
3. **Slice the odd-looking result normally**, with flat layers, in any slicer.
4. Run a second script that **back-transforms the G-code**, so the flat layers become cones.

The scripts are open source from ZHAW. CNC Kitchen published a fork with fixes, a written guide and sample G-code. Some slicers move parts away from their STL coordinates, which makes it fiddly to keep the axis centred.

**Limitations**

- **Nozzle clearance.** Already-printed parts of the model sit above the current move, so the cooling duct, probe or carriage can hit the print. That limits the cone angle (about 20° for small parts on one compact printer). Longer nozzles add clearance but put the cooling further away, and cooling matters a lot here.
- **Outward overhangs only** in one pass. Inward overhangs need the opposite cone. If both occur at the same height there's no solution. True non-planar slicers that automatically split parts and vary the angle are still being developed.
- **Extra Z motion** wears lead screws faster, and the flat area of the nozzle tip affects the surface.

**On the H2C / H3C:** the tool-changer heads and part-cooling ducts sit close to the nozzle, and this method is outside anything Bambu supports. Treat it as an experiment. Start with a small cone angle, do a dry run with the bed lowered while you watch the head, and don't leave it unattended. For most overhangs, [arc overhangs](../arc-overhangs/README.md) or better [support settings](../../slicer-settings/easy-support-removal/README.md) are safer choices.

## Related

- [Arc overhangs](../arc-overhangs/README.md): flat, supportless overhangs without any nozzle-clearance worries.
- [Brick layers and textured walls](../../design-for-printing/brick-layers-and-textured-walls/README.md)
- [Line width, layer height and nozzle size](../../slicer-settings/line-width-layer-height-nozzle/README.md)

## Sources

- CNC Kitchen, *Anti-Aliasing for FDM 3D Printing Is Finally Here (Micro-Non-Planar Printing)* (2026): [notes](../../../sources/youtube/2026-02-07-cnc-kitchen-z-anti-aliasing.md)
- CNC Kitchen, *Stop Using Fuzzy Skin - I made something better!* (2026): [notes](../../../sources/youtube/2026-04-04-cnc-kitchen-bumpmesh-textures.md)
- CNC Kitchen, *Half a Million Views Later… BumpMesh Is Way Better* (2026): [notes](../../../sources/youtube/2026-07-11-cnc-kitchen-bumpmesh-update.md)
- CNC Kitchen, *This Plate Embosses Your Logo Into Every 3D Print* (2025): [notes](../../../sources/youtube/2025-06-24-cnc-kitchen-embossing-build-plate.md)
- CNC Kitchen, *Conical Slicing: A different angle of 3D printing* (2022): [notes](../../../sources/youtube/2022-11-12-cnc-kitchen-conical-slicing.md)
- *Anti-aliasing for fused filament deposition* (2016/2017), [arXiv:1609.03032](https://arxiv.org/abs/1609.03032).
- OrcaSlicer documentation, [Z contouring](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_z_contouring); [2.4.0 release notes](https://www.orcaslicer.com/wiki/releases/release_2_4_0_alpha).
- Bambu Studio [2.2.0 release notes](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-2-0) (fuzzy skin painting).
- [BumpMesh](https://bumpmesh.com/)
