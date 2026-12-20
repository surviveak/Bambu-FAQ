---
title: "Smoothing, solvents and coatings: looks vs strength"
category: finishing
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/youtube/2019-06-15-cnc-kitchen-vapor-smoothing-strength.md
  - ../../../sources/youtube/2019-12-21-cnc-kitchen-glue-and-carbon-fibers.md
  - ../../../sources/youtube/2020-03-28-cnc-kitchen-ipa-and-strength.md
  - ../../../sources/youtube/2022-08-20-cnc-kitchen-solvent-every-layer.md
updated: 2026-12-19
---

# Smoothing, solvents and coatings: looks vs strength

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Solvents and coatings are great for **looks**. They give glossy surfaces, hide layer lines and seal parts. A common hope is that they also make prints **stronger** by filling the notches between layers or "gluing" the layers together. CNC Kitchen tested four versions of that idea. None of them fixed weak layer adhesion, and some made parts weaker.

| What was tried | Effect on strength |
|---|---|
| Acetone vapor on ABS | Flat parts **−17%**, upright +9% (still broke between layers) |
| IPA vapor on PolySmooth (PVB) | No significant change |
| 48 h soak in 70% IPA (disinfecting) | From no change (PP, HIPS, PC) to **−40%** (TPU) |
| Acetone brushed on every ABS layer while printing | Upright strength **fell from 19 to 6 MPa** |
| CA glue coating | Flat +10%, upright unchanged |
| Epoxy coating | Flat unchanged, upright **−7%** |
| Epoxy + continuous carbon fibre along the load | Upright **+30%** |

![Cross-section: smoothing fills notches only at the surface; layer interfaces inside stay weak](images/surface-only.png)

The reason is the same in every case. Solvents and coatings reach only a thin outer skin. The weak bonds between layers inside the part stay as they were.

## Vapor smoothing

![Animation: layer bumps flatten in solvent vapor, then fine details soften if left too long](images/vapor-smoothing.gif)

**Which material, which solvent**

- **ABS, ASA (and HIPS):** acetone.
- **PVB (sold as PolySmooth):** isopropyl alcohol (IPA). It prints much like PLA. It's easier and safer to smooth than ABS because IPA is less volatile.
- **PLA:** needs nasty solvents, such as chloroform, that are hard to get and unsafe at home. Sand and coat PLA instead (see [hard stone or plaster finish](../hard-stone-finish/README.md)).

**How it was done in the tests**

- **ABS:** a container with acetone-soaked towels sat on a printer bed at about 60 °C. The parts were hung inside, not touching each other, for about an hour. Smoothing carried on for a while after the parts came out, so remove them a little early.
- **PolySmooth:** 40 minutes in an ultrasonic mist smoother (a rotating platform in an IPA mist) with 99% IPA. Spraying with IPA also works.
- **Wait before using the part.** It stays tacky until the solvent evaporates. Give it about a day for looks, and longer before loading it. The test parts were stored for 3 weeks before testing.

![Bar chart: vapor smoothing hook loads for ABS and PolySmooth, flat and upright](images/vapor-smoothing-strength.png)

**Results**

- **ABS flat hooks dropped from 340 to 281 N** (about −17%), although their size didn't change. The acetone may have damaged the ABS, or some was still trapped inside after 3 weeks.
- **ABS upright hooks went from 175 to 191 N** (+9%). They still broke between layers, and the acetone hadn't soaked in deeply.
- **PolySmooth** was unchanged within the scatter: flat 527 vs 505 N, upright 188 vs 183 N.

**Safety: use the cold method.** Acetone has a flash point of about −20 °C. Its vapor is flammable at 2.5–12.8% in air, and because it's heavier than air it collects at floor level. The safer way to work:

- Skip the heated bed. Line a **glass** jar with acetone-damp paper towels, stand the part on a small platform so it doesn't touch them, and close the lid.
- Check every 15–20 minutes. 30–60 minutes is typical at room temperature.
- Work outdoors or with exhaust ventilation, away from any ignition source. Wear nitrile gloves and eye protection.
- Don't do this inside a printer's enclosure, and never inside a heated chamber.

## Disinfecting with isopropyl alcohol

During 2020, many people printed door openers and face shields and wanted to know whether wiping them with disinfectant would weaken them. CNC Kitchen soaked 10 materials in 70% IPA for **48 hours**, far longer than a wipe, to exaggerate any effect.

![Bar chart: strength change after 48 h in 70% IPA for 10 materials](images/ipa-soak.png)

- **Barely affected:** PP, HIPS, PC, ASA and PLA. PLA's upright bars were unchanged at about 35 MPa.
- **Noticeably weaker but still usable:** PETG (−14%, upright −7%) and PA12 (−13%).
- **Most affected:**
  - **ABS** lost 21% flat, and its upright bars lost more than half (18 → 8 MPa).
  - **Standard resin** lost 26%.
  - **TPU** went from about 50 to 30 MPa and got softer. It also gained 6% in weight and grew longer.
