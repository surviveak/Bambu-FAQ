"""Dual-view illusion example: a fish from the front, the word FISH from above.
Print it standing upright on the flat base, no supports needed.

Requires build123d (pip install build123d). Writes fish-dual-view.stl and .step
next to this script.

How it works: the silhouette is extruded front-to-back, the text is extruded
top-to-bottom, and the part is their intersection. Each view only "sees" one of
the two shapes.
"""
from pathlib import Path
from build123d import *

W, D, H = 100, 30, 50       # X width, Y depth (text height seen from above), Z height (silhouette height)
FONT_SIZE = 34
LETTERS = "FISH"

# Front view: fish silhouette in the XZ plane, extruded through the full depth (Y)
with BuildPart() as silhouette:
    with BuildSketch(Plane.XZ) as s:
        with Locations((40, H / 2)):
            Ellipse(40, H / 2 - 2)                       # body
        Polygon((72, H / 2), (W, H - 2), (W, 2), align=None)   # tail
    extrude(amount=-D)                                   # Plane.XZ normal points -Y, so extrude toward +Y

# Top view: text in the XY plane, extruded through the full height (Z).
# Letters are placed individually and overlapped slightly so they print as one piece.
with BuildPart() as text:
    with BuildSketch(Plane.XY) as t:
        x = 0
        for ch in LETTERS:
            with Locations((x, D / 2)):
                Text(ch, FONT_SIZE, font_style=FontStyle.BOLD, align=(Align.MIN, Align.CENTER))
            bb = t.sketch.bounding_box()
            x = bb.max.X - 0.6                           # overlap the next letter by 0.6 mm
    extrude(amount=H)

# Scale the text so its footprint exactly matches the silhouette's (W x D)
tb = text.part.bounding_box()
text_part = text.part.moved(Location((-tb.min.X, -tb.min.Y, 0)))
text_part = scale(text_part, by=(W / tb.size.X, D / tb.size.Y, 1))

result = silhouette.part & text_part

# Flat base: trim the curved belly so the part stands upright on the print bed
BASE = 5
result = result & Pos(W / 2, D / 2, BASE + H / 2) * Box(W + 10, D + 10, H)
result = result.moved(Location((0, 0, -BASE)))

out = Path(__file__).with_name("fish-dual-view")
export_stl(result, str(out) + ".stl")
export_step(result, str(out) + ".step")
bb = result.bounding_box()
print(f"volume {result.volume:.0f} mm3, size {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm")
