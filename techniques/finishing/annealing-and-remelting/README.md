---
title: "Annealing and remelting: heat resistance, strength and warping"
category: finishing
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/youtube/2017-06-24-cnc-kitchen-annealed-heat-resistance.md
  - ../../../sources/youtube/2019-09-28-cnc-kitchen-annealing-pla.md
  - ../../../sources/youtube/2020-07-18-cnc-kitchen-pc-core-abs.md
  - ../../../sources/youtube/2020-09-19-cnc-kitchen-plaster-annealing.md
  - ../../../sources/youtube/2020-10-24-cnc-kitchen-salt-remelting.md
updated: 2026-12-19
---

# Annealing and remelting: heat resistance, strength and warping

[← Techniques](../../README.md) · [Repo home](../../../README.md)

"Bake your prints to make them stronger" is one of the most repeated tips in 3D printing. CNC Kitchen tested it in five videos. The short version:

| Treatment | Heat resistance | Layer strength | Shape |
|---|---|---|---|
| **Annealing** PLA in an oven (about 100–110 °C, below melting) | **Big gain** (softened at about 60 °C before, about 160–170 °C after, under a light load) | **No change.** Flat parts gained about 7–16% | Shrinks and warps, up to about 10% |
| Annealing **PETG or ABS** | No change | No change | ABS warps badly |
| Annealing **packed in plaster or salt** | Same gains as above | Same as plain annealing | **Under 1% change** |
| **Remelting** packed in powder salt or plaster (about 180–210 °C, above melting) | Like the base material | **Layers fuse: upright parts reach about flat-printed strength** | Small changes, matte porous skin |

## Why annealing changes PLA

![Animation: free-standing PLA shrinks and warps in the oven while a part packed in salt keeps its shape](images/annealing-warp.gif)

Plastic leaves the nozzle and is cooled by the fan almost instantly, so the polymer chains freeze in a tangled, **amorphous** state. PLA can reorganise into a partly **crystalline** structure if you hold it above its glass transition (about 55–60 °C) but below its melting point (roughly 150–180 °C). That needs three things:

- **Temperature.** The lower the temperature, the longer it takes.
- **Time.**
- **Nucleation points**, such as impurities and pigments.

Ordered chains pack more tightly, like folded T-shirts compared with a heap. So the part gets denser and **shrinks**. Clear PLA also turns cloudy, which is a visible sign that it has crystallised. At the same time, **internal stress** from printing relaxes. Together these explain the shape change: parts shrink in X/Y and grow in Z. In one test a 50 mm part came out about 45 mm wide and 55 mm tall.

PETG and ABS can't crystallise this way. Annealing them only relieves stress, so their heat resistance doesn't improve.

## Heat resistance

![Bar chart: softening temperature as printed vs annealed for PLA, high-temp PLA, PETG and ABS](images/heat-resistance.png)

CNC Kitchen laid strips across an 80 mm gap with a small weight on each, then raised the oven temperature in 10 °C steps. Each set had one strip as printed and one annealed at 110 °C for 30 min.

- **PLA:** failed at about 60 °C as printed. Annealed, it held to about 160–170 °C, across four brands and colours.
- **High-temp (annealable) PLA:** failed at 55 °C as printed, but annealed it held to 180 °C. It shrank only 0.2%, against almost 8% for one black PLA.
- **PETG** failed at about 80 °C and **ABS** at about 110 °C, annealed or not.

> **Read these as "keeps its shape under a light load", not a design rating.** The weight was tiny. Standard heat deflection tests use much higher loads, and the numbers drop accordingly. For example, Polymaker's annealable HT-PLA lists about 72 °C at 1.8 MPa and 107 °C at 0.45 MPa after annealing, with a Vicat softening point of about 155 °C. Every plastic also gets gradually softer as it warms; annealed PLA just does it more slowly. Design with a margin.

## Strength: annealing doesn't fuse layers

In the PLA test, CNC Kitchen annealed at 100 °C for 45 minutes, then let the parts cool slowly in the oven:

