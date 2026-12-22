---
title: "Batch plates: clone, fill and arrange"
category: slicer-settings
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-20-rodrigojulianib-clone-and-fill-plate.md
updated: 2026-12-20
---

# Batch plates: clone, fill and arrange

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: one model fills the plate with tight copies, then re-arranges at 10 mm spacing](images/fill-and-arrange.gif)

Printing products in quantity starts in the slicer. Bambu Studio can fill a plate or make an exact number of copies in a few clicks. The catch is spacing: copies packed too tightly are harder to print, remove and rescue.

## Two ways to make copies

![Diagram: right-click a model, then Fill bed with copies or Clone, then arrange with your spacing](images/copy-workflow.png)

Start with **one** model on the plate and right-click it.

- **Fill bed with copies** packs in as many as fit. In the reel, a small figurine became 101 copies.
- **Clone** asks how many *extra* copies to add. The original counts, so **for 30 in total, type 29.**

Then fix the spacing (next section) and arrange.

## Set the spacing, then arrange

Open the **Arrange** tool's settings from the top toolbar:

- **Spacing:** the minimum gap between neighbouring objects. **0 means automatic.** The reel's copies landed about 5 mm apart, which the creator found too close; **10 mm** gave a safer layout.
- **Auto rotate for arrangement:** Studio tries up to 4 angles (0°, 45°, 90°, 135°) to fit more parts in.
- **Allow multiple materials on same plate:** keeps different filaments together on one plate. Two different AMS slots count as different materials even if they hold the same colour.
- **Align to Y axis:** lines parts up in rows.

Then arrange. Press **A** (or the Arrange button) to arrange all objects, or **Shift+A** for just the selected ones. If the copies no longer fit, Studio adds a new plate for the rest. Lock a plate (padlock icon) to stop arrange from moving its parts.

![Three plates of the same part at 2, 5 and 10 mm spacing](images/spacing-plates.png)

![Bar chart: copies that fit at 0 to 15 mm spacing](images/copies-vs-spacing.png)

Spacing has a real cost. In this example (a 20 × 25 mm part on a 256 × 256 mm plate), going from 2 mm to 10 mm gaps cuts a plate from 99 copies to 56. Small parts lose the most. Pick the smallest gap that still gives you:

- **Room for brims**, so they don't merge into one sheet.
- **Room to remove parts** without chipping neighbours.
- **A clean skip.** If one part fails, it shouldn't knock over or drag into the next.

## Protecting a big production plate

A full plate means one failure can cost hours and a lot of filament. Comments on the reel ask exactly that: "a setting that guarantees the print". No setting guarantees it, but these help:

1. **Print one, then a small batch, before a full plate.** Check the first layer and removal on 4–6 copies first.
2. **Watch the first layer.** Most full-plate failures are adhesion. Clean the plate (wash it with dish soap and water) and use a brim on small or tall parts.
3. **Use Skip Objects.** Bambu printers label each object so a failed one can be skipped mid-print from the printer screen, Bambu Handy, or (from Bambu Studio 2.2) the slicer itself. Some printers, such as the A1 and P1 series, skip only through Bambu Handy. Notes:
   - The job must come from a recent Bambu Studio, usually sent through the cloud.
   - With multicolour prints, filament changes and the prime tower aren't skipped.
   - An older Handy error listed "64+ objects in a single plate" as a case where skipping wasn't available. If you rely on skipping, test it with your plate size first.
4. **Consider "By object" print sequence** for a handful of taller parts. Each part finishes before the next starts, so one failure doesn't ruin the rest. Arrange then keeps parts much further apart to clear the toolhead, so it fits far fewer parts.
5. **Mind multicolour plates.** Every layer with a colour change purges once for the *whole* plate, so a full plate wastes less filament per part than printing them one at a time. On the H2C/H3C, assign each colour its own nozzle where possible to cut purging further.
6. **Time per part goes down, not up.** A full plate takes long, but heating, levelling and purging happen once, and travel between parts is short.

## Related

- [Reducing multicolour purge waste](../reducing-purge-waste/README.md): why more copies per plate cut purge per part.
- [Easy support removal](../easy-support-removal/README.md)
- [Flow rate and fast printing](../flow-rate-and-fast-printing/README.md)
- [Calibration that matters](../../print-quality/calibration-that-matters/README.md)

## Sources

- [Source notes: @rodrigojulianib, cloning objects in the slicer](../../../sources/instagram/2026-12-20-rodrigojulianib-clone-and-fill-plate.md)
- Bambu Lab wiki: [Auto arranging](https://wiki.bambulab.com/en/software/bambu-studio/auto-arranging), [Skip objects](https://wiki.bambulab.com/en/general/skipping-objects), [Bambu Studio 2.2.0 release notes](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-2-0).
- Bambu forum: [Fill bed and Clone on the right-click menu](https://forum.bambulab.com/t/option-to-fill-build-plate-when-cloning/2920), [skip-object limits](https://forum.bambulab.com/t/not-allowed-to-skip-a-failed-object-while-printing/57690).

Diagrams, chart and animation are original to this repo. Copy counts are a simple grid estimate.
