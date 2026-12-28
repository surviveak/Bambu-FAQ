---
title: "Calibration that matters: dimensions, skew, extruder tension, blobs and warping"
category: print-quality
printers: [H2C, H3C, any]
slicers: [OrcaSlicer, Bambu Studio, PrusaSlicer, Cura]
sources:
  - ../../../sources/youtube/2024-01-27-cnc-kitchen-calibration-cubes.md
  - ../../../sources/youtube/2022-05-07-cnc-kitchen-extruder-pre-tension.md
  - ../../../sources/youtube/2021-10-09-cnc-kitchen-fixed-ugly-layers.md
  - ../../../sources/youtube/2020-01-18-cnc-kitchen-got-rid-of-blobs.md
  - ../../../sources/youtube/2018-03-25-cnc-kitchen-why-prints-warp.md
  - ../../../sources/instagram/2026-12-22-makerexplained-bulging-corners.md
updated: 2026-12-22
---

# Calibration that matters: dimensions, skew, extruder tension, blobs and warping

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Some calibration rituals do more harm than good, and some causes of bad prints are hiding where you'd never look. This guide collects CNC Kitchen's findings on what to calibrate, how, and what to leave alone.

![Animation: printed layers stacking up and pulling on each other until the corners lift off the bed](images/warping.gif)

## Don't calibrate size with a calibration cube

The classic 20 mm cube is a poor ruler:

- **Its corners and bottom edge are distorted** by bulging corners and elephant foot.
- **Outside dimensions change with flow.** Over-extrusion makes the cube bigger without anything being wrong with the motion system.
- **It's small**, so a normal 0.1 mm caliper error is already 0.5%. On a 100 mm part the same error is 0.1%.
- **It can't show skew**, when the X and Y axes aren't exactly square. Skew is why lids don't fit their boxes.

If you "fix" steps/mm from a cube, you're likely to make things worse.

**Do this instead.** Measure a bigger part, measure **both inside and outside** dimensions, and average them. Over-extrusion makes the outside bigger and the inside smaller by the same amount, so the average lands on the true centreline:

![Diagram: outer and inner dimensions of a ring with correct and too much flow; the average stays on the centreline](images/inner-outer-measurement.svg)

CNC Kitchen uses the **CaliFlower** from Vector3D (paid; a spreadsheet does the maths). It has 100 mm and 50 mm references, flat measuring faces with stops, and chamfers top and bottom. You take 10 dimensions, three times each, which takes about 5 minutes and gives X/Y error **and** skew.

1. **Tune the filament first**: temperature, flow, retraction and pressure advance.
2. **Use decent calipers** with steady pressure, held parallel to the face.
3. **Correct skew in firmware** where you can, for example with Klipper's skew correction. On locked firmware like Bambu's, use a slicer post-processing script, or square the frame mechanically.
4. **Correct size per material, not with steps/mm.** Shrinkage is a material property:

![Chart: scale-up needed for PLA, PETG, ABS and ASA, and measured skew of a dozen printers](images/shrink-and-skew.svg)

- PLA needed **+0.35%**, PETG **+0.4%**, and ABS/ASA about **+0.7%**. All the printers tested printed slightly **undersized**, mostly from thermal shrinkage.
- **OrcaSlicer** has a per-filament shrinkage setting (Cura too). In other slicers, scale the model.
- X and Y errors weren't always equal, so occasionally scale the axes separately.
- **Skew under 0.1° is normal.** Most of the Bambu and Prusa machines were near zero; a pre-production A1 Mini was 0.55°, about 1.7 mm across the bed.
- One round of measuring and correcting cut the error by roughly 10×. Under 0.1 mm is good enough for most work. Check by reprinting.

**Calibration cubes still have a use** as a quick visual quality check: wall consistency, corners (pressure advance), top surface (flow), and the letters (cooling and overhangs). See [Accurate holes](../../design-for-printing/accurate-holes/README.md) for sizing holes and pins.

## Extruder pre-tension: usually leave it alone

![Diagram: filament with faint, good and crushed gear marks](images/extruder-tension-marks.svg)

- **Too loose:** the gears slip and **grind** the filament.
- **Too tight:** they **crush** it, which wastes motor torque, causes skipping, and stresses the idler.
- **Grinding vs skipping:** if the motor shaft turns but the filament doesn't move, it's grinding; if the shaft stutters, it's skipping. A paint mark on the shaft shows which. **Skipping is the lesser evil**, since a print can recover, while grinding chews away its own grip.
- **TPU:** lower tension acts as a fail-safe. The gears slip before the filament can buckle into the gear path.

In flow tests on a Prusa (Bondtech gears), Hemera, OmniaDrop and LGX, **any reasonable tension gave the same result once the teeth bit**. Only the extremes hurt. On the LGX, the tightest gap settings were "devastating" for PLA, while on an Ender-3 extruder **lowering** tension improved high-flow results.

**Rule of thumb:** about 95% of feeding problems are *downstream* of the extruder. Check the PTFE tube, dirty or worn gears, a partial clog, heat creep from a failed hotend fan, too-low temperature, or exceeding your flow limit ([Flow rate and fast printing](../../slicer-settings/flow-rate-and-fast-printing/README.md)). Only then look at the filament's bite marks. If your extruder has no tension adjustment, as is common on enclosed consumer printers, this list *is* the troubleshooting.

## Ugly, inconsistent layers: check the drive gear

A Cetus printer in the tests had rough, uneven layers for two years. The usual suspects, worked through in order: the usual suspects:

