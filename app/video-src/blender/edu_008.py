"""EDU-008 The Glaciers That Didn't Shrink (Karakoram anomaly), wide real-terrain view over the Shimshal glaciers.
Most mountain glaciers shrink; many Karakoram glaciers have stayed about the same (slight gains / balanced budgets
since ~2000); explanations: winter westerly storms bring snow, cooler cloudier summers, very high cold glacier tops;
the anomaly is not expected to last as warming continues. Glacier tint, snow drift and arrows are stylised."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp

ID = "EDU-008"; SEC = 14.0; NF = int(SEC * kit.FPS)
def overlay(m, col):
    N = m.node_tree.nodes
    kit.value_node(m, "g", 0.0); kit.value_node(m, "hi", 0.0)
    g = kit.attr(m, "glac")
    pos = kit.node(m, "ShaderNodeNewGeometry"); sep = kit.node(m, "ShaderNodeSeparateXYZ"); kit.link(m, pos.outputs["Position"], sep.inputs[0])
    hi = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", sep.outputs[2], 5.6), 4.0, True)
    c = kit.mix_col(m, kit.math_(m, "MULTIPLY", g, kit.math_(m, "MULTIPLY", N["g"], 0.35)), col, (0.55, 0.78, 1.0))
    em = kit.mix_col(m, kit.math_(m, "MULTIPLY", g, kit.math_(m, "MULTIPLY", N["g"], 0.12)), (0, 0, 0), (0.45, 0.70, 1.0))
    em = kit.mix_col(m, kit.math_(m, "MULTIPLY", hi, kit.math_(m, "MULTIPLY", N["hi"], 0.25)), em, (0.85, 0.92, 1.0), "ADD")
    return c, em

S = valley.build(NF, overlays=overlay, samples=28, sun_el=24, sun_az=215, haze_amt=0.45, haze_dist=120.0)
high = S.R.Z > 5.4
snow, snow_upd = valley.snowfall(S, high & (np.random.default_rng(2).random(high.shape) < 0.25), n=2600, height=2.0, period=3.5, size=0.07, seed=9)
cam = kit.camera(lens=28, fstop=None)
tgt = valley.ll(S, 75.42, 36.30)
W = (1, 0.98, 0.94)
L = {
    "kar": kit.label("KARAKORAM GLACIERS: ABOUT THE SAME SIZE", valley.ll(S, 75.42, 36.30, 3.0), size=1.25, color=W, strength=1.7),
    "west": kit.label("WINTER SNOW FROM THE WEST", valley.ll(S, 75.36, 36.27, 3.6), size=1.25, color=(0.80, 0.92, 1.0), strength=1.9),
    "high": kit.label("HIGH, COLD GLACIER TOPS", valley.ll(S, 75.45, 36.20, 2.6), size=1.15, color=(0.88, 0.95, 1.0), strength=1.8),
}
for o in L.values():
    c = o.constraints.new("COPY_ROTATION"); c.target = cam
arr_m = kit.emit_mat("WindArrow", (0.80, 0.90, 1.0), 1.4)
arrows = []
for i, (lo, la) in enumerate([(75.18, 36.22), (75.16, 36.30), (75.20, 36.38)]):
    a = kit.arrow_mesh(f"W{i}", length=4.0, width=0.30, head=1.0, head_w=0.9, thick=0.05); a.data.materials.append(arr_m)
    a.visible_shadow = False
    arrows.append((a, valley.ll(S, lo, la, 2.4), i))

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, kit.orbit(tt, SEC, tgt, 24.0, 19.0, 172, swing=4.0, h_amp=0.2), tgt)
    out = 1 - ramp(tt, 13.0, 13.9)
    kit.setv(S.mat, "g", ramp(tt, 3.2, 4.2) * out * (0.85 + 0.15 * math.sin(tt * 1.8)))
    kit.setv(S.mat, "hi", ramp(tt, 8.4, 9.4) * (1 - ramp(tt, 10.4, 11.2)))
    snow_upd(tt, amount=ramp(tt, 6.8, 7.6) * (1 - ramp(tt, 10.4, 11.2)))
    aa = ramp(tt, 6.8, 7.5) * (1 - ramp(tt, 10.2, 10.9))
    for a, p, i in arrows:
        k = ((tt * 0.35 + i * 0.33) % 1.0)
        a.location = (p[0] - 6 + 10 * k, p[1], p[2] + 0.3 * math.sin(tt + i))
        s_ = aa * min(1.0, k * 5, (1 - k) * 5)
        a.scale = (s_, s_, s_); a.hide_render = s_ < 0.01
    kit.set_alpha(L["kar"], ramp(tt, 3.4, 4.0) * (1 - ramp(tt, 6.6, 7.0)))
    kit.set_alpha(L["west"], ramp(tt, 7.0, 7.6) * (1 - ramp(tt, 8.6, 9.0)))
    kit.set_alpha(L["high"], ramp(tt, 9.0, 9.5) * (1 - ramp(tt, 10.6, 11.0)))

kit.run(ID, NF, update, samples=28)
