---
title: "Simulation (FEA) and topology optimization for printed parts"
category: design-for-printing
printers: [any]
slicers: [any]
cad: [Fusion, FreeCAD, build123d]
sources:
  - ../../../sources/youtube/2018-09-16-cnc-kitchen-fusion-simulation.md
  - ../../../sources/youtube/2018-04-21-cnc-kitchen-topology-optimization-tutorial.md
updated: 2026-12-19
---

# Simulation (FEA) and topology optimization for printed parts

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Before you print and break five versions of a bracket, a simulation can show where it will crack or buckle. Topology optimization goes one step further and suggests where the material should go in the first place. This guide follows two CNC Kitchen tutorials made in Fusion, and adds a free script so you can try topology optimization yourself.

![Animation: a topology optimization run carving a bracket out of a solid block](images/topology-optimization.gif)

## Part 1: Finite element analysis (FEA) to find weak spots

### The example

The example: two wall brackets for a filament rack, previously break-tested by their designer. They failed in two ways: some **broke** from high stress, and some **buckled** (a slender arm folded sideways before the plastic itself failed). Two studies were set up in Fusion: **static stress** to find the stress hot spots, and **structural buckling** to find the folding risk. Then the bracket was redesigned from the results, and all three versions were break-tested.

### The workflow, and where it goes wrong

![Diagram: six steps from material to test, with the checks for each](images/fea-workflow.svg)

1. **Material.** Fusion had no PLA, so polystyrene was used, whose stiffness is similar. That's fine for finding hot spots.
2. **Loads and supports.** The model was loaded with 300 N (the reference tests failed at 200–400 N) and fixed it at the screw holes. With only that, a large stress appeared at a bolt. That was an *artifact*: in real life, the wall stops the bracket bending there. Adding a "frictionless support" on the back to stand in for the wall made it disappear.
3. **Mesh.** Rules of thumb: at least **2 elements through any thin wall** and at least **3 elements per 90° of a fillet**. Finer is more accurate but slower. For serious work, refine until the answer stops changing.
4. **Solve.** Small static studies solve locally in seconds. Fusion sent buckling studies to the cloud.
5. **Read the right result.** Ignore Fusion's safety factor; it assumes the plastic is equally strong in all directions, and prints aren't. Look at **von Mises stress** instead and compare it with your material. PLA reaches roughly 50–70 MPa along the layers. The original bracket showed about 50 MPa at the corner by the load, so it was close to failing. For buckling, each mode has a **load factor**: 1.9 means it will buckle at 1.9 times the load you applied. Ignore negative factors, which mean the load would have to point the other way.
6. **Test.** Always.

### The redesign and the result

From the two studies, the redesign doubled the thickness of the lower arm (against buckling), added a middle strut, moved the screw holes, and used big fillets everywhere. In the simulation, peak stress dropped from about 50 to about 16 MPa, and the lowest buckling factor that mattered rose from about 1.9 to 10.

![Chart: original 45 kg, revised-by-testing 69 kg, FEA-revised 74 kg, with part weights](images/bracket-fea-test.svg)

All three were printed in PLA with the same settings and pulled with a ratchet strap:

- The **original** (59 g) buckled at the lower arm at **45 kg**, just as the buckling study predicted.
- The **hand-revised** version (71 g) buckled sideways at **69 kg**.
- The **FEA-revised** version was the strongest at **74 kg**, and lighter at 67 g.

But it broke somewhere the simulation said was fine. The frictionless "wall" support added to remove the bolt artifact also hid a real weak spot. Rerunning without it showed the problem. The lesson: **bad assumptions give worthless answers.** Try different boundary conditions and see how much the result moves, then check against a real test.

One sample per design, so treat the exact kilograms as rough.

### Why FEA is only a map for FDM parts

The simulation assumes a solid, uniform part. Your print is a few walls around sparse infill, and it's much weaker between layers than along them (see [Layer adhesion](../../print-quality/layer-adhesion/README.md) and [Print orientation for strength](../print-orientation-strength/README.md)). So use FEA to find **where** the trouble is and to **compare** designs, not to predict the breaking load.