| Suspect | How to check |
|---|---|
| Uneven layer height | Z binding, z-wobble (a regular pattern), bed-heater PID swings, "magic" layer heights |
| Play | Loose pulley set screws (random layer shifts), a loose hotend or nozzle |
| Uneven flow | Filament diameter, acceleration lag (print very slowly to compare; use pressure advance), extruder slip, Bowden drag |

The cause was **an off-centre bore in the extruder drive gear**. The gear wobbled, so the amount of filament fed changed through every rotation, giving a repeating over/under-extrusion. It was spotted by running the extruder fast with G-code and watching the gear. Swapping the gear (plus a new spring-loaded idler) made the printer print "just shy of perfect".

## Bulging or dented corners: five checks

![Diagram: a corner with a blob means pressure advance too low; a sharp corner is right; a rounded or dented corner means it's too high](images/corner-pa.svg)

The nozzle slows into every corner, but the pressure in the melt zone lags behind, so plastic keeps coming out. Work through these in order:

| Symptom | Likely cause | Fix |
|---|---|---|
| **Blobs or bulges at corners** | Pressure advance too low | Calibrate it. On Bambu printers it's called **Flow Dynamics**. |
| **Rounded or dented corners, gaps just after them** | Pressure advance too high | Lower the value. |
| **Walls thick everywhere, not just corners** | Flow ratio too high | Calibrate flow rate. Corners won't fix this. |
| **Bulges only on the outer wall** | Outer wall printed fast; big slow-down at each corner | Lower the outer-wall speed (or acceleration). |
| **Small part looks melted, especially the corners** | Layers too short to cool | More minimum layer time, or print several copies so each layer has time to cool. |

On the H2C and H3C:

- **Turn on Flow Dynamics calibration** in the print dialog. For a filament you know, you can also save a manual value in Calibration › Flow Dynamics › Manage results.
- **Calibrate manually** if corners still bulge with that filament: Bambu Studio's **Calibration** tab has Flow Dynamics (pressure advance) and Flow Rate tests.
- **Calibrate each hotend or tool separately.** Each one can need its own value, so check the result is saved against the hotend you're actually printing with.
- **Several copies is free cooling time.** It's the same trick as in [reducing purge waste](../../slicer-settings/reducing-purge-waste/README.md).

Elephant's foot can look like a bulge at the bottom corners only; see [Elephant foot](../elephant-foot/README.md).

## Random blobs on smooth walls: too many tiny moves

On an Alfawise printer, even vase-mode prints had zits. The head was **stuttering**: the fine mesh produced thousands of tiny moves, more than the controller could process. Each pause let pressure build in the Bowden tube and push out a blob. (Normal seam blobs are different; wipe, coasting and retraction handle those.)

**Fix:** coarsen the slicer's G-code resolution. In Cura that's *Maximum resolution* and *Maximum deviation*. At 0.05 mm, a printer at 60 mm/s may need to process up to 1200 moves a second. Ultimaker's own profiles use 0.5–0.7 mm. At 0.5 mm the blobs vanished. Keep the deviation small so dimensions don't change.

Modern 32-bit boards like the H2C's rarely choke like this. Bambu Studio and OrcaSlicer use **arc fitting** and resolution settings for the same purpose, and printing through the network or SD card avoids streaming bottlenecks.

## Why prints warp

Plastic shrinks as it cools from over 200 °C. Each new layer contracts and pulls on the layers beneath it. CNC Kitchen demonstrated this with stacked strips of pre-stretched tape. Once the combined pull beats the bed adhesion, the corners lift. Higher-temperature, higher-shrink plastics (ABS, ASA, PC, nylon) warp most. The fixes all reduce that pull or increase the grip:

- A warm chamber (the H2C's heated chamber for ABS/ASA/PC).
- Less part cooling on those materials.
- Brims and mouse ears.
- A clean plate with the right adhesive.
- Rounded corners in the design.
- Fibre-filled grades, which barely warp.

## Related

- [Calibrating with a flatbed scanner](../scanner-calibration/README.md): measure flow and extruder slip from a scan (Klipper).
- [Elephant foot](../elephant-foot/README.md)
- [Accurate holes](../../design-for-printing/accurate-holes/README.md)
- [Flow rate and fast printing](../../slicer-settings/flow-rate-and-fast-printing/README.md)
- [Nozzle wear and cleaning](../nozzle-wear-and-cleaning/README.md)

## Sources

- @makerexplained, *Bulging corners: 5 fixes* (Instagram reel, 2026): [notes](../../../sources/instagram/2026-12-22-makerexplained-bulging-corners.md)
- Bambu Lab Wiki, [Flow dynamics calibration](https://wiki.bambulab.com/en/software/bambu-studio/calibration_pa)
- CNC Kitchen, *Calibration cubes: more harm than good?* (2024): [notes](../../../sources/youtube/2024-01-27-cnc-kitchen-calibration-cubes.md)
- CNC Kitchen, *Everything about extruder pre-tension* (2022): [notes](../../../sources/youtube/2022-05-07-cnc-kitchen-extruder-pre-tension.md)
- CNC Kitchen, *(How) I fixed the ugly layers on my 3D printer* (2021): [notes](../../../sources/youtube/2021-10-09-cnc-kitchen-fixed-ugly-layers.md)
- CNC Kitchen, *(How) I finally got rid of these blobs!* (2020): [notes](../../../sources/youtube/2020-01-18-cnc-kitchen-got-rid-of-blobs.md)
- CNC Kitchen, *Understand why 3D prints warp* (2018): [notes](../../../sources/youtube/2018-03-25-cnc-kitchen-why-prints-warp.md)
