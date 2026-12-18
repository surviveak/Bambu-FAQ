---
title: "Concrete planters from a printed master"
category: design-for-printing
printers: [any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-18-splitmold3d-concrete-planter-mold.md
updated: 2026-12-18
---

# Concrete planters from a printed master

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Print a planter once, use it as a **master** to make a silicone mold, then cast concrete (or plaster, or Jesmonite) planters from that mold. Every cast is a real concrete piece, not a printed one.

![Animation: from printed master to concrete planter](images/planter-mold-animation.gif)

## How the mold works

![Cross-section of the two stages](images/mold-cross-section.svg)

The mold has three printed parts and one poured part:

- **Printed walls and a base** form a box around the master and hold the liquid silicone.
- **A printed core** hangs inside the planter's opening from a **bridge** that rests on the walls. It sets the silicone's thickness on the inside, can't float up or drift off center, and replaces silicone that would otherwise fill the whole cavity. The reel claims about 36% less silicone.
- **Silicone** is poured around the master. It forms both the outside and the inside surfaces of the planter.

After it cures, you peel the silicone off the master and flip it. You put the core back in to support the thin inner layer, then pour concrete through the **foot**, the planter's bottom, which is now facing up. The rim forms against smooth silicone, and the pour spot ends up on the underside where nobody sees it.

## Steps

### 1. Choose or design the master

- Use a **hollow** planter model. If yours is solid, cut the top off and hollow it in CAD, or in Splitmold's editor.
- Silicone flexes, so moderate texture and undercuts are fine. Very deep undercuts and thin protruding parts tear the mold.
- A flat foot is easiest, since it becomes the pour face.

### 2. Print and prep the master

![Master prep steps](images/master-prep.svg)

Every flaw on the master is copied into the silicone and then into every planter. Commenters on the reel made the same point. This is the step that pays off most.

- **Print:** fine layers, enough walls to sand into, and put the seam where it won't show.
- **Smooth:** sand, then fill with a filler primer and sand again until the layer lines are gone.
- **Seal:** use a smooth clear coat, then test it (below).

### 3. Generate the mold parts

- **Splitmold** (splitmold.com) runs in the browser. You load the STL, choose *Vases & planters* mode, and it generates the walls, base, core, bridge, clips and vents. It exports STLs or a 3MF, plus the silicone volume in ml and grams. **Licensing:** the free tier allows 3 exports a month for personal use only, and free files carry a small mark on an outer wall. Selling planters made from the mold needs the paid Pro plan, which includes commercial rights.
- **DIY in CAD:** offset the master's outline outward by your silicone thickness (about 10–15 mm) to get the walls. Offset the cavity inward by the same amount to get the core, and add a cross bar to act as the bridge. build123d can do this with the master STL as input.

### 4. Pour the silicone

- **Tin-cure silicone** is cheaper and less fussy. **Platinum-cure silicone** lasts longer and holds its shape better, but some contaminants stop it from curing (cure inhibition): sulfur-based clays, some primers and paints, and latex gloves. If you seal the master, brush a little platinum silicone onto a scrap with the same finish first.
- Mix it exactly as the label says, pour slowly in a thin stream into one low spot, and let it rise around the master. Don't pour directly onto the master.
- Let it cure fully before you demold.

### 5. Demold, flip, and cast

1. Remove the walls and the core, then peel the silicone off the master.
2. Flip the silicone so the foot opening faces up, and put the core back in.
3. Mix the concrete, pour it through the foot, and tap or vibrate the mold to release air bubbles.
4. Let it set according to your mix's instructions before demolding. Concrete keeps curing for days after that.

## Business notes

- The reel's pitch is that plastic planters sell for about $4 and concrete ones for about $30, with 12 from one print. Those are marketing numbers. Check prices in your own market, and count silicone, concrete, sealer and your time.
- Silicone molds wear out. Concrete is abrasive, so expect a limited number of casts per mold, and keep the master to make a new one.
- Casting is hands-on work. A printer runs unattended, but casting doesn't. It's best for products where the concrete look justifies the price.
- Add a drainage hole by drilling the cured planter, or by building a peg into the core design.

## Sources

- [Source notes: @splitmold.3d, concrete planter reel](../../../sources/instagram/2026-12-18-splitmold3d-concrete-planter-mold.md)
- [Splitmold: browser mold generator (features, pricing, licensing)](https://splitmold.com)
- [Smooth-On: silicone molds of 3D-printed models (tin vs platinum, sealers)](https://smooth-on.com/support/faq/210)
- [Formlabs: How to make silicone molds](https://formlabs.com/blog/how-to-make-silicone-molds/)

Diagrams and animation are original to this repo.
