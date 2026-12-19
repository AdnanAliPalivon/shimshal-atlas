"""EDU-005 Mountains Up, Mountains Down: uplift (India's push thickens the crust) and erosion (frost, ice, landslides,
rivers) act together; erosion is strong enough that rocks once buried many km deep now lie at the surface; most
river sediment moves in July-August (snow/ice melt). Concept diagram: as the land rises, the top is worn down
about as fast, so the peak stays at a similar height while the cover is stripped and deep rock is exposed."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks
from kit import ramp

ID = "EDU-005"; SEC = 14.0; NF = int(SEC * kit.FPS); TAIL = 30
blocks.studio(NF, samples=28, floor_z=-2.05, key=(-7, -8, 9), key_e=2000)
def M(X, Y):
    r = np.exp(-((X - 0.2) / 1.6) ** 2 - (Y / 1.5) ** 2)
    ridge = 0.25 * np.sin(X * 3.1 + Y * 1.3) * r + 0.12 * np.sin(X * 6.3 - Y * 4.1) * r
    return 1.55 * r + ridge
def U(t): return 1.25 * ramp(t, 1.0, 12.0, lambda x: x)
def surf(X, Y, t):
    u = U(t); m = M(X, Y)
    top0 = 0.15 + m
    er = u * (0.12 + 0.78 * np.clip(m / 1.55, 0, 1.2))          # strongest wear where it is highest
    def lay(z): return np.minimum(z + u, top0 + u - er)
    deep = -1.35 + 0.8 * m * 0.6
    S_ = [np.full_like(X, -2.0), -1.65 + 0.0 * X, lay(deep), lay(deep + 0.30 + 0.35 * m * 0.5),
          lay(deep + 0.62 + 0.55 * m * 0.6), lay(top0 - 0.08), top0 + u - er]
    S_[1] = np.minimum(S_[1] + u * 0.9, S_[2] - 0.02)
    return S_
cols = [(0.07, 0.06, 0.065), (0.10, 0.08, 0.09), (0.55, 0.42, 0.40), (0.30, 0.17, 0.12), (0.36, 0.26, 0.14), (0.27, 0.24, 0.21)]
mats = [blocks.strata_mat(f"U{k}", c, band=0.10 if k >= 2 else 0.03, band_scale=26 + 5 * k) for k, c in enumerate(cols)]
mats[2] = blocks.strata_mat("Gneiss", (0.60, 0.45, 0.42), band=0.22, band_scale=60, warp=1.2)
mats[5] = blocks.ground_mat("Top", c1=(0.22, 0.17, 0.10), c2=(0.34, 0.27, 0.16), snow_z=1.15)
B = blocks.Block("Mtn", -3.2, 3.2, -1.8, 1.8, 150, 90, mats, surf)

# muddy river leaving the mountain foot (turbid in summer)
riv = kit.mat("River", (0.10, 0.22, 0.26), rough=0.12, spec=0.6)
P = riv.node_tree.nodes["Principled BSDF"]
mud = kit.value_node(riv, "mud", 0.0)
kit.link(riv, kit.mix_col(riv, mud, (0.06, 0.20, 0.26), (0.34, 0.30, 0.24)), P.inputs["Base Color"])
ys = np.linspace(-1.79, 1.79, 70)
rx = 2.35 + 0.18 * np.sin(ys * 2.0)
rib = kit.ribbon("Riv", np.c_[rx, ys, np.zeros_like(ys)], 0.16); rib.data.materials.append(riv)
rbase = np.array([v.co[:] for v in rib.data.vertices])

gold = kit.emit_mat("Gold", (0.80, 0.36, 0.05), 0.9)
ice = kit.emit_mat("IceArrow", (0.45, 0.70, 0.95), 0.9)
ups = []
for x in (-2.2, 0.2, 2.6):
    a = kit.arrow_mesh(f"Up{x}", length=0.9, width=0.12, head=0.3, head_w=0.34, thick=0.03); a.data.materials.append(gold)
    a.rotation_euler = (math.pi / 2, -math.pi / 2, 0); ups.append((a, x))
downs = []
for x, y in ((-0.6, -0.4), (0.6, 0.3), (0.1, -1.0)):
    a = kit.arrow_mesh(f"Dn{x}", length=0.7, width=0.10, head=0.26, head_w=0.30, thick=0.03); a.data.materials.append(ice)
    a.rotation_euler = (math.pi / 2, math.pi / 2, 0); downs.append((a, x, y))
cam = kit.camera(lens=38, fstop=8.0)
W = (0.96, 0.94, 0.90); G = (0.95, 0.80, 0.52)
L = {
    "up": kit.label("UPLIFT", (-2.2, -2.0, -0.6), size=0.2, cam=cam, color=G, strength=2.2),
    "down": kit.label("EROSION: FROST, ICE, LANDSLIDES, RIVERS", (0.2, 0.0, 3.05), size=0.15, cam=cam, color=(0.80, 0.90, 1.0), strength=2.2),
    "summer": kit.label("SUMMER MELT: RIVERS TURN GREY WITH MUD", (2.4, -1.4, 0.95), size=0.13, cam=cam, color=W, strength=2.2),
    "deep": kit.label("ROCK FROM DEEP DOWN, NOW AT THE SURFACE", (0.2, -1.85, 2.55), size=0.14, cam=cam, color=W, strength=2.2),
}
TGT = (0.1, 0.0, 0.0)

def update(f, t):
    tc = t % SEC; tt = min(t, SEC)
    kit.set_cam(cam, kit.orbit(tc, SEC, TGT, 10.6, 3.6, 202, swing=8.0, h_amp=0.12), TGT)
    B.update(tt)
    z = B.top_at(rbase[:, 0], rbase[:, 1]) + 0.012
    V = rbase.copy(); V[:, 2] = z; rib.data.vertices.foreach_set("co", V.astype(np.float32).ravel()); rib.data.update()
    season = 0.5 - 0.5 * math.cos(2 * math.pi * (tc / SEC) * 2)          # two summers per loop
    kit.setv(riv, "mud", ramp(tt, 6.5, 7.5) * season ** 2)
    au = ramp(tt, 2.8, 3.6); ad = ramp(tt, 6.4, 7.2)
    for a, x in ups:
        a.location = (x, -1.95, -1.75 + 0.15 * math.sin(tt * 3 + x)); a.scale = (au,) * 3; a.hide_render = au < 0.01
    for a, x, y in downs:
        zt = B.top_at(np.array([x]), np.array([y]))[0]
        a.location = (x, y, zt + 1.15 + 0.08 * math.sin(tt * 3 + x)); a.scale = (ad,) * 3; a.hide_render = ad < 0.01
    kit.set_alpha(L["up"], au)
    kit.set_alpha(L["down"], ad * (1 - ramp(tt, 10.0, 10.6)))
    kit.set_alpha(L["summer"], ramp(tt, 7.0, 7.8) * (1 - ramp(tt, 10.0, 10.6)))
    kit.set_alpha(L["deep"], ramp(tt, 10.6, 11.4))

kit.run(ID, NF, update, samples=16, tail=TAIL)
