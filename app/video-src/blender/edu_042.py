"""EDU-042 The Lake on the Roof: the Shimshal Pamir lakes (Shuvorth) near Shimshal Pass, about 4,755 m, fed by
glacier meltwater through streams and springs. Real terrain (DEM + Sentinel-2 2016); lake outlines from
data/geojson; the meltwater path is traced downhill on the DEM from the Shuwert Glacier snout (stylised)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp

ID = "EDU-042"; SEC = 14.0; NF = int(SEC * kit.FPS)
S = valley.build(NF, samples=28, region="shuvorth", center=(75.685, 36.445), fields=(), sun_el=24, sun_az=228, haze_dist=90.0)
R = S.R
lakes = np.zeros(R.X.shape, bool)
for n in ("Shimshal Pass lake (largest)", "Shimshal Pass lake (north-west)", "Shimshal Pass pond (south-east)"):
    lakes |= R.poly_mask(S.F[n]["coordinates"])
lev = float(np.median(R.Z[lakes])) + 0.004
print("lake level km", lev, "cells", lakes.sum())
near = kit.blur(lakes.astype(float), 4) > 0.01          # stream target zone
shore = kit.blur(lakes.astype(float), 1) > 0.2             # real outlines, one cell of overlap so the water meets the bank
# glossy, slightly see-through water (small mesh, so blending is cheap); the dark lake in the imagery shows through
wm = kit.mat("Shuvorth", (0.015, 0.07, 0.08), rough=0.035, spec=0.9, alpha=0.72)
wm.surface_render_method = "BLENDED"
nzn = kit.node(wm, "ShaderNodeTexNoise"); nzn.inputs["Scale"].default_value = 60.0; nzn.inputs["Detail"].default_value = 2.0
bpn = kit.node(wm, "ShaderNodeBump"); bpn.inputs["Strength"].default_value = 0.05
kit.link(wm, nzn.outputs["Fac"], bpn.inputs["Height"]); kit.link(wm, bpn.outputs["Normal"], wm.node_tree.nodes["Principled BSDF"].inputs["Normal"])
wb = valley.water_body(S, shore & (R.Z < lev + 0.012), "Lake", wm); wb.location.z = lev
wb.visible_shadow = False
# meltwater stream: steepest-descent paths from high ground around the lakes; keep the longest one that ends in a lake
Zb = kit.blur(R.Z, 2)
def descend(j, i):
    path = [(j, i)]
    for _ in range(1500):
        a0, a1, b0, b1 = max(j - 1, 0), min(j + 2, R.ny), max(i - 1, 0), min(i + 2, R.nx)
        win = Zb[a0:a1, b0:b1]; k = np.unravel_index(np.argmin(win), win.shape)
        nj, ni = a0 + k[0], b0 + k[1]
        if Zb[nj, ni] >= Zb[j, i]: return path, False
        j, i = nj, ni; path.append((j, i))
        if near[j, i]: return path, True
    return path, False
cx, cy = S.fr.xy(75.684, 36.441)
dist = np.hypot(R.X - cx, R.Y - cy)
cand = np.argwhere((dist < 6.0) & (dist > 2.0) & (R.Z > lev + 0.35))
rng_ = np.random.default_rng(3); cand = cand[rng_.choice(len(cand), min(500, len(cand)), replace=False)]
path = []
for j0, i0 in cand:
    pth, ok = descend(j0, i0)
    if ok and len(pth) > len(path): path = pth
print("stream cells", len(path))
P = np.array([[R.X[a, b], R.Y[a, b], R.Z[a, b] + 0.006] for a, b in path])
k = max(1, len(P) // 120); P = P[::k]
print("stream points", len(P))
st = kit.ribbon("Stream", P, 0.035)
sm = kit.emit_mat("StreamMat", (0.55, 0.85, 1.0), 1.0)
N = sm.node_tree.nodes
uv = kit.node(sm, "ShaderNodeUVMap"); sp = kit.node(sm, "ShaderNodeSeparateXYZ"); kit.link(sm, uv.outputs[0], sp.inputs[0])
fl = kit.value_node(sm, "fl", 0.0); on = kit.value_node(sm, "on", 0.0)
dash = kit.math_(sm, "POWER", kit.math_(sm, "FRACT", kit.math_(sm, "MULTIPLY", kit.math_(sm, "SUBTRACT", sp.outputs[0], fl), 6.0)), 3.0)
kit.link(sm, kit.math_(sm, "MULTIPLY", kit.math_(sm, "ADD", 0.25, kit.math_(sm, "MULTIPLY", dash, 3.0)), on), N["Emission"].inputs[1])
st.data.materials.append(sm); st.visible_shadow = False
cam = kit.camera(lens=40, fstop=None)
ctr = np.array([*S.fr.xy(75.684, 36.441), lev])
W = (1, 0.98, 0.94)
L = {
    "lake": kit.label("SHUVORTH LAKE  ·  ABOUT 4,755 m", (ctr[0], ctr[1], lev + 0.75), size=0.24, color=W, strength=1.7),
    "melt": kit.label("MELTWATER STREAMS", tuple(P[len(P) // 3] + np.array([0, 0, 0.6])), size=0.22, color=(0.75, 0.92, 1.0), strength=1.9),
    "cold": kit.label("ABOUT 10 °C IN JULY  ·  NO FISH", (ctr[0], ctr[1], lev + 0.75), size=0.22, color=(0.80, 0.92, 1.0), strength=1.8),
    "life": kit.label("BIRDS, GRASSES, YAKS, IBEX, SNOW LEOPARDS", (ctr[0], ctr[1], lev + 0.75), size=0.21, color=(1.0, 0.88, 0.66), strength=1.8),
}
for o in L.values():
    c = o.constraints.new("COPY_ROTATION"); c.target = cam
tgt = tuple(ctr + np.array([0.3, 0.6, 0.0]))

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, kit.orbit(tt, SEC, tgt, 6.4, lev + 4.6, 200, full=False, swing=12.0, h_amp=0.1), tgt)
    kit.setv(sm, "fl", tt * 0.25); on = ramp(tt, 3.2, 4.0) * (1 - ramp(tt, 13.0, 13.9)); kit.setv(sm, "on", on); st.hide_render = on < 0.01
    kit.set_alpha(L["lake"], ramp(tt, 0.3, 1.0) * (1 - ramp(tt, 3.2, 3.7)))
    kit.set_alpha(L["melt"], ramp(tt, 3.6, 4.2) * (1 - ramp(tt, 6.8, 7.2)))
    kit.set_alpha(L["cold"], ramp(tt, 7.2, 7.8) * (1 - ramp(tt, 10.2, 10.6)))
    kit.set_alpha(L["life"], ramp(tt, 10.6, 11.2) * (1 - ramp(tt, 13.3, 13.9)))

kit.run(ID, NF, update, samples=28)
