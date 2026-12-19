---
title: "Outdoor use, food contact and composting: where prints end up"
category: materials
printers: [H2C, any]
slicers: [any]
sources:
  - ../../../sources/youtube/2026-12-cnc-kitchen-food-safe-3d-printing.md
  - ../../../sources/youtube/2024-05-11-cnc-kitchen-rmrrf-prints-outside-7-years.md
  - ../../../sources/youtube/2022-02-05-cnc-kitchen-pla-in-compost.md
updated: 2026-12-19
---

# Outdoor use, food contact and composting: where prints end up

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Three questions that come up constantly: Will it survive outside? Can it touch food? Can I compost it? CNC Kitchen's research and tests give practical answers:

- **Outdoors:** PLA falls apart within 1–2 years. PETG, nylon and carbon-filled filaments lasted seven.
- **Food:** it depends on the filament, the printer and especially the use. A cookie cutter is low risk; a water bottle isn't.
- **Compost:** PLA doesn't break down in a home compost. "Biodegradable" usually means *industrial* composting.

> Stefan is a mechanical engineer, not a food-safety expert, and says so. Nothing here certifies a part as food safe. If you **sell** anything for food contact, you're responsible for showing the finished product meets food-contact regulations. He wouldn't sell printed kitchenware without that.

![Animation: a PLA and a PLA/PHB test card over 100 days in a garden compost; PLA only fades, the PHB blend crumbles at the thin steps](images/compost.gif)

## Outdoors: seven years on a fence

At RMRRF 2024 Stefan met Stan Baldwin (3D PT), who hung identical test chips on a **west-facing fence in Denver for seven years**, with a matching control chip of each kept indoors.

- **PLA was the worst:** very brittle and badly faded (a pink went pale) within 1–2 years. That's fine for a garden marker you don't mind replacing.
- **PETG and nylon were the best:** mostly just some colour loss.
- **Carbon-fibre filaments** held up well, if black is OK.
- ABS, PP, TPU, wood, cork and metal fills were also in the set; Stan sells the full report.
- **Secure your experiment:** squirrels knocked the board down, and several samples broke in the fall rather than from weathering.

For outdoor parts, ASA is the usual UV-resistant choice (see [PLA vs PETG vs ASA](../pla-petg-asa-compared/README.md)). Stan didn't test it, so the seven-year result doesn't cover it.

## Food contact: what actually matters

"Food safe" is a property of the **finished part and how you use it**, not just the filament. Contact time, temperature, the type of food, and whether the food gets cooked afterwards all matter.

**1. The filament.** "Food safe" claims often refer only to the base resin, such as NatureWorks Ingeo 4043D PLA. Pigments and additives must comply too, so a natural spool's paperwork doesn't cover the red or glitter version. Look for a reputable maker that documents the **exact colour**. Bambu Lab PLA Pure is one example: according to Bambu, all ingredients including pigments are verified against EU food-contact rules, but only below 60 °C and **not for liquid foods**. Suitable grades also exist in PETG, PP, some nylons and flexibles.

**2. The printer.**
- Clean out **extruder-gear dust** (especially after CF filaments) and old residue.
- Brush the nozzle and **purge** well.
- Watch for **bed coatings, glue and adhesives** on the bottom face.
- PTFE tubes are a smaller worry; Germany's risk agency (BfR) expects no harm from swallowed PTFE flakes from non-stick pans.

**3. Lead from brass nozzles.** Many brass alloys contain a few percent lead. A 2019 study found lead in extracts from printed parts, but not from the raw filament, and 7–12× more with brass than steel nozzles. In absolute terms it's tiny:

