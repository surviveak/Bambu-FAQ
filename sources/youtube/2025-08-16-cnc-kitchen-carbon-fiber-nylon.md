---
title: "Source notes: Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon"
source: https://www.youtube.com/watch?v=u8dIpwd6tzo
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~22 min, published 2025-08-16; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials]
used_in: [../../techniques/materials/engineering-filaments/README.md]
---

# Source notes: Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon

[← Sources](../README.md) · Used in: [Engineering filaments guide](../../techniques/materials/engineering-filaments/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=u8dIpwd6tzo

## Notes

- His failures: CF-PA6 CPU cooler bracket (2019) deformed under load+heat within hours; Voron 0 in CF-PA6 needed screws re-tightened daily (creep).
- Nylon = PA (polyamide); number = carbon atoms in monomer (PA6: 6, PA12: 12). PA6 far more moisture sensitive, 10–20% heavier, cheaper (CF-PA6 from ~$50/kg), creeps unless post-processed.
- Creep: slow deformation under constant load even within elastic range.
- Tests: bolt block (M4 torqued 0.8 N·m ≈ 50% of tensile strength in compression; re-torque daily, measure angle) for a week; printed springs loaded to 25% of tensile strength, measure pin distance over days; PA6, PA12, each annealed and not.
- Annealing (Sunlu): 8 h at 110 °C in the E2 dryer. Fibers → almost no warping when annealing: PA6/PA12 <0.5% vs PLA >10% (springs warped more).
- Printing: fibers stop warping (prints like PLA; PEEK/PPS come with CF for printability); ~280 °C nozzle; hardened nozzle mandatory; PEI with VisionMiner Nano Polymer Adhesive. Heated chamber helps but open works.
- Moisture conditioning: box with saturated salt solution (~75% RH) in a 35 °C oven, 3 days, then ≥1 day equilibrate → PA6 ~3% moisture, PA12 ~0.7%.
- Stiffness (3-pt bend deflection under 3 weights): PLA 1.2 mm, CF-PA12 1.15 mm, CF-PA6 0.7 mm (≈2× as rigid). Conditioned: PA12 ~unchanged (annealed slightly stiffer); PA6 → bent ~2 mm (~1/3 stiffness); annealed+conditioned PA6 41% of dry stiffness.
- Tensile: PA12 dry ~120 MPa (small sample ~90 kg); conditioned −15%; annealed+conditioned −10%. PA6 dry 140 MPa (failed at secondary point; Sunlu claims 170); conditioned 56% of dry (below PA12); annealing only slightly helps. Layer adhesion: PA12 barely affected; PA6 much reduced (fibers only reinforce XY).
- Impact: dry PA6 15% of hammer energy (tougher than PLA/PETG); conditioned PA6 >50% (≥3×; like PC). PA12 slight increase.
- Creep bolt test: unannealed PA6 re-tightened almost daily; PA12 once after half a week (similar to PLA and ASA); PLA+ also crept (his PLA+ coat hangers deformed, PLA ones not). Annealed PA6 greatly reduced (2 slight re-torques), near other polymers; annealing PA12 made little difference.
- Spring test: all crept; PA6 most, then PA12; annealed PA6 lowest. PLA spring crept even more over first 3 days (surprise; bending case). Partial recovery within 48 h.
- Heat (2 °C/min, nut on bar): PA12 soft 160 °C, fail 170; PA6 soft 195, fail 205; annealing no significant change.
- Verdict: PA6 for max heat & toughness if you handle moisture; anneal PA6 (must) to cut creep. PA12 easier, predictable, less moisture-sensitive, pricier. For constantly loaded frames he'd now use fiber-filled ASA or PC (less moisture sensitive). Condition parts to know real-world properties.
