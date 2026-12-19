"""EDU-010 How Rivers Carve Valleys: the lower Shimshal River gorge (real terrain). The river is fed by snow and
glacier melt: low and clear in winter, high, fast and grey with rock flour in summer (80-85% of the sediment moves in
July-August in Hunza-type basins); stones carried by the water cut the bed deeper; the river joins the Hunza.
The loop runs winter -> summer -> winter. River width and colour are stylised (painted on the real terrain)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp

ID = "EDU-010"; SEC = 14.0; NF = int(SEC * kit.FPS)
def overlay(m, col):
    N = m.node_tree.nodes
    for k in ("season", "fl", "fade"):
        kit.value_node(m, k, 0.0)
    d = kit.attr(m, "riv"); a = kit.attr(m, "riv_s")
    w = kit.math_(m, "ADD", 0.035, kit.math_(m, "MULTIPLY", N["season"], 0.075))
    inside = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", w, d), 60.0, True)
    k = kit.math_(m, "MULTIPLY", inside, N["fade"])
    water = kit.mix_col(m, N["season"], (0.05, 0.22, 0.24), (0.42, 0.38, 0.32))
    pos = kit.node(m, "ShaderNodeNewGeometry"); sep = kit.node(m, "ShaderNodeSeparateXYZ"); kit.link(m, pos.outputs["Position"], sep.inputs[0])
    cmb = kit.node(m, "ShaderNodeCombineXYZ")
    kit.link(m, kit.math_(m, "MULTIPLY", kit.math_(m, "ADD", a, N["fl"]), 6.0), cmb.inputs[0])
    kit.link(m, kit.math_(m, "MULTIPLY", d, 60.0), cmb.inputs[1])
    nz = kit.node(m, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 3.0
    kit.link(m, cmb.outputs[0], nz.inputs["Vector"])
    foam = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", nz.outputs["Fac"], 0.55), 5.0, True)
    c = kit.mix_col(m, k, col, water)
    e = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", foam, k), kit.math_(m, "ADD", 0.15, kit.math_(m, "MULTIPLY", N["season"], 0.5)))
    em = kit.mix_col(m, e, (0, 0, 0), (0.80, 0.78, 0.72))
    return c, em

S = valley.build(NF, overlays=overlay, samples=28, region="gorge", center=(75.13, 36.49), fields=("riv",), sun_el=24, sun_az=225)
D, A = S.R.line_dist_s(S.F["Shimshal River"]["coordinates"])
kit.set_attr(S.terrain, "riv", D); kit.set_attr(S.terrain, "riv_s", A)
cam = kit.camera(lens=32, fstop=70)
tgt = valley.ll(S, 75.10, 36.515)
W = (1, 0.98, 0.94)
L = {
    "riv": kit.label("SHIMSHAL RIVER", valley.ll(S, 75.17, 36.488, 0.75), size=0.36, color=W, strength=1.6),
    "win": kit.label("WINTER: LOW AND CLEAR", valley.ll(S, 75.12, 36.53, 1.3), size=0.34, color=(0.80, 0.92, 1.0), strength=1.8),
    "sum": kit.label("SUMMER: HIGH, FAST AND GREY", valley.ll(S, 75.12, 36.53, 1.3), size=0.34, color=(1.0, 0.86, 0.62), strength=1.8),
    "hun": kit.label("TO THE HUNZA RIVER", valley.ll(S, 74.93, 36.505, 0.8), size=0.32, color=W, strength=1.6),
}
for o in L.values():
    c = o.constraints.new("COPY_ROTATION"); c.target = cam
st = {"fl": 0.0}

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, kit.orbit(tt, SEC, tgt, 11.0, 9.2, 120, swing=7.0, h_amp=0.12), tgt)
    season = 0.5 - 0.5 * math.cos(2 * math.pi * tt / SEC)
    kit.setv(S.mat, "season", season); kit.setv(S.mat, "fade", 1.0)
    st["fl"] -= (0.06 + 0.5 * season) / kit.FPS          # river flows toward decreasing along-line? (line starts upstream)
    kit.setv(S.mat, "fl", st["fl"])
    kit.set_alpha(L["riv"], 1.0)
    kit.set_alpha(L["win"], 1 - ramp(season, 0.25, 0.45))
    kit.set_alpha(L["sum"], ramp(season, 0.55, 0.75))
    kit.set_alpha(L["hun"], ramp(tt, 9.5, 10.3) * (1 - ramp(tt, 13.2, 13.9)))

kit.run(ID, NF, update, samples=28)
