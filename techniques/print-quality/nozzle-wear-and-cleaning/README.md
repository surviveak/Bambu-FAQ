---
title: "Nozzle wear, abrasive filaments and cleaning a dirty nozzle"
category: print-quality
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/youtube/2019-cnc-kitchen-abrasive-filament-nozzle-wear.md
  - ../../../sources/youtube/2017-11-23-cnc-kitchen-3dklean-nozzle-cleaning.md
updated: 2026-12-19
---

# Nozzle wear, abrasive filaments and cleaning a dirty nozzle

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Nozzles wear out and get dirty, and both show up as print problems that look like something else: more stringing, thicker first layers, clicking extruders, under-extrusion. CNC Kitchen wore out brass nozzles on purpose, cut them in half, and tried a cleaning filament on a ruined one.

![Animation: a brass nozzle tip grinding down while printing carbon-fibre PETG, so the first layer gets thicker](images/nozzle-wear.gif)

## Which filaments wear nozzles

Brass is used because it's easy to machine and conducts heat well, but it's soft. Plain PLA, PETG and ABS hardly wear it, though CNC Kitchen still found visible wear on a nozzle after more than 1000 hours. The additives are what grind:

| Additive | Wear risk on brass | Notes |
|---|---|---|
| Carbon or glass fibre | **High** | 360 g of CF-PETG destroyed a cheap brass nozzle. |
| Glow-in-the-dark (strontium aluminate) | Varies | Online reports say a few hundred grams; 330 g of DasFilament glow PLA left no measurable wear. Particle size probably matters. |
| Wood, metal fills | Medium to high | Fibres and metal particles grind. |
| White (titanium dioxide) and other heavy pigments | Low, adds up | The same mild abrasive used in toothpaste. |
| Anti-warp mineral fillers | Low to medium | Not always on the label. |

On the **H2C** this is mostly handled for you: the induction hotends use **hardened-steel** nozzles, except the 0.2 mm, which is stainless. The **H3C**'s PrintTools also use hardened-steel nozzles (rated to 350 °C). Keep abrasive filaments off the H2C's 0.2 mm, and on any brass-nozzle printer use hardened steel, ruby or tungsten carbide for abrasives. See [Engineering filaments](../../materials/engineering-filaments/README.md) for the trade-off: CNC Kitchen saw weaker layer bonding with a hardened-steel nozzle than with brass.

## How a nozzle actually wears

![Diagram: cross-sections of a quality nozzle, a cheap chamfered nozzle, a CF-worn nozzle and one worn into the cone](images/nozzle-wear-sections.svg)

- **The tip wears first, not the hole.** After 360 g of CF-PETG the bore was barely bigger, but the tip was ground short and its edges rounded. The tell-tale sign is that **first layers get thicker** because the nozzle is shorter. You may also see wear marks in the directions the head moves most.
- **Then it accelerates.** Once the tip is worn back into the internal cone, the hole widens quickly with every gram.
- **A bigger hole means more strings.** Printing the same 0.4 mm G-code through 0.6 and 0.8 mm nozzles caused progressively more stringing, holes in walls, lost detail and worse overhangs. (A 0.25 mm nozzle gave the cleanest Benchy, but small nozzles clog more easily.)
- **The exit edge matters on new nozzles too.** Cheap nozzles had a rough spiral bore, a 90° inner cone and a **chamfered exit**. The E3D nozzle had a smooth 60° cone and a **sharp exit edge**, and printed without strings where the cheap one strung. A chamfered or worn-round exit seems to behave like a larger nozzle.

**Check yours:** look at the tip with a loupe or macro lens. Missing material, rounded edges or a shiny flat worn into the face are signs. If prints suddenly string more or first layers look squashed with no setting change, suspect the nozzle.

## Measuring the inside: the cold pull

A cold pull pulls out an imprint of the nozzle's interior, so you can see residue and even measure the bore. The method for PLA:

1. Use **very dry PLA** (bubbles spoil the imprint). Heat to about 180 °C and push a few mm through.
2. Let it cool below 40 °C, and release the extruder tension so the gears don't mark the filament.
3. Reheat. At about **65–70 °C**, pull firmly while supporting the printhead.
4. Measure the tip of the imprint, not the chamfered part.

> **Careful:** if the temperature is off, a cold pull can jam the filament path badly. On the H2C, use Bambu's own nozzle-cleaning and unclogging procedures and tools first. The induction hotends are swappable units, so a badly clogged one can be replaced.

## Cleaning a dirty nozzle

Plastic that sits hot for too long degrades and leaves dark residue inside the nozzle. This can happen during a jam, when printing too hot, with very thin layers, or when printing very slowly. **Symptoms:**

- The extruder clicks and you get under-extrusion when flakes break loose.
- When you extrude by hand, the strand is uneven and curls sideways instead of hanging straight down.
- A cold-pull imprint comes out black and crusty.

A ruined ABS nozzle couldn't be saved by repeated cold pulls. A **cleaning (purge) filament** did it. The test used 3Dklean, the 3D-printing version of the purge compounds used on injection-moulding machines:

1. Heat to about 230 °C and push cleaning filament through until the old plastic is gone.
2. **Wait about 5 minutes.** Bubbles are normal.
3. Push more through and wait again; repeat a few times.
4. Switch back to normal filament.

The nozzle then printed a clean Benchy, and later cold pulls were much cleaner, though not perfect. It won't clear a solid clog, but it can rescue a nozzle full of burnt residue. Check your cleaning filament's own temperature instructions.

**Avoiding it:** don't leave a hot nozzle idling with filament inside, and don't print much hotter than needed.

## Related

- [Line width, layer height and nozzle size](../../slicer-settings/line-width-layer-height-nozzle/README.md)
- [Engineering filaments](../../materials/engineering-filaments/README.md): CF nylon and why hardened nozzles are mandatory.
- [Elephant foot](../elephant-foot/README.md): a squashed first layer has several causes, and a worn nozzle is one.

## Sources

- CNC Kitchen, *How much abrasive filaments damage your nozzle!* (about 2019): [notes](../../../sources/youtube/2019-cnc-kitchen-abrasive-filament-nozzle-wear.md)
- CNC Kitchen, *Clean a dirty nozzle with 3Dklean filament* (2017; sample from 3DK Berlin): [notes](../../../sources/youtube/2017-11-23-cnc-kitchen-3dklean-nozzle-cleaning.md)
- Bambu Lab, [H2C induction hotend](https://jp.store.bambulab.com/en/products/h2c-induction-hotend-right) (nozzle materials).
