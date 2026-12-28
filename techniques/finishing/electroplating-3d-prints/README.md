---
title: "Electroplating 3D prints (copper, then gold)"
category: finishing
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/instagram/2026-12-28-hen3drik-electroplated-crown.md
updated: 2026-12-28
---

# Electroplating 3D prints (copper, then gold)

[← Techniques](../../README.md)

Electroplating gives a plastic print a real metal skin. You make the surface conductive, hang it in a copper bath as the negative electrode, and let a DC current deposit copper on it. Then you polish it and, if you like, plate a decorative metal on top. One reel shows the whole process on a resin-printed cosplay crown that ends up looking like polished gold.

![Diagram: print, cure and prep, conductive paint, copper bath, polish, barrier layer then gold](images/plating-steps.svg)

## The steps

1. **Print it smooth.** Resin prints are easiest because plating shows every flaw. The reel's crown is a resin print with fine engraved texture.
2. **Prepare the surface.** Wash and UV-cure resin parts fully (the reel cures for at least 5 minutes). Sand, then degrease; fingerprints stop the paint and metal sticking.
3. **Make it conductive.** Apply a copper (or graphite or silver) conductive paint so the whole surface is covered. The reel dabs it on with a foam brush; airbrushing gives a thinner, more even coat. Any bare patch stays bare.
4. **Copper bath.** Hang the part from a wire on the **negative (−)** terminal of a constant-current DC supply, with copper anodes on the **positive (+)**. Use an acid copper electrolyte (copper sulfate with sulfuric acid, usually bought ready-made). Moving or rotating the part evens out the coating. Thin decorative layers take a few hours: in another of the creator's demos, a small PLA ring grew from 1.4 g to 4.6 g in about 4 hours.
5. **Polish.** Sand and buff the copper to the finish you want. The reel does this in an extraction booth.
6. **Top metal (optional).** **Gold must not go directly onto copper:** it needs a nickel or chromium separation layer. The creator uses palladium under gold. A plating pen (galvanic brush) is the economical way to add gold, either to the whole part or just as accents.

![Diagram: two copper anodes on the positive terminal, the painted print on the negative terminal of a constant-current supply, in an acid copper bath](images/plating-cell.svg)

## Setting the current

Follow your electrolyte supplier's **current density** (amps per unit area) and multiply by the part's surface area. Too much current gives rough, burnt deposits at edges and points. A slicer or CAD tool can report surface area: export the model and check its properties. Start low; you can always plate longer.

## FDM prints from the H2C and H3C

Plating FDM parts works but needs more prep, and some guides note FDM prints aren't ideal for it:

- **Seal the print.** FDM surfaces aren't perfectly smooth, so electrolyte can seep into gaps and cause problems. Use more walls and top/bottom layers, or high infill, and prime the surface.
- **Remove layer lines first.** Use filler primer and sand through progressively finer grits, as the creator does on large props. Metal plating doesn't hide layer lines; it highlights them.
- **Don't expect heat resistance.** The metal skin makes a part much stiffer and stronger, but it still sags quickly when heated, because the plastic inside softens.
- **Small details:** for fine engravings like the crown's, print on a resin printer or use a 0.2 mm nozzle with fine layers, and orient the detailed face up.

## Safety

- **The chemicals are hazardous.** Acid copper electrolyte contains sulfuric acid, and copper salts are toxic to aquatic life. Wear nitrile gloves and eye protection, work with good ventilation, and keep everything away from food and children.
- **Nickel plating is the risky step.** One write-up of the creator's work calls his nickel process very dangerous. If you're new to plating, use a ready-made commercial electrolyte with its safety data sheet, or a plating pen.
- **Dispose of baths properly.** Take spent electrolyte to a hazardous-waste collection point; never pour it down the drain.

## Related

- [Smoothing: solvents and coatings](../smoothing-solvents-and-coatings/README.md)
- [Scarf seams and ironing](../../print-quality/scarf-seams-and-ironing/README.md): smoother FDM surfaces to start from

## Sources

- [Source notes: @hen3drik, electroplated cosplay crown](../../../sources/instagram/2026-12-28-hen3drik-electroplated-crown.md)
- Prusa Research, [Electroplating 3D prints: the symphony of plastic and metal](https://blog.prusa3d.com/how-hard-can-electroplating-3d-prints-be_92939/)
- All3DP, [Turn plastic into real metal: electroplating 3D prints](https://all3dp.com/1/electroplating-3d-prints-all-you-need-to-know/)
- Formlabs, [Electroplating 101](https://formlabs.com/blog/electroplating-metal-plating/)
- Fabbaloo, [The complexity of electroplating 3D prints](https://www.fabbaloo.com/news/the-complexity-of-electroplating-3d-prints-the-process-of-electroplating-explained)
- TechEBlog, [3D-printed ring electroplating](https://www.techeblog.com/3d-printed-ring-electroplating/)
- Hackaday, [Electroplated 3D-printed sword](https://hackaday.com/2022/11/24/electroplated-3d-printed-sword-shiny)
