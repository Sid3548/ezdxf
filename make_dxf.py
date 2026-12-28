"""Create the DXF file to compare the clipping of filled polygons with CAD applications."""
import sys
import ezdxf
from ezdxf import xclip
from ezdxf.enums import TextEntityAlignment as A

doc = ezdxf.new("R2018", setup=True)
doc.header["$XCLIPFRAME"] = 2
doc.header["$INSUNITS"] = 0
msp = doc.modelspace()
blk = doc.blocks.new("BACKGROUND")
hatch = blk.add_hatch(color=30)
hatch.paths.add_polyline_path([(0, 0), (100, 0), (100, 100), (0, 100)])
for i in (30, 50, 70):
    blk.add_line((0, i), (100, i), dxfattribs={"color": 5})
blk.add_circle((30, 30), 18, dxfattribs={"color": 1})
blk.add_circle((65, 65), 18, dxfattribs={"color": 1})
CASES = [
    ("0: NOT CLIPPED", None),
    ("1: RECTANGLE (CONTROL)", [(20, 20), (80, 20), (80, 80), (20, 80)]),
    ("2: L-SHAPE", [(20, 20), (80, 20), (80, 40), (40, 40), (40, 80), (20, 80)]),
    ("3: U-SHAPE", [(20, 20), (80, 20), (80, 80), (60, 80), (60, 40), (40, 40), (40, 80), (20, 80)]),
]
for i, (label, path) in enumerate(CASES):
    x = i * 120
    insert = msp.add_blockref("BACKGROUND", (x, 0))
    if path:
        xclip.XClip(insert).set_block_clipping_path(path)
    msp.add_text(label, height=5).set_placement((x + 50, -12), align=A.MIDDLE_CENTER)
doc.set_modelspace_vport(height=180, center=(230, 45))
auditor = doc.audit()
assert not auditor.has_issues
doc.saveas(sys.argv[1])
