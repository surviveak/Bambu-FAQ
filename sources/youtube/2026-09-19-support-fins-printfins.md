---
title: "Source notes: Stop Using Tree Support for Your 3D Prints"
source: https://www.youtube.com/watch?v=WGsi5SCurpM
creator: "@matthew.trahan, YouTube"
format: YouTube video, ~12 min, published 2026-09-19; read from YouTube's transcript panel
captured: 2026-12-20
topic: [3d-printing, supports, support-fins, orientation, tools]
used_in: [../../techniques/design-for-printing/support-fins/README.md]
---

# Source notes: Stop Using Tree Support for Your 3D Prints

[← Sources](../README.md) · Used in: [Support fins guide](../../techniques/design-for-printing/support-fins/README.md)

Paraphrased notes. Not a verbatim transcript. Sponsor segment and comedy skit skipped.

Original: https://www.youtube.com/watch?v=WGsi5SCurpM

## Notes

- Problem: tree and grid supports waste plastic, scar the part and are hard to remove (sometimes cutting fingers). The breakaway gap needed for easy removal also hurts surface quality.
- Printing flat avoids supports but can make a part weak across its layers. Tilting a part 45° runs the layers across the load and makes it stronger (cites CNC Kitchen's 45° test), but then it needs support.
- Built a free, open-source, in-browser tool, **printfins.com**, that adds **support fins** into the model instead. Files never leave the browser. Built with three.js; most of the code written with an AI assistant and reviewed by the author; source on GitHub.
- Credits the idea to **Slant 3D**, who showed how to model support fins in CAD.
- Workflow: upload STL, click "add fins" (auto), optionally use **draw mode** to add or draw fins by hand, export STL or 3MF. The 3MF keeps fins as a separate part so they can be toggled. Turn **slicer supports off**.
- **Bed pad** option (on by default): a part balanced on an edge has nothing to hold it, and early prints fell over or were knocked off.
- **Tines:** small teeth that fuse the fin to the side of the part so it can't rock or tip. First cube test without tines failed; adding tines fixed it. Not always required (earlier ground stakes printed fine without), so tines are an option. Leaves a tiny mark where they touched.
- Later additions: sliders for number of tines and number of fins; a **suggest orientation** button.
- Results (weighed fins vs slicer supports):
  - Cube: saved 3 g and 4 min, arguably better surface.
  - Large flat bracket: from over 25 h to about 10 h, saving about 325 g.
  - Brackets, hooks and other parts printed well.
- Mentions PrusaSlicer's new (alpha) plugin system as a possible future route.

## Fact check

- printfins.com describes itself as free and open source, reading files in the browser only. Source: github.com/gittrahan/support-fins. Current version adds sway braces, anchor fins, a 45° default overhang angle and slicer/CAD plugins.
- Slant 3D has promoted designed-in fins with sprue-like tines for 45° prints for years (Hackaday covered it in 2024); Hackaday covered this tool in September 2026.
- Savings are single comparisons by the creator, not controlled tests.
