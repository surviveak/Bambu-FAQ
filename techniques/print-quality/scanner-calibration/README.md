---
title: "Calibrating with a flatbed scanner (TrueToSize)"
category: print-quality
printers: [any]
slicers: [Klipper G-code generators]
sources:
  - ../../../sources/instagram/2026-12-28-rawmechatronics-scanner-calibration.md
updated: 2026-12-28
---

# Calibrating with a flatbed scanner (TrueToSize)

[← Techniques](../../README.md)

Instead of judging test prints by eye, print **single lines straight onto a dark build sheet**, scan them on an ordinary flatbed scanner at 1200 dpi, and let scripts measure them. Each pixel is about 21 µm. The nozzle sets a line's height, so its **width shows how much plastic actually came out** at every point.

This is the method from one reel, plus the open-source scripts the creator published as **TrueToSize** (MIT license). In the reel, the same printer and filament produced very different Benchys half a day apart. The scan revealed an extruder slipping once per drive-gear turn.

![Diagram: describe the printer, generate G-code, print, scan at 1200 dpi, find the frame, measure, apply by hand, reprint](images/scanner-loop.svg)

> **Before you start: this is Klipper-only, and early work.** The test G-code uses Klipper commands and macros, such as `SET_PRESSURE_ADVANCE` and `BED_MESH_CALIBRATE`. Everything so far was measured on **one** printer (an Ender 3 with a Clockwork 2 extruder, 0.5 mm nozzle, PETG), with one scanner and one plastic. **Don't send the G-code to an H2C or H3C**; see [Bambu printers](#on-the-h2c-and-h3c).

## What it found on the author's printer

| Test | Found | Changed |
|---|---|---|
| Feed rhythm | Lines thinned **±8% once per drive-gear turn** (every 22.7 mm of filament) | Extruder cleaned and greased: ±1% |
| Maximum flow | 255 °C fed evenly up to 20 mm³/s | Slicer limit 5.4 → 14 mm³/s (70–80% of the last even flow) |
| Pressure advance | Zero error at 0.023, same in three repeats | 0.05 → 0.023 |
| Nozzle height along X | 0.09 mm low at the right edge (sagging beam) | Klipper `axis_twist_compensation` |
| Flow multiplier | Smoothest top at 0.95–0.97 | 1.0 → 0.96 |
| Ringing | Y shakes at 33 Hz | Input shaper on, acceleration 4000 → 3000 |

The reel's bridges were fixed separately, by hand. The scripts don't cover bridging.

## Why a slipping extruder shows up as a diagonal

![Diagram: rows of printed lines with dips that drift one step along each row, forming a diagonal, because the fault follows the filament, not the bed](images/feed-rhythm.svg)

`feed_rhythm.py` lays the measured width out **along the filament** instead of along the sheet, then looks for a repeating period:

