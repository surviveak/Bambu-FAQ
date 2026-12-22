---
title: "Reducing multicolour purge waste"
category: slicer-settings
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-22-sovynx3d-purge-waste-fixes.md
updated: 2026-12-22
---

# Reducing multicolour purge waste

[← Techniques](../../README.md)

Every time the nozzle changes filament, the old colour has to be pushed out before the new one prints cleanly. On a single-nozzle printer with an AMS that "poop" can outweigh the part. One reel shows a 16.5 g two-colour keychain producing about 60 g of purge, and three slicer changes that cut it to about 13 g.

![Chart: purge for one keychain falls from 60 g to 25 g with a flush object, then 12.8 g with a 0.6 flushing multiplier](images/purge-steps.svg)

## 1. Print more copies at once

![Chart: one copy wastes 60 g for 16.5 g of model; ten copies waste the same 60 g for 165 g of model, 6 g per keychain](images/copies-share-purge.svg)

When the plate prints **by layer**, the flush happens once per colour change per layer, however many copies share that layer. Ten keychains flushed the same ~60 g as one, so waste per keychain fell from 60 g to 6 g. Use [clone and fill bed](../batch-plates-clone-and-arrange/README.md) to set it up.

**This doesn't work in "print by object"** sequence: then each object flushes for its own colour changes.

## 2. Flush into something useful

Bambu Studio can send purge into parts instead of the waste chute:

| Option | Where | What it does |
|---|---|---|
| **Flush into objects' infill** | Process › Global › Others (or per object) | Purges into hidden infill. |
| **Flush into objects' support** | Process › Global › Others | Purges into supports. |
| **Flush into this object** | Process › **Objects** › select the object › Others | Prints that whole object (walls and infill) with purge filament. |

The reel adds a sacrificial object (an infinity cube) and ticks both *Flush into objects' infill* and *Flush into this object* on it, which took waste from 60 g to 25 g.

- **Make the flush object as tall as the last colour change.** Above that height there's nothing left to flush into it.
- **Pick something you don't mind being random colours:** fidget toys, test cubes, spool clips, internal brackets.
- **Prime tower required:** Bambu's wiki says these options do nothing unless the prime tower is on.
- **A small model's infill can only absorb a little.** The separate object does most of the work.

## 3. Lower the flushing volumes, but carefully

Open **Flushing volumes** (next to the project filaments). The table holds the mm³ flushed for each *from → to* colour pair, and the **Multiplier** scales all of them (1.0 = default).

The reel's settings:

- **Multiplier 1.0 → 0.6**, a common community value. Forum users report good results at 0.5–0.6, and one retailer suggests a 50% cut is often safe.
- **Keep the hard transitions high:** the reel overrides black → white at 500 mm³ and black → other colours at 400 mm³. Dark to light bleeds most.
- Result: 12.8 g, about 79% less than the default.

Before trusting a lower multiplier:

- **Print a small test with your actual colour pairs** and look for tinted first lines after each change.
- **Check the table after editing.** Forum users have reported Bambu Studio resetting flush volumes to zero, and from/to pairs appearing swapped compared with OrcaSlicer in some versions.
- **There may be a minimum flush** below which lowering the multiplier makes no difference to the poop size.

## On the H2C and H3C

- **H2C (Vortek):** each of up to seven filaments in a job can have its own hotend, so swaps between them need no purge-flushing. Purge only comes back when two filaments must share a hotend, so map your most-changed colours to separate hotends first. A prime tower is still used.
- **H3C (tool changer):** the same logic applies. Give each colour its own tool where possible. The tips above matter only for colours that share a tool.
- **Clone-and-fill** still helps on both, because the prime tower is shared across all copies.

## Quick checklist

- [ ] Print by layer, and fill the plate with copies.
- [ ] Prime tower on; *Flush into objects' infill* on.
- [ ] Add a flush object as tall as the last colour change, with *Flush into this object*.
- [ ] Multiplier around 0.6; keep dark → light pairs high; test for bleed.
- [ ] H2C/H3C: one colour per hotend or tool where you can.

## Related

- [Batch plates: clone and arrange](../batch-plates-clone-and-arrange/README.md)
- [Easy support removal](../easy-support-removal/README.md)

## Sources

- [Source notes: @sovynx3d, three purge-waste fixes](../../../sources/instagram/2026-12-22-sovynx3d-purge-waste-fixes.md)
- Bambu Lab Wiki, [Reduce wasting during filament change](https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change)
- Bambu Lab Wiki, [Vortek FAQ](https://wiki.bambulab.com/en/h2/manual/vortek-faq)
- Bambu forum: [flush-into-object only saves in print by layer](https://forum.bambulab.com/t/flush-into-object-does-not-change-flush-volume/172915), [0.5–0.6 multiplier reports](https://forum.bambulab.com/t/making-better-use-of-flush-into-object-in-bambu-studio/29422?page=2), [flush volumes reset to zero](https://forum.bambulab.com/t/flush-volumes-auto-calculating-to-zero-with-support-filament/73276), [from/to pairs swapped](https://forum.bambulab.com/t/flushing-volumes-from-to-are-switched/159451)
- Micro Center, [Reducing waste from multifilament 3D prints](https://www.microcenter.com/site/mc-news/article/reduce-multifilament-waste.aspx)
