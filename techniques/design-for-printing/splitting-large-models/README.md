---
title: "Splitting large models: Cleave for Blender vs the slicer's cut tool"
category: design-for-printing
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, any]
sources:
  - ../../../sources/web/2026-12-20-cleave-blender-addon.md
updated: 2026-12-20
---

# Splitting large models: Cleave for Blender vs the slicer's cut tool

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: a figure is split along a curved seam, gets a peg and socket, explodes apart and reassembles](images/split-and-reassemble.gif)

When a model is too big for the build plate, or prints better in pieces, you have two main options:

- **The slicer's Cut tool** (Bambu Studio, OrcaSlicer). It's free and quick for **flat cuts** on mechanical parts.
- **Cleave**, a paid Blender add-on. It's built for **organic models** (figures, busts, creatures, props) and for **AI-generated meshes** like Meshy output. It splits along the model's natural joints with curved seams and fitted connectors.

## Option 1: Bambu Studio's Cut tool

Select the object and press **C**. You can rotate and move the cut plane freely, or switch to **Dovetail** mode. **Add connectors** offers:

- **Plug:** a pin on one side and a hole in the other.
- **Dowel:** holes in both halves plus a separate pin to print. Each half can lie flat, so this is usually the best choice for big split prints.
- **Snap:** a clip that flexes into place. It often needs supports.

Limits:

- Every cut is a **flat plane**. On a figure, that's often a weak, visible seam.
- A forum report (Bambu Studio 2.9.1 on an H2C) says connectors **weren't created when the model was larger than the build volume**, which is exactly when you need them. If that happens, scale down, cut, then scale back, or cut in Blender instead.

## Option 2: Cleave (Blender add-on)

![Diagram: a flat cut through a figure's neck vs a curved seam along the collar](images/planar-vs-seam.png)

| | |
|---|---|
| Price | €20 (about $22), one-time, free 1.x updates; €25 to support the developer. No refunds. |
| Blender | 4.2 LTS and newer, as an extension (tested on 4.2 and 5.2) |
| Licence | GPL-3.0 or later, full Python source |
| Input / output | STL in; one STL per piece or one 3MF per plate, in mm, laid flat |
| Where | 3D Viewport sidebar (**N**) → **Cleave** tab |

### Workflow

![Diagram: Analyse, Refine, Seam, Cut, Connect, Check and export](images/cleave-workflow.png)

0. **Set your printer** in the add-on's preferences: one of over 120 profiles, or a custom build volume. Pieces then show **red** if too big and **green** if they fit.
1. **Check the mesh.** The panel says whether it's solid (manifold). For Meshy or Tripo models, run **Make Manifold** first to weld open seams and fill holes.
2. **Analyse:** press **Scan Model**, then drag the **Parts** slider. Parts are coloured along the shape: a figure breaks at the neck, not across the face. You can also split by material, if the model has several.
3. **Refine:**
   - **Merge** parts.
   - **Repaint** a boundary with brush, lasso or box.
   - **Add a part** the scan missed.
   - **Subsplit** a part that's still too big.
   - **Snap To Creases** to pull boundaries into natural grooves.
4. **Seam:** each boundary becomes an editable curve. Drag it and preview the cut. **Flatness** pulls it toward a plane, which glues better. You can also build seams from a loop, a groove, by drawing, or click by click (**Seam from Points**).
5. **Cut:** **Cut Seam** turns the parts into real pieces. For a thin part such as an eye, **Extrude** makes it a printable plug. **Leave Open** lets you model a joint by hand and copy it to the other side.
6. **Connect:** choose a connector per joint, sized in millimetres. Drag its handles to move, turn or resize it.
   - Use **Fill Cut** to add several in one go, and **Flip** to swap which side has the peg.
   - Save presets for next time.
   - The panel warns, and shows the connector **red**, if it pokes out of the part.
7. **Check & export:** use **Exploded View** and **Reassemble** to check the joints seat. **Print View** packs pieces onto as few plates as possible. Then export one STL per piece, or a 3MF per plate.

![Diagram: peg, dowel, rod channel, magnet pockets, ball joint, and plain seam](images/connector-types.png)

### Connector choices

| Connector | Use it for |
|---|---|
| **Peg** (rectangle, round, D, dovetail) | Most joints. **D** only fits one way, which helps with similar-looking pieces. |
| **Dowel** | Large pieces. Both halves lie flat, and the pins print separately (they're exported too). |
| **Rod channel** | Long or heavy builds. Run a rod through; the panel gives the length to cut. |
| **Magnet pockets** | Removable parts, such as heads, weapons or display swaps. Disc magnets 5×2 to 10×3 mm, or a custom size. |
| **Ball joint** | Posable limbs. |
| **None** | Glued seams, or parts that just sit in place. |

### What Cleave doesn't do

It stops at the file. Slicing, hollowing, supports and print settings stay in Bambu Studio.

## Which to use

- **Box-like mechanical part, one or two cuts:** the Bambu Studio Cut tool with dowels.
- **Figures, busts, creatures, cosplay props, Meshy models:** Cleave. Shape-aware seams hide in natural creases, and it fits and checks the connectors for you.
- **Selling the prints:** Cleave's licence covers the add-on, not the models. Check each model's own licence before selling the parts.

## Printing split pieces

- Print a **test joint** first. Clearance depends on your printer and material, so print one pair of mating pieces before the whole kit.
- Lay pieces with the **cut face down** where possible. The face then stays flat and the connector prints upright.
- For **magnets**, check polarity before gluing, and print the pockets with a little clearance.

## Related

- [Accurate holes](../accurate-holes/README.md): sizing sockets and dowel holes.
- [Threads and inserts](../threads-and-inserts/README.md)
- [Batch plates: clone, fill and arrange](../../slicer-settings/batch-plates-clone-and-arrange/README.md)

## Sources

- [Source notes: Cleave product page](../../../sources/web/2026-12-20-cleave-blender-addon.md) ([store page](https://v4ss3ur.gumroad.com/l/cleave))
- Bambu Lab wiki: [Cut tool](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool)
- Bambu forum: [Cut tool fails to generate connectors on oversized models](https://forum.bambulab.com/t/bug-cut-tool-fails-to-generate-connectors-on-oversized-models/263637)
- Prusa knowledge base: [Cut tool connectors](https://help.prusa3d.com/article/narzedzie-przetnij_1779) (same plug, dowel and snap model)

Diagrams and animation are original to this repo.