- **Bed problems** (an uneven sheet) stay in the same place on every line.
- **Feed problems** follow the filament, so they drift from line to line and form a diagonal.
- **The period is the clue:** if it equals the filament fed by one drive-gear turn (Klipper's `rotation_distance`), the drive gear is the culprit. Fix this first; every other result is wrong until you do.

## The full process

**You need:** Klipper; a flatbed scanner that does 1200 dpi; a dark, removable build sheet; Python 3.10+ (`numpy`, `scipy`, `matplotlib`, `opencv-python`). Matte, opaque filament scans best.

### 1. Describe your printer

Edit `generators/printer.json`. **Never print with the shipped values:** if a macro doesn't exist, Klipper skips it and the nozzle runs without a bed mesh.

| Field | What to put |
|---|---|
| `bed` | Bed size, mm |
| `z_speed` | `max_z_velocity` from `printer.cfg` |
| `probe_nozzle_temp` | Nozzle temperature while probing (150 °C if the nozzle is the probe) |
| `mesh_command` | Usually `BED_MESH_CALIBRATE` (the shipped file has a renamed macro) |
| `mesh_profile` | Any name; the mesh isn't saved |
| `end_gcode` | Your end macro; it must turn the heaters off |
| `prime` | Filament your end macro pulls back, mm |
| `pressure_advance`, `max_accel` | Your current values; each test restores them |

The scripts assume a **0.5 mm nozzle**. For a 0.4 mm nozzle, pass `--width` and `--layer`. Also check `--temp`, `--bed` and `--glass` (the usable sheet size). Look at the preview PNG before printing, and watch the first layer.

### 2. Generate and print, in this order

| # | Test | Generator | Time* | Gives |
|---|---|---|---|---|
| 1 | Maximum flow | `generators/max_flow_lines.py` | 5 min | Flow limit, extruder faults, nozzle height along X |
| 2 | Pressure advance | `generators/pa_lines.py` | 6 min | Pressure advance |
| 3 | Combined sheet | `generators/combo_sheet.py` | 12 min | Flow, ringing, retraction |
| 4 | Elephant foot | `generators/foot_comb.py` | 13 min | Elephant foot compensation |
| – | Temperature × flow | `generators/temp_flow_plate.py` | 38 min | Compares four temperatures (draft) |

\*Plus 10–15 min of heating and probing each. Each generator writes the G-code, a JSON plan of every line (the analysis needs it) and a preview.

### 3. Scan

- Let the sheet cool and leave the lines on it. Place it **print side down**, with the whole frame on the glass.
- Scan at **1200 dpi, 8-bit greyscale, PNG**, with all automatic corrections off (sharpening, contrast, dust removal).
- **Tests 1 and 2:** one scan, lines along the scanner's long side.
- **Test 3:** at least two scans, turned 90° between them; four for the 3D relief.
- **Test 4:** scan the comb lying on its side (teeth up) and standing on its teeth, under the white lid.

### 4. Find the frame

One corner of the printed frame is cut off, so a scan can only be read one way round:

```
python analysis/prepare_scan.py scan.png scans/pa --turn 90
# open scans/pa/plate.png, read the four corners in pixels (front-left, back-left, back-right, front-right)
python analysis/prepare_scan.py scan.png scans/pa --turn 90 --corners "160,5610 160,150 6940,150 6940,5610"
```

It should report a miss of only a few pixels per side.

### 5. Measure

```
# Maximum flow, extruder rhythm, beam sag
python analysis/line_width.py scans/flow out/max_flow_lines_v0.json out/max_flow_lines_v0.gcode
python analysis/plot_width.py scans/flow
python analysis/feed_rhythm.py scans/flow --turn <rotation_distance> --gear-ratio <gearing>
python analysis/beam_sag.py out/max_flow_lines_v0.json scans/flow

# Pressure advance
python analysis/score_pa.py scans/pa out/pa_lines_v0.json

# Combined sheet (scans named plate000/090/180/270.png with matching frameNNN.json)
python analysis/ringing.py scans/combo out/combo_sheet_v0.json
python analysis/flow_tiles.py scans/combo out/combo_sheet_v0.json
python analysis/retraction.py scans/combo out/combo_sheet_v0.json

# Elephant foot
python analysis/foot.py soles.png side.png out/foot_comb_v0.json
```

- **Trust the pressure advance** only when the repeats agree and the measured slope matches the expected one (9.8 measured vs 9.6 expected on the author's printer).
- **Use `beam_sag.py`** only if two prints agree.
- **Ringing** reports "not resolved" when the waves don't repeat.

### 6. Change one thing and print again

The scripts don't edit your config. Back up `printer.cfg`, change **one** value, and reprint. The number from a scan is only a proposal; the next print is the proof.

## What each script does

| Script | Purpose |
|---|---|
| `analysis/prepare_scan.py` | Rotates a scan and finds the printed frame |
| `analysis/find_frame.py` | Refines the four corners by fitting the frame's sides |
| `analysis/register.py` | Aligns four scans turned by 90° into one frame |
| `analysis/line_width.py` | Width along every line of the maximum-flow test |
| `analysis/plot_width.py` | Plots delivered plastic along each line and against flow |
| `analysis/feed_rhythm.py` | Looks for a repeating feed fault tied to one turn of an extruder part |
| `analysis/compare_runs.py` | Two max-flow runs side by side (before/after a repair) |
| `analysis/beam_sag.py` | Nozzle height along X, from the width of slow lines |
| `analysis/score_pa.py` | Best pressure advance from slow–fast–slow lines |
| `analysis/ripple_pa.py` | Width ripple after speeding up, from the PA lines |
| `analysis/flow_tiles.py` | Compares nine flow tiles (groove depth, roughness) |
| `analysis/ringing.py` | X/Y resonance from wavy lines after corners |
| `analysis/retraction.py` | Strings and dash starts/ends for each retraction length |
| `analysis/foot.py` | Elephant-foot size from two scans of the comb |
| `analysis/score_lines.py`, `plot_lines.py` | Scores and plots the temperature × flow plate |
| `analysis/relief.py`, `relief_sheet.py`, `export_view.py` | Rebuild the surface from four scans for the 3D viewer |

Try the analysis without printing: the repo includes one example scan. The README says `python analysis/score_pa.py examples/pa_lines examples/pa_lines/plan.json` should print `zero at PA 0.0227`. *I haven't run the scripts myself; this guide is written from the repo's documentation and code.*

## On the H2C and H3C

- **Don't print the generated G-code.** It's written for Klipper (mesh macros, `SET_PRESSURE_ADVANCE`, a 235 mm Ender bed), not Bambu firmware.
- **Use the built-in tools first.** Flow Dynamics and flow-rate calibration already cover pressure advance and flow. Bambu printers don't use `rotation_distance`, so the feed-rhythm test would need porting too.
- **The scanning idea still transfers.** A single-layer line test on a dark plate, scanned at 1200 dpi, can reveal uneven feeding, for example from a worn extruder gear or one AMS slot. Porting the generators to Bambu G-code (or to a 3MF made in Bambu Studio) is possible, but it's real work and isn't tested by the author.

## Related

- [Calibration that matters](../calibration-that-matters/README.md)
- [Flow rate and fast printing](../../slicer-settings/flow-rate-and-fast-printing/README.md)
- [Elephant foot](../elephant-foot/README.md)

## Sources

- [Source notes: @rawmechatronics, calibrating with a document scanner](../../../sources/instagram/2026-12-28-rawmechatronics-scanner-calibration.md)
- Raw Mechatronics, [TrueToSize project page](https://rawmechatronics.com/projects/truetosize/)
- [TrueToSize on GitHub](https://github.com/RawMechatronicsOrg/TrueToSize) (MIT): `README.md`, `docs/how-to-repeat.md`
- Related prior work: University of Twente, [Automated XY calibration for 3D printers using a scanner](https://data.4tu.nl/articles/_/17075885) (nozzle offsets for multi-material printers)
