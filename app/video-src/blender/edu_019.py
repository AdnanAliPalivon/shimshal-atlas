"""EDU-019 Checking a Glacier's Health (mass balance), on Khurdopin Glacier (real terrain): snow adds ice high up,
melting removes it low down, the difference is the mass balance; satellites map glacier height; before the 2017
surge Khurdopin's surface rose 50-160 m between km 3 and km 12 (2015-2017). Tints, the scan sweep and the
height-change colours are stylised; the thickening band follows the km 3-12 fact along the glacier."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp

ID = "EDU-019"; SEC = 14.0; NF = int(SEC * kit.FPS)
ELA = 5.36
def overlay(m, col):
    for k in ("acc", "abl", "scan", "map"):
        kit.value_node(m, k, 0.0)
    N = m.node_tree.nodes
    mask = kit.attr(m, "khur"); s = kit.attr(m, "khur_s")
    pos = kit.node(m, "ShaderNodeNewGeometry"); sep = kit.node(m, "ShaderNodeSeparateXYZ"); kit.link(m, pos.outputs["Position"], sep.inputs[0])
    z = sep.outputs[2]
    above = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", z, ELA), 10.0, True)
    below = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", ELA, z), 10.0, True)
    a = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", mask, above), kit.math_(m, "MULTIPLY", N["acc"], 0.45))
    c = kit.mix_col(m, a, col, (0.62, 0.84, 1.0))
    b = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", mask, below), kit.math_(m, "MULTIPLY", N["abl"], 0.40))
    c = kit.mix_col(m, b, c, (0.85, 0.45, 0.22))
    # satellite height-change map: thickening (blue) between km 3 and km 12, revealed behind a scan line moving up-glacier
    band = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", s, 2.6), 2.0, True),
                     kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", 12.4, s), 2.0, True))
    shown = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", N["scan"], s), 3.0, True)
    k = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", mask, shown), N["map"])
    peak = kit.math_(m, "SUBTRACT", 1.0, kit.math_(m, "ABSOLUTE", kit.math_(m, "DIVIDE", kit.math_(m, "SUBTRACT", s, 7.5), 5.0)))
    th = kit.math_(m, "MULTIPLY", band, kit.math_(m, "ADD", 0.45, kit.math_(m, "MULTIPLY", peak, 0.55)))
    mapcol = kit.mix_col(m, th, (0.50, 0.50, 0.48), (0.10, 0.35, 0.95))
    c = kit.mix_col(m, kit.math_(m, "MULTIPLY", k, 0.75), c, mapcol)
    line = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", 1.0, kit.math_(m, "MULTIPLY", kit.math_(m, "ABSOLUTE", kit.math_(m, "SUBTRACT", s, N["scan"])), 6.0, True)), kit.math_(m, "MULTIPLY", mask, N["map"]))
    em = kit.mix_col(m, kit.math_(m, "MULTIPLY", line, 2.0), (0, 0, 0), (0.75, 0.95, 1.0))
    em = kit.mix_col(m, kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", th, k), 0.35), em, (0.2, 0.45, 1.0), "ADD")
    return c, em

S = valley.build(NF, overlays=overlay, samples=28)
acc = S.khur_mask & (S.R.Z > ELA + 0.05)
snow, snow_upd = valley.snowfall(S, acc, n=2200, height=1.3, period=3.5, size=0.03)
# melt drips: same helper, warm and short, over the low tongue (rising instead would be odd; we use small sparkles)
abl = S.khur_mask & (S.R.Z < 4.4) & (S.khur_s < 14)
melt, melt_upd = valley.snowfall(S, abl, n=900, height=0.25, period=1.75, size=0.022, color=(1.0, 0.62, 0.30), strength=2.4, seed=4)
# a small satellite crossing high above
sat_m = kit.mat("Sat", (0.7, 0.7, 0.72), rough=0.3, metal=0.8)
pan_m = kit.mat("Panel", (0.05, 0.10, 0.25), rough=0.2, spec=0.8)
bpy.ops.mesh.primitive_cube_add(size=0.35); sat = bpy.context.active_object; sat.data.materials.append(sat_m)
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx * 0.75, 0, 0)); p = bpy.context.active_object
    p.scale = (0.55, 0.22, 0.02); p.data.materials.append(pan_m); p.parent = sat
cam = kit.camera(lens=30, fstop=90)
tgt = valley.ll(S, 75.50, 36.262)
W = (1, 0.98, 0.94)
L = {
    "acc": kit.label("SNOW ADDS ICE  +", valley.ll(S, 75.55, 36.18, 1.4), size=0.85, color=(0.80, 0.92, 1.0), strength=1.8),
    "abl": kit.label("MELTING TAKES ICE AWAY  −", valley.ll(S, 75.47, 36.33, 0.9), size=0.80, color=(1.0, 0.80, 0.62), strength=1.8),
    "sat": kit.label("SATELLITES MAP ITS HEIGHT", valley.ll(S, 75.50, 36.27, 2.6), size=0.80, color=W, strength=1.8),
    "thick": kit.label("2015-2017: 50 TO 160 m THICKER", valley.ll(S, 75.50, 36.27, 1.0), size=0.75, color=(0.62, 0.80, 1.0), strength=2.0),
}
for o in L.values():
    c = o.constraints.new("COPY_ROTATION"); c.target = cam
p0 = np.array(valley.ll(S, 75.30, 36.40, 7.0)); p1 = np.array(valley.ll(S, 75.70, 36.12, 7.0))

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, kit.orbit(tt, SEC, tgt, 21.0, 15.5, 352, swing=5.0, h_amp=0.15), tgt)
    out = 1 - ramp(tt, 13.0, 13.9)
    kit.setv(S.mat, "acc", ramp(tt, 0.3, 1.3) * out)
    kit.setv(S.mat, "abl", ramp(tt, 3.4, 4.4) * out)
    kit.setv(S.mat, "map", ramp(tt, 7.0, 7.6) * out)
    kit.setv(S.mat, "scan", -1.0 + 21.0 * ramp(tt, 7.2, 10.6, kit.smooth))
    snow_upd(tt, amount=ramp(tt, 0.0, 0.8) * (1 - ramp(tt, 6.6, 7.2)))
    melt_upd(tt, amount=ramp(tt, 3.4, 4.2) * (1 - ramp(tt, 6.6, 7.2)))
    u = ramp(tt, 6.6, 11.2, lambda x: x)
    sat.location = tuple(p0 + (p1 - p0) * u); sat.rotation_euler = (0, 0, -0.6)
    sat.hide_render = (u <= 0.0) or (u >= 1.0)
    for ch in sat.children: ch.hide_render = sat.hide_render
    kit.set_alpha(L["acc"], ramp(tt, 0.8, 1.5) * (1 - ramp(tt, 6.6, 7.1)))
    kit.set_alpha(L["abl"], ramp(tt, 3.8, 4.5) * (1 - ramp(tt, 6.6, 7.1)))
    kit.set_alpha(L["sat"], ramp(tt, 7.2, 7.8) * (1 - ramp(tt, 10.2, 10.7)))
    kit.set_alpha(L["thick"], ramp(tt, 10.4, 11.0) * out)

kit.run(ID, NF, update, samples=28)
