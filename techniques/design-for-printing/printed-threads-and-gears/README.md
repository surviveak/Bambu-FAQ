---
title: "Printed threads and gears: modeling, fit and materials"
category: design-for-printing
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
cad: [Fusion, build123d]
sources:
  - ../../../sources/youtube/2017-07-04-cnc-kitchen-modeling-threads-fusion.md
  - ../../../sources/youtube/2019-06-29-cnc-kitchen-pla-gear-after-2-years.md
  - ../../../sources/youtube/2017-04-07-cnc-kitchen-gear-repair.md
  - ../../../sources/instagram/2026-12-20-sovynx3d-thread-xy-compensation.md
updated: 2026-12-20
---

# Printed threads and gears: modeling, fit and materials

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Threads and gears are where printed parts most often "almost" work: the nut won't go on, or the teeth bind. This guide covers how CNC Kitchen models them in Fusion, how to measure a broken gear so you can copy it, and the print tweaks that make them fit on the first or second try. It includes a free [build123d gear script](examples/spur_gear.py).

For **how strong** printed threads are compared with heat-set inserts and nuts, see [Threads and heat-set inserts](../threads-and-inserts/README.md).

![Animation: an 18-tooth and a 12-tooth involute gear turning together](images/gears-meshing.gif)

## Threads

### Three ways to model them in Fusion

1. **Thread tool** (covers most needs). Draw a cylinder, then use *Create → Thread*. Fusion suggests the standard size: a 10 mm cylinder becomes M10 × 1.5. It includes pipe threads too; a G 3/4 garden-tap adapter in the video fit on the first print. **Tick "Modeled".** Without it the thread is only a picture, and the STL exports a plain cylinder. Internal threads (nuts) work the same way on a hole.
2. **Coil tool** for round threads, like a ball thread or a jar lid. Set the coil to the cylinder's diameter, choose height and pitch, and pick a round section. Fillet the edges afterwards.
3. **Sweep** for any custom profile. Use the coil tool only to get two helix edges, project them into a sketch, draw your own tooth shape, then *Sweep* (path plus guide rail, profile scaling off) as a cut. Add a chamfer where the thread starts.

### Getting the fit right

![Diagram: bolt and nut thread profiles with the clearance gap between them](images/thread-clearance.svg)

Fusion's modeled threads already include a small clearance, but your printer and material may need more. If it binds, enlarge the **nut**: push its inner (minor diameter) surface out about **0.2 mm** and one thread flank **0.1–0.2 mm** with *Press Pull*. Then:

- **Print a short test ring** of the threaded section before the whole part. Adjust and reprint; it saves hours.
- **Coarse and large is easier.** Big threads with a coarse pitch print far more reliably than fine small ones.
- **Small threads need thin layers**, 0.1 mm or less. Use variable layer height so only the threaded zone is printed fine.
- **Print the axis upright** so each turn of the thread is built from layers, not from a drooping overhang. (This is also the strong direction for threads; see the inserts guide.)
- **PLA is the easiest** for threads: it handles overhangs well and is easy to clean up. A tight thread may need force for the first few turns while it wears in, and you can chase a printed thread with a normal tap.

### Or fix the fit in the slicer

![Diagram: hole compensation enlarges the nut's hole, contour compensation shrinks the bolt's outline](images/xy-compensation-threads.svg)

If a downloaded screw and nut bind and you can't (or don't want to) edit the model, Bambu Studio can open up the fit for you. Go to **Process › Quality › Precision**:

- **X-Y hole compensation +0.1 mm:** enlarges every closed hole, such as the nut's threaded bore. Outer outlines don't change.
- **X-Y contour compensation −0.1 mm:** shrinks the outer outline, such as the screw's threads. Holes stay the same.

Both values apply **per side**. Bambu's own example: +0.1 mm contour turns a 5 × 6 mm part into 5.2 × 6.2 mm. So this pair adds about 0.4 mm of diametral clearance. Re-slice the same file and test.

Caveats:

- **It changes every part on the plate.** Contour −0.1 mm makes *all* outer dimensions 0.2 mm smaller, and hole +0.1 mm opens *all* holes. If other parts must stay to size, put the screw and nut on their own plate, or apply the change only to those objects with per-object settings in the object list.
- **Only closed holes count.** Compensation works layer by layer. Where a hole is open to the side on a layer, it isn't treated as a hole there, so only contour compensation applies.
- **Fix the cause where you can.** Holes print small mainly because the nozzle drags material inward. If every hole on your printer is small, see [Accurate holes](../accurate-holes/README.md) for a test print and a printer-wide value. Modelled clearance (above) is the most predictable fix for parts you design yourself.

## Gears

### Will a printed gear last?

CNC Kitchen printed a replacement gear in **PLA** for a broken salad spinner. After two years of almost daily use it looked like new, with all teeth intact and barely any wear. The explanation: the spinner runs for only seconds at a time, so the gear sees few cycles. The original gear had probably failed from a single overload (something jammed), and **PLA is very strong at room temperature**. For gears that run continuously, get hot, or take shocks, the video recommends **nylon (PA)**, which slides with less friction and handles impact better. The nylon replacement couldn't be broken with pliers.

How the material was chosen when no nylon was on hand:

