---
title: "Source notes: four SolidWorks fixes for better 3D prints"
source: https://www.instagram.com/reel/DhLG7f5gU96/
creator: "@sovynx3d (Instagram)"
format: Instagram reel; read from the post caption
captured: 2026-12-20
topic: [3d-printing, cad, solidworks, design-for-printing]
used_in: [../../techniques/design-for-printing/cad-rules-for-fdm/README.md]
---

# Source notes: four SolidWorks fixes for better 3D prints

[← Sources](../README.md) · Used in: [CAD rules for FDM guide](../../techniques/design-for-printing/cad-rules-for-fdm/README.md)

Paraphrased notes. Not a verbatim transcript.

Original: https://www.instagram.com/reel/DhLG7f5gU96/

## Notes

1. **Bottom edges:** use a 45° chamfer, not a fillet. A bottom fillet starts almost flat on the plate, so the first layers curl and droop.
2. **Horizontal holes:** make them teardrops. The top of a round hole is a flat ceiling that sags; two 45° lines on top let it print without supports and the bolt still fits.
3. **Holes print small:** a 10 mm peg won't fit a 10 mm printed hole. Start with 0.2 mm clearance per side and dial it in for your printer.
4. **STL export:** Save As › STL › Options › Custom, and lower deviation and angle so circles don't become polygons.
- **Bonus:** run Draft Analysis with the pull direction pointing up and 45°; red faces will need support.
- A commenter adds: a small test strip of holes on each printer settles the clearance faster than any rule.

## Fact check

- Consistent with the repo's existing guides (elephant's foot, accurate holes, STEP vs STL).
- The Draft Analysis trick works as an overhang check, but the colour meaning depends on the chosen pull direction; verify on a known shape first.
