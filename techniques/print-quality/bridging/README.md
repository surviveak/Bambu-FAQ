---
title: "Bridging: flat spans without supports"
category: print-quality
printers: [H2C, H3C, any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/instagram/2026-11-30-sovynx3d-bridging.md
updated: 2026-12-20
---

# Bridging: flat spans without supports

[← Techniques](../../README.md) · [Repo home](../../../README.md)

![Animation: a slow, hot strand droops across a gap; a tuned, cooled strand stays taut](images/bridge-strand.gif)

A **bridge** is a flat run of plastic printed in mid-air between two supported points: the roof of a box opening, the top of a hole, a shelf between walls. The reel's picture is a good one: pull the strand **taut** across the gap like a guitar string, then **freeze it** before gravity wins.

It's less clear which settings get you there. There are two schools, and they recommend opposite flow settings.

## The two approaches

![Cross-sections: thin separate strands at low flow, fused strands at high flow, nozzle-sized strands with thick bridges](images/bridge-cross-sections.png)

| | Low flow, moderate speed | High flow, slow |
|---|---|---|
| Typical values | Flow 0.85–0.95, 25–40 mm/s (the reel's advice) | Flow ~1.3–1.5, ~10 mm/s |
| Idea | Less molten plastic means less weight to sag, and speed keeps tension | Fat strands touch their neighbours and fuse into one sheet |
| Good for | Long, thin spans; quick prints | Smooth, solid-looking undersides; long spans that must look good |
| Risks | Gaps between strands; strands can snap | Sag if too hot or too slow; slower prints |

Bambu's wiki sums up both sides of the trade-off:
- **Too fast with too little flow:** bridges get pulled off. Slow down or enable thick bridges.
- **Too slow with too much flow:** bridges sag. Speed up or reduce flow.

**Why the high-flow approach works:** a line printed in mid-air isn't squashed flat. It hangs as a round strand, and at normal flow that strand is thinner than the line spacing.

![Chart: round strand diameter vs bridge flow, crossing the line spacing at about 1.34](images/bridge-line-diameter.png)

For 0.42 mm lines at 0.2 mm layers, a strand at flow 1.0 is only about 0.33 mm across, while lines are about 0.38 mm apart, so the strands don't touch. They only start to touch at around flow 1.34. Community tests on Bambu printers since late 2025 (flow 1.5 at 10 mm/s) produced very smooth bridges this way, including spans of hundreds of millimetres.

## Settings in Bambu Studio

- **Bridge flow:** Process › Quality › Advanced. The base profile uses 0.95, and some printer profiles use 1.0.
- **Thick bridges:** same place. The bridge is printed as nozzle-sized round strands. This applies only to *external* bridges; internal bridges over infill always use thick bridges.
- **Bridge speed:** Process › Speed (25 mm/s in the base profile; many printer profiles use more).
- **Fan:** the filament profile's fan speed for overhangs and bridges should be **100%** for PLA. For PETG and ASA, use as much as the material tolerates.

OrcaSlicer adds **bridge density** (line spacing), separate **internal bridge flow**, and a bridge angle. Its documentation notes that flow above 1.0 adds material without changing spacing, which improves contact between lines.

## Design rules (these matter more than any setting)

1. **Anchor both ends on solid walls.** A bridge that ends in open air has nothing to pull against.
2. **Bridge the short way.** If a slot is 10 × 60 mm, the bridge should span the 10 mm. Check the preview. If the slicer picks the long way, rotate the part, or set the bridge angle in OrcaSlicer.
3. **Keep spans reasonable** for parts you sell. 10–30 mm is routine; 100 mm works with tuning, but expect a slightly drooped underside.
4. **Use a chamfer or a teardrop shape** on horizontal holes, so the "bridge" becomes a series of printable overhangs (see [Accurate holes](../../design-for-printing/accurate-holes/README.md)).
5. **For flat overhangs with no second wall**, use [arc overhangs](../arc-overhangs/README.md) or [support fins](../../design-for-printing/support-fins/README.md) instead.

## Test plan

Print a bridge test with several flow and speed combinations from MakerWorld; several run as Bambu Studio projects. Then:

1. Start with your profile's defaults as a baseline.
2. Try **flow 1.5 at 10 mm/s**, and a middle setting (around 1.2 at 20 mm/s).
3. Look at the **underside** in raking light. You want straight, touching strands, no gaps and no droop.
4. Change one thing at a time. Note it per filament, because PLA and PETG behave differently.

**Mind the side effect:** Bambu Studio also uses bridge speed for internal bridges over infill. A very slow bridge speed adds time to every print; one test measured about +15% at 10 mm/s on a Benchy. If that matters, set slow bridge settings per object rather than in your default profile.

## Related

- [Arc overhangs](../arc-overhangs/README.md)
- [Easy support removal](../../slicer-settings/easy-support-removal/README.md): when supports are simply the better answer.
- [Calibration that matters](../calibration-that-matters/README.md)

## Sources

- [Source notes: @sovynx3d, clean 100 mm bridges](../../../sources/instagram/2026-11-30-sovynx3d-bridging.md)
- Bambu Lab wiki: [Bridge settings](https://wiki.bambulab.com/en/software/bambu-studio/parameter/bridge), [Bridging troubleshooting](https://wiki.bambulab.com/en/filament-acc/filament/print-quality/bridging), [Quality advanced settings](https://wiki.bambulab.com/en/software/bambu-studio/parameter/quality-advance-settings).
- Bambu Studio [base process profile](https://github.com/bambulab/BambuStudio/blob/master/resources/profiles/BBL/process/fdm_process_common.json) (bridge flow 0.95, bridge speed 25).
- OrcaSlicer wiki: [Bridging](https://www.orcaslicer.com/wiki/print_settings/quality/quality_settings_bridging).
- MakerWorld: [Unsupported Bridge Experiments](https://makerworld.com/en/models/1916063-unsupported-bridge-experiments) (flow 1.5 at 10 mm/s) and a [remix noting the print-time cost](https://makerworld.com/en/models/3471789).
- Hackaday: [Better 3D printed bridges are possible with the right settings](https://hackaday.com/2025/11/05/better-3d-printed-bridges-are-possible-with-the-right-settings) (2025).

Diagrams, chart and animation are original to this repo. Strand diameters are calculated, not measured.