![Chart: a 10 g cookie cutter's worst-case lead (~0.3 µg) next to 30 ml of tap water at the EU limit and a typical daily diet of 15–30 µg](images/nozzle-lead-perspective.svg)

There's no known safe level of lead, so **use a steel or lead-free nozzle** when it's easy. On the **H2C** it is: the induction hotends are hardened steel, and the 0.2 mm is stainless.

**4. Layer lines and cleaning.** The grooves between layers trap food residue, where bacteria can form **biofilms**.
- In Stefan's agar-plate demo, deliberately contaminated prints still grew hundreds of colonies after washing. Dishwashed PETG was worst; it came out heavier, likely because water had got into the infill.
- In a 2025 study, dishwashing kept germ counts down better than hand washing, but a 70 °C cycle cost PETG about a quarter of its layer strength and a PLA blend about 85%.
- PLA softens at 55–60 °C, so it isn't dishwasher-safe.

**5. Microplastics.** Worn or stringy prints shed particles. A 2023 mouse study found PLA microplastics broken into nanoparticles that caused gut inflammation, though how that applies to people is unclear. **Remove strings and wash parts before first use.**

**6. Keep perspective.** Scratched plastic cutting boards also shed plastic and hide bacteria. A 2022 European test found almost a quarter of 44 shop-bought silicone baking moulds released too much or increasing amounts of substances. Hold printed parts to the same standard as everything else in the kitchen.

### What he'd print and what he wouldn't

![Three columns: fine (cookie cutters, dry scoops), think first (egg separator, liquid funnel), buy instead (cups, bottles, hot food, baby items)](images/kitchen-print-verdict.svg)

**The deciding question:** how long, how wet and how hot is the contact, and is the food cooked afterwards? A cookie cutter touches cool dough for seconds, and the cookies are baked at 180 °C. A water bottle holds liquid all day, every day, with nothing to kill what grows.

### If you print for food

- [ ] Documented food-contact filament, in the exact colour, from a reputable maker.
- [ ] Clean extruder, brushed and purged nozzle; steel or lead-free nozzle.
- [ ] Design for cleaning: no crevices, no support-scarred surfaces, no trapped cavities. Print small parts solid or with thick walls, though even 100% infill may not be watertight.
- [ ] Dry filament; remove strings.
- [ ] Wash before first use and after every use; dry fully; replace parts that look worn or smell.
- [ ] Epoxy coating only with a **food-contact-rated** epoxy, mixed and fully cured as specified. Otherwise you've just swapped one unknown surface for another.

## Composting: "biodegradable" isn't what you think

**The terms:**
- **Biodegradable** (EN 13432 in the EU, ASTM D6400 in the US) means microbes break most of the material down into CO₂, water and biomass within a set time.
- **Industrially compostable** plastics like PLA only do that at the high temperatures and humidity of an industrial composting plant.
- **Bio-based isn't the same as biodegradable.** Bio-PET doesn't break down, while fossil-based PVA does.

Stefan buried four "bio" filaments plus his coffee-filled PLA in an insulated garden thermo-composter for 100 days.

![Chart: flat and upright tensile strength before and after 100 days in compost for PLA, PLA/PHA, GreenTEC Pro and NonOilen](images/compost-strength.svg)

- **PLA, PLA/PHA and GreenTEC Pro were essentially untouched:** faded, some parts deformed by heat, and at most about 10% weaker.
- **Only NonOilen (PLA/PHB) really degraded.** Thin sections went fluffy, two samples broke in the pile, and layer adhesion almost disappeared. Whether that left PLA microplastics behind is unknown.
- Breakdown starts at the surface, so thin parts and layer gaps go first.

**What to do:** don't put PLA in a home compost or leave it in nature; it just fragments into microplastics. Few composting plants accept bioplastics, so old prints go in the regular bin, where incineration at least recovers the energy.

## Related

- [Nozzle wear and cleaning](../../print-quality/nozzle-wear-and-cleaning/README.md): brass nozzle wear is also where the lead comes from.
- [Drying and storing filament](../drying-and-storing-filament/README.md): wet filament strings, and strings shed particles.
- [PLA vs PETG vs ASA](../pla-petg-asa-compared/README.md): heat and UV resistance.

## Sources

- CNC Kitchen, *I changed my mind about food-safe 3D printing* (December 2026; no sponsor; mentions his own store's lead-free nozzles): [notes](../../../sources/youtube/2026-12-cnc-kitchen-food-safe-3d-printing.md). The video cites Rindelaub et al. (2019), Hall et al. (2021), a 2025 Hungarian dishwasher study, Ak, Cliver and Kaspar (1994), a 2023 *Nature Nanotechnology* study, BEUC (2022), EFSA (2025) and BfR guidance.
- CNC Kitchen, *3D prints outside for 7 years* (RMRRF 2024; Stan Baldwin's experiment): [notes](../../../sources/youtube/2024-05-11-cnc-kitchen-rmrrf-prints-outside-7-years.md)
- CNC Kitchen, *I put PLA 3D prints in my compost* (2022): [notes](../../../sources/youtube/2022-02-05-cnc-kitchen-pla-in-compost.md)
