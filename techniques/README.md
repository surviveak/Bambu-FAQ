# Techniques

[← Repo home](../README.md)

One guide per technique or problem. Each guide lives in its own folder with its images next to it.

## Print quality

- [Bridging](print-quality/bridging/README.md): low flow vs high flow bridges, why strands leave gaps, speed, cooling and anchors, with a test plan.
- [Scarf seams and ironing](print-quality/scarf-seams-and-ironing/README.md): hide the Z seam on round parts and smooth flat tops in Bambu Studio, with starting values and tuning.
- [Nozzle wear and cleaning](print-quality/nozzle-wear-and-cleaning/README.md): which filaments wear nozzles, how wear shows up in prints, cold pulls, and rescuing a dirty nozzle.
- [Arc overhangs](print-quality/arc-overhangs/README.md): print flat overhangs into thin air with self-supporting arcs, and how to stop them warping.
- [Calibration that matters](print-quality/calibration-that-matters/README.md): why calibration cubes mislead, measuring size and skew properly, per-material shrinkage, extruder tension, blobs and warping.
- [Surface textures and non-planar tricks](print-quality/surface-textures-and-non-planar/README.md): Z anti-aliasing for smooth top surfaces, displacement textures instead of fuzzy skin, conical slicing for supportless overhangs, and embossed build plates.
- [Layer adhesion: temperature, cooling, speed and chamber](print-quality/layer-adhesion/README.md): CNC Kitchen's test data on the four settings that make layers bond, with a recipe per material.
- [Elephant foot](print-quality/elephant-foot/README.md): lip at the base of prints. Five fixes, with diagrams and an animation.
- [Calibrating with a flatbed scanner (TrueToSize)](print-quality/scanner-calibration/README.md): scan single-line tests at 1200 dpi to measure extruder slip, flow, pressure advance (Klipper).

## Design for printing

- [Folded flat prints](design-for-printing/folded-flat-prints/README.md): print a box or vase as a flat net and fold it up, so every outside face is the smooth or patterned build-plate side with no layer lines.
- [Splitting large models](design-for-printing/splitting-large-models/README.md): Cleave for Blender (shape-aware seams, pegs, magnets, ball joints, build-volume check) vs Bambu Studio's Cut tool.
- [Support fins](design-for-printing/support-fins/README.md): designed-in breakaway supports with tines and a bed pad, so parts can print at 45° for strength without slicer supports.
- [Printed threads and gears](design-for-printing/printed-threads-and-gears/README.md): modeling threads and involute gears, measuring a broken gear, and fit tweaks. Includes a free gear script.
- [Threads and heat-set inserts](design-for-printing/threads-and-inserts/README.md): screws, printed threads, inserts, Helicoils and captive nuts compared, plus insert hole sizing and installation.
- [Brick layers and textured walls](design-for-printing/brick-layers-and-textured-walls/README.md): staggered walls that interlock layers (+10–29% in tests, with extra flow), and rib patterns that stop thin walls warping.
- [Simulation and topology optimization](design-for-printing/simulation-and-topology-optimization/README.md): find weak spots with FEA, let a solver suggest the shape, and redraw it for printing. Includes a free Python script.
- [Infill and walls](design-for-printing/infill-and-walls/README.md): why more walls beat more infill, which infill pattern for which load, and FEA "smart infill" with modifiers.
- [Dual-view illusion](design-for-printing/dual-view-illusion/README.md): one print that shows a shape from the front and a word from above. Includes a build123d example model.
- [Concrete planters from a printed master](design-for-printing/concrete-planter-molds/README.md): silicone mold with a hanging printed core, then cast concrete through the foot.
- [Print orientation for strength](design-for-printing/print-orientation-strength/README.md): why parts are half as strong across layers, when to tilt 45°, and how to make tilted parts print.
- [CAD rules for FDM](design-for-printing/cad-rules-for-fdm/README.md): a design checklist: bottom chamfers, teardrop holes, clearances, fine export settings and an overhang check, for SolidWorks, Fusion and others.
- [Accurate holes](design-for-printing/accurate-holes/README.md): why holes print small, slicer hole compensation (and its sign), polyholes, CAD offsets and heat-set insert sizing. Includes a printable hole test plate.
- [Print-in-place hinges that move](design-for-printing/print-in-place-hinges/README.md): the contour-compensation fix, design clearances, orientation.

