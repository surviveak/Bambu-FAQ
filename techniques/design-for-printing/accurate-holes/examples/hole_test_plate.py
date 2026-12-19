"""Hole test plate: round holes and polyholes side by side, 3 to 10 mm.

Top row: round holes. Bottom row: polyholes. Print it flat, measure each hole with calipers or drill bits used as gauges,
and compare round vs polyhole. Requires build123d (pip install build123d).
Writes hole-test-plate.stl and .step next to this script.
"""
import math
from pathlib import Path
from build123d import *

SIZES = [3, 4, 5, 6, 8, 10]          # nominal diameters in mm
PITCH = 16                            # spacing between hole centers
T = 4                                 # plate thickness

def polyhole(d):
    """nophead's polyhole: a polygon sized so its flats sit on the nominal diameter.
    Side count n = max(round(2*d), 3). Circumradius = r / cos(pi/n)."""
    n = max(round(2 * d), 3)
    R = (d / 2) / math.cos(math.pi / n)
    return RegularPolygon(R, n, major_radius=True)

W = PITCH * len(SIZES) + 8
H = 52
with BuildPart() as plate:
    Box(W, H, T, align=(Align.MIN, Align.MIN, Align.MIN))
    top = plate.faces().sort_by(Axis.Z)[-1]
    for i, d in enumerate(SIZES):
        x = 4 + PITCH / 2 + i * PITCH
        with BuildSketch(Plane.XY.offset(T)):
            with Locations((x, 34)):
                Circle(d / 2)                     # row 1: true circles
            with Locations((x, 14)):
                polyhole(d)                       # row 2: polyholes
        extrude(amount=-T, mode=Mode.SUBTRACT)
        with BuildSketch(Plane.XY.offset(T)):     # size labels, engraved 0.6 mm
            with Locations((x, 47)):
                Text(str(d), 5, align=(Align.CENTER, Align.CENTER))
        extrude(amount=-0.6, mode=Mode.SUBTRACT)

out = Path(__file__).with_name("hole-test-plate")
export_stl(plate.part, str(out) + ".stl")
export_step(plate.part, str(out) + ".step")
bb = plate.part.bounding_box()
print(f"plate {bb.size.X:.0f} x {bb.size.Y:.0f} x {bb.size.Z:.0f} mm")
