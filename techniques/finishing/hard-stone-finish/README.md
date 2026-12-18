---
title: "Hard stone or plaster finish"
category: finishing
printers: [any FDM]
slicers: []
sources:
  - ../../../sources/web/2026-12-18-ai-answer-dip-coatings.md
updated: 2026-12-18
---

# Hard stone or plaster finish

[← Techniques](../../README.md) · [Repo home](../../../README.md)

How to give an FDM print a hard, smooth shell that looks and feels like stone or plaster and stands up to handling. It also covers the lighter dip-on finishes, and why they don't get you there on their own.

## The problem

Bare prints show layer lines, feel like plastic, and scratch easily. Most "clear coat" advice only seals the surface. A stone or plaster look needs three things at once:

- **Enough material** to bury the layer lines, not just coat them.
- **An opaque, mineral look**, matte and slightly speckled, not glossy plastic.
- **A hard surface**, so it doesn't dent or scuff with a fingernail.

![Three tiers of coating: seal, fill, build](images/coating-tiers.svg)

## Pick a coating

Coatings fall into three tiers. Only the last one gives a stone or plaster result. The first two are still useful as a primer or a topcoat.

| Product | Tier | What it does | Hardness | Notes |
|---|---|---|---|---|
| **Minwax Polycrylic** (water-based) | Seal | Thin, clear, non-yellowing film | Soft film | Made for interior wood. Easy dip-and-hang. Hides little. |
| **Siraya Tech Aegis** Clear / Matte | Seal | Clear levels fine lines, Matte hides them visually | Soft film | Brush or spray. The Matte topcoat gives a velvet, non-glossy feel. |
| **UV resin**, brushed or dipped | Fill | Hard, glossy shell in minutes under UV | Hard | Shaded crevices and thick puddles stay tacky. |
| **Smooth-On XTC-3D** | Fill | Self-levelling 2-part epoxy, fills lines | 80 Shore D | Clear and glossy unless you add filler. |
| **XTC-3D + stone powder** | Build | Opaque, mineral-filled epoxy | 80 Shore D base | **Recommended starting point.** See below. |
| **Jesmonite AC100** | Build | Water-based acrylic/gypsum composite, real mineral | ~80 Shore D | Looks and feels most like real stone or plaster. Test adhesion first. |
| **Smooth-On Habitat Cast N Coat** | Build | Filled epoxy, cures "rock-hard" | 85 Shore D | Tan colour, long working time. Made for foam, wood and wallboard, so test on prints. |
| **2K high-build primer** | Build (spray) | Thick, hard urethane primer, sand smooth | Hard | Isocyanate hazard. See [Safety](#safety). |

Hardness figures are the manufacturers'. "Soft film" means thin enough that the plastic underneath still decides how dent-resistant the part is.

## Recommended methods

![Layer stack for a hard stone finish](images/stone-layer-stack.svg)

### 1. Filled epoxy: XTC-3D + stone powder (start here)

XTC-3D is made for 3D prints and won't melt them. Smooth-On lists PLA, ABS and resin/powder prints (PETG isn't listed, so test it). Smooth-On also allows fillers, up to an equal volume to Part A. Loading it with marble powder or talc turns the clear gloss into an opaque, stone-like shell that you can sand to a matte finish.

