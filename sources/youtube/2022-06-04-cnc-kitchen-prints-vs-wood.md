---
title: "Source notes: Strength Test: 3D Prints VS Wood"
source: https://www.youtube.com/watch?v=chCmwSdQzcE
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, ~18 min, published 2022-06-04; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials, strength]
used_in: [../../techniques/materials/pla-petg-asa-compared/README.md]
---

# Source notes: Strength Test: 3D Prints VS Wood

[← Sources](../README.md) · Used in: [PLA vs PETG vs ASA guide](../../techniques/materials/pla-petg-asa-compared/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=chCmwSdQzcE

## Notes

- Densities (g/cm³): spruce 0.40, balsa 0.17, birch multiplex plywood 0.68, MDF 0.76, particle board 0.66, OSB 0.69; dasFilament PLA & PETG 100% infill ~1.2; 30% infill + 3 perimeters ~0.8. Printed on Prusa MK3 and Bambu Lab X1.
- Wood like prints: strong along fibers, weak across (like layers). Tested only strong axis.
- Why stress not force: thicker sample holds more load without being a stronger material; MPa = N/mm²; 1 MPa ≈ 145 psi; bending stress = moment / section modulus (thickness squared).
- Bending bars 9 × 9 mm, 135 mm span. Max bending stress: spruce 72; balsa 21; multiplex 88; MDF 23; particle board 10 (broke at defects); OSB 41; PETG 100% 72 (yielded, no break); PETG 30% 49; PLA 100% 91 (strongest); PLA 30% 61 MPa. Wood scatter higher.
- Per weight: spruce best, then balsa and multiplex; prints fall far behind.
- Stiffness: spruce and multiplex >2× PLA/PETG; balsa almost as stiff as solid PETG. (No numbers.)
- Hooks (9 mm, wood CNC-machined on Mekanika EVO, double-sided with dowel pins): PETG 100% 110 kg (violent); PETG 30% 54 kg (yielded); PLA 100% 131 kg; PLA 30% 71 kg; spruce 20 kg (shear failure at lug due to grain); balsa 6 kg; multiplex 83 kg; MDF 31 kg; particle board 11 kg; OSB 29 kg (scatter).
- Per weight hooks: multiplex beats prints; natural woods hurt by anisotropy in complex shape.
- Summary: wood very stiff/strong per weight if loaded along grain; plywood best of both; particle/fiber boards for fill, not strength; PLA/PETG strong but not stiff, not lightweight unless infill/perimeters tuned; prints scatter less (predictable).
