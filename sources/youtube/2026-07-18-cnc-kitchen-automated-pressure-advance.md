---
title: "Source notes: I Automated Pressure Advance Using a Bed-Leveling Sensor"
source: https://www.youtube.com/watch?v=sHLGrTBLxLg
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~21 min, published 2026-07-18; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, flow, speed, pressure-advance]
used_in: [../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md]
---

# Source notes: I Automated Pressure Advance Using a Bed-Leveling Sensor

[← Sources](../README.md) · Used in: [Flow rate and fast printing guide](../../techniques/slicer-settings/flow-rate-and-fast-printing/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=sHLGrTBLxLg

## Notes

- Pressure advance (PA / K value) fixes over-extruded corners after deceleration and under-extrusion after acceleration: extrusion system acts like a spring (filament compresses; force needed to push melt through nozzle). PA adds extra extruder motion during acceleration and removes/retracts during deceleration. Too low → bulging corners; too high → under-extruded corners/holes.
- Traditional: print pattern lines (slow-fast-slow) with different K and pick most uniform; newer corner/tower tests same principle.
- PA depends on filament (polymer, even colour/pigment) → ideally calibrate per spool/print.
- Bambu: original X1 printed pattern and scanned with LiDAR; newer machines extrude in the purge area and analyze with a sensor in the hotend. Few others automate.
- Snapmaker U1 (Klipper-based) does auto PA via slow-fast-slow purge and toolhead sensor; final evaluation in closed separate process.
- Prusa Nextruder load cell + open metrics interface → his web tool records nozzle force while extruding into free air with square-wave flow, sweeping K.
- Force response: K too low → slow rounded rise/fall; good K → follows square wave; K too high → overshoot on acceleration, undershoot after deceleration. Metrics: overshoot, undershoot, edge slopes, settling, area vs ideal square wave. Area error less reliable (timing unknown since extruder position not in metrics). Best simple metric: last K before clear undershoot after fast→slow.
- Validation vs printed PA test (ground truth): close; equal or slightly higher; hot-printed ASA more off. Limited sample; fallback defaults also matter (taped-LiDAR X1 still prints well).
- Same sensor can sweep flow to find max volumetric flow for exact material/temp/nozzle/hotend (implemented); possibly skew detection, crash/clog detection, process monitoring. Free & open source tool.
