---
title: "Source notes: four Bambu Studio tweaks for supports that pop off"
source: https://www.instagram.com/reel/DhLF9z8gJvy/
creator: "@sovynx3d (Instagram)"
format: Instagram reel; read from the post caption and comments
captured: 2026-12-20
topic: [3d-printing, supports, bambu-studio]
used_in: [../../techniques/slicer-settings/easy-support-removal/README.md]
---

# Source notes: four Bambu Studio tweaks for supports that pop off

[← Sources](../README.md) · Used in: [Easy support removal guide](../../techniques/slicer-settings/easy-support-removal/README.md)

Paraphrased notes. Not a verbatim transcript.

Original: https://www.instagram.com/reel/DhLF9z8gJvy/

## Notes

- Problem: default supports fuse onto overhangs and leave scarred undersides.
- In Bambu Studio's Support tab, enable auto tree supports and set:
  - Top Z distance 0.16 mm.
  - Interface pattern Rectilinear Interlaced.
  - Top interface layers 5.
  - Top interface spacing 0.35 mm.
- Claim: this builds a dense woven roof that separates in one snap with no tools.

## Comments worth noting

- Does 0.16 mm work for PETG, which "loves to weld onto supports"? (Unanswered.)
- Several say most people increase top Z instead.
- One suggests rotating the model so there's no overhang.
- One asks whether it works with PETG as the support material.

## Fact check

- Rectilinear Interlaced is a real interface pattern whose lines alternate direction between layers. Forum reports say it can fall back to plain Rectilinear with Normal supports in some Bambu Studio versions, and one user found it scars more.
- 0.16 mm is below a 0.2 mm layer; Bambu's defaults are 0.2 mm, 2 interface layers and 0.5 mm spacing.
