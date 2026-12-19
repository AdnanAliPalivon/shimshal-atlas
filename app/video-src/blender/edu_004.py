"""EDU-004 The Great Sliding Crack: two blocks slide past each other along the Karakoram Fault (right-lateral).
Facts: the Karakoram Fault is right-lateral (dextral): looking across it, the far side has moved to the right;
maximum offset along its central part c. 120 km, minimum 17-25 km (teams disagree). Camera looks north from the
south block, so the far (north) block moves to the viewer's right (+x), the near block to the left."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks
from kit import ramp, lerp

ID = "EDU-004"; SEC = 14.0; NF = int(SEC * kit.FPS); TAIL = 30
blocks.studio(NF, samples=40, floor_z=-1.62)

def hills(X, Y):
    return (0.16 * np.sin(X * 0.9 + 0.3) * np.cos(Y * 0.7 - 0.4) + 0.08 * np.sin(X * 2.1 + Y * 1.3)
            + 0.04 * np.cos(X * 3.7 - Y * 2.9) + 0.03 * np.sin(X * 6.1 + Y * 4.3) + 0.10 + 0.22 * np.clip(Y - 1.2, 0, None) ** 1.5)
def riv(y): return 1.7 + 0.32 * np.sin(y * 1.7 + 0.6)
def surf(X, Y, t):
    top = hills(X, Y) - 0.16 * np.exp(-((X - riv(Y)) / 0.42) ** 2) + 0.02
    warp = 0.05 * np.sin(X * 0.8 + Y * 0.3)
    return [np.full_like(X, -1.6), -1.22 + warp, -0.86 + warp * 0.8, -0.55 + warp * 0.6, -0.28 + warp * 0.4,
            np.minimum(top - 0.07, -0.08 + warp * 0.2), top]

cols = [(0.20, 0.13, 0.12), (0.07, 0.065, 0.07), (0.34, 0.19, 0.07), (0.27, 0.25, 0.21), (0.24, 0.09, 0.05), (0.26, 0.19, 0.10)]
mats = [blocks.strata_mat(f"L{k}", c, band=0.10 if k in (2, 3, 4) else 0.03, band_scale=18 + 4 * k) for k, c in enumerate(cols)]
mats[-1] = blocks.ground_mat("Topsoil", snow_z=0.55)

DMAX = 1.8
def offset(t): return DMAX * ramp(t, 1.6, 11.0, kit.smoother)
GAP = 0.045
north = blocks.Block("North", -4.2, 4.2, GAP, 2.6, 170, 54, mats, surf, move=lambda X, Y, t: (offset(t) / 2, 0))
south = blocks.Block("South", -4.2, 4.2, -2.6, -GAP, 170, 54, mats, surf, move=lambda X, Y, t: (-offset(t) / 2, 0))

# road (with dashed centre line) and a meandering river, both cut by the fault
road = kit.mat("Road", (0.045, 0.045, 0.05), rough=0.6, spec=0.3)
P = road.node_tree.nodes["Principled BSDF"]
uv = kit.node(road, "ShaderNodeUVMap"); sep = kit.node(road, "ShaderNodeSeparateXYZ"); kit.link(road, uv.outputs[0], sep.inputs[0])
dash = kit.math_(road, "LESS_THAN", kit.math_(road, "FRACT", kit.math_(road, "MULTIPLY", sep.outputs[0], 5.0)), 0.5)
mid = kit.math_(road, "LESS_THAN", kit.math_(road, "ABSOLUTE", kit.math_(road, "SUBTRACT", sep.outputs[1], 0.5)), 0.07)
kit.link(road, kit.mix_col(road, kit.math_(road, "MULTIPLY", dash, mid), (0.045, 0.045, 0.05), (0.85, 0.66, 0.30)), P.inputs["Base Color"])
water = kit.mat("River", (0.06, 0.24, 0.30), rough=0.3, spec=0.35)
ys_s = np.linspace(-2.6, -GAP - 0.004, 60); ys_n = np.linspace(GAP + 0.004, 2.6, 60)
RX = -1.1
r_s, up_rs = blocks.surface_line("RoadS", np.c_[np.full_like(ys_s, RX), ys_s], south, 0.17, road)
r_n, up_rn = blocks.surface_line("RoadN", np.c_[np.full_like(ys_n, RX), ys_n], north, 0.17, road)
w_s, up_ws = blocks.surface_line("RivS", np.c_[riv(ys_s), ys_s], south, 0.22, water, lift=0.006)
w_n, up_wn = blocks.surface_line("RivN", np.c_[riv(ys_n), ys_n], north, 0.22, water, lift=0.006)

# motion arrows floating above each block (gold), and labels
gold = kit.emit_mat("Gold", (0.80, 0.36, 0.05), 0.9)
an = kit.arrow_mesh("ArrowN", length=1.5, width=0.12, head=0.36, head_w=0.38, thick=0.03); an.data.materials.append(gold)
as_ = kit.arrow_mesh("ArrowS", length=1.5, width=0.12, head=0.36, head_w=0.38, thick=0.03); as_.data.materials.append(gold)
as_.rotation_euler = (0, 0, math.pi)
cam = kit.camera(lens=40, fstop=7.0)
TGT = (0.0, 0.3, -0.55)
lab_f = kit.label("KARAKORAM FAULT", (-3.0, 0.0, 0.62), size=0.21, cam=cam, color=(0.96, 0.94, 0.90), strength=2.2)
lab_o = kit.label("UP TO ~120 KM", (0.0, 0.0, 0.62), size=0.19, cam=cam, color=(0.95, 0.80, 0.52), strength=2.4)
dim = kit.ribbon("Dim", [(0, 0, 0.36), (1, 0, 0.36)], 0.025); dim.data.materials.append(kit.emit_mat("DimMat", (0.95, 0.75, 0.45), 2.0, alpha=0.999))

def update(f, t):
    tt = t % SEC if f <= NF else SEC + (t - SEC)          # tail frames hold the final state
    tc = t % SEC
    p = kit.orbit(tc, SEC, TGT, 13.0, 6.2, 188, swing=6.0, h_amp=0.15)
    kit.set_cam(cam, p, TGT)
    tt = min(t, SEC)
    d = offset(tt)
    north.update(tt); south.update(tt)
    up_rs(-d / 2); up_rn(d / 2); up_ws(-d / 2); up_wn(d / 2)
    a = ramp(tt, 1.2, 2.2) * (1 - ramp(tt, 11.2, 12.0))
    an.location = (0.9 + d / 2, 1.0, 0.42); an.scale = (a, a, a)
    as_.location = (-0.9 - d / 2 + 0.0, -1.0, 0.42); as_.scale = (a, a, a)
    an.hide_render = as_.hide_render = a < 0.01
    kit.set_alpha(lab_f, ramp(tt, 0.4, 1.4))
    o = ramp(tt, 10.6, 11.6)
    kit.set_alpha(lab_o, o); kit.set_alpha(dim, o)
    x0, x1 = RX - d / 2, RX + d / 2
    dim.location = (x0, 0, 0); dim.scale = (max(x1 - x0, 1e-3), 1, 1)
    lab_o.location = ((x0 + x1) / 2, 0.0, 0.62)

kit.run(ID, NF, update, samples=16, tail=TAIL)
