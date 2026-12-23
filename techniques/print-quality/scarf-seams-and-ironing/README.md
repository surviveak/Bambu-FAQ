---
title: "Scarf seams and ironing: hide the Z seam, smooth flat tops"
category: print-quality
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer]
sources:
  - ../../../sources/instagram/2026-12-20-sovynx3d-scarf-seam-and-ironing.md
  - ../../../sources/instagram/2026-12-23-elirstudio-seam-zits.md
updated: 2026-12-23
---

# Scarf seams and ironing: hide the Z seam, smooth flat tops

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Two Bambu Studio settings that fix the two most visible flaws on otherwise clean prints: the **Z seam** on round walls, and **line marks** on flat tops. Neither is quite a "ten-second fix" as the reel suggests. Both are quick to switch on, but they're worth one test print to tune.

## Scarf seam: hide the Z seam on round parts

![Animation: one layer starts with a ramp and ends by filling over it](images/scarf-layer.gif)

Every wall loop has to start and end somewhere. On a box the slicer hides that point in a corner. On a cylinder or vase there's no corner, so the start/end bumps stack up into a visible vertical **Z seam**.

A **scarf seam** spreads the joint out. The loop starts low and ramps up to full layer height over a short distance. At the end, it ramps down on top of that start. The two halves overlap like a scarf joint in woodwork, so there's no single bump.

![Diagram: normal seam stacks a bump at one point; scarf seam ramps start and end over each other](images/normal-vs-scarf-seam.png)

**In Bambu Studio** (Process › Quality › Seam):

- **Scarf joint seam:** None (default), **Contour** (outer walls only) or **Contour and Hole** (also the walls around holes). Start with **Contour**.
- **Smart scarf seam application:** applies the scarf only where a seam can't be hidden in a corner. Leave it on.
- Since Bambu Studio 1.10, filament profiles also have a scarf seam setting. If your choice doesn't take effect, check the **filament** profile and its override setting too.
- **Length and steps:** a scarf length around 20 mm and about 10 steps are common starting points. Longer blends more, but adds a longer ramp.

**Tips**

- Set **seam position** to *Aligned* (or paint the seam) so the scarf lands where you choose.
- On some filaments the blended band shows as a faint smudge instead of a line. That's normal, and usually far less visible than a seam.
- OrcaSlicer exposes more scarf controls, such as scarf flow and wipe before the outer loop. If Bambu Studio's options aren't enough for a product you print often, compare the two.

## Zits: blobs at the seam

Every wall is a loop that starts and stops somewhere, and that's the seam. As the nozzle brakes for the stop, the melt is still under pressure and keeps flowing, so a little plastic lands late and piles up into a bump. Fix it in this order:

1. **Calibrate pressure advance** (Bambu: Flow Dynamics) for every filament. This is the root cause; see [Calibration that matters](../calibration-that-matters/README.md#bulging-or-dented-corners-five-checks).
2. **Choose where the seam goes.** Use *Aligned* or *Back*, or paint it into a corner (Bambu Studio's seam painting has a *Vertical* option for straight lines). **Random doesn't remove zits, it scatters them:** 150 layers means 150 bumps across the visible face. Bambu's own wiki says random seams are the most common cause of dots on a print.
3. **Leave a seam gap and wipe.** *Seam gap* (Quality › Seam) stops extrusion slightly early, leaving a small gap that the leftover pressure fills. The reel suggests about 10% of the nozzle diameter. A wipe at the end of the outer wall moves inward so any ooze lands inside the part. OrcaSlicer calls this *Wipe on loops*. Results vary by printer: some X1C users got their best seams with a 0% gap once pressure advance was calibrated.
4. **Slow the outer wall.** Halving the speed roughly halves the pressure built up in the nozzle, so there's less to dump at the stop.

![Diagram: random seams scatter one zit per layer across the face; aligned or back seams stack them in one line; a painted seam hides them in a corner](images/seam-placement.svg)

**Bumps all over the surface, not just at seams,** with popping, steam or fuzzy walls, are usually **wet filament**. Dry it first; see [Drying and storing filament](../../materials/drying-and-storing-filament/README.md).

## Ironing: smooth flat tops

![Diagram: the top layer's rounded lines leave ridges; an ironing pass melts them flat](images/ironing.png)

The top layer is a set of rounded lines, so flat tops show stripes in raking light. **Ironing** runs the hot nozzle over the finished top again, at very low flow and tightly spaced. It melts the ridges flat and fills the tiny gaps.

**In Bambu Studio** (Process › Quality › Ironing; ironing is **off by default**):

- **Ironing type:**
  - **Topmost surface only** irons just the very top layer. Use this for most parts: it's fastest.
  - **All top surfaces** irons every flat top, including steps partway up. Use it when those show.
  - All solid layers is an experimental option, mostly used for clearer transparent prints.
- **Typical starting values** for a 0.4 mm nozzle are around 10–15% flow, about 0.1 mm line spacing, and 15–30 mm/s. Profiles differ, so start from your profile's values and print a test.
- **Ironing inset** (Bambu Studio 1.10+) keeps the pass away from the edges to stop material piling up there.

**Tuning by what you see:**

- **Faint stripes or gaps:** raise the flow a little.
- **Ridges, blobs or a smeared rough surface:** lower the flow, widen the spacing, or speed up.
- **Ironing can only smooth a good top layer.** Do flow-rate and pressure-advance calibration first, use a monotonic top pattern, and have enough top layers.

**When not to iron:** curved or sloped tops (it does nothing there; see Z anti-aliasing below), textured parts, and surfaces that won't be seen. It adds a slow extra pass, so use it only where it shows: lids, nameplates, coasters, box tops.

## Related

- [Surface textures and non-planar tricks](../surface-textures-and-non-planar/README.md): Z anti-aliasing for *sloped* tops, and textures that hide seams completely.
- [Calibration that matters](../calibration-that-matters/README.md): flow and pressure advance before ironing.
- [Folded flat prints](../../design-for-printing/folded-flat-prints/README.md): no seams or layer lines at all on box sides.

## Sources

- @elir.studio, *Seam zits* (Instagram reel, 2026): [notes](../../../sources/instagram/2026-12-23-elirstudio-seam-zits.md)
- Bambu Lab Wiki, [Seam](https://wiki.bambulab.com/en/software/bambu-studio/Seam) and [Dots on the print](https://wiki.bambulab.com/en/knowledge-sharing/dots-on-the-print)
- [Source notes: @sovynx3d, scarf seam and ironing](../../../sources/instagram/2026-12-20-sovynx3d-scarf-seam-and-ironing.md)
- Bambu Lab wiki: [Seam](https://wiki.bambulab.com/en/software/bambu-studio/Seam), [Ironing](https://wiki.bambulab.com/en/software/bambu-studio/parameter/ironing), [Bambu Studio 1.9.1 release notes](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-1-9-1).
- OrcaSlicer wiki: [Seam settings](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_seam), [Ironing](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_ironing).
- PrusaSlicer knowledge base: [Ironing](https://help.prusa3d.com/en/article/ironing_177488) (all-solid-surfaces mode for clear prints).

Diagrams and animation are original to this repo.