1. **Prep.** Sand the print with 120–220 grit to scuff it, then wipe off the dust.
2. **Pre-mix the filler into Part A.** Use fine marble powder (325 mesh) for stone or plaster, or talc for a smooth white plaster. Start at about half of Part A's volume. Never add more than Part A's volume.
3. **Add Part B.** The ratio is 2A:1B by volume (100A:42B by weight). Weigh it if you can. Mix in a plastic cup, never glass or foam.
4. **Brush on thin coats** with a foam or chip brush, under 0.4 mm (1/64 in) each. Spread it out quickly. In the cup, the pot life is only about 10 minutes, but a thin film stays workable for about 20 minutes.
5. **Recoat when "tacky hard"**, about 90 minutes later. Two coats is typical. It's tack-free in about 2 hours and fully cured in about 3.5–4 hours.
6. **Sand** the cured coat with 220–400 grit to knock back the gloss and reveal the stone texture. Wear a respirator while sanding.
7. **Texture, colour and seal** (see [Getting the stone look](#getting-the-stone-look)).

> **Don't heat-cure PLA.** Smooth-On's datasheet allows a fast cure at 60 °C (150 °F). That is right at the point where PLA softens, so let PLA parts cure at room temperature.

### 2. Real mineral: Jesmonite AC100

Jesmonite AC100 is a water-based, two-part acrylic and gypsum composite. Artists and designers use it for casting and surface finishes, and its maker gives a hardness of about 80 Shore D. There are pre-coloured "Stone Finish" kits too. Because it actually is a mineral coat, it gives the most convincing stone or plaster look and feel.

1. **Scuff and prime the print.** Jesmonite has no published guidance for coating plastic prints, so give it some tooth: 120–180 grit sanding, then a plastic adhesion primer.
2. **Mix a small batch** following Jesmonite's own ratio for AC100.
3. **Brush on a 1–2 mm "gel coat"** and let it get touch-dry. Then add a second coat if needed.
4. **Sand smooth**, or leave the brushed texture for plaster.
5. **Seal** with Jesmonite Acrylic Sealer. Dilute the first coat with 10–20% water.

**Test on a scrap print first.** A thick mineral coat on a smooth plastic part can crack or flake if the part flexes or the coat doesn't bond. This method suits rigid, chunky parts better than thin or flexible ones.

### 3. Hard epoxy for bigger parts: Habitat Cast N Coat

Habitat Cast N Coat is a filled epoxy. It mixes 1:1, has an 85-minute pot life, cures in 16 hours and reaches 85 Shore D. Thicken it with Habitat Folding Powder to brush it on vertical faces. The long working time makes it easier than XTC-3D on large pieces. It cures tan, so it has to be painted, and Smooth-On only lists foam, wood and wallboard, so test it on a print first.

### 4. Spray route: high-build primer, then stone paint

Sand the print, spray a high-build filler primer, then sand again and repeat until the lines are gone. Finish with paint or stone-texture spray. 2K (two-part) primers cure much harder than 1K rattle-can filler primers. Their hazard is much bigger too (see [Safety](#safety)). A 1K filler primer under a hard topcoat is the safer compromise.

## Getting the stone look

Hardness comes from the build coat. The look mostly comes from what goes on top:

- **Filler choice.** Marble powder gives a speckled stone look. Talc or calcium carbonate gives smooth plaster.
- **Texture.** While the coat is still soft, stipple it with a stiff brush or dab it with a sponge for a porous surface. Sanding after it cures gives a honed stone look.
- **Colour.** Tint the filled coat, or paint over it: a base colour, then a sponged darker tone, then a light dry-brush on the high points.
- **Seal.** A matte or satin sealer protects the paint. On Jesmonite, use Jesmonite's own sealer.
- **Start with a stone-filled filament** (for example, Formfutura StoneFil, which is 50% powdered stone). It gives a matte mineral surface even before you coat it. It's heavier and more brittle than plain PLA.

## Dip-on finishes (lighter option)

Thin water-based finishes like Polycrylic can be dipped. That's quick, but it won't give a stone shell. Use them to seal paint or to add sheen. Minwax recommends 3 coats with 2 hours between them, a light 220-grit sanding between coats, and 24 hours before normal use.

![Dipping a thin finish without drips](images/dip-workflow.svg)

1. **Hook the part** with wire through a hidden hole, so you never touch wet surfaces.
2. **Stir, don't shake.** Shaking traps bubbles that dry into the surface.
3. **Dip fully, then lift slowly.** Lifting slowly lets the excess drain back into the can.
4. **Wick the bottom drip.** After about a minute, touch the hanging drop with a dry foam brush or paper towel.

Don't dip in XTC-3D or other epoxies. The mass in a deep cup heats up and can cure in the cup, or even melt a plastic cup. Brush them on instead.

## Safety

- **Epoxies and UV resin:** wear nitrile gloves and eye protection, and work with good ventilation. Uncured resin irritates skin. Keep mixed epoxy shallow and in small batches, because a concentrated mass gets hot.
- **Sanding** cured epoxy, resin, Jesmonite or primer: wear a dust respirator.
- **2K primers and clears** contain isocyanates, the most common cause of occupational asthma. A basic mask isn't enough. Follow the product's SDS for respirator type, spray outdoors or with proper extraction, and consider 1K products instead.

## Quick reference

| Goal | Use | Coats |
|---|---|---|
| Hard, stone or plaster look, small to medium parts | XTC-3D + marble powder or talc, sand, paint, matte seal | 2 thin coats |
| Most realistic stone or plaster | Jesmonite AC100 over a scuffed, primed print, then Jesmonite sealer | 1–2 coats, 1–2 mm each |
| Hard coat on large parts | Habitat Cast N Coat + Folding Powder, then paint | 1–2 coats |
| Glossy clear shell | XTC-3D (no filler) or UV resin | 1–2 thin coats |
| Velvet matte, no hard shell | Aegis Clear (1–3 coats), then Aegis Matte (1–2 coats) | 2–5 coats total |
| Quick seal over paint | Polycrylic dip, satin or matte | 3 coats, 2 hours apart |

Test any coating on a scrap print of the same filament before coating a finished part. For durability, check that a fingernail can't mark it, then try a coin scratch and a short drop onto a hard floor.

## Sources

- [Source notes: AI answer on dip-and-dry coatings](../../../sources/web/2026-12-18-ai-answer-dip-coatings.md)
- [Smooth-On XTC-3D technical bulletin (PDF)](https://www.smooth-on.com/tb/files/XTC3D_TB.pdf) and [product page](https://www.smooth-on.com/products/xtc-3d/)
- [Smooth-On Habitat Cast N Coat](https://www.smooth-on.com/products/habitat-cast-coat/)
- [Siraya Tech Aegis user guide](https://siraya.tech/pages/siraya-tech-aegis-finishing-coating-system-user-guide)
- [Minwax Polycrylic Protective Finish](https://www.minwax.com/wood-products/espanol/polycrylic-protective-finish)
- [Jesmonite: what is AC100](https://jesmonite.com/product-range/what-is-ac100/) and [Jesmonite composite manual (PDF)](https://cdn.shopify.com/s/files/1/0664/3541/6281/files/Jesmonite_Composite_Manual_-_2023_-_230516-revC-EW.pdf)
- [Hackaday: print smoothing tests with UV resin](https://hackaday.com/2018/03/08/3d-printering-print-smoothing-tests-with-uv-resin) and [UV resin plus talc on FDM prints](https://hackaday.com/2022/01/04/uv-resin-perfects-3d-print-but-not-how-you-think)
- [Artmolds: marble powder for cold casting](https://artmolds.com/products/marble-powder-325-mesh)
- [HSE: working with isocyanate (2K) paints](https://www.hse.gov.uk/MVR/bodyshop/isocyanates.htm)

Diagrams are original to this repo.
