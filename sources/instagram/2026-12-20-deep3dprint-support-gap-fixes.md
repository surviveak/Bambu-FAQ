---
title: "Source notes: Deep Fix #18, supports that won't come off or rip the part"
source: https://www.instagram.com/reel/DhLZ-bRB2p_/
creator: "@deep3dprint (Instagram), labelled AI content"
format: Instagram reel, ~143 s, animated infographic with captions; read from the post caption and video frames
captured: 2026-12-20
topic: [3d-printing, supports, top-z-distance, interface, research]
used_in: [../../techniques/slicer-settings/easy-support-removal/README.md]
---

# Source notes: Deep Fix #18, supports that won't come off or rip the part

[← Sources](../README.md) · Used in: [Easy support removal guide](../../techniques/slicer-settings/easy-support-removal/README.md)

Paraphrased notes. Not a verbatim transcript. Instagram labels the reel as AI content; it ends with an ad for the poster's text-to-3D app.

Original: https://www.instagram.com/reel/DhLZ-bRB2p_/

## Notes

- A torn, scarred underside isn't only a tree-vs-normal issue: check the top Z gap first.
- **Study:** Feng et al. 2021 (Materials), described as the only peer-reviewed gap study found. Conditions: PLA, 0.2 mm layers, 0.8 mm nozzle, 90% grid support, gaps 0.08 vs 0.14 mm. Roughness fell from 139.5 µm (small gap) to 86.5 µm (bigger gap). At 70% density: 178 vs 177 µm. Labelled "one study, not a rule".
- **Why it fuses:** the top Z distance is the air between support and part; too thin and strands tear off. Bambu Studio's generic profiles use one layer (0.2 mm gap at 0.2 mm layers).
- **Support type:** no grip test by type was found, but a G-code check (fixstl.ai) reported that Bambu's default Tree turns a set gap into a real 0.2 mm (a whole layer), while Normal and Tree Slim keep the set value.
- **Fix 1, gap:** at least one full layer. 0 mm is for soluble supports (OrcaSlicer wiki); Prusa guide suggests 50–75% of a layer.
- **Fix 2, trees:** jump a whole layer. Shown values: Bambu default tree set 0.4, Prusa Organic 0.3 or more, Cura trees 0.25.
- **Fix 3, interface and density:** more interface layers are flatter but "harder to peel off" (OrcaSlicer wiki); tune density too.
- **Fix 4, material:** use an interface of another material. Pull test cited as Schulze et al. 2026: PLA on PLA 20.13 MPa vs PLA on PETG 0.55 MPa (solid test pieces), tens of times less.
- **Fix 5, removal:** Prusa's guide says to remove stuck support with a scalpel, and warns pieces are sometimes violently ejected in a random direction: wear glasses.
- A commenter asks whether, with support-specific materials, you'd use 100% interface density and 0 gap.

## Fact check

- Feng et al. is real: Materials 2021, 14(14), 4008, on a DF-G450 printer; its main topic is compressive strength of supported parts, with support distances 0.08–0.14 mm. The roughness figures above weren't re-checked against the paper's tables.
- I couldn't locate the "Schulze et al. 2026" pull test. A 2026 Polymers paper (18(7), 805) studies support-material adhesion for ABS, ASA, PETG and PA-CF. Separately, Richter & Wu (Materials & Design, 2025) measured PLA–PETG bonds close to the base materials' strength, so PLA/PETG adhesion depends on conditions.
- On the commenter's question: Bambu Studio's support-filament presets do use 0 gap and 0 interface spacing (dense interface) with dedicated support materials.
