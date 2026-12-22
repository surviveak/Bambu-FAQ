---
title: "Drying and storing filament: how, how long, and what actually works"
category: materials
printers: [H2C, H3C, any]
slicers: [any]
sources:
  - ../../../sources/youtube/2018-08-11-cnc-kitchen-why-dry-filament.md
  - ../../../sources/youtube/2020-04-25-cnc-kitchen-vacuum-vs-dehydrator.md
  - ../../../sources/youtube/2024-10-19-cnc-kitchen-desiccant-bags.md
  - ../../../sources/youtube/2024-02-24-cnc-kitchen-solid-state-dehumidifier.md
  - ../../../sources/youtube/2018-02-02-cnc-kitchen-filament-dry-box.md
  - ../../../sources/instagram/2026-12-21-deep3dprint-silica-packet-in-bag.md
updated: 2026-12-21
---

# Drying and storing filament: how, how long, and what actually works

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Wet filament causes stringing, bubbles and brittle parts, and it's one of the most overlooked causes of bad prints. CNC Kitchen tested how much it matters, which drying methods work, and which storage tricks backfire. The short version:

1. **Dry with heat**, below the plastic's softening point, until the spool stops losing weight.
2. **Store it already dry** in a sealed box with **fresh** desiccant.
3. **Don't toss used desiccant bags in.** In dry air they give their water back.

![Animation: humidity inside three AMS units over six days: used silica stalls at 31%, fresh silica reaches 19%, a membrane dehumidifier 13%](images/ams-humidity.gif)

## Is my filament wet?

- **When loading:** a bubbly, frothy strand; the nozzle keeps oozing after the extruder stops; you can hear popping.
- **When printing:** lots of stringing, bubbles or rough spots on the outer wall, and inconsistent lines.

**Why it matters.** Water boils into steam in the nozzle, which causes voids and uneven flow. It also breaks the plastic's long molecules (hydrolysis), which makes parts brittle. In CNC Kitchen's PETG-type test (Spoolworks EDGE), the deliberately wet spool printed horribly, made **upright hooks about 40% weaker**, and lowered impact strength. Flat-printed strength barely changed, and the dried spool printed nearly perfectly.

**Which filaments care most:** nylon, TPU, PC and PVA are the worst; nylon goes bad within hours in room air. ABS, ASA and PETG are affected too, and some PLAs. A roll of PLA, PETG or ABS can hold about 5 g of water; nylon can hold up to 30 g per kg.

## Drying it

**Heat beats vacuum.** A vacuum chamber that boils water at room temperature removed only 0.1–0.2% over several days. A food dehydrator removed more, in about 12 hours. Vacuum plus desiccant is good for *storage*, not for drying.

**How hot:** stay safely below the glass transition temperature. CNC Kitchen's numbers are PLA about 45 °C (55 °C was fine in a later test), PETG about 65 °C, and ABS, ASA and nylon about 80 °C.

- Check the spool can take it; a PLA or cardboard spool limits you.
- Leave a filament end poking out: if it softens, it's too hot.
- Dryers and dehydrators often run hotter or cooler than their dial (one in the tests ran 10 °C low).
- Long or excessive heat can damage additives, so don't overdo it.

**How long:** most of the water leaves in the first few hours. For PLA and PETG, **4–6 h** is often enough, and **about 12 h** (overnight) gets the whole spool. Nylon pre-dried at 65 °C still lost a lot more at 85 °C and was still changing after nearly a day. **The best timer is a scale:** weigh the spool until it stops getting lighter.

**Cost:** about 100–120 W for a dehydrator or oven, roughly €0.30 per overnight run (2018 prices).

### On the H2C, H3C and their AMS units

- The **AMS 2 Pro dries up to 65 °C**, with a vent and spool rotation, and Bambu spools set themselves up via RFID. Bambu suggests PLA at 45–55 °C for 6–8 h. An H2-series printer can power one AMS 2 Pro's drying directly.
- **The H3C's AMS 3H dries 2 spools at up to 85 °C**, which covers nylon-class temperatures for those two slots. Check each filament's datasheet.
- **65 °C isn't hot enough** for nylon and some engineering filaments; the AMS will warn you. Use a filament dryer or oven at the datasheet temperature for those.

## Storing it

**A sealed box with plenty of fresh desiccant works.** CNC Kitchen's original dry box was an IKEA container with about 1 kg of silica beads for three rolls, a hygrometer, and PTFE tubes so it could be printed straight out of it. It held below 10% RH. Add a filament dust filter, because silica sheds dust.

![Chart: final humidity in AMS units with used silica, fresh silica and a membrane dehumidifier, empty and with spools](images/dry-box-humidity.svg)

What the 2024 tests showed:

- **Used silica stalls.** "Still working" silica reading 15–25% only got a loaded AMS down to 31%. Fresh silica reached 19%, and a membrane dehumidifier 13%.
- **The spools hold far more water than the air.** A half-spool of PLA that sat in a 50% RH room for a year released 3.7 g, about 100× the water in the box's air. About half of that came from the **cardboard core**. So **dry first, then store**, or the spools will use up the desiccant and dampen each other.
- **Membrane (solid-state) dehumidifiers** are the reliable, maintenance-free option. They draw about 4 W, roughly €10 a year at 24/7. But they're expensive (the big unit was €169), fragile, need a little airflow, and let moisture back in when unpowered. They also produce oxygen inside the box, which is worth thinking about. Good for a big storage box.

