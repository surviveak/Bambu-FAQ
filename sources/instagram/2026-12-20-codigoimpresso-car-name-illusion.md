---
title: "Source notes: 3D printed optical illusion made in the slicer"
source: https://www.instagram.com/reel/DehfMoEMbUC/
creator: "@codigoimpresso (Instagram)"
format: Instagram reel in Portuguese, ~97 s, screen recording of Bambu Studio with burned-in captions; read from the captions and video frames
captured: 2026-12-20
topic: [3d-printing, dual-view-illusion, bambu-studio, mesh-boolean]
used_in: [../../techniques/design-for-printing/dual-view-illusion/README.md]
---

# Source notes: 3D printed optical illusion made in the slicer

[← Sources](../README.md) · Used in: [Dual-view illusion guide](../../techniques/design-for-printing/dual-view-illusion/README.md)

Paraphrased and translated from Portuguese. Not a verbatim transcript. Post caption: "Ilusão de ótica impressa em 3D" (3D printed optical illusion).

Original: https://www.instagram.com/reel/DehfMoEMbUC/

## Notes

- Shows a yellow print that looks like a hatchback car from the side and spells a name ("LUCAS") from above.
- Steps, all in Bambu Studio:
  1. Start from a car silhouette, already on the plate as a flat extruded outline.
  2. Select it and rotate it so the silhouette stands upright.
  3. Open Scale with uniform scale on and set X to 120 mm, or whatever size you like (smaller makes a smaller car).
  4. Open the Text tool and type the name. Under Advanced, reduce Text Gap as far as possible so the letters stick together.
  5. Select the name, open Scale with uniform scale off, and copy the car's sizes: the car is 40 mm in Y and 37.47 mm in Z, so type 40 and 37.47 into the name's fields (X also 120 mm).
  6. Ctrl+A to select both, use the Move tool to align them to the center.
  7. Ctrl+A again, open Mesh Boolean, choose Intersection. If "Keep original models" is on, turn it off. Execute.
- The result on the plate reads as the name from the top view.

## Fact check

- Matches the method already in the guide and Bambu's Mesh Boolean documentation: intersection keeps only the overlapping region and deletes the inputs.
- The car outline appears to be a real car model's silhouette; for prints you sell, use your own artwork.