## Part 2: Topology optimization

### What it does

You give the solver a block of material (the **design space**), where it's held, where it's loaded, and how much material to keep. It removes everything that isn't helping stiffness. In the tutorial, the example is a wall-mounted spool holder:

- Design space 200 × 160 × 20 mm, with an 8 mm wall-bolt hole at the top and bottom and a 25 mm hole for a wooden bar 140 mm from the wall.
- Fixed at the top hole; the bottom hole was fixed in every direction except vertical, so the part wasn't over-constrained.
- 100 N (about 10 kg of spools) on the bar.
- **Preserve regions** around each hole, so the solver couldn't eat the material you need to bolt and load the part.
- 3 mm mesh, target: maximize stiffness with **30% of the volume**. It took about 20 minutes in Fusion's cloud solver.

### Redraw it, don't print it

The result is a rough density map. Fusion can export it as a mesh, but the advice is not to print that directly. Instead, import it as a background and **redraw the part** in CAD with clean sketches, splines, real holes and fillets. The redesign added a small lip so the bar can't slide out, which the solver would never think of. Topology optimization is easy to start and takes years to master; almost every result needs hand work, especially around the supports and loads.

![Diagram: design space with supports and load, the 30% density result, and a clean redrawn part](images/topology-three-steps.png)

The images above come from our own run of the same kind of problem (2D, 160 × 200 mm, bolted at the top and bottom of the wall edge, a single load 140 mm out). With one point load and two supports, the best answer is a simple two-bar truss. A real load spread over the bar hole, or several load cases, gives more interesting shapes.

### Try it free

The animation and figure were made with [`examples/topology_2d.py`](examples/topology_2d.py), a short Python script (numpy + scipy) based on the well-known published "top88" method. Change the design-space size, the support band, the load position and the volume fraction at the top of the file, run it, and trace the result in your CAD tool.

For 3D and for real FEA without a paid licence:

- **FreeCAD FEM workbench** (CalculiX solver) handles static stress studies, and the **FEMbyGEN** add-on adds topology optimization.
- **Fusion:** in the free personal licence, simulation and shape optimization are not included. They need a paid subscription or the Simulation Extension. Autodesk is renaming its plans in January 2027, so check the current plan before relying on it.

### Printing an optimized part

- Topology results assume a solid part. Print with **more walls and less infill**: the spool holder used 3 perimeters and reduced infill See [Infill and walls](../infill-and-walls/README.md).
- Orient it so the main load runs **along the layers**, not across them.
- Put generous fillets where struts meet. Sharp inside corners undo the gains.

## Related

- [Infill and walls](../infill-and-walls/README.md), including FEA-guided "smart infill" with modifiers.
- [Print orientation for strength](../print-orientation-strength/README.md)
- [Brick layers and textured walls](../brick-layers-and-textured-walls/README.md)

## Sources

- CNC Kitchen, *SIMULATION in FUSION 360: Improve the strength of your 3D prints!* (2018): [notes](../../../sources/youtube/2018-09-16-cnc-kitchen-fusion-simulation.md)
- CNC Kitchen, *TUTORIAL: Topology Optimization in Fusion 360* (2018): [notes](../../../sources/youtube/2018-04-21-cnc-kitchen-topology-optimization-tutorial.md)
- Autodesk, [Fusion Simulation Extension](https://help.autodesk.com/cloudhelp/ENU/Fusion-Extensions/files/EXT-SIMULATION.htm) and [new Fusion plans](https://autodesk.com/products/fusion-360/blog/introducing-new-autodesk-fusion-plans-what-you-need-to-know) (November 2026).
- FreeCAD, [FEMbyGEN workbench](https://wiki.freecad.org/FEMbyGEN_Workbench).
- *Efficient topology optimization in MATLAB using 88 lines of code* (2011), the "top88" method behind the example script.
