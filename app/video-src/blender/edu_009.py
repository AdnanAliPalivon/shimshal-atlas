"""EDU-009 Ice Dams and Floods: Khurdopin's surged tongue dams the Virjerab River, a lake fills behind the ice,
then drains suddenly and a flood runs down the Shimshal valley; bonfires along the slopes warn people downstream.
Facts (key_facts): surge advances dam rivers; the 2017 Khurdopin lake peaked ~2 million m3 (28 June) and drained
21 July - 5 August; the drainage damaged roads and a bridge and cut the valley off for about a week; bonfire
early-warning system. Lake depth and flood width are exaggerated so they read at this distance."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp, lerp

ID = "EDU-009"; SEC = 14.0; NF = int(SEC * kit.FPS)
S = valley.build(NF, samples=28)
R = S.R
SG = valley.surge_ice(S, tint_base=0.07)

# ---------------------------------------------------------------- lake behind the ice dam (Virjerab side, upstream = east)
basin = (~S.khur_mask) & (~SG["lobe"]) & (R.lon > 75.474) & (R.lon < 75.55) & (R.lat > 36.322) & (R.lat < 36.352) & (S.riv < 0.75)
zf = SG["zfloor"]
print("basin floor", float(np.percentile(R.Z[basin], 3)), "zfloor", zf)
LAKE_LO = float(np.percentile(R.Z[basin], 2)) - 0.004
LAKE_HI = LAKE_LO + 0.050
basin &= R.Z < LAKE_HI + 0.02
lake = valley.water_body(S, basin, "Lake", valley.water_material("LakeMat", (0.07, 0.20, 0.21)))

# ---------------------------------------------------------------- flood ribbon down the Shimshal River from the dam
coords = S.F["Shimshal River"]["coordinates"]
down = [c for c in coords if c[0] < 75.462]
P, sd = valley.line_xyz(S, down, dz=0.0, step_km=0.04)
P = P[sd < 21.0]; sd = sd[sd < 21.0]
n = len(P)
T = np.gradient(P[:, :2], axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
Nrm = np.stack([-T[:, 1], T[:, 0]], -1)
Fr = np.array([[2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2] for k in range(n - 1)])
flood = kit.fast_mesh("Flood", np.zeros((2 * n, 3)), Fr)
fm = kit.mat("FloodMat", (0.36, 0.29, 0.20), rough=0.2, spec=0.5)
kit.with_haze(fm, valley.HAZE, 75.0, 0.7, 5.0)
flood.data.materials.append(fm)
def set_flood(front, width, recede):
    w = width * np.clip((front - sd) / 0.8, 0, 1) * np.clip(1 - recede, 0, 1)
    w = np.where(sd < front, w, 0.0)
    L = P[:, :2] + Nrm * (w[:, None] / 2); Rr = P[:, :2] - Nrm * (w[:, None] / 2)
    zl = S.R.height_at(L[:, 0], L[:, 1]); zr = S.R.height_at(Rr[:, 0], Rr[:, 1])
    zc = P[:, 2] + 0.010
    z = np.where(w > 0.001, np.minimum(np.maximum(zc, np.minimum(zl, zr) + 0.004), zc + 0.03), zc - 0.06)
    V = np.empty((2 * n, 3)); V[0::2, :2] = L; V[1::2, :2] = Rr; V[0::2, 2] = z; V[1::2, 2] = z
    flood.data.vertices.foreach_set("co", V.astype(np.float32).ravel()); flood.data.update()

# ---------------------------------------------------------------- bonfires on the slopes, lit one after another downstream
fires = []
fire_m = kit.emit_mat("Fire", (1.0, 0.45, 0.10), 18.0)
glow_m = kit.emit_mat("FireGlow", (1.0, 0.50, 0.15), 3.0, alpha=0.35)
def on_glacier(x, y):
    i = int(round((x - R.X[0, 0]) / (R.X[0, 1] - R.X[0, 0]))); j = int(round((y - R.Y[0, 0]) / (R.Y[1, 0] - R.Y[0, 0])))
    return bool(S.fields["glac"][j, i] > 0.05)
for i, sk in enumerate([2.4, 3.6, 4.8, 6.0, 7.2, 8.4]):
    k = int(np.searchsorted(sd, sk)); side = 1 if i % 2 == 0 else -1
    x, y = P[k, :2] + Nrm[k] * side * 0.6
    if on_glacier(x, y): x, y = P[k, :2] - Nrm[k] * side * 0.6
    z = float(S.R.height_at(np.array([x]), np.array([y]))[0])
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(x, y, z + 0.07), segments=12, ring_count=8)
    core = bpy.context.active_object; core.data.materials.append(fire_m); core.visible_shadow = False
    ld = bpy.data.lights.new(f"FireL{i}", "POINT"); ld.energy = 0.0; ld.color = (1.0, 0.55, 0.2); ld.shadow_soft_size = 0.05
    halo = bpy.data.objects.new(f"FireL{i}", ld); bpy.context.scene.collection.objects.link(halo); halo.location = (x, y, z + 0.12)
    fires.append((core, halo, 9.4 + 0.42 * i))

# ---------------------------------------------------------------- camera + labels
cam = kit.camera(lens=30, fstop=70)
tgt0 = np.array(valley.ll(S, 75.475, 36.343)); tgt1 = np.array(valley.ll(S, 75.428, 36.378))
def target(t):
    w = ramp(t, 6.8, 10.8, kit.smooth) * (1 - ramp(t, 11.6, 14.0, kit.smooth))
    return tuple(tgt0 + (tgt1 - tgt0) * w)
def campos(t):
    return kit.orbit(t, SEC, target(t), 10.5, 10.4, 312, swing=4.0, h_amp=0.12)
lab_d = kit.label("ICE DAM", valley.ll(S, 75.468, 36.350, 0.55), size=0.30, cam=cam, color=(0.92, 0.97, 1.0), strength=1.6)
lab_l = kit.label("LAKE", valley.ll(S, 75.507, 36.341, 0.35), size=0.30, cam=cam, color=(0.92, 0.97, 1.0), strength=1.6)
lab_f = kit.label("FLOOD", valley.ll(S, 75.44, 36.372, 0.5), size=0.36, cam=cam, color=(1.0, 0.90, 0.75), strength=1.6)
lab_b = kit.label("BONFIRE WARNINGS", valley.ll(S, 75.405, 36.405, 1.0), size=0.36, cam=cam, color=(1.0, 0.78, 0.45), strength=1.8)
lab_v = kit.label("TO SHIMSHAL VILLAGE", valley.ll(S, 75.37, 36.425, 0.6), size=0.26, cam=cam, color=(1, 0.98, 0.94), strength=1.5)

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, campos(tt), target(tt))
    fade = ramp(tt, 0.0, 0.8) * (1 - ramp(tt, 13.0, 13.9))
    SG["set"](1.0, fade=fade, speed=0.05)
    fill = ramp(tt, 1.0, 6.2, kit.smooth); drain = ramp(tt, 6.6, 8.4, kit.smooth)
    lev = lerp(LAKE_LO, LAKE_HI, fill * (1 - drain))
    lake.location.z = lev
    lake.hide_render = fill * (1 - drain) < 0.01
    front = 20.5 * ramp(tt, 6.9, 10.6, lambda x: 1 - (1 - x) ** 1.6)
    set_flood(front, 0.42, ramp(tt, 11.6, 13.2))
    for core, halo, t0 in fires:
        a = ramp(tt, t0, t0 + 0.3) * (1 - ramp(tt, 12.8, 13.6))
        fl = 0.85 + 0.15 * math.sin(tt * 23 + t0 * 7)
        core.scale = (a * fl,) * 3; halo.data.energy = 2.5 * a * fl
        core.hide_render = halo.hide_render = a < 0.01
    kit.set_alpha(lab_d, ramp(tt, 0.5, 1.3) * (1 - ramp(tt, 12.6, 13.4)))
    kit.set_alpha(lab_l, ramp(tt, 2.8, 3.6) * (1 - ramp(tt, 7.6, 8.3)))
    kit.set_alpha(lab_f, ramp(tt, 7.6, 8.4) * (1 - ramp(tt, 11.4, 12.2)))
    kit.set_alpha(lab_b, ramp(tt, 9.8, 10.6) * (1 - ramp(tt, 12.8, 13.6)))
    kit.set_alpha(lab_v, ramp(tt, 0.5, 1.3) * (1 - ramp(tt, 12.8, 13.6)))

kit.run(ID, NF, update, samples=28)
