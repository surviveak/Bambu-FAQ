---
title: "PLA variants: PLA+, tough PLA, colour and foaming LW-PLA"
category: materials
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2020-08-16-cnc-kitchen-how-much-stronger-pla-plus.md
  - ../../../sources/youtube/2018-08-24-cnc-kitchen-tough-pla-strongman.md
  - ../../../sources/youtube/2023-01-31-cnc-kitchen-color-vs-strength-pla.md
  - ../../../sources/youtube/2020-02-15-cnc-kitchen-lw-pla-foaming.md
updated: 2026-12-19
---

# PLA variants: PLA+, tough PLA, colour and foaming LW-PLA

[← Techniques](../../README.md) · [Repo home](../../../README.md)

"PLA" covers a family of filaments. CNC Kitchen tested four kinds of variation: modified "PLA+" and "tough" PLA, the effect of colour alone, and a foaming lightweight PLA. The short answers:

- **PLA+ isn't stronger. It's tougher.** It bends before breaking and survives impacts, but it's weaker and floppier under slow loads, and no more heat resistant.
- **Colour changes strength** by up to 15% in the print plane and up to 50% between layers. Matte and specialty finishes were the weakest.
- **Foaming LW-PLA** lets you dial density down to under half, but strength and stiffness fall faster than the weight.

![Animation: LW-PLA lines swelling with gas bubbles as nozzle temperature rises from 205 °C to 250 °C](images/lw-pla-foaming.gif)

## PLA+ and tough PLA

Modified PLAs ("PLA+", "Tough PLA", "Impact PLA", even "Eco ABS") blend PLA with modifiers such as elastomers or acrylic polymers. CNC Kitchen compared Polymaker's plain PolyLite PLA with its modified PolyMax PLA (2020), and earlier tested AzureFilm Strongman (2018).

![Six small charts comparing regular PLA and PLA+: tensile flat and upright, stiffness, hooks flat and upright, impact](images/pla-vs-pla-plus.svg)

- **Static strength goes down.** PolyMax reached 43 MPa against 57 MPa for plain PLA, and its hook held 48 kg against 72 kg. Strongman was about 20% weaker than standard PLA.
- **It yields instead of shattering.** The modified PLAs stretched and stress-whitened like ABS, and the PolyMax hook bent without breaking through. Plain PLA snapped without warning. Most real loads are at least a little dynamic, which is why makers call PLA+ "stronger".
- **Impact is far better:** about 4× plain PLA for PolyMax, and 2–3× for Strongman.
- **Stiffness drops:** 2200 MPa vs 3000 MPa (PolyMax), and about 2100 MPa for Strongman. That's in the range of PETG and ABS, so a PLA+ part flexes more.
- **Layer adhesion stayed good**, around 70–75% of the flat strength for all of them.
- **No extra heat resistance.** Both PolyLite and PolyMax failed at 65 °C, and Strongman softened at about 60 °C. Some modified PLAs with crystallisation additives may do better; check the datasheet.
- **Printing is a little easier:** PolyMax warped less and printed matte. Quality was otherwise the same.
- **It costs more:** PolyMax was about twice the price per kg, and other brands charge 5–40% extra.

**When it's worth it:** clips, cases and parts that get dropped or knocked, where a bend is better than a snap. The video's question: for that job, is PETG a cheaper alternative? It's tough, yields, and handles more heat (see [PLA vs PETG vs ASA](../pla-petg-asa-compared/README.md)). For stiff, strong brackets that are loaded slowly, plain PLA is better.

Strongman tuning, as a template for any new tough PLA: about 107% flow, a fan tower that settled on 85%, and a temperature tower that settled on 220 °C for layer adhesion.

## Colour changes strength

Ten colours of dasFilament PLA, all made from the same base pellets with only the colour masterbatch different, were printed with identical G-code on a Voron 2.4 (2023).

![Dot plot: flat and upright tensile strength for ten PLA colours](images/pla-color-strength.svg)

- **In the print plane**, the spread was 60–68 MPa. Matte black was weakest, and white and clear blue strongest (+15%).
- **Between layers**, the spread was much bigger: silver (31 MPa) and matte black (32 MPa) kept only about half their flat strength. Red (46 MPa) and white (45 MPa) kept about 70%.
- **No colour won everything.** Clear blue was strongest flat but poor between layers. Red bonded best but was the most brittle. Silver was weak between layers but twice as tough on impact.
- **Hooks**, which combine all of these, ranged from 72 kg (matte black) to 83 kg (blue), a 17% difference.
- **Annealing warp** also depended on colour. Silver, white and clear blue deformed 4–7%, while most others moved 10% or more, and natural moved 19%.

