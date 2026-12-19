---
title: "PLA vs PETG vs ASA/ABS: strength, stiffness, toughness, heat and cold"
category: materials
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2020-02-01-cnc-kitchen-pla-petg-asa-compared.md
  - ../../../sources/youtube/2018-10-07-cnc-kitchen-most-rigid-material.md
  - ../../../sources/youtube/2018-03-04-cnc-kitchen-prints-at-minus-20c.md
  - ../../../sources/youtube/2022-06-04-cnc-kitchen-prints-vs-wood.md
updated: 2026-12-19
---

# PLA vs PETG vs ASA/ABS: strength, stiffness, toughness, heat and cold

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Which of the three everyday filaments should a part be printed in? CNC Kitchen's side-by-side tests answer it property by property. The short version: **there's no best material**. PLA is strongest and stiffest, PETG bends instead of snapping, and ASA/ABS takes heat and impact but needs a warm chamber to bond its layers.

![Animation: PLA, PETG and ASA bars carrying a weight in an oven as it heats up; PLA fails at 65 °C, PETG at 85 °C, ASA at 120 °C](images/heat-resistance.gif)

## The head-to-head (Prusament, 2020)

CNC Kitchen printed the same parts in Prusament PLA, PETG and ASA on a stock Prusa MK3S with stock settings and no enclosure. PLA ran at 215 °C with full fan, PETG at 250 °C with 30–50% fan, and ASA at 260 °C with 20% fan.

![Six small charts comparing PLA, PETG and ASA: flat hook, upright hook, stiffness, impact, oven failure temperature and cost per metre](images/pla-petg-asa-compared.svg)

What the numbers mean:

- **Strength:** PLA's flat-printed hook held 73 kg against 57 kg for ASA and 55 kg for PETG. PLA and ASA snapped suddenly. PETG never snapped; it just kept stretching, which makes PETG parts forgiving.
- **Layer adhesion:** printed upright, PLA kept 55% of its flat strength and PETG 46%. ASA kept only 29%. ASA, like ABS, wants a warm chamber and little fan. Even a ~30 °C enclosure gave its upright hooks 20% more strength. See [Layer adhesion](../../print-quality/layer-adhesion/README.md).
- **Stiffness:** PLA is the stiffest at 3300 MPa, ASA is at 2300 MPa, and PETG is the floppiest at 1900 MPa. (The video called PETG "70% of PLA"; the measured numbers work out to about 58%.)
- **Impact:** in a notched Izod test, ASA absorbed more than three times PLA's energy (18 vs 5 kJ/m²). PETG, despite its stretchy behaviour in slow tests, managed only 8.6 kJ/m². A material can be ductile under slow loads and still break easily when hit.
- **Heat:** loaded in an oven, PLA started to give at 60 °C and failed at 65 °C. PETG held to about 80 °C and failed at 85 °C. ASA softened at 110 °C and failed at 120 °C, hot enough for boiling water. (Bambu's own guidance puts PLA softening around 45 °C and PETG around 70 °C, so treat the oven numbers as the upper limit for a lightly loaded part.)
- **Print quality:** all three looked great when tuned. PETG strung slightly; ASA bridged worst but handled steep overhangs best, and showed a little more shrinkage.

> **Brand matters.** "PLA" on the label isn't one material. Additives and base resins differ, which is why there are $10 and $50 spools. Treat these numbers as typical for good filament, not guaranteed for yours.

## Stiffness ranking (2018)

When a part needs to stay rigid rather than just not break, look at **stiffness** (modulus), not strength. CNC Kitchen bent solid 120 × 12 × 4 mm bars on a home-made 3-point jig.

![Chart: bending modulus of PP, nylon, ABS, PETG, PLA, carbon-fibre PETG and nano-diamond PLA](images/stiffness-ranking.svg)

- **PLA is about 50% stiffer than ABS and PETG.** Annealed PLA came out a little stiffer still.
- **Filled materials win.** Carbon-fibre PETG was about twice as stiff as plain PETG, and a nano-diamond PLA reached almost 5000 MPa. These fillers only help along the print direction, so orient the part to suit.
- **Nylon and PP are flexible** (about 1000 and 300 MPa).
- Per gram, nylon moves up (it's light) and PETG drops behind ABS (it's dense).
- **Shape beats material.** Bending stiffness grows with the **cube** of thickness, so making a beam 25% thicker nearly doubles its stiffness. No filament swap does that.

## In the cold (−20 °C, 2018)

Will prints survive winter? CNC Kitchen chilled hooks and impact samples in an ice-salt bath to about −20 °C.

![Chart: hook failure loads at about 20 °C vs −20 °C for PLA, PC, PETG, nylon and ABS](images/cold-temperature-hooks.svg)

- **Every material got stronger** in the hook test; PLA went past 100 kg.
- **But they got more brittle.** PETG stretched less and then shattered. Polycarbonate's impact energy roughly halved, and nylon's dropped from 36% to 25%. ABS barely changed.
- Conclusion: none of them changed character at −20 °C, so parts stay usable. Brittle parts give less warning before they break, though, and colder climates will push this further.

## How do prints compare with wood? (2022)

![Chart: bending strength and strength per weight for PLA, PETG, plywood, spruce, OSB, MDF, balsa and particle board](images/prints-vs-wood.svg)

- **Solid PLA was the strongest** bending bar (91 MPa), just ahead of birch plywood (88 MPa). Solid PETG matched spruce (72 MPa).
- **Per weight, wood wins easily.** Prints are dense (about 1.2 g/cm³ solid), so spruce, balsa and plywood come out far ahead.
- **Wood is also much stiffer:** spruce and plywood were more than twice as stiff as PLA or PETG. Even balsa was close to solid PETG.
- **Prints are more predictable.** Wood scattered more, and hooks cut across the grain failed early: spruce hooks broke at the lug at only 20 kg. Plywood (83 kg) was the best wood for complex shapes. Solid PLA hooks reached 131 kg, and 30% infill still held 71 kg.
- Particle board and MDF are fillers, not structural materials.

## Which one should you pick?

| You need… | Pick | Why |
|---|---|---|
| Strong and stiff, indoors, easy printing | **PLA** | Highest strength and stiffness of the three, best layer bonding, no smell. Fails above about 60 °C. |
| A part that bends instead of snapping (clips, brackets that get abused slowly) | **PETG** | Yields and stretches before failing. Good up to about 80 °C. Floppier and denser than PLA. |
| Heat, sunlight or knocks (car interior, outdoors, machine parts) | **ASA** (or ABS) | Takes about 110 °C, best impact toughness, UV-resistant (ASA). Print it in a warm chamber with little fan for layer strength. |
| Maximum stiffness | Carbon- or glass-filled filaments, or just a thicker section | Fillers roughly double stiffness along the print direction. |
| Light and stiff | Rethink the design (ribs, thicker walls, plywood?) | Prints are heavy for their stiffness. |

CNC Kitchen's own picks: PLA for most things; PETG when you need more toughness and heat resistance without the smell of ASA; ASA for hot or demanding jobs. For a drone frame, the video suggests PLA or ASA, not PETG, because PETG is heavy for its strength and stiffness and barely tougher than PLA under impact.

### On the H2C

- **ASA/ABS:** use Bambu's ABS/ASA profiles with chamber heating on. In CNC Kitchen's test, even a 30 °C box added 20% layer strength, and the H2C's active chamber goes much hotter. Keep the part fan low on strength-critical parts.
- **PLA/PETG:** keep chamber heating **off** and the door or lid as the profile says. A hot chamber softens these filaments in the extruder and causes clogs.
- Dry PETG and ASA before printing; both pick up moisture. See [Drying and storing filament](../drying-and-storing-filament/README.md).

## Related

- [Layer adhesion](../../print-quality/layer-adhesion/README.md): temperature, fan and chamber effects on strength.
- [Clear PETG](../clear-petg/README.md)
- [Infill and walls](../../design-for-printing/infill-and-walls/README.md)

## Sources

- CNC Kitchen, *The best 3D printing material? Comparing PLA, PETG & ASA (ABS)* (2020): [notes](../../../sources/youtube/2020-02-01-cnc-kitchen-pla-petg-asa-compared.md)
- CNC Kitchen, *Which is the most rigid 3D printing material?* (2018): [notes](../../../sources/youtube/2018-10-07-cnc-kitchen-most-rigid-material.md)
- CNC Kitchen, *3D prints at low temperatures* (2018): [notes](../../../sources/youtube/2018-03-04-cnc-kitchen-prints-at-minus-20c.md)
- CNC Kitchen, *Strength test: 3D prints vs wood* (2022): [notes](../../../sources/youtube/2022-06-04-cnc-kitchen-prints-vs-wood.md)
- Bambu Lab Wiki, [Chamber temperature](https://wiki.bambulab.com/en/software/bambu-studio/chamber-temperature) and [X1E chamber temperature guide](https://wiki.bambulab.com/en/x1/manual/X1E-chamber-temp-guide) (PLA and PETG softening temperatures).
