---
title: "Flow rate and fast printing: max volumetric speed, temperature and pressure advance"
category: slicer-settings
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer, Cura]
sources:
  - ../../../sources/youtube/2020-03-07-cnc-kitchen-how-fast-can-your-hotend-print.md
  - ../../../sources/youtube/2022-04-02-cnc-kitchen-hotend-benchmark-fast-profiles.md
  - ../../../sources/youtube/2021-05-15-cnc-kitchen-high-speed-printing-hotend-sock.md
  - ../../../sources/youtube/2026-07-18-cnc-kitchen-automated-pressure-advance.md
updated: 2026-12-19
---

# Flow rate and fast printing: max volumetric speed, temperature and pressure advance

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Fast printing isn't really about head speed. It's about how much plastic the hotend can melt per second. Push past that and you get gaps, weak layers and a clicking extruder. CNC Kitchen measured where that limit sits, how temperature moves it, and how pressure advance keeps corners clean at speed.

![Animation: nozzle force following a slow-fast-slow extrusion command as the pressure advance value is swept from too low to too high](images/pressure-advance.gif)

## The number that matters: volumetric flow

**Flow (mm³/s) = line width × layer height × speed.** A 0.4 mm line at 0.2 mm and 100 mm/s is 8 mm³/s. Bambu Studio and OrcaSlicer can colour the preview by flow so you can see your peaks. The filament profile's **"Max volumetric speed"** caps it, and that cap is the single most important setting for fast printing.

**Real speed needs more than the average.** A speed-run Benchy (about 9 g of ABS in 10 minutes) averages 14 mm³/s. Because the head is always accelerating, braking and travelling, the fast sections need about twice that.

## Find your limit: the extrusion test

This method works on any printer and needs only a milligram scale:

1. Heat to your normal temperature and purge.
2. Extrude a fixed length of filament (200–500 mm in the tests) into the air above the bed at a set flow rate, so it coils into a pile. Repeat at increasing flow rates. A later version automates this as a row of blobs, with G-code for common printers on Printables.
3. **Weigh each pile.** Every pile should weigh the same. When they start getting lighter, the extruder is slipping because the hotend can't melt fast enough.

What it showed:

- **Slip starts before you hear clicking.** On a Prusa MK3S with an E3D V6, piles were already about 3% light at 9 mm³/s, with skipping from 15 mm³/s. A flow ratio calibrated on fast infill can therefore over-extrude slow walls by a few percent.
- **Temperature raises the limit a lot.** Bambu Studio's flow-rate and max-volumetric-speed calibrations do the same job on the H2C.

![Chart: usable flow at different nozzle temperatures for an Ender-3, a Mosquito hotend and a Mosquito Magnum](images/flow-vs-temperature.svg)

- **Raising the flow multiplier won't fix it.** A physical limit is a physical limit. Raise temperature, slow down, or get a bigger melt zone.
- **Printing hot has costs:** more stringing and blobs, more fumes, and possible degradation. Raise temperature only as much as your speed needs. Tip: a **matte** surface on a normally glossy filament often means you're printing too cold for the flow.
- **High-flow melt zones help** (about 30% more for the Mosquito Magnum), and the effect grows at higher temperatures.
- **Filament matters:** at 280 °C most materials were about 10% short at 35 mm³/s, but a nano-diamond PLA ran almost perfectly to 30 mm³/s.

## Heat and the silicone sock

At normal speeds, melting plastic takes under 5 W. At speed-printing flow it can take about 20 W, half of a 40 W heater cartridge. Add a cold room and part-cooling fans, and the test hotend hit **thermal runaway** after the printer was moved into a 15 °C basement. A **silicone sock** fixed it, and it also made flow more consistent: with the sock, flow stayed flat to 20 mm³/s instead of sagging gradually. **Keep the sock on** your H2C hotends.

## Pressure advance (PA / K)