What to do with this:

- **Avoid matte, silk and other specialty finishes for load-bearing parts.** They were consistently weaker, and they tend to print less reliably too.
- **If a filament gives you trouble, try another colour** before giving up on the brand.
- **Don't treat colours as interchangeable** in a critical design. Test the colour you'll actually use, and expect bigger differences between brands than between colours.

> **About annealing.** The video described annealing (about 30 min at 100 °C, then slow cooling) as lifting PLA from about 60 °C to over 170 °C. That matches CNC Kitchen's own oven tests, but those used only a very light load. Under real loads the gain is much smaller. As a reference, Polymaker's datasheet for its annealable HT-PLA lists a heat deflection temperature (1.8 MPa load) of about 59 °C as printed and about 72 °C after annealing. Under a lighter 0.45 MPa load, the annealed value is about 107 °C, and the Vicat softening point is about 155 °C. See [Annealing and remelting](../../finishing/annealing-and-remelting/README.md). Real gains depend on the grade, and standard PLA crystallises less. It also explained the warping: printing traps stress in each layer, and heating releases it, so parts shrink in X and Y and grow in Z.

## Foaming lightweight PLA (LW-PLA)

ColorFabb LW-PLA contains a **blowing agent** that releases gas in a hot nozzle. The hotter you print, the more it foams, so you can **set density with nozzle temperature**. It's controlled foaming, with tiny even bubbles. It is not the same as wet filament.

How to tune it:

1. Print single-wall test parts across a temperature range. Below about 210 °C it behaves like normal PLA. Foaming starts around 215 °C and maxes out around 240–250 °C.
2. **Reduce flow as it foams**, or you'll over-extrude. Measure the wall thickness and adjust; repeat, because speed and flow also change the foaming. The tests reached a bit over 2× volume, about 44% density.
3. Expect **stringing on travel moves**. More retraction helps, but too much clogs: 2.5 mm was the limit on a Prusa MK3S.

![Line chart: tensile strength, stiffness and layer adhesion vs density for LW-PLA, all falling below the weight line](images/lw-pla-density.svg)

- **Properties drop faster than weight.** At 67% density it kept about half its strength and stiffness. At 44% density it kept about a quarter of both, and only about 13% of its layer adhesion. That's normal for foams (the Gibson–Ashby scaling laws describe it).
- **It stays tough.** Even foamed parts yielded rather than shattering, and upright impact samples absorbed similar energy at all densities.
- **Annealing didn't help**: hooks annealed at 100 °C for 1 h broke at the same loads, and upright parts warped.
- **Where it shines:** RC aircraft skins and other big, light, lightly loaded parts. Add stiffness with carbon rods or ribs. You can also vary temperature by height to make a dense/foamed sandwich.
- **On a multi-nozzle printer like the H2C**, an idea suggested in the video is printing a foamed LW-PLA skin with a solid PLA internal structure from the second nozzle.

## Related

- [PLA vs PETG vs ASA/ABS](../pla-petg-asa-compared/README.md)
- [Layer adhesion](../../print-quality/layer-adhesion/README.md)
- [Infill and walls](../../design-for-printing/infill-and-walls/README.md)

## Sources

- CNC Kitchen, *How much STRONGER is PLA+ really?* (2020): [notes](../../../sources/youtube/2020-08-16-cnc-kitchen-how-much-stronger-pla-plus.md)
- CNC Kitchen, *What is TOUGH PLA? Testing AzureFilm Strongman PLA* (2018; filament supplied by AzureFilm): [notes](../../../sources/youtube/2018-08-24-cnc-kitchen-tough-pla-strongman.md)
- CNC Kitchen, *Myth Busting: Color vs Strength in PLA* (2023): [notes](../../../sources/youtube/2023-01-31-cnc-kitchen-color-vs-strength-pla.md)
- CNC Kitchen, *ColorFabb Light-Weight, foaming PLA* (2020; filament supplied by 3DJake/ColorFabb): [notes](../../../sources/youtube/2020-02-15-cnc-kitchen-lw-pla-foaming.md)
- Polymaker, [HT-PLA technical data sheet](https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/pla/ht-pla) (heat deflection as printed and annealed).
