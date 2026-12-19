"""EDU-006 Rivers Made of Ice, shown on Yazghil Glacier (real terrain): snow builds up high (accumulation), is
pressed into firn and ice, the ice flows downhill, and melts low down (ablation); the boundary is the equilibrium
line. The line is drawn at 5,360 m, the mean elevation of Himalaya-Karakoram glaciers that the sources use as a
rough proxy for it (key_facts); flow dashes, tints and snowfall are stylised."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp

ID = "EDU-006"; SEC = 14.0; NF = int(SEC * kit.FPS)
ELA = 5.36
V = {}
def overlay(m, col):
    for k in ("acc", "flow", "abl", "line", "fl"):
        V[k] = kit.value_node(m, k, 0.0)
    mask = kit.attr(m, "yaz"); s = kit.attr(m, "yaz_s")
    pos = kit.node(m, "ShaderNodeNewGeometry"); sep = kit.node(m, "ShaderNodeSeparateXYZ"); kit.link(m, pos.outputs["Position"], sep.inputs[0])
    z = sep.outputs[2]
    above = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", z, ELA), 12.0, True)
    below = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", ELA, z), 12.0, True)
    a = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", mask, above), kit.math_(m, "MULTIPLY", V["acc"], 0.65))
    c = kit.mix_col(m, a, col, (0.80, 0.90, 1.0))
    b = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", mask, below), kit.math_(m, "MULTIPLY", V["abl"], 0.55))
    c = kit.mix_col(m, b, c, (0.55, 0.42, 0.30))
    # flow dashes moving down-glacier
    cmb = kit.node(m, "ShaderNodeCombineXYZ")
    kit.link(m, kit.math_(m, "MULTIPLY", kit.math_(m, "ADD", s, V["fl"]), 1.4), cmb.inputs[0])
    kit.link(m, kit.math_(m, "MULTIPLY", kit.math_(m, "ADD", sep.outputs[0], sep.outputs[1]), 4.0), cmb.inputs[1])
    nz = kit.node(m, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 1.0
    kit.link(m, cmb.outputs[0], nz.inputs["Vector"])
    dash = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", nz.outputs["Fac"], 0.56), 6.0, True)
    inner = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", mask, 0.6), 2.5, True)
    e1 = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", dash, inner), kit.math_(m, "MULTIPLY", V["flow"], 1.6))
    # equilibrium line (gold)
    d = kit.math_(m, "ABSOLUTE", kit.math_(m, "SUBTRACT", z, ELA))
    ln = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", 1.0, kit.math_(m, "MULTIPLY", d, 60.0, True)), kit.math_(m, "MULTIPLY", inner, V["line"]))
    em = kit.mix_col(m, e1, (0, 0, 0), (0.70, 0.88, 1.0))
    em = kit.mix_col(m, kit.math_(m, "MULTIPLY", ln, 2.5), em, (1.0, 0.62, 0.18), "ADD")
    c = kit.mix_col(m, kit.math_(m, "MULTIPLY", ln, 0.8), c, (1.0, 0.72, 0.30))
    return c, em

S = valley.build(NF, overlays=overlay, samples=28, fields=("glac", "riv", "khur"))
mask, sd = valley.glacier_field(S, "Yazghil Glacier")
kit.set_attr(S.terrain, "yaz", kit.blur(mask.astype(float), 1)); kit.set_attr(S.terrain, "yaz_s", sd)
acc = mask & (S.R.Z > ELA + 0.05)
snow, snow_upd = valley.snowfall(S, acc, n=1800, height=1.2, period=3.5, size=0.028)
cam = kit.camera(lens=30, fstop=80)
tgt = valley.ll(S, 75.31, 36.30)
W = (1, 0.98, 0.94)
L = {
    "yaz": kit.label("YAZGHIL GLACIER", valley.ll(S, 75.33, 36.33, 1.5), size=0.75, color=W, strength=1.6),
    "acc": kit.label("SNOW BUILDS UP", valley.ll(S, 75.275, 36.27, 1.3), size=0.70, color=(0.85, 0.93, 1.0), strength=1.8),
    "flow": kit.label("ICE FLOWS DOWNHILL", valley.ll(S, 75.33, 36.33, 0.9), size=0.65, color=(0.80, 0.92, 1.0), strength=1.8),
    "ela": kit.label("EQUILIBRIUM LINE", valley.ll(S, 75.30, 36.29, 1.0), size=0.60, color=(1.0, 0.78, 0.45), strength=1.9),
    "abl": kit.label("ICE MELTS LOW DOWN", valley.ll(S, 75.355, 36.35, 1.2), size=0.60, color=(1.0, 0.86, 0.70), strength=1.8),
}
for o in L.values():
    c = o.constraints.new("COPY_ROTATION"); c.target = cam
st = {"fl": 0.0}

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, kit.orbit(tt, SEC, tgt, 13.0, 15.0, 140, swing=6.0, h_amp=0.15), tgt)
    out = 1 - ramp(tt, 13.0, 13.9)
    a = ramp(tt, 0.3, 1.5) * out; fl = ramp(tt, 6.6, 7.6) * out; ab = ramp(tt, 10.2, 11.0) * out
    kit.setv(S.mat, "acc", a); kit.setv(S.mat, "flow", fl); kit.setv(S.mat, "abl", ab); kit.setv(S.mat, "line", ab)
    st["fl"] -= 0.45 / kit.FPS
    kit.setv(S.mat, "fl", st["fl"] % 1000)
    snow_upd(tt, amount=ramp(tt, 0.0, 0.8) * (1 - ramp(tt, 6.4, 7.2)) + 0.0)
    kit.set_alpha(L["yaz"], ramp(tt, 0.2, 1.0) * (1 - ramp(tt, 3.4, 4.0)))
    kit.set_alpha(L["acc"], ramp(tt, 0.8, 1.5) * (1 - ramp(tt, 6.4, 7.0)))
    kit.set_alpha(L["flow"], ramp(tt, 7.0, 7.6) * (1 - ramp(tt, 10.0, 10.5)))
    kit.set_alpha(L["ela"], ramp(tt, 10.4, 11.0) * out)
    kit.set_alpha(L["abl"], ramp(tt, 10.8, 11.4) * out)

kit.run(ID, NF, update, samples=28)