## Materials

- [PLA vs PETG vs ASA/ABS](materials/pla-petg-asa-compared/README.md): strength, layer adhesion, stiffness, impact, heat and cold compared, plus how prints stack up against wood.
- [PLA variants](materials/pla-variants/README.md): PLA+ and tough PLA tested, how colour changes strength, and foaming lightweight LW-PLA.
- [Resin prints: curing, strength and inserts](materials/resin-prints-curing-and-inserts/README.md): heat during post-cure for about 40% more strength, how tough resin compares with FDM, and threads and glued inserts in resin parts.
- [Engineering filaments](materials/engineering-filaments/README.md): PCTG, PC Blend and carbon-fibre nylon (PA6/PA12), including moisture, creep and annealing.
- [Flexible filaments](materials/flexible-filaments/README.md): TPU, TPC and PEBA compared for hardness, toughness, grip and bounce, plus the DAB printing rules.
- [Drying and storing filament](materials/drying-and-storing-filament/README.md): how hot and how long to dry, dry boxes, the AMS 2 Pro, and why used desiccant bags can make things worse.
- [Outdoor, food contact and composting](materials/outdoor-food-contact-and-composting/README.md): which filaments survive years outside, what matters for food-contact prints, and why PLA doesn't compost at home.
- [Clear PETG](materials/clear-petg/README.md): print see-through PETG parts by closing the air gaps between lines.

## Slicer settings

- [Flow rate and fast printing](slicer-settings/flow-rate-and-fast-printing/README.md): find your hotend's real flow limit, how temperature raises it, and how pressure advance keeps corners clean.
- [Line width, layer height and nozzle size](slicer-settings/line-width-layer-height-nozzle/README.md): layer height ≤ ½ nozzle, wider lines for strength in the same time, and what bigger nozzles really change.
- [Easy support removal](slicer-settings/easy-support-removal/README.md): support settings that release cleanly without wrecking the underside, an ASA-CF recipe, plus the multi-material interface trick.
- [Batch plates: clone, fill and arrange](slicer-settings/batch-plates-clone-and-arrange/README.md): fill a plate or make an exact number of copies, pick a safe spacing, and protect a big production plate.
- [STEP vs STL, and what arc fitting really does](slicer-settings/step-vs-stl-and-arc-fitting/README.md): why STEP imports print smoother curves, how fine an STL needs to be, when G2/G3 arcs actually help, and why STEP or parametric files are far easier to edit.
- [Reducing multicolour purge waste](slicer-settings/reducing-purge-waste/README.md): copies per plate, flush objects, flushing volumes, H2C/H3C hotend mapping.

## Finishing

- [Annealing and remelting](finishing/annealing-and-remelting/README.md): what oven annealing really does to heat resistance and strength, warp-free annealing in salt or plaster, and remelting prints to fuse the layers.
- [Smoothing, solvents and coatings](finishing/smoothing-solvents-and-coatings/README.md): vapor smoothing ABS/ASA and PolySmooth, what disinfecting with IPA does to 10 materials, and why glue coatings and solvent-bonded layers don't add strength.
- [Hard stone or plaster finish](finishing/hard-stone-finish/README.md): coatings that bury layer lines in a hard, opaque shell (filled epoxy, Jesmonite, high-build primer), plus dip-on seal coats.
- [Electroplating 3D prints (copper, then gold)](finishing/electroplating-3d-prints/README.md): conductive paint, acid copper bath, polishing, barrier layers, FDM prep, safety.

## Adding a guide

1. Copy [`templates/technique.md`](../templates/technique.md) to `techniques/<category>/<technique>/README.md`.
2. Put its diagrams and animations in an `images/` folder beside it.
3. Link the source notes, and add the guide to this list.
4. Run `python3 scripts/build_index.py` to update [INDEX.md](../INDEX.md).