| Material | Reasoning |
|---|---|
| PLA | Best detail and the best layer bonding of what was on hand. Brittle. |
| PETG | The PETG brand on hand bonded poorly between layers, and gear torque loads the teeth across the layers. Rejected. |
| ABS | Tougher, but lower print quality. Mixed results. |
| Nylon | The best choice for gears. Print it dry and hot. |

See [Layer adhesion](../../print-quality/layer-adhesion/README.md) for how to get better layer bonding.

### Gear numbers, and how to measure them

![Diagram: two meshing gears with pitch circles, centre distance and formulas](images/gear-terms.svg)

A gear generator asks for a few values. Two of them must **match between gears that mesh**: the **module** and the **pressure angle**.

- **Module (m)** is the tooth size in mm. The pitch diameter is m × teeth. (Imperial gears use *diametral pitch* instead.)
- **Find the module of a broken gear** two ways:
  - Measure the **outside diameter**: m = outside diameter ÷ (teeth + 2). Use the biggest gear for the least error.
  - Measure the **distance between the shafts**: m = 2 × distance ÷ (teeth 1 + teeth 2).

  The measurements gave 0.96–0.99 mm, so the standard **module 1** was used.
- **Pressure angle** is hard to measure. It's almost always 20°, sometimes 14.5° or 25°. A smaller angle runs more smoothly; a larger one gives stronger teeth. The video overlaid a calibrated photo of the original gear in Fusion (*Insert → Canvas*, then *Calibrate* against a known dimension) to compare tooth shapes.
- **Teeth, thickness, bore** are just counted and measured.

### Modeling in Fusion

- Use the **SpurGear** add-in (*Utilities → Scripts and Add-Ins*). It makes proper involute teeth. The first repair used hand-sketched teeth, and that worked too for a slow, lightly loaded gear.
- **Chamfer all teeth in one go:** the generator builds one tooth and patterns it. Add the chamfer to that one tooth and include it in the circular pattern, instead of picking every edge.

### Print tweaks for gears

- **Elephant-foot chamfer.** Add a small chamfer around the bottom edge of the teeth (0.3 mm on a module-1 gear) so the squashed first layer doesn't bind. See [Elephant foot](../../print-quality/elephant-foot/README.md).
- **No supports.** Section the part in your print orientation and chamfer any internal step that would need support; 1.2–1.25 mm chamfers worked on non-critical overhangs.
- **Backlash.** Thin the teeth slightly. Tooth thickness was trimmed after a test fit; the example script has a backlash setting (0.15 mm by default).
- **Small nozzle for small gears.** Reprinting with a **0.25 mm nozzle and 0.1 mm layers** made the module-1 teeth much crisper than 0.4 mm. On the H2C, the 0.2 mm nozzle does the same job.
- **Walls, not solid infill.** The repair gear used 4 walls, 0.15 mm layers and 50% infill; the nylon one used 3 walls and 30% infill. The advice: stress is highest at the surface, so add walls rather than going to 100% infill, which mostly hurts tolerances. See [Infill and walls](../infill-and-walls/README.md).
- **Nylon settings used:** dried filament, 280 °C, flow capped at 2 mm³/s for good layer bonding, 80 °C bed with a PA glue. Check your filament's datasheet.

### Free gear script (build123d)

[`examples/spur_gear.py`](examples/spur_gear.py) makes true involute spur gears with the print tweaks built in: backlash, a tooth chamfer and an elephant-foot chamfer. As a test, it rebuilds the salad-spinner pair (module 1; 18 teeth × 5 mm and 12 teeth × 11 mm; 3 mm bores). The STLs are in [`examples/`](examples/). Edit the settings at the bottom to make your own.

![Render: the generated 18- and 12-tooth gears](images/gear-pair-render.png)

Notes on the script:

- Gears with fewer than about 17 teeth at 20° are slightly *undercut* at the root. That's normal and prints fine.
- It checks itself: the outside diameters come out at 20.00 and 14.00 mm, matching m × (teeth + 2).

## Related

- [Threads and heat-set inserts](../threads-and-inserts/README.md): strength of printed threads vs inserts and nuts.
- [Accurate holes](../accurate-holes/README.md): bores and shafts that fit.
- [Line width, layer height and nozzle size](../../slicer-settings/line-width-layer-height-nozzle/README.md)

## Sources

- CNC Kitchen, *3D printed threads: 3 ways to model them in Fusion 360* (2017): [notes](../../../sources/youtube/2017-07-04-cnc-kitchen-modeling-threads-fusion.md)
- CNC Kitchen, *3D Printed Gear Repair with Fusion 360* (2017): [notes](../../../sources/youtube/2017-04-07-cnc-kitchen-gear-repair.md)
- CNC Kitchen, *3D Printed PLA Gear after 2 Years? Spur Gear Tool in Fusion 360* (2019): [notes](../../../sources/youtube/2019-06-29-cnc-kitchen-pla-gear-after-2-years.md)
- [Source notes: @sovynx3d, screw won't thread into the nut](../../../sources/instagram/2026-12-20-sovynx3d-thread-xy-compensation.md)
- Bambu Lab wiki: [X-Y hole and contour compensation](https://wiki.bambulab.com/en/software/bambu-studio/xy-hole-contour-compensation)
