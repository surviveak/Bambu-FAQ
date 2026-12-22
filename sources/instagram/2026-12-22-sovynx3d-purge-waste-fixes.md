---
title: "Source notes: three Bambu Studio fixes for multicolour purge waste"
source: https://www.instagram.com/reel/DhQL8eYzjrj/
creator: "@sovynx3d (Instagram)"
format: Instagram reel; read from the post caption
captured: 2026-12-22
topic: [3d-printing, multicolour, ams, bambu-studio]
used_in: [../../techniques/slicer-settings/reducing-purge-waste/README.md]
---

# Source notes: three fixes for multicolour purge waste

[← Sources](../README.md) · Used in: [Reducing purge waste](../../techniques/slicer-settings/reducing-purge-waste/README.md)

Paraphrased notes. Not a verbatim transcript.

## Notes

- Example: a 16.5 g carrot keychain produces about 60 g of purge.
- Fix 1: clone more copies. Ten keychains still flush about 60 g while model weight rises to 165 g.
- Fix 2: add an infinity-cube flush object as tall as the final colour change. Under Objects › Others, tick "Flush into objects' infill" and "Flush into this object". Waste drops to about 25 g.
- Fix 3: Flushing Volumes multiplier 1.0 → 0.6, keeping black → white at 500 and black → other colours at 400 to avoid bleed. Waste drops to 12.8 g (nearly 80% less).
- No comments at capture time.

## Fact check

- Bambu's wiki confirms the multiplier, "Flush into objects' infill" and "Flush into this object" (per object, in Process › Objects), and that they need the prime tower.
- Forum users note flush-into-object only reduces purge in print-by-layer mode.
- 0.5–0.6 multipliers are widely reported as working; results depend on colours. 60 → 12.8 g is a 79% cut.
