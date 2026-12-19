---
title: "Engineering filaments: PC Blend, PCTG and carbon-fibre nylon"
category: materials
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2021-06-12-cnc-kitchen-prusament-pc-blend.md
  - ../../../sources/youtube/2021-05-29-cnc-kitchen-pctg.md
  - ../../../sources/youtube/2025-08-16-cnc-kitchen-carbon-fiber-nylon.md
updated: 2026-12-19
---

# Engineering filaments: PC Blend, PCTG and carbon-fibre nylon

[← Techniques](../../README.md) · [Repo home](../../../README.md)

When PLA, PETG and ASA run out of heat resistance or toughness, these are the next step up. CNC Kitchen's tests show what each one is good at, and the catches that datasheets don't mention: nylon changes properties as it absorbs water and creeps under constant load, and nozzle material can change layer strength.

![Animation: a carbon-fibre PA6 bar bending further under the same load as its moisture content rises from 0 to 3%](images/cf-nylon-moisture.gif)

![Chart: softening and failure temperatures for PLA, PCTG, PETG, ASA, PC Blend, CF-PA12 and CF-PA6](images/heat-resistance-ladder.svg)

## Quick picks

| Material | Strengths | Watch out for | Heat (oven test) |
|---|---|---|---|
| **PCTG** | Very good layer adhesion (about 75–80% of flat strength), tough (24 kJ/m², like ABS), glossy, barely warps | Soft (1600 MPa, floppier than PETG); needs ~270 °C and an all-metal hotend | ~80 °C, like PETG |
| **PC Blend** (Prusament) | Strongest flat strength in CNC Kitchen's tests so far (68–71 MPa), tough (27 kJ/m²), barely bothered by moisture | Warps on big parts; 275 °C nozzle and 115 °C bed; contains BPA, so ventilate | Soft at 110 °C, failed at 125 °C |
| **CF-PA12** | Strong (~120 MPa dry), stiff, stable when damp, low warp | Costs more than PA6; creeps like PLA | Soft at 160 °C, failed at 170 °C |
| **CF-PA6** | Strongest and stiffest when dry (140 MPa, about 2× PLA's stiffness), hugely tough when damp, cheapest nylon | Loses ~2/3 of its stiffness when it absorbs water; creeps unless annealed | Soft at 195 °C, failed at 205 °C |

## PCTG

PCTG is a copolyester like PETG, not polycarbonate. CNC Kitchen tested Essentium's (2021).

- **Settings:** 270 °C nozzle and 30% fan on 85 °C powder-coated PEI. Glue on smooth PEI didn't hold well. With no fan at all, bridges and overhangs were ugly; from 25% fan they looked good.
- **Quick strength check:** snap the spikes off a temperature or fan tower by hand. Hot (270–280 °C) and low-fan spikes only bent, while cooler or windier ones snapped.
- **Results:** 48–51 MPa printed flat, very ductile. 38 MPa printed upright (40 MPa with 10% fan). Hooks held 58 kg flat and 36 kg upright. Impact was 24 kJ/m², but only 1.5 kJ/m² when printed upright.
- **Verdict:** not truly isotropic, as some marketing claims, but among the best layer adhesion measured in the series. It's better than PETG in almost every way, at a reasonable price. Keep it very dry, print it hot, and use little fan.

## PC Blend

Polycarbonate blended with other polymers so it prints on open machines (Prusament PC Blend, 2021; supplied free by Prusa).

- **Moisture:** a spool left open for a year printed almost as well as a dried one, with only slightly more stringing.
- **The nozzle surprise:** after switching to a hardened-steel nozzle (needed for the CF version), layer strength dropped from 35 to 25 MPa. Reprinting with brass raised it to about 43 MPa, 73% more, with slightly heavier parts. Steel conducts heat worse than brass, which may be why, but that wasn't confirmed.

![Chart: PC Blend upright strength: undried brass 35 MPa, dried steel 25 MPa, dried brass about 43 MPa](images/pc-blend-nozzle.svg)

- **Other numbers:** bending modulus 2200 MPa (a bit above PETG), hooks held 74–77 kg flat, and impact was 27 kJ/m².
- **H2C note:** the H2C's induction hotends use hardened-steel nozzles (all except the 0.2 mm, which is stainless). If layer strength matters, **print a bit hotter** than the brass-nozzle profile suggests, and test.

## Carbon-fibre nylon (PA6 and PA12)

The motivation came from real failures: a CF-PA6 CPU-cooler bracket sagged within hours, and a Voron 0 frame in CF-PA6 needed its screws retightened daily. This 2025 study, sponsored by Sunlu, tests the two catches.

**What the numbers mean:**
- *PA6* and *PA12* name the polyamide (nylon) type; the number is the carbon atoms in its building block. PA6 is cheaper, heavier and much more moisture-sensitive than PA12.
- **Creep** means slow, permanent deformation under a constant load, even one well below the breaking strength.

### Printing it

- **The fibres make it easy.** Plain nylon warps badly, but CF nylon prints almost like PLA, even on open printers. (That's also why high-end PEEK and PPS filaments come carbon-filled.)
- Use a **hardened nozzle**; brass wears out within a few prints. Run about 280 °C and use an adhesive on PEI.
- **Dry it before printing**, and print from a dry box.

### Water changes everything (for PA6)

Samples were conditioned for 3 days at ~75% humidity and 35 °C, using a box with saturated salt solution. PA6 took up about 3% water and PA12 about 0.7%.

![Chart: retained stiffness, strength and impact toughness after moisture conditioning, PA12 vs PA6](images/cf-nylon-moisture.svg)

- **PA6 lost about two-thirds of its stiffness** (deflection went from 0.7 mm to about 2 mm) and kept only 56% of its strength. Annealing helped only a little (41% of stiffness kept).
- **But it got much tougher:** impact energy more than tripled, to polycarbonate levels. Water acts as a plasticiser.
- **PA12 barely changed** (about 15% weaker, same stiffness).
- **Takeaway:** a freshly printed CF-PA6 part is not the part you'll have in a month. Condition test parts before trusting the numbers, or use PA12.

### Creep and annealing

- In a bolted-block test (M4 at 0.8 N·m), **unannealed PA6 needed retightening almost daily**. PA12 needed it once in half a week, similar to PLA and ASA. A PLA+ sample crept too.
- **Annealing fixes PA6's creep:** 8 h at 110 °C (check your filament's datasheet) brought it close to other plastics. The fibres keep parts from warping during annealing: under 0.5% change, against more than 10% for PLA.
- In a bending-spring test at only 25% load, everything crept, PLA included; annealed PA6 crept least.
- Annealing did not change the heat resistance of these Sunlu filaments.

**Verdict:** use PA6 for maximum heat resistance and toughness if you anneal it and accept the moisture changes. PA12 is the predictable one. For frames under constant load, the video recommends fibre-filled ASA or PC instead.

### On the H2C

- The H2C reaches nylon temperatures with hardened nozzles and a heated chamber. Bambu's profiles for PA and PC turn chamber heating on by default.
- **Anneal in a filament dryer** that reaches the datasheet temperature, or in an oven.
- **Store and print from the AMS with fresh desiccant**, and dry first.

## Related

- [Drying and storing filament](../drying-and-storing-filament/README.md)
- [PLA vs PETG vs ASA/ABS](../pla-petg-asa-compared/README.md)
- [Layer adhesion](../../print-quality/layer-adhesion/README.md)
- [Threads and heat-set inserts](../../design-for-printing/threads-and-inserts/README.md): creep matters for bolted joints too.

## Sources

- CNC Kitchen, *Prusament PC Blend: the strongest material I tested!* (2021): [notes](../../../sources/youtube/2021-06-12-cnc-kitchen-prusament-pc-blend.md)
- CNC Kitchen, *PCTG: the isotropic 3D printing filament?* (2021; filament from Essentium): [notes](../../../sources/youtube/2021-05-29-cnc-kitchen-pctg.md)
- CNC Kitchen, *Everyone gets this wrong when 3D printing carbon fiber nylon* (2025; sponsored by Sunlu): [notes](../../../sources/youtube/2025-08-16-cnc-kitchen-carbon-fiber-nylon.md)
- Bambu Lab, [H2C induction hotend](https://jp.store.bambulab.com/en/products/h2c-induction-hotend-right) (nozzle materials).
- Bambu Lab Wiki, [Chamber temperature](https://wiki.bambulab.com/en/software/bambu-studio/chamber-temperature) (chamber heating on by default for PC and PA).
