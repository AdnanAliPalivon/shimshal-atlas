"""Shared cut-away scene for EDU-001 (India-Asia collision) and EDU-003 (Kohistan island arc).
x runs south (left, India) -> north (right, Asia); the front face (y = -D) is the cross-section.
Story facts respected: India moves north into Asia; the ocean floor sinks beneath Asia; the volcanic island arc
(Kohistan) is caught between India and Asia; by c. 50 Ma the ocean is gone; crust folds, thickens, partly melts
at depth and rises (Karakoram); Shimshal sits on the Asian side; India still pushes north today."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks
from kit import ramp, lerp

D = 1.5
TRENCH = 0.35      # where the ocean floor bends down under Asia
SHIFT = 1.75       # how far India travels (scene units)

def build(nframes, t_move=(1.0, 7.2), t_rise=(6.6, 11.2), samples=40):
    blocks.studio(nframes, samples=samples, floor_z=-2.45, key=(-7, -9, 8), key_e=2200, rim=(6, 9, 6))
    C = {}
    def shift(t): return SHIFT * ramp(t, *t_move, kit.smooth)
    def rise(t): return ramp(t, *t_rise, kit.smoother)
    C["shift"], C["rise"] = shift, rise

    def hills(X, Y, a=0.05):
        return a * (np.sin(X * 2.3 + Y * 1.7) * 0.6 + np.sin(X * 5.1 - Y * 3.3) * 0.3 + np.cos(X * 9.7 + Y * 6.1) * 0.15)

    # ---------------- India (moves north = +x)
    I0, I1 = -10.0, -2.25
    def india_surf(X, Y, t):
        shelf = np.clip((X - (I1 - 0.9)) / 0.9, 0, 1)
        top = 0.10 + hills(X, Y) - shelf * 0.62
        return [np.full_like(X, -2.2), np.full_like(X, -1.25), -0.62 + 0.03 * np.sin(X * 1.3), np.minimum(top - 0.06, -0.10 - shelf * 0.5), top]
    im = [blocks.strata_mat("I_mantle", (0.09, 0.07, 0.065), grain=0.05),
          blocks.strata_mat("I_lower", (0.22, 0.12, 0.07), band=0.05),
          blocks.strata_mat("I_upper", (0.40, 0.25, 0.11), band=0.12, band_scale=22),
          blocks.ground_mat("I_top", c1=(0.13, 0.15, 0.06), c2=(0.30, 0.22, 0.10))]
    C["india"] = blocks.Block("India", I0, I1, -D, D, 150, 30, im, india_surf, move=lambda X, Y, t: (shift(t), 0))

    # ---------------- Asia (fixed); thickens, folds and rises after the collision
    A0, A1 = TRENCH - 0.05, 9.0
    def asia_surf(X, Y, t):
        r = rise(t)
        margin = np.clip((X - A0) / 1.0, 0, 1)
        rng = np.exp(-((X - 2.2) / 1.5) ** 2) * (1 + 0.45 * np.sin(X * 4.1 + Y * 2.2) + 0.25 * np.sin(X * 9 - Y * 5))
        up = r * 1.05 * rng
        top = 0.10 + hills(X, Y) - (1 - margin) * 0.62 * (1 - r) + up
        root = r * 1.1 * np.exp(-((X - 2.0) / 1.7) ** 2)
        fold = r * 0.16 * np.sin(X * 5.0) * np.exp(-((X - 1.8) / 1.3) ** 2)
        moho = -1.25 - root
        mid = -0.62 - 0.55 * root + fold
        up2 = np.minimum(top - 0.07, -0.12 + 0.5 * up + fold * 0.6 - (1 - margin) * 0.45 * (1 - r))
        return [np.minimum(np.full_like(X, -2.2), moho - 0.3), moho, mid, up2, top]
    am = [blocks.strata_mat("A_mantle", (0.08, 0.075, 0.08), grain=0.05),
          blocks.strata_mat("A_lower", (0.16, 0.13, 0.15), band=0.06),
          blocks.strata_mat("A_upper", (0.30, 0.22, 0.16), band=0.14, band_scale=26),
          blocks.ground_mat("A_top", c1=(0.20, 0.15, 0.09), c2=(0.33, 0.26, 0.15), snow_z=0.62)]
    C["asia"] = blocks.Block("Asia", A0, A1, -D, D, 190, 30, am, asia_surf)

    # ---------------- ocean floor slab (attached to India) bending down under Asia
    slab_m = blocks.strata_mat("Slab", (0.035, 0.04, 0.05), grain=0.08)
    NS = 60
    C["slab"] = blocks.Prism("Slab", 2 * NS, -D - 0.012, D + 0.012, slab_m)
    def slab_outline(t):
        x0 = I1 - 0.25 + shift(t)
        xs = np.linspace(x0, 3.6, NS)
        dip = np.where(xs > TRENCH, ((xs - TRENCH) / 2.3) ** 2 * 2.0, 0.0)
        topz = -0.60 - dip; botz = topz - 0.16
        return blocks.band(np.c_[xs, topz], np.c_[xs, botz])
    C["slab_outline"] = slab_outline

    # ---------------- sea water (shrinks to nothing as the ocean closes)
    sea_m = kit.mat("Sea", (0.02, 0.10, 0.16), rough=0.08, spec=0.6)
    C["sea"] = blocks.Prism("Sea", 4, -D + 0.002, D - 0.002, sea_m)
    def sea_set(t):
        a = I1 - 0.35 + shift(t); b = TRENCH + 0.55
        top = -0.03 - 0.56 * ramp(t, 5.6, 7.3)
        if top < -0.55:
            C["sea"].set([[0, 0], [0.01, 0], [0.01, 0.01], [0, 0.01]], hide=True); return
        C["sea"].set([[a, -0.58], [b, -0.58], [b, top], [a, top]])
    C["sea_set"] = sea_set

    # ---------------- volcanic island arc (Kohistan), carried and squeezed; layered: deep rock -> middle -> lava
    arc_cols = [(0.055, 0.075, 0.065), (0.16, 0.12, 0.12), (0.035, 0.03, 0.03)]
    arc_ms = [blocks.strata_mat(f"Arc{k}", c, band=0.05 + 0.04 * k, band_scale=30) for k, c in enumerate(arc_cols)]
    NB = 10
    C["arc_layers"] = [blocks.Prism(f"ArcL{k}", 2 * NB, -D - 0.015 - 0.003 * k, D + 0.015 + 0.003 * k, m_) for k, m_ in enumerate(arc_ms)]
    lava = kit.emit_mat("Lava", (1.0, 0.35, 0.06), 6.0)
    cones = []
    for k, (dy, h, r) in enumerate([(-0.9, 0.62, 0.42), (0.0, 0.78, 0.50), (0.9, 0.55, 0.38)]):
        c = blocks.cone(f"Volc{k}", (0, dy, -0.42), r, h, arc_ms[2])
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * 0.12, location=(0, dy, -0.42 + h - 0.02), segments=12, ring_count=8)
        tip = bpy.context.active_object; tip.data.materials.append(lava); tip.visible_shadow = False
        cones.append((c, tip, dy, h))
    C["cones"] = cones
    ARC0 = -0.95
    C["arc_tilt"] = lambda t: 0.0
    C["arc_extra"] = lambda t: 0.0
    def arc_set(t):
        xa = max(ARC0, I1 + 0.42 + shift(t))
        r = rise(t)
        squeeze = 1 - 0.45 * r
        w = 0.55 * squeeze
        zb = -0.66 - 0.25 * r - C["arc_extra"](t) * 0.4
        zt = -0.40 + 0.25 * r + C["arc_extra"](t) * 0.6
        th = C["arc_tilt"](t)
        cx, cz = xa, (zb + zt) / 2
        xs = np.linspace(xa - w, xa + w, NB)
        prof = 1 - 0.35 * ((xs - xa) / w) ** 2
        fr = [0.0, 0.40, 0.72, 1.0]
        def rot(P):
            P = np.asarray(P, float); c, s_ = math.cos(th), math.sin(th)
            x = P[:, 0] - cx; z = P[:, 1] - cz
            return np.c_[cx + c * x - s_ * z, cz + s_ * x + c * z]
        for k in range(3):
            zlo = zb + (zt - zb) * fr[k] * prof if k else np.full(NB, zb)
            zhi = zb + (zt - zb) * fr[k + 1] * prof
            C["arc_layers"][k].set(rot(blocks.band(np.c_[xs, zhi], np.c_[xs, zlo])))
        lav = 1 - ramp(t, 5.5, 7.0)
        for c, tip, dy, h in cones:
            p_ = rot([[xa, zt - 0.03]])[0]
            c.location = (p_[0], dy, p_[1]); c.rotation_euler = (0, -th, 0)
            c.scale = (squeeze, 1.0, (0.7 + 0.3 * (1 - r)) * (1 - ramp(t, 9.0, 11.0) * C.get("cone_erode", 0)))
            tip.location = (p_[0], dy, p_[1] + h * c.scale[2] - 0.03)
            tip.scale = (lav,) * 3; tip.hide_render = lav < 0.02
            c.hide_render = c.scale[2] < 0.02
        return xa
    C["arc_set"] = arc_set

    # ---------------- partial melting deep under the thickened crust
    melt_m = kit.emit_mat("Melt", (1.0, 0.30, 0.04), 3.0)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(2.1, -D + 0.02, -1.55), segments=32, ring_count=16)
    melt = bpy.context.active_object; melt.data.materials.append(melt_m); melt.visible_shadow = False
    C["melt"] = melt
    def melt_set(t):
        a = ramp(t, 8.6, 10.2)
        melt.scale = (0.55 * a, 0.08 * a, 0.22 * a); melt.hide_render = a < 0.01
        melt_m.node_tree.nodes["Emission"].inputs[1].default_value = 2.4 + 0.8 * math.sin(t * 2.4)
    C["melt_set"] = melt_set

    def update(t):
        C["india"].update(t); C["asia"].update(t)
        C["slab"].set(slab_outline(t)); sea_set(t); arc_set(t); melt_set(t)
    C["update"] = update
    return C