### A packet in a bag stores; it doesn't rescue

![Chart: the same desiccant reached about 30% RH in a zip freezer bag but about 10% in an airtight box](images/bag-vs-box.svg)

- **Zip bags leak.** In one forum user's test the same desiccant stalled at about 30% RH in a freezer bag but reached about 10% in an airtight box within half an hour. Zip bags are semi-permeable to water vapour, so they're fine for days, not months. Use a gasketed box, or the resealable foil (Mylar) bag the spool came in.
- **That's the air, not the filament.** A wet spool in a dry box takes a very long time to dry. A sealed bag with desiccant keeps a *dry* spool dry; a *wet* one needs the dryer. Room-temperature drying with very dry air (for example a molecular sieve, around 15% RH) does work but takes days, whereas heat takes hours (about 4–6 h for PLA and PETG).
- **Don't trust a reading at the bottom of the scale.** Cheap round hygrometers often floor at 10% and are typically only within about ±5 points. Use them to spot a *rise*, which means it's time to regenerate.

### The desiccant-bag trap

![Chart: silica holds 26 g of water per 100 g at 50% RH but only 10 g at 20%; a box of freshly dried PLA rose from 16% to ~35% RH when a used bag was added](images/desiccant-capacity.svg)

- **Most bags in filament packs are already saturated.** Five of six barely absorbed any more. The one that still worked came in an **aluminium (Mylar) bag**; ordinary plastic bags let moisture through over time.
- **In dry air a used bag releases water.** A box of freshly dried PLA dropped from over 50% to 16% RH, then rose to about 35% after a used bag was dropped in.
- **Use ≥10 g, better 20 g, of fresh desiccant per roll**, and regenerate it before use.
- **Clay (bentonite) bags** are greener and safer, hold about 25% less, but do better at low humidity. They regenerate too.
- **Avoid indicating desiccant** where possible: blue/pink contains cobalt chloride, which is toxic, and orange/green should also be handled with care. A cheap hygrometer in each box is a better gauge; regenerate above about 10–25% RH.

### Regenerating desiccant

![Chart: water removed, time and energy for toaster oven, microwave, printer bed and filament dryer](images/desiccant-regeneration.svg)

- **Oven at 110 °C for about 2 h** is the safest and gets it driest. Spread it thin and crack the door to let steam out. Don't share the oven with food if you use indicating gel.
- **Microwave on defrost in 5-minute cycles** is the fastest and most efficient: 20 g took about 20 minutes, and 200 g of AMS silica took 8 cycles. Stir and cool between cycles, and check the temperature. Clay bags can exceed 130 °C and one melted; on full power, beads exploded and a glass shattered.
- A **printer bed in drying mode** or a **filament dryer** also works, just more slowly.
- **Judge dryness by weight**, or by whether the air coming out still feels humid. Indicator colours change too early and are damaged above about 120 °C.

## Quick checklist

- [ ] New spool? Dry it before it goes into a box or the AMS, unless it came sealed in foil.
- [ ] Nylon, TPU, PC, PVA: dry, then print **from** a dry box or the AMS, never from open air.
- [ ] Hygrometer in every box; regenerate desiccant above ~20% RH.
- [ ] 20 g fresh desiccant per roll; no random used sachets.
- [ ] Stringing or bubbles out of nowhere? Suspect moisture first. For a slightly damp TPU, printing 10 °C cooler can save the print.

## Related

- [Engineering filaments](../engineering-filaments/README.md): how moisture changes nylon's properties.
- [Flexible filaments](../flexible-filaments/README.md): drying is rule number one for TPU.

## Sources

- CNC Kitchen, *Why you need to dry your filaments* (2018): [notes](../../../sources/youtube/2018-08-11-cnc-kitchen-why-dry-filament.md)
- CNC Kitchen, *Vacuum vs dehydrator: what's the best way to dry filament?* (2020): [notes](../../../sources/youtube/2020-04-25-cnc-kitchen-vacuum-vs-dehydrator.md)
- CNC Kitchen, *Don't use desiccant bags unless you do this!* (2024): [notes](../../../sources/youtube/2024-10-19-cnc-kitchen-desiccant-bags.md)
- CNC Kitchen, *Solid-state dehumidifier: the ultimate filament dry box* (2024; units from Rohsal): [notes](../../../sources/youtube/2024-02-24-cnc-kitchen-solid-state-dehumidifier.md)
- CNC Kitchen, *Filament dry box* (2018): [notes](../../../sources/youtube/2018-02-02-cnc-kitchen-filament-dry-box.md)
- @deep3dprint, *Silica packets and wet filament* (Instagram reel, 2026): [notes](../../../sources/instagram/2026-12-21-deep3dprint-silica-packet-in-bag.md)
- Bambu Lab forum: [zip bags are semi-permeable; round hygrometers floor at 10%](https://forum.bambulab.com/t/help-me-understand/263930)
- MatterHackers, [Bambu Lab H3C listing](https://www.matterhackers.com/store/l/bambu-lab-h3c-tool-changer-3d-printer/sk/M5M56N3J) (AMS 3H drying up to 85 °C).
- Bambu Lab Wiki, [AMS 2 Pro for drying](https://wiki.bambulab.com/en/ams-2-pro/ams-2-pro-for-drying-in-x1-p1-series) (65 °C limit, PLA 45–55 °C for 6–8 h).