- **Weight gain** was under 1% for most materials (PETG +0.16%). Resin gained 2%.

Each material had only one flat sample, so treat small differences as noise. The video makes no claim about how well this disinfects anything. FDM surfaces, with their layer lines and pores, are hard to clean properly. Standard resin isn't suitable for medical use because of outgassing and skin-allergy risks.

## Brushing solvent on every layer

If acetone glues broken LEGO bricks back together, could brushing acetone onto each ABS layer before printing the next one fuse the whole part? The test used a layer-change pause script: park the head, brush, then resume. It took 2–3 hours per set of samples.

![Bar chart: ABS upright strength 19 MPa normal, 17 MPa glued, 6 MPa with acetone on every layer](images/acetone-every-layer.png)

- **A single acetone joint works.** Broken samples glued back together reached 17 MPa, about the same as normal layer adhesion. Two of three broke *beside* the joint.
- **Brushing every layer failed.** On a warm layer the acetone boils off. If it soaks in, the next hot layer makes it **foam**. The print needed full fan and only 80–85% flow to work at all. Strength fell to **6 MPa**, about 15% of a flat-printed part. Hooks stayed at 6 kg.
- **PVB with IPA** printed more cleanly but came out soft and still didn't beat normal layer adhesion. Even two days in a dehydrator didn't fully recover it.
- **Verdict:** it's tedious, it doesn't work, and it puts flammable solvent right next to a hot nozzle. **Don't do this**, especially not in a heated chamber.

## Glue coatings and continuous fibres

Hooks made from a tough PLA blend were coated with thin CA glue, medium CA glue, or 15-minute epoxy. One extra set had carbon-fibre rovings embedded in epoxy.

![Bar chart: hook loads for no coating, CA glues, epoxy, and epoxy with carbon fibre](images/coatings-strength.png)

- **CA glue:** flat hooks gained about 10% (53 → 58–59 kg). Upright hooks were unchanged, so even thin CA didn't soak far enough into the layer gaps to matter. The fumes irritated the eyes, so ventilate.
- **Epoxy:** the brittle coating **cracked audibly** before the part failed. Flat hooks showed no gain, and upright hooks were **7% weaker**. The cracks probably acted as stress risers and set off failure in the plastic.
- **Continuous carbon fibre along the load direction:** upright hooks went from 24.4 to **32 kg (+30%)**. They broke where the reinforcement ended, so a better layout could do more. Fibres wrapped *around* the part (the worst direction) added only what the extra material would.

Laying long fibres yourself means you can orient them in any direction, not just along the print layers. It's messy, but it's the only coating-type method here that added real strength.

## Practical takeaways

- **Smooth for looks or sealing, not strength.** For strength, fix the print itself: [orientation](../../design-for-printing/print-orientation-strength/README.md), [layer-adhesion settings](../../print-quality/layer-adhesion/README.md), [walls and infill](../../design-for-printing/infill-and-walls/README.md), or [remelting](../annealing-and-remelting/README.md).
- **Expect an ABS part to lose some strength** after acetone smoothing. Size critical ABS parts with margin, or use ASA, which held up better in the IPA test.
- **For parts you'll disinfect often**, choose PP, PC, PLA or ASA. Avoid ABS, TPU and standard resin.
- **H2C / H3C:** the enclosed, heated chamber makes ABS and ASA easy to print for smoothing. Do the smoothing outside the printer, with the cold method. Dry PVB like other filaments before printing (see [drying and storing filament](../../materials/drying-and-storing-filament/README.md)).

## Related

- [Hard stone or plaster finish](../hard-stone-finish/README.md): coatings that hide layer lines on PLA.
- [Annealing and remelting](../annealing-and-remelting/README.md): the one post-process that did fuse layers.
- [PLA vs PETG vs ASA compared](../../materials/pla-petg-asa-compared/README.md)

## Sources

- CNC Kitchen, *Stronger 3D prints with Vapor Smoothing?* (2019): [notes](../../../sources/youtube/2019-06-15-cnc-kitchen-vapor-smoothing-strength.md)
- CNC Kitchen, *STRONGER 3D Prints with GLUE? (and CARBON FIBERS)* (2019): [notes](../../../sources/youtube/2019-12-21-cnc-kitchen-glue-and-carbon-fibers.md)
- CNC Kitchen, *Does 70% IPA reduce the strength of 3D prints?* (2020): [notes](../../../sources/youtube/2020-03-28-cnc-kitchen-ipa-and-strength.md)
- CNC Kitchen, *Perfect Layer Adhesion if you Brush Solvent onto every Layer of your Print?* (2022): [notes](../../../sources/youtube/2022-08-20-cnc-kitchen-solvent-every-layer.md)
- QIDI Tech, [Acetone vapor smoothing for ABS: safety guide](https://qidi3d.com/blogs/print-lab/acetone-smoothing-abs-guide) (flash point, explosive range, cold vapor method).
