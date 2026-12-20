---
title: "Resin prints: curing, strength and inserts"
category: materials
printers: [MSLA / SLA resin printers]
slicers: [any]
sources:
  - ../../../sources/youtube/2019-04-19-cnc-kitchen-tough-resin.md
  - ../../../sources/youtube/2022-10-29-cnc-kitchen-inserts-in-resin.md
  - ../../../sources/youtube/2024-03-09-cnc-kitchen-heat-curing-resin.md
updated: 2026-12-19
---

# Resin prints: curing, strength and inserts

[← Techniques](../../README.md) · [Repo home](../../../README.md)

Resin prints have a reputation for being brittle display pieces. CNC Kitchen's tests tell a different story: with the right resin, functional resin parts can match FDM parts, and they have one big advantage, **almost the same strength in every direction**. This guide covers three tests: a tough resin against FDM, curing with heat, and putting threads and inserts into resin parts.

> This repo is mostly about Bambu FDM printers. Resin is here because it's a useful option for small, detailed or isotropic functional parts. The only link to the H2C/H3C is the heated-bed tip in the [heat-curing section](#heat-makes-post-curing-much-more-effective).

## How resin printing works

- **SLA** printers steer a UV laser across the resin with mirrors.
- **MSLA** printers shine UV light through an LCD mask and cure a whole layer at once. (They're often wrongly called "DLP".)
- The resin is a mix of **monomers**, short chains called **oligomers**, and **photoinitiators**. UV light makes the photoinitiators link everything into a solid polymer.
- During printing each layer is only partly cured. After washing, a **post-cure** finishes the job.
- Cured resin is a **thermoset**. It doesn't melt, which matters for inserts.

## Tough resin vs FDM

CNC Kitchen tested a tough resin (fully dense, 0.05 mm layers, printed in a 30 °C enclosure) with the same tests used for filaments:

- **Tensile strength:** about 50 MPa with plenty of yielding. That's stronger than ABS and in PETG's range. **Upright and flat samples were equally strong.**
- **Stiffness:** a bending modulus of about 2,000 MPa, similar to PETG and ABS. Under constant load it **crept** slowly.
- **Impact:** 2–3× PLA or PETG, the same in both orientations.
- **Test hook** (hollowed with a lattice to match FDM walls and infill): 51 kg lying, 53 kg standing. That's above ABS and just below the flat-printed results for PETG, PLA or nylon. In the layer direction it beat every FDM print tested.
- **Not tested:** heat resistance and long-term UV ageing outdoors. Painting may help outdoors.

**Print conditions:** resin can misbehave in a cold room. The maker recommended about 30 °C ambient. A simple foam-board enclosure, warmed before printing, was enough; the UV light and the curing reaction kept it warm during the print.

## Heat makes post-curing much more effective

![Animation: during post-cure, warm resin forms more cross-links than resin cured at room temperature](images/post-cure-network.gif)

Composite makers heat-cure epoxy for full strength, but most hobby curing stations are just UV LEDs and a turntable. CNC Kitchen tested the same tough resin with UV curing at controlled temperatures. The test rig was a UV lamp and a battery turntable inside a precision oven.

![Bar chart: tensile strength 46 MPa uncured, 48 room temp, 56 at 40 °C, 64 at 65 °C, 68 at 80 °C](images/post-cure-temperature.png)

- **Room-temperature UV cure barely helped**: 48 MPa, against 46 MPa with no post-cure at all.
- **Warmer was steadily stronger**: 56 MPa at 40 °C, 64 MPa at 65 °C, and **68 MPa at 80 °C**, about 40% more than a room-temperature cure. That's in the range of flat-printed PLA or polycarbonate FDM parts.
- **Trade-offs at 80 °C:**
  - The parts lost a little ductility, though they didn't feel brittle.
  - Impact strength dropped slightly but stayed above PLA and PETG.
  - Parts were **soft while hot**, so large or thin parts could sag. No warping was measured on the test bars.
- **A curing station whose heater only runs during the drying step** gave only about +10%, because the parts cooled once the UV started.
- **The twist: heat after UV works too.** Parts UV-cured cold and then baked for **1 h at 80 °C without any UV** came out almost as strong as those UV-cured at 80 °C. The heat seems to finish linking the polymer chains. That's a different mechanism from annealing FDM plastics, where the chains crystallise.

**How to use this**

- Only one resin was tested. Check your resin maker's post-cure advice. Formlabs, for example, lists heated post-cure settings for many of its resins: often 60–80 °C, and 160 °C thermal post-curing for its high-temperature resin. Some of its newer general-purpose resins need only a short cure with no heat.
- For **functional parts**, cure with the part warm, or bake it after the UV cure. A small oven with a separate thermometer works. CNC Kitchen also suggested a covered box on an FDM printer's heated bed.
- **On the H2C / H3C:** if you use the heated bed this way, put only fully washed, UV-cured parts inside the box. Keep uncured resin and IPA out of the printer.
- For **miniatures**, you may prefer to keep a room-temperature cure for slightly more toughness.

## Threads and inserts in resin

Heat-set inserts melt into thermoplastics. In cured resin they don't: the resin does nothing for a while, then crumbles. So the inserts were **glued** in instead, and compared with other ways of making an M3 thread. Two resins were tested, a dark tough resin and a translucent standard resin, with the same thread length in every sample.

![Bar chart: M3 pull-out loads in two resins for screws, tapped holes, printed threads and glued inserts, with PLA reference](images/resin-threads.png)

- **Threads modelled in CAD and printed were strongest** in both resins: 106 kg (tough) and 121 kg (translucent). M3 threads print fine on an MSLA printer.
  - Add about **0.05 mm** clearance on M3 threads. The right value depends on the resin, the print orientation, and how well the hole washes out.
- **Tapped holes were weaker than printed threads**, especially in the tough resin (55 kg), which seems sensitive to the notches a tap cuts. Resin parts often failed by **exploding** rather than stripping.
- **Inserts glued with resin failed** in the dark resin (6 kg). UV couldn't get through to cure the resin around the insert, and the runny resin didn't fill the gaps. In translucent resin it worked better but was unreliable.
- **Thick CA glue** in a plain hole gave 52–56 kg, about the same as screwing straight into the tough resin.
- **Shape the hole to the insert.** A pocket that follows the insert's stepped outline leaves a thin, even glue gap, and the insert can't fall in.
  - In translucent resin this raised CA-glued inserts to **82 kg**, and **2-part epoxy** to **over 100 kg**.
  - In the tough resin the gain was small (56–59 kg), and the epoxy didn't bond well.

![Diagram: straight hole leaves big glue gaps; stepped hole follows the insert for a thin, even glue film](images/insert-hole-shapes.png)

For comparison, a melted-in insert in **PLA** held **205 kg** and a tapped PLA hole 163 kg. Glued inserts in resin are weaker, but strength usually isn't the point. Inserts are for **repeated assembly** without wearing out the thread. Thick CA is the easy choice; epoxy gives a little more.

## Safety

- **Wear gloves** whenever you handle uncured resin. It can sensitise your skin and cause allergies.
- **Ventilate.** Resin smells, and the fumes probably aren't healthy.
- Wash in two IPA baths: a pre-wash, then a cleaner second bath (3–15 minutes each in these tests). Polypropylene trays and baskets survive IPA indefinitely.
- Standard resin isn't suitable for medical or skin-contact parts unless it's certified for that use.

## Related

- [Threads and inserts in FDM prints](../../design-for-printing/threads-and-inserts/README.md)
- [Printed threads and gears](../../design-for-printing/printed-threads-and-gears/README.md)
- [Annealing and remelting](../../finishing/annealing-and-remelting/README.md): heat treatment for FDM plastics.
- [Smoothing, solvents and coatings](../../finishing/smoothing-solvents-and-coatings/README.md): includes how standard resin reacted to an IPA soak.

## Sources

- CNC Kitchen, *STRONG parts from a Resin 3D Printer? Testing TOUGH Engineering Resin!* (2019): [notes](../../../sources/youtube/2019-04-19-cnc-kitchen-tough-resin.md)
- CNC Kitchen, *Mastering Heat-Set Inserts in Resin 3D Prints* (2022): [notes](../../../sources/youtube/2022-10-29-cnc-kitchen-inserts-in-resin.md)
- CNC Kitchen, *Why does Nobody Cure their Resin 3D Prints like this? (40% more strength)* (2024): [notes](../../../sources/youtube/2024-03-09-cnc-kitchen-heat-curing-resin.md)
- Formlabs, [Form Cure time and temperature settings](https://formlabs.com/global/support/Form-Cure-Time-and-Temperature-Settings/) and [Form Cure (2nd gen) settings](https://formlabs.com/support/Form-Cure-2nd-Generation-time-and-temperature-settings/).
