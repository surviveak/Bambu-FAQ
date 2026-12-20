---
title: "Source notes: clean 100 mm bridges"
source: https://www.instagram.com/reel/DgXr2aNg741/
creator: "@sovynx3d (Instagram)"
format: Instagram reel, posted 2026-11-30; read from the post caption and comments
captured: 2026-12-20
topic: [3d-printing, bridging, slicer-settings]
used_in: [../../techniques/print-quality/bridging/README.md]
---

# Source notes: clean 100 mm bridges

[← Sources](../README.md) · Used in: [Bridging guide](../../techniques/print-quality/bridging/README.md)

Paraphrased notes. Not a verbatim transcript.

Original: https://www.instagram.com/reel/DgXr2aNg741/

## Claims

- A long (100 mm) bridge sags because the slicer stretches molten plastic at the wrong speed. Good bridging is like a guitar string: pull the strand taut, then freeze it before gravity wins.
- Settings for OrcaSlicer or PrusaSlicer:
  - Bridge speed 25–40 mm/s (30 mm/s suggested).
  - Bridge flow ratio 85–95%, for "tension" with less molten mass.
  - Part cooling fan 100% on bridges.
  - Always bridge between solid walls, never into open air.

## Comments worth noting

- One commenter says bridge flow above 100% has worked better.
- Another says to just use good supports instead.

## Fact check

- Bambu's wiki agrees on the trade-off: too fast with too little flow pulls bridges off; too slow with too much flow makes them sag. It suggests 0.9 bridge flow as an example to reduce sag.
- Widely shared tests since late 2025 found the opposite direction works for smooth, fused bridges: bridge flow about 1.5 at about 10 mm/s on Bambu printers, because at 1.0 the round airborne strands don't touch.
- Bambu Studio's base profile uses bridge flow 0.95 and bridge speed 25 mm/s.
