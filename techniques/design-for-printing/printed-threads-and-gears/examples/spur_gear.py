"""Involute spur gears for 3D printing, in build123d (free, Python).

Usage:  python3 spur_gear.py            -> writes gear_18t.step/.stl and gear_12t.step/.stl
Edit the settings at the bottom. Pairs that mesh need the same module and pressure angle.

Printing tweaks built in (from CNC Kitchen's gear repair videos):
- backlash: thins each tooth slightly so printed gears don't bind (0.1-0.2 mm is a good start)
- tooth_chamfer: small chamfer on the top tooth edges
- foot_chamfer: chamfer on the bottom edge to cancel elephant foot (0.3 mm worked for module 1)
"""
import math
from build123d import *

def gear_teeth(z, m, pa_deg=20.0, backlash=0.0, steps=10):
    """Per-tooth point lists (left flank root->tip, right flank tip->root, root arc) of an
    involute spur gear (mm). Root circle = pitch radius - 1.25 m."""
    pa = math.radians(pa_deg)
    r = m * z / 2; rb = r * math.cos(pa); ra = r + m; rf = r - 1.25 * m
    inv = lambda a: math.tan(a) - a
    half_base = math.pi / (2 * z) - (backlash / 2) / r + inv(pa)
    t_max = math.sqrt((ra / rb) ** 2 - 1)
    t0 = math.sqrt(max((max(rb, rf) / rb) ** 2 - 1, 0))
    teeth = []
    for k in range(z):
        rot = 2 * math.pi * k / z
        def flank(sign):
            pts = []
            for i in range(steps + 1):
                t = t0 + (t_max - t0) * i / steps
                rr = rb * math.hypot(1, t)
                ang = rot + sign * (half_base - (t - math.atan(t)))
                pts.append((rr * math.cos(ang), rr * math.sin(ang)))
            return pts
        left, right = flank(-1), flank(+1)
        a_l, a_r = rot - half_base, rot + half_base
        root_l = (rf * math.cos(a_l), rf * math.sin(a_l)) if rf < rb else None
        root_r = (rf * math.cos(a_r), rf * math.sin(a_r)) if rf < rb else None
        teeth.append(dict(left=left, right=right[::-1], root_l=root_l, root_r=root_r,
                          a_r=a_r, a_next=rot + 2 * math.pi / z - half_base, rf=rf, ra=ra, rot=rot))
    return teeth

def spur_gear(z, m=1.0, thickness=5.0, bore=3.0, pa_deg=20.0, backlash=0.15,
              tooth_chamfer=0.3, foot_chamfer=0.3):
    with BuildPart() as g:
        with BuildSketch():
            with BuildLine():
                T = gear_teeth(z, m, pa_deg, backlash)
                for k, t in enumerate(T):
                    nxt = T[(k + 1) % z]
                    start = t["root_l"] or t["left"][0]
                    if t["root_l"]: Line(t["root_l"], t["left"][0])
                    Spline(*t["left"])
                    tip_mid = (t["ra"] * math.cos(t["rot"]), t["ra"] * math.sin(t["rot"]))
                    ThreePointArc(t["left"][-1], tip_mid, t["right"][0])
                    Spline(*t["right"])
                    end = t["right"][-1]
                    if t["root_r"]: Line(end, t["root_r"]); end = t["root_r"]
                    nstart = nxt["root_l"] or nxt["left"][0]
                    am = (t["a_r"] + t["a_next"]) / 2
                    ThreePointArc(end, (t["rf"] * math.cos(am), t["rf"] * math.sin(am)), nstart)
            make_face()
            Circle(bore / 2, mode=Mode.SUBTRACT)
        extrude(amount=thickness)
        if foot_chamfer:
            bottom = g.edges().filter_by(Axis.Z, reverse=True).group_by(Axis.Z)[0]
            try: chamfer(bottom.filter_by(lambda e: e.center().length > bore), foot_chamfer)
            except Exception as e: print("foot chamfer skipped:", e)
        if tooth_chamfer:
            top = g.edges().filter_by(Axis.Z, reverse=True).group_by(Axis.Z)[-1]
            try: chamfer(top.filter_by(lambda e: e.center().length > bore), tooth_chamfer)
            except Exception as e: print("tooth chamfer skipped:", e)
    return g.part

if __name__ == "__main__":
    # The salad-spinner pair from the video: module 1, 18 and 12 teeth, 3 mm bores.
    # Centre distance = m * (z1 + z2) / 2 = 15 mm.
    for z, t in ((18, 5.0), (12, 11.0)):
        part = spur_gear(z, m=1.0, thickness=t, bore=3.0, pa_deg=20.0, backlash=0.15)
        export_step(part, f"gear_{z}t.step"); export_stl(part, f"gear_{z}t.stl")
        bb = part.bounding_box()
        print(f"{z} teeth: outside diameter {bb.size.X:.2f} mm (theory {1.0*(z+2):.2f}), volume {part.volume:.0f} mm^3")