- **Flat tensile bars:** 63.5 → 68.2 MPa (+7.5%). Stiffness barely changed, about +7% in an earlier test.
- **Flat hooks:** 75 → 87 kg (+16%). The hook also shrank, which shortened the lever arm and flatters the result a little.
- **Upright hooks (layer adhesion):** 42 kg before and **42 kg after**, still breaking between layers. Annealing at 140 °C and 180 °C (in sand, so the parts didn't melt away), and a 5 h stress relief at 55 °C first, changed nothing. The stress relief did reduce warping.
- **Impact strength:** unchanged. The annealed parts weren't more brittle.

**Dual-material filament.** A research paper suggested filament with a polycarbonate core inside an ABS shell. The idea: anneal between ABS's and PC's glass transitions, so the PC skeleton holds the shape while the ABS layers fuse. CNC Kitchen made the filament on a tool-changer and annealed at 130 °C for 112 h. Results:

- The **PC core did stop warping**: changes of 0–2%, while plain ABS grew about 20% in Z.
- The layers **did not fuse**.
- The dual filament had the best impact strength as printed, better than ABS or PC on their own.

## Warp-free annealing

![Diagram: free part shrinks 10% in X/Y and grows 10% in Z; packed part changes under 1%](images/anneal-warp.png)

Free-standing parts warp unevenly, so you can't fix it by scaling the model up. Ways to limit it:

1. **Leave the part on the build plate**, supports and all, so at least the base stays flat.
2. **Pack it** in a medium that holds its shape:
   - Loose sand helped only a little.
   - **Compacted powder salt** or a **plaster cast** held parts within about 1%.
3. **Use an annealing-grade PLA** made to shrink very little.
4. **Stress-relieve first** at just below the glass transition, which reduced warping in one test.
5. Ramp up slowly, and **let the parts cool in the oven**.

## Remelting: real layer fusion

The method that *did* fuse layers was going **above the melting point** while the part is held in a mold. The plastic flows and heals the layer boundaries, and the packing keeps the shape. Two variants were tested.

### Plaster cast (PLA and PETG, up to 200 °C)

![Bar chart: PETG upright hooks 36 kg as printed vs 100 kg plaster-annealed vs 106 kg flat; PLA weaker after](images/plaster-hooks.png)

- **PETG fully remelted.** Upright hooks rose from 36 to **100 kg**, almost the 106 kg of flat-printed hooks. They tore or yielded instead of snapping between layers. Upright tensile bars went from 30 to 41 MPa, against 53 for flat bars.
- **PLA got about 30% *weaker*** and still broke between layers. It crystallised during the slow heating, so it never really flowed. Pushing hotter turned it into a brittle mess. On the plus side, PLA in plaster annealed **without any warping**.
- **Process lessons:**
  - Mix the plaster runny so bubbles rise on their own. Vacuum degassing separated the mix.
  - Work in small batches; large ones heat up as they cure.
  - **Dry everything thoroughly** before heating. Trapped water boils and cracks the cast, and moisture makes PETG brittle. In the test, 36 h at 50 °C wasn't quite enough. Weigh the casts until the weight stops changing.
  - Above about 150 °C the gypsum turns back into plaster. Crumble off what you can dry, then brush off the rest under running water. Wear gloves.

### Powder salt (PLA, PLA+, PETG, ABS)

![Bar chart: upright strength as printed vs remelted vs flat for PLA, PLA+, PETG and ABS](images/salt-remelt-strength.png)

Results at 200 °C, switched off once the core reached 190 °C:

- **PLA, PLA+ and PETG** upright samples reached **about the strength of flat-printed parts**. Fracture surfaces were uniform, with no visible layer lines.
- **PLA+** lost some ductility.
- A PETG spool that had been open longer came out brittle, which suggests moisture.
- **ABS** layer adhesion rose by about 150%, to roughly 90% of its flat strength.
- Dimensions changed by **less than 1%**. Threads needed force to assemble, because the porous skin makes outer and inner threads slightly bigger.

**How to do it**

1. **Print 100% solid.** Any infill gaps become holes, because the molten plastic flows into them.
2. **Use powder salt**, not table salt or sand. Its fine, sharp grains compact into a solid block that holds the shape.
   - Grind your own in short bursts in a strong blender. CNC Kitchen used 300–400 g batches for 30 s, and finer is better.
   - People have wrecked coffee grinders doing this.
   - Salt dust rusts tools nearby, so vacuum it up, and wear gloves.
3. **Pack it in a tall metal container.** CNC Kitchen used about 2.2 kg of salt for a 1.5 L container.
   - Put down a base layer, then place the parts with gaps between them.
   - Tap the container so salt flows into every detail.
   - Compact it **in stages** as you fill (doing it only at the end caused flashing).
   - A tall layer of salt, or a weight on top, keeps the top surface from moving.
4. **Heat with a probe in the salt.** Salt insulates, so the core lags far behind the oven:
   - In an oven without a fan set to 210 °C, the core took more than 4 h to get close.
   - In a fan oven it took about 2 h.
   - Switch off when the core is within about 10 °C of the set temperature.
   - 180–210 °C was enough for PLA and PETG. ABS needed at least 190 °C.
   - At 230 °C, ABS smelled and browned. Its strength was fine, but avoid overcooking.
5. **Cool overnight in the salt**, brush the part off, and dissolve the remaining salt in water. The surface comes out matte and slightly porous; finer salt gives a better finish.

Open questions from the tests: impact strength after remelting, nylon and carbon-fibre materials, and whether other packings (talc, foundry sand) work as well.

## Practical tips

- **Pick the right goal.**
  - Need **heat resistance** in PLA? Anneal, ideally an annealing-grade PLA, packed or left on the plate.
  - Need **strong layers**? Annealing won't help. Use [orientation](../../design-for-printing/print-orientation-strength/README.md), [layer-adhesion settings](../../print-quality/layer-adhesion/README.md), or remelting for a few critical parts.
  - Need both and a stable shape? Consider an [engineering filament](../../materials/engineering-filaments/README.md) instead.
- **Use a dedicated oven** (a cheap convection toaster oven works) with a separate thermometer. Ovens overshoot when heating up. CNC Kitchen stopped one heat test early rather than bake bread afterwards in a plastic-smelling oven.
- **H2C / H3C:** the heated chambers reach about 65 °C, which is fine for printing but too cool to anneal. The AMS dryers don't get hot enough either: up to 65 °C on the AMS 2 Pro, and 85 °C on the H3C's AMS 3H. Anneal in a separate oven. To anneal parts still on the build plate, check your plate's maximum temperature first.
- **Print for remelting** with 100% infill. Leave a little extra size or clearance on threads and fits, because the surface grows slightly porous.
- **Dry the filament** before printing parts you plan to remelt, especially PETG. See [drying and storing filament](../../materials/drying-and-storing-filament/README.md).

## Related

- [PLA variants](../../materials/pla-variants/README.md): annealing warp varied a lot by PLA colour.
- [Engineering filaments](../../materials/engineering-filaments/README.md): annealing carbon-fibre nylon to stop creep.
- [Print orientation for strength](../../design-for-printing/print-orientation-strength/README.md)

## Sources

- CNC Kitchen, *What's the temperature resistance of annealed PLA, PETG and ABS?* (2017): [notes](../../../sources/youtube/2017-06-24-cnc-kitchen-annealed-heat-resistance.md)
- CNC Kitchen, *Strong 3D prints through ANNEALING, but... Part 1: PLA* (2019): [notes](../../../sources/youtube/2019-09-28-cnc-kitchen-annealing-pla.md)
- CNC Kitchen, *PC-Core ABS - WARP-FREE annealing with Ingenious Dual-Material Filament* (2020): [notes](../../../sources/youtube/2020-07-18-cnc-kitchen-pc-core-abs.md)
- CNC Kitchen, *Triple (x3) your Layer Strength by Annealing 3D Prints in Plaster!* (2020): [notes](../../../sources/youtube/2020-09-19-cnc-kitchen-plaster-annealing.md)
- CNC Kitchen, *The STRENGTH of 3D prints REMELTED in SALT* (2020): [notes](../../../sources/youtube/2020-10-24-cnc-kitchen-salt-remelting.md)
- Polymaker, [HT-PLA technical data sheet](https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/pla/ht-pla) (heat deflection and Vicat values).
- 3D-Fuel, [High Heat PLA technical data sheet](https://assets.tequipment.net/assets/1/26/Technical_DataSheet_High_Heat_PLA.pdf) (PLA melt range 165–180 °C).
