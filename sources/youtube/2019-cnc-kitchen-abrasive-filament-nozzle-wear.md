---
title: "Source notes: HOW MUCH abrasive filaments damage your nozzle!"
source: https://www.youtube.com/watch?v=uvlMeTnjriQ
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, publish date not captured (about 2019); read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, nozzles, maintenance]
used_in: [../../techniques/print-quality/nozzle-wear-and-cleaning/README.md]
---

# Source notes: HOW MUCH abrasive filaments damage your nozzle!

[← Sources](../README.md) · Used in: [Nozzle wear and cleaning guide](../../techniques/print-quality/nozzle-wear-and-cleaning/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript.

Original: https://www.youtube.com/watch?v=uvlMeTnjriQ

## Notes

- His E3D brass nozzle showed wear after >1000 h of standard materials only.
- Brass: easy to machine, great thermal properties, but soft. Plain PLA/PETG/ABS barely wear it. Abrasive additives: TiO2 white pigment; glow-in-the-dark (strontium aluminate; reports of brass destroyed after a few hundred grams); carbon/glass fibre; wood; metal fills; anti-warp fillers.
- Simulated wear: same 0.4 mm G-code printed with 0.4–0.8 mm nozzles: more stringing as diameter grows; 0.6 mm holes in shell; 0.8 mm nasty; detail and overhangs worse. 0.25 mm nozzle: cleaner, no strings (but clogs more easily).
- Real wear test with cheap Chinese brass nozzles: regular-PLA Benchy, then a block of abrasive, then another Benchy; macro photos; cold pull imprint to measure bore.
- Cold pull method: very dry PLA, 180 °C, feed a few mm, cool below 40 °C (extruder gears disengaged), remove ooze, heat to 65 °C and pull hard while supporting printhead. Risky: wrong temp can block the filament path badly.
- DasFilament glow PLA (strontium aluminate confirmed), 330 g: essentially no wear; Benchy unchanged. Particle size/shape may matter.
- ColorFabb XT-CF20 (CF PETG), 360 g: bore diameter barely changed, but the TIP wore down and edges rounded (first layer got thicker as nozzle shortened; wear pattern from X/Y/±45° moves). Nozzle destroyed. Print quality: more strings, holes, worse overhangs and detail, but less bad than 0.8 mm test. Further wear would reach internal chamfer → rapid bore growth.
- Sectioned on CNC: cheap nozzles have rough spiral internal finish and 90° drill point and chamfered exit; E3D V6 has smooth bore, 60° point angle and sharp exit edge; E3D Benchy no stringing vs cheap one stringy → exit edge geometry matters (chamfer acts like larger nozzle / worse flow separation). Worn E3D had rounded exit edge similarly.
- Summary: brass wears; rate depends on material; tip wears first, then bore grows after reaching taper; check tip for missing material/rounded edges; avoid chamfered cheap nozzles; for abrasives use hardened steel, ruby, tungsten carbide etc.
