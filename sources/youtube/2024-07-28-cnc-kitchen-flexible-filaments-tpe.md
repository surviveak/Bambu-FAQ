---
title: "Source notes: Why aren't more people 3D Printing this Indestructible Filament?"
source: https://www.youtube.com/watch?v=4InFd5DoZa4
creator: "CNC Kitchen (Stefan Hermann), YouTube"
format: YouTube video, published 2024-07-28; read from YouTube's transcript panel
captured: 2026-12-19
topic: [3d-printing, materials]
used_in: [../../techniques/materials/flexible-filaments/README.md]
---

# Source notes: Why aren't more people 3D Printing this Indestructible Filament?

[← Sources](../README.md) · Used in: [Flexible filaments guide](../../techniques/materials/flexible-filaments/README.md)

Paraphrased notes on the test setup and results. Not a verbatim transcript. Sponsor segments are skipped.

Original: https://www.youtube.com/watch?v=4InFd5DoZa4

## Notes

- TPE = thermoplastic elastomer (meltable, unlike cross-linked rubber/silicone); TPU is one subgroup; others TPA (PEBA), TPC, TPO. Recycled-tire filament (Polar Filament) smells.
- Materials: Extrudr FLEX Hard/Medium/SemiSoft TPU, Fiberlogy FiberFlex 40D & 30D (TPC), Recreus Filaflex 60A TPU, Fillamentum Flexfill PEBA (TPA), CF-TPU (Extrudr), GF-TPU (CR3D), ColorFabb VarioShore TPU (foaming; softer when hotter; fabric-like texture, good for cases).
- Shore A (flat tip, soft) and D (needle, harder). Measured: GF-TPU 99A/59D (hardest), Extrudr Hard close; mid ~90A/40D; Filaflex 60A measured 59A. Car tire 64A, flip-flop ~30A, shoe outsole ~60A. Infill lowers effective hardness; vary density for insoles/saddles.
- DAB rules: Dry (TPU absorbs moisture → stringing, bubbles; new spools often too wet; 60 °C oven ~6 h; print from dry box (MarsGizmo cereal-container); partly wet → lowering temp 10 °C can fix (245 → 235 °C example)); Adjust (print slower via max volumetric speed 1.5–4 mm³/s: hard TPU start 3.5, very soft 1.5; retraction often ~3× (MK4 1 mm → 2–3 mm; some profiles go lower); temperature mid-range, not too low (jams)); Bed (glue stick as separation layer; TPU can rip chunks from PEI/glass).
- Tensile: FiberFlex 40D flat yield ~7 MPa (PLA ~60), never broke within machine travel; "stiffness" relative 140 vs PLA 3000, PETG 2000. Upright 5.5 MPa yield, huge yielding (near isotropic). Harder = stronger. CF: Extrudr Hard 9 → 27 MPa (lost flexibility, broke); GF-TPU >50 MPa but less tough. Fiber gains only in XY; upright = unreinforced level. Most flexibles ≥10× more compliant than PLA/PETG; GF-TPU near PETG stiffness. Doubling cantilever thickness → 8× stiffness.
- Impact: unfilled didn't break (flexed past hammer), upright too. CF-TPU flat absorbed all energy without breaking; upright broke but high. GF broke, still far above PLA/PETG.
- Friction (2 kg weight on varnished table, pull force): FLEX Hard static 0.7 kg / sliding 0.6 kg (μ ~0.35/0.3); Medium 0.8/0.7; SemiSoft 1.2 static, higher when sliding; Filaflex 60A 2.2 static, 2.7 sliding (μ >1). Softer = more grip.
- Bounce: 40 mm gyroid spheres dropped 78.5 cm on concrete: FLEX Hard 34 cm (lost 57%; transcript says "34 mm", clearly cm), Medium 30, SemiSoft 25; FiberFlex 40D 53 cm; 30D lost only 26%; PEBA 58 cm (lost 27%); fiber-filled 34 and 37 cm; VarioShore foamed 25 cm (most damping). Type of TPE matters more than hardness.
- Summary: TPEs tough, underrated; downside low stiffness and heat resistance (melt). For PLA/PETG-type tough parts pick hard (≥60D); gaskets/hinges 30–40D. PEBA airless basketball (70% scale, >2 days) bounced better than expected but soft spots.
