---
title: "Flexible filaments (TPU, TPE, PEBA): choosing and printing them"
category: materials
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2024-07-28-cnc-kitchen-flexible-filaments-tpe.md
  - ../../../sources/youtube/2020-11-28-cnc-kitchen-varioshore-tpu.md
updated: 2026-12-19
---

# Flexible filaments (TPU, TPE, PEBA): choosing and printing them

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Flexible filaments are nearly unbreakable: they bend instead of snapping, and they're almost as strong between layers as along them. CNC Kitchen tested ten of them for hardness, strength, toughness, grip and bounce. This guide covers how to pick one and his "DAB" rules for printing them.

![Animation: three printed balls dropped from 78.5 cm, bouncing back to 58, 34 and 25 cm](images/tpe-bounce.gif)

## The names

- **TPE** (thermoplastic elastomer) is the family. It behaves like rubber but melts, so it can be printed; real rubber and silicone are cross-linked and can't be.
- **TPU** is the common type. Others include **TPC** (copolyester, e.g. Fiberlogy FiberFlex), **TPA/PEBA** (polyamide, e.g. Fillamentum Flexfill PEBA) and **TPO**.
- **Shore hardness** rates softness: **A** for soft materials and **D** for harder ones. Higher means harder. For reference, a car tyre measured 64A, a shoe sole ~60A and a flip-flop ~30A, while PLA is 78D.

## Printing them: the DAB rules

1. **Dry.** Most TPU trouble is wet filament: strings, bubbles and a rough surface. New spools are often too wet. Dry at about 60 °C for ~6 h and **print from a dry box**. If a spool is only a little damp, printing 10 °C cooler can rescue it; one part went from ugly to clean between 245 and 235 °C.
2. **Adjust.**
   - **Limit max volumetric speed** rather than fiddling with every speed. Use about 3.5 mm³/s for hard TPU and about 1.5 mm³/s for very soft ones, then adjust.
   - **Retraction** is often 2–3× the rigid-filament value, though some stock profiles go lower to avoid jams.
   - **Temperature:** start mid-range. TPE bonds well, so it doesn't need to be hot, but too cold jams.
3. **Bed.** Put a **dab of glue stick** on the plate. TPU sticks so well it can tear chunks out of PEI or glass; glue lets it release.

A direct-drive extruder helps. On Bambu printers, the AMS handles stiff TPUs, and Bambu sells a "TPU for AMS" grade. Softer TPUs (85A–90A) are marked not supported or not recommended for some hotends in Bambu's compatibility table, so feed them from the external spool holder and check the table for your hotend.

## What the tests showed

**Strength and stiffness**
- A mid-hard TPU (FiberFlex 40D) yielded at about 7 MPa printed flat and 5.5 MPa printed upright. That's nearly the same in both directions. It stretched until the test machine ran out of travel. PLA is about ten times stronger, but snaps.
- **Harder means stronger.** Most flexibles are at least 10× floppier than PLA or PETG. To stiffen a part, make it thicker: double the thickness of a beam and it gets 8× stiffer.
- **Fibre-filled TPU** is much stronger (CF: 9 → 27 MPa; GF: over 50 MPa, almost as stiff as PETG), but only in the print plane. Between layers it's no better than plain TPU, and it's less tough.

**Impact:** unfilled TPUs simply bent out of the hammer's way without breaking, even when printed upright. CF-TPU absorbed the whole blow flat. Filled grades did break when printed upright, but still far outperformed PLA and PETG.

**Grip:** softer means grippier.

![Chart: pull force to start and keep a loaded block sliding, from hard to very soft TPU](images/tpe-friction.svg)

Very soft grades grip *more* once sliding, a friction coefficient above 1. Hard TPU tyres feel slippery for this reason.

**Bounce:** the type of TPE matters more than hardness.

![Chart: rebound height of 40 mm printed balls for eight flexible filaments](images/tpe-bounce.svg)

PEBA and FiberFlex 30D lost only about a quarter of their energy per bounce. The Extrudr TPUs and the filled grades were dampers, and foamed VarioShore absorbed the most.

## Making it softer: foaming VarioShore TPU and infill

**ColorFabb VarioShore TPU** foams in the nozzle, so **the hotter you print, the softer the part**.

![Chart: VarioShore Shore A hardness vs print temperature, minimum at 220 °C](images/varioshore-hardness.svg)

- **Tune flow per temperature** by printing single walls and measuring them. The test needed 113% flow at 190 °C (no foam) and only 57% at 220 °C (maximum foam, double the volume). Above 220 °C it foamed less.
- At 220 °C it measured 65A, almost as soft as the hard-to-print Diabase X60 (59A), yet it's easy enough to print on a Bowden Ender-3. Being half as dense made it more than four times softer by indentation depth.
- **Extras:** foamed parts are matte and paintable, float (about 0.5–0.6 g/cm³), and barely absorb water (about 1% in 14 h; the bubbles are closed). Expect stringing on travel moves.

**Any TPU gets softer with less infill.** Dropping from 30% to 10% made a medium TPU almost as soft as foamed VarioShore. You can vary infill by region for things like insoles and saddles.

## Which to choose

| Use | Pick |
|---|---|
| Tough parts where you'd have used PLA or PETG | A hard TPE, about 60D, or CF/GF-TPU for stiffness in the print plane |
| Gaskets, living hinges, bumpers | 30–40D; still easy to print |
| Tyres, grips, feet | Soft TPU, around 60A, for grip |
| Bouncy parts | PEBA or a TPC like FiberFlex 30D |
| Shock absorbing | Standard TPU or foamed VarioShore |
| Very soft without a special extruder | VarioShore at ~220 °C, or low infill |

Their weak spot is **heat**: TPEs melt, at much lower temperatures than real rubber.

## Related

- [Drying and storing filament](../drying-and-storing-filament/README.md)
- [Engineering filaments](../engineering-filaments/README.md)
- [PLA variants](../pla-variants/README.md): foaming LW-PLA works the same way as VarioShore.

## Sources

- CNC Kitchen, *Why aren't more people 3D printing this indestructible filament?* (2024): [notes](../../../sources/youtube/2024-07-28-cnc-kitchen-flexible-filaments-tpe.md)
- CNC Kitchen, *Super soft TPU by foaming: colorFabb varioShore TPU* (2020; durometers lent by Mitutoyo): [notes](../../../sources/youtube/2020-11-28-cnc-kitchen-varioshore-tpu.md)
