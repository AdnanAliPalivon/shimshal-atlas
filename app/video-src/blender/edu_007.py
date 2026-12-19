"""EDU-007 Glaciers That Suddenly Rush: Khurdopin Glacier, real terrain, stylised surge.
Facts (topics.json key_facts): surge-type glaciers are quiet for years while ice builds up high and the tongue
thins, then flow 10-100x faster and the snout advances; Khurdopin surged 1979, 1999, 2017 (>5 km/yr in May 2017);
its ice can block the river. Shown: ice bulge stored ~3-12 km up the glacier (it rose 50-160 m there in 2015-17),
then a fast wave carries it down and the front pushes across the valley floor against the far wall."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp, lerp

ID = "EDU-007"; SEC = 14.0; NF = int(SEC * kit.FPS)

S = valley.build(NF, samples=28)
R = S.R
# ---------------------------------------------------------------- surge domain: glacier + lobe across the valley
khur = S.khur_mask
outside = ~khur
near = kit.blur(khur.astype(float), 12) > 0.02          # within ~0.6 km of the outline
# the 2017 advance: ice spreads north-east from the snout edge across the valley floor and the river
ax, ay = S.fr.xy(75.447, 36.362); bx, by = S.fr.xy(75.491, 36.333)
ux, uy = bx - ax, by - ay; Lab = math.hypot(ux, uy); ux, uy = ux / Lab, uy / Lab
nxv, nyv = -uy, ux                                   # left normal of A->B = toward the north-east
if nxv * 1 + nyv * 1 < 0: nxv, nyv = -nxv, -nyv
tt_ = ((R.X - ax) * ux + (R.Y - ay) * uy) / Lab
dd_ = (R.X - ax) * nxv + (R.Y - ay) * nyv
cand = outside & (tt_ > -0.05) & (tt_ < 1.02) & (dd_ > -0.2) & (dd_ < 0.9)
zfloor = np.percentile(R.Z[cand], 8)
lobe = cand & (R.Z < zfloor + 0.07)
cell = abs(R.X[0, 1] - R.X[0, 0])
s = np.where(khur, S.khur_s, np.where(lobe, -np.clip(dd_ + 0.2, 0, None), 99.0))
print("LOBE cells", lobe.sum(), "zfloor", zfloor, "maxd", float((dd_ + 0.2)[lobe].max()))
dom = (khur | lobe) & (s < 27.0)
dom_c = dom[:-1, :-1] & dom[1:, 1:] & dom[:-1, 1:] & dom[1:, :-1]
idx = -np.ones(dom.shape, int); idx[dom] = np.arange(dom.sum())
F = kit.grid_faces(R.nx, R.ny, dom_c)
F = idx.ravel()[F]
Z0 = R.Z[dom]; sv = s[dom]; X = R.X[dom]; Y = R.Y[dom]
LOBE_MAX = max(0.4, -sv.min())
EF = np.clip((kit.blur(dom.astype(float), 3)[dom] - 0.45) * 2.6, 0, 1)   # soft edges meet the terrain

def g(x, c, w): return np.exp(-((x - c) / w) ** 2)
def thick(p, amp_q=0.11):
    """Ice overlay thickness (km) for surge progress p (0 quiet, 1 surge over)."""
    e = p * p * (3 - 2 * p)
    c = lerp(7.5, -0.1, e); A = lerp(amp_q, 0.055, e); w = lerp(3.2, 2.4, e)
    th = 0.010 + A * g(sv, c, w)
    th = th - 0.006 * np.clip((sv - c) / 6, 0, 1) * e           # drawn down behind the wave
    front = -LOBE_MAX * ramp(p, 0.45, 1.0)                         # lobe front (negative s)
    lob = 0.05 * np.clip((sv - front) / 0.35, 0, 1) ** 0.7 * (sv < 0) * (p > 0.45)
    th = np.where(sv < 0, np.where(sv > front, lob + 0.004, -0.03), th)
    return th * EF - 0.006 * (1 - EF)

V0 = np.stack([X, Y, Z0 + thick(0, 0.07)], -1)
ice = kit.fast_mesh("SurgeIce", V0, F, np.stack([R.U[dom], R.V[dom]], -1))
kit.set_attr(ice, "s", sv)
ice.shape_key_add(name="Basis")
PK = np.linspace(0, 1, 13)
keys = []
for p in PK:
    k = ice.shape_key_add(name=f"p{p:.2f}"); k.data.foreach_set("co", np.stack([X, Y, Z0 + thick(p)], -1).astype(np.float32).ravel())
    keys.append(k)

# ---------------------------------------------------------------- ice material (opaque: re-samples the same imagery
# under a cool tint, which is far cheaper in EEVEE than real transparency on a large mesh)
UV = np.stack([R.U[dom], R.V[dom]], -1)
def ice_overlay(m, col):
    flow = kit.value_node(m, "flow", 0.0); speed = kit.value_node(m, "speed", 0.0); fade = kit.value_node(m, "fade", 0.0)
    front = kit.value_node(m, "front", 0.0); crest = kit.value_node(m, "crest", 7.5)
    sa = kit.attr(m, "s")
    pos = kit.node(m, "ShaderNodeNewGeometry")
    sep = kit.node(m, "ShaderNodeSeparateXYZ"); kit.link(m, pos.outputs["Position"], sep.inputs[0])
    across = kit.math_(m, "ADD", kit.math_(m, "MULTIPLY", sep.outputs[0], 0.89), kit.math_(m, "MULTIPLY", sep.outputs[1], 0.45))
    cmb = kit.node(m, "ShaderNodeCombineXYZ")
    kit.link(m, kit.math_(m, "MULTIPLY", kit.math_(m, "ADD", sa, flow), 1.1), cmb.inputs[0])
    kit.link(m, kit.math_(m, "MULTIPLY", across, 5.0), cmb.inputs[1])
    nz = kit.node(m, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 2.0
    kit.link(m, cmb.outputs[0], nz.inputs["Vector"])
    streak = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", nz.outputs["Fac"], 0.58), 4.0, True)
    # local speed: everything below the moving crest is racing, above it the ice slows again
    above = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", sa, crest), 0.25, True)
    ls = kit.math_(m, "MULTIPLY", speed, kit.math_(m, "SUBTRACT", 1.0, above))
    far = kit.math_(m, "MAXIMUM", kit.math_(m, "SUBTRACT", 1.0, kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", sa, 15.0), 0.15, True)), 0.0)
    frontmask = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", sa, front), 10.0, True)
    k = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", far, fade), frontmask)
    d = kit.math_(m, "DIVIDE", kit.math_(m, "SUBTRACT", sa, crest), 1.1)
    bump = kit.math_(m, "EXPONENT", kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", d, d), -1.0))
    tint = kit.math_(m, "MULTIPLY", k, kit.math_(m, "ADD", 0.10, kit.math_(m, "ADD", kit.math_(m, "MULTIPLY", ls, 0.16), kit.math_(m, "MULTIPLY", bump, kit.math_(m, "ADD", 0.12, kit.math_(m, "MULTIPLY", speed, 0.25))))))
    icecol = kit.mix_col(m, ls, (0.46, 0.66, 0.84), (0.74, 0.90, 1.0))
    out = kit.mix_col(m, tint, col, icecol)
    glow = kit.math_(m, "ADD", kit.math_(m, "MULTIPLY", streak, kit.math_(m, "MULTIPLY", ls, 0.22)), kit.math_(m, "MULTIPLY", bump, kit.math_(m, "MULTIPLY", speed, 0.18)))
    e = kit.math_(m, "MULTIPLY", glow, k)
    em = kit.mix_col(m, e, (0, 0, 0), (0.70, 0.88, 1.0))
    return out, em
m = kit.terrain_material(R, name="IceOverlay", haze_color=valley.HAZE, haze_dist=75.0, haze_amt=0.7, haze_start=5.0, overlays=ice_overlay)
ice.data.uv_layers.remove(ice.data.uv_layers[0])
ul = ice.data.uv_layers.new(name="UVMap"); ul.data.foreach_set("uv", UV.astype(np.float32)[F.ravel()].ravel())
ice.data.materials.append(m)

# ---------------------------------------------------------------- camera + labels
cam = kit.camera(lens=28, fstop=60)
tgt = valley.ll(S, 75.492, 36.282)
snout = valley.ll(S, 75.468, 36.338)
def campos(t): return kit.orbit(t, SEC, snout, 9.0, 11.0, 2, swing=5.0, h_amp=0.15)
lab_g = kit.label("KHURDOPIN GLACIER", valley.ll(S, 75.492, 36.282, 1.0), size=0.52, cam=cam, color=(1, 0.98, 0.94), strength=1.6)
lab_q = kit.label("QUIET YEARS", valley.ll(S, 75.492, 36.282, 0.22), size=0.36, cam=cam, color=(0.85, 0.93, 1.0), strength=1.4)
lab_s = kit.label("SURGE  ·  2017", valley.ll(S, 75.492, 36.282, 0.22), size=0.36, cam=cam, color=(1.0, 0.86, 0.55), strength=1.8)
lab_r = kit.label("VIRJERAB RIVER BLOCKED", valley.ll(S, 75.512, 36.346, 0.6), size=0.36, cam=cam, color=(1, 0.98, 0.94), strength=1.5)

state = {"flow": 0.0, "last": 0.0}
def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, campos(tt), tgt, focus=valley.ll(S, 75.474, 36.32))
    p = ramp(tt, 4.4, 10.2, kit.smooth)
    sp = 0.04 + 0.96 * (ramp(tt, 4.2, 5.4) * (1 - ramp(tt, 10.0, 12.0)))
    dt = 1 / kit.FPS if f > 1 else 0.0
    state["flow"] -= sp * dt * 1.3
    kit.setv(m, "flow", state["flow"]); kit.setv(m, "speed", sp)
    kit.setv(m, "fade", ramp(tt, 0.0, 0.9) * (1 - ramp(tt, 12.5, 13.2)))
    kit.setv(m, "front", -LOBE_MAX * ramp(p, 0.45, 1.0) - 0.06)
    e = p * p * (3 - 2 * p); kit.setv(m, "crest", lerp(7.5, -0.1, e))
    back = 1 - ramp(tt, 13.2, 13.97, kit.smooth)          # geometry eases back while the tint is off
    for k in keys: k.value = 0.0
    if p <= 0:
        keys[0].value = ramp(tt, 0.0, 4.4, kit.smooth)
    else:
        x = p * (len(PK) - 1); i = min(int(x), len(PK) - 2); fr = x - i
        keys[i].value = (1 - fr) * back; keys[i + 1].value = fr * back
    kit.set_alpha(lab_g, ramp(tt, 0.3, 1.3) * (1 - ramp(tt, 12.8, 13.6)))
    kit.set_alpha(lab_q, ramp(tt, 0.8, 1.6) * (1 - ramp(tt, 4.0, 4.6)))
    kit.set_alpha(lab_s, ramp(tt, 4.8, 5.6) * (1 - ramp(tt, 12.6, 13.4)))
    kit.set_alpha(lab_r, ramp(tt, 8.8, 9.6) * (1 - ramp(tt, 12.6, 13.4)))

kit.run(ID, NF, update, samples=28)
