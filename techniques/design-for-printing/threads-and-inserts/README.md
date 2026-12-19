---
title: "Threads and heat-set inserts"
category: design-for-printing
printers: [any]
slicers: [Bambu Studio, OrcaSlicer, PrusaSlicer]
sources:
  - ../../../sources/youtube/2019-03-24-cnc-kitchen-threaded-inserts-strength.md
  - ../../../sources/youtube/2019-12-07-cnc-kitchen-inserts-cheap-vs-expensive.md
  - ../../../sources/youtube/2020-05-30-cnc-kitchen-helicoil-insert-nut.md
  - ../../../sources/youtube/2026-03-28-cnc-kitchen-heat-set-insert-hole-size.md
updated: 2026-12-19
---

# Threads and heat-set inserts

[← Techniques](../../README.md) · [Repo home](../../../README.md)

How to put a bolt into a printed part, and which method holds best. This guide is based on four CNC Kitchen tests (2019–2026) covering pull-out and torque-out in PLA and PETG. One caveat: CNC Kitchen also **sells** heat-set inserts, so the 2026 video comes from a vendor. Its results agree with the earlier, independent tests.

![Animation: an insert going into a well-sized hole vs one that's too small](images/insert-install-animation.gif)

## The options

![Five ways to put a thread in a print](images/thread-methods.svg)

| Method | Pull-out | Torque-out | Repeated assembly | Notes |
|---|---|---|---|---|
| **Screw into an undersized hole** | Good | Low (~1 N·m on M3) | Poor | Fine for one-time assembly. Don't overtighten. Self-tapping screws can split parts. |
| **Tapped or printed thread** | Good | Low | Poor | Printed threads work down to M3 printed upright, but are weaker printed sideways. |
| **Heat-set insert** | Good to best | **Best** | **Best** | The default for anything you'll take apart. |
| **Helicoil** | Same as direct | Same as direct | OK | No gain in plastic, and needs a special tap and tool. |
| **Captive nut** | Side pocket weakest; **from below, strongest** | Medium | Good | Needs access, and nuts fall out if the pocket is loose. |

## The test data

![M5 in PLA](images/m5-pla-threads.svg)

**M5 in PLA (2019):** screwing into the hole, tapping and printing the thread all pulled out at about 2000 N. The plastic **around** the thread sheared out, not the thread itself. Inserts held up to about 3000 N. On torque, plastic threads gave up at **3–4 N·m**, below the ~6 N·m an M5 bolt is normally tightened to. Inserts reached **~10 N·m**, and the brass failed first.

![M3 inserts in PLA](images/m3-pla-inserts.svg)

**M3 inserts in PLA (2019):** quality inserts pulled out at **157–181 kg**, and **cheap injection-molding inserts at only 39 kg**. With all of them, the **M3 bolt head sheared** at 3–4 N·m before the insert spun. A plain screw in a 2.7 mm hole held a surprising 142 kg in pull-out, but stripped at about 1 N·m.

![M3 methods in PETG](images/m3-petg-methods.svg)

**M3 in PETG (2020):** direct screw, insert and Helicoil all pulled out at about **120 kg**. A nut pressed in **from below** held **166 kg**, while a nut slid into a **side pocket** held only 86 kg because it sheared straight through. PETG was weaker than PLA here, though more ductile.

## Choosing and installing heat-set inserts

1. **Buy inserts with a lead-in chamfer and knurling that runs both ways**, like Ruthex or CNC Kitchen. They go in straight, grip in pull-out and torque, and cost a few cents more. Cheap molding inserts with only vertical knurling held a quarter of the pull-out load.
2. **Size the hole from the insert's datasheet, then add your printer's hole offset.** The datasheet size is the *actual* hole you want. CNC Kitchen's M3 inserts call for 4.0 mm. His holes printed about 0.2–0.25 mm small, so he draws **4.2 mm** in CAD. With that he got easy pre-seating, no burr and about **90% of maximum pull-out**. See [Accurate holes](../accurate-holes/README.md) to measure your own offset.
3. **Too small** means you can't pre-seat the insert, plastic bulges up around it and a burr forms underneath that can block the bolt. **Too big** means strength drops fast, because the knurling has nothing to grip.
4. **Install at roughly 200–240 °C** with a matching tip and very little force. Let the heat do the work. Stop just short of flush and press the rest of the way with a flat tool so it ends up square.
5. **Add walls around insert holes.** The plastic around the insert is what fails, so extra walls there add strength. To add them only locally, use a cylinder **modifier** around each insert and set more wall loops inside it.

## Quick estimate: will it pull out?

![Shear-out estimate](images/shear-out-estimate.svg)

The plastic around the insert shears along a cylinder. Pull-out is roughly **π × d × L × (tensile strength ÷ √3)**. That gives the right ranking, but CNC Kitchen's measured values came in **lower** than the estimate, so treat it as an upper bound and leave a big margin.

## Quick reference

| Need | Use |
|---|---|
| Assemble once, light load | Screw into a hole about 0.3 mm under the thread size (M3 → 2.7 mm) |
| Take apart often | Quality heat-set insert, hole sized from the datasheet plus your printer's offset |
| Maximum pull-out, far side reachable | Nut seated in a pocket on the far side from the bolt head |
| High clamping torque | Insert, or a through-bolt with a nut |
| Strengthen just the boss | Cylinder modifier with extra walls around the hole |

## Sources

- [Threaded inserts in 3D prints: how strong? (2019)](../../../sources/youtube/2019-03-24-cnc-kitchen-threaded-inserts-strength.md)
- [Threaded inserts: cheap vs expensive (2019)](../../../sources/youtube/2019-12-07-cnc-kitchen-inserts-cheap-vs-expensive.md)
- [Helicoil, threaded insert or embedded nut? (2020)](../../../sources/youtube/2020-05-30-cnc-kitchen-helicoil-insert-nut.md)
- [Are our heat-set insert datasheets wrong? (2026)](../../../sources/youtube/2026-03-28-cnc-kitchen-heat-set-insert-hole-size.md)

Charts, diagrams and animation are original to this repo. The test data is from CNC Kitchen.