The filament and melt act like a **spring**. When the head brakes for a corner, stored pressure keeps pushing plastic out and the corner bulges. When it speeds up again, the line runs thin until pressure rebuilds. Pressure advance adds extra extruder motion when accelerating and takes some away when braking.

![Three schematic force traces: K too low (rounded), right (square), too high (overshoot and undershoot)](images/pressure-advance-force.svg)

- **Too low:** bulging corners. **Too high:** thin corners and holes.
- **It depends on the filament**, even its colour, so ideally calibrate per spool.
- **Bambu printers automate this** ("flow dynamics calibration"). The original X1 scanned a printed pattern with its lidar; newer Bambu printers extrude in the purge area and measure with a hotend sensor. On the H2C, **leave flow dynamics calibration on** for new or unfamiliar filaments, or run it manually from the calibration menu. Bambu Studio's manual PA line or pattern test is the fallback.
- CNC Kitchen rebuilt the idea with a Prusa load cell and a free web tool. It extrudes a slow-fast-slow pattern into air while sweeping K, and picks **the last K before the force dips below the line after slowing down**. It matched printed tests closely for most filaments; hot-printed ASA was the outlier.

On printers without PA, such as a stock Ender-3, **jerk** is the fallback. Raising it from 8 to 20 mm/s cleaned up corners by spending less time braking.

## A quick, fast draft profile

On a stock Ender-3, CNC Kitchen cut a part from 2 h 12 min to 51 min, with draft quality:

![Chart: print time falling from 2 h 12 min to 51 min across five profile changes](images/fast-profile-steps.svg)

The same principles apply in Bambu Studio or OrcaSlicer on the H2C, which already moves fast. **Your extra speed comes from flow:**

1. **Thicker layers** (0.28–0.3 mm with a 0.4 mm nozzle), with fewer top and bottom layers for the same thickness.
2. **Wider lines.** Inner walls and infill at 0.5–0.6 mm on a 0.4 mm nozzle, so fewer lines are needed, and you can drop a wall. Keep outer walls narrow for detail. See [Line width, layer height and nozzle size](../line-width-layer-height-nozzle/README.md).
3. **Raise max volumetric speed only after testing.** Check where your filament and hotend actually start to slip; Bambu lists about 25 mm³/s for the standard 0.4 mm induction hotend and about 40 mm³/s for the high-flow one.
4. **Raise nozzle temperature with flow**, within the filament's range.
5. **Check strength.** Fast, hot and wide is fine for drafts, but see [Layer adhesion](../../print-quality/layer-adhesion/README.md) for how speed and cooling affect strength.

## Related

- [Line width, layer height and nozzle size](../line-width-layer-height-nozzle/README.md)
- [Nozzle wear and cleaning](../../print-quality/nozzle-wear-and-cleaning/README.md): a worn nozzle also changes flow.
- [Engineering filaments](../../materials/engineering-filaments/README.md): hardened-steel nozzles and layer bonding.

## Sources

- CNC Kitchen, *How fast can your hotend print?* (2020): [notes](../../../sources/youtube/2020-03-07-cnc-kitchen-how-fast-can-your-hotend-print.md)
- CNC Kitchen, *Easy hotend benchmark for fast printing profiles* (2022): [notes](../../../sources/youtube/2022-04-02-cnc-kitchen-hotend-benchmark-fast-profiles.md)
- CNC Kitchen, *High speed printing: hot end, temperatures, silicone sock and materials* (2021): [notes](../../../sources/youtube/2021-05-15-cnc-kitchen-high-speed-printing-hotend-sock.md)
- CNC Kitchen, *I automated pressure advance using a bed-leveling sensor* (2026): [notes](../../../sources/youtube/2026-07-18-cnc-kitchen-automated-pressure-advance.md)
- MatterHackers, [Bambu Lab H2C high-flow induction hotend](https://www.matterhackers.com/store/l/bambu-lab-h2c-induction-hotend/sk/M8S5QGDH) (listed max flow by nozzle, tested with Bambu PLA Basic).
