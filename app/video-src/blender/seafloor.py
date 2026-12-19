"""Shared sea-floor block for EDU-002 (Shimshal's ancient sea floor) and EDU-046 (seashells in the mountains).
Old basement rock; a shallow sea (Permian, c. 290-260 Ma) where brachiopod shells settle and are buried by mud and
sand layer by layer; much later (India-Asia collision, c. 50 Ma) the layers fold and rise; optionally a river gorge
cuts down through them. Concept diagram, not to scale."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks
from kit import ramp

X0, X1, Y0, Y1 = -3.6, 3.6, -1.9, 1.9

def build(nframes, t_dep=(1.0, 6.0), t_drain=(6.0, 7.4), t_up=(7.6, 11.4), gorge=None, n_shells=46, samples=28,
          up_amp=2.1, seed=3):
    blocks.studio(nframes, samples=samples, floor_z=-1.55, key=(-7, -8, 9), key_e=2000)
    S = {}
    dep = [(1.0, 0.22), (2.2, 0.16), (3.3, 0.20), (4.4, 0.14), (5.3, 0.18)]  # (start time, thickness) of new layers
    tdep0, tdep1 = t_dep
    sc = (tdep1 - tdep0) / 5.3
    dep = [(tdep0 + (a - 1.0) * sc, b) for a, b in dep]
    SHELL_LAYER = 1          # shells live on the sea floor and are buried by deposit layer 0..; they sit at interface 1

    def uplift(X, Y, t):
        u = ramp(t, *t_up, kit.smoother)
        mt = up_amp * np.exp(-((X - 0.2) / 1.9) ** 2 - (Y / 2.6) ** 2) + 0.25 * np.exp(-((X + 2.3) / 1.0) ** 2 - ((Y - 0.8) / 1.2) ** 2)
        return u * mt, u

    def fold(X, Y, z, u):
        return u * 0.22 * np.sin(X * 2.4 + 0.4 * Y) * (0.6 + 0.4 * np.cos(Y * 1.3))

    def surf(X, Y, t):
        up, u = uplift(X, Y, t)
        base = [np.full_like(X, -1.5), -0.95 + 0.05 * np.sin(X * 1.1), -0.45 + 0.04 * np.sin(X * 1.7 + Y)]
        z = base[-1]
        out = base[:]
        for k, (ts, th) in enumerate(dep):
            z = z + th * ramp(t, ts, ts + 1.1, kit.smooth)
            out.append(z)
        out = [o + up + fold(X, Y, o, u) * (1 if i > 0 else 0.3) for i, o in enumerate(out)]
        if gorge is not None:
            g = gorge(X, Y, t)
            if g is not None:
                new = [out[0]]
                for i in range(1, len(out)):        # cut layers collapse just under the layer below, so walls show strata
                    new.append(np.where(g < out[i - 1], new[i - 1] - 0.003, np.minimum(out[i], g)))
                out = new
        return out

    cols = [(0.10, 0.075, 0.07), (0.16, 0.11, 0.09),                   # basement
            (0.42, 0.33, 0.20), (0.34, 0.32, 0.28), (0.24, 0.20, 0.17), (0.45, 0.36, 0.22), (0.30, 0.29, 0.26)]
    mats = [blocks.strata_mat(f"S{k}", c, band=0.08 if k >= 2 else 0.03, band_scale=30 + 6 * k) for k, c in enumerate(cols)]
    S["block"] = blocks.Block("Sea", X0, X1, Y0, Y1, 150, 80, mats, surf)
    S["dep"] = dep

    # sea water (transparent, few faces: cheap)
    water = kit.mat("Water", (0.06, 0.26, 0.36), rough=0.05, spec=0.6, alpha=0.38)
    S["water"] = blocks.Prism("Water", 4, Y0 + 0.004, Y1 - 0.004, water)
    def water_set(t):
        lvl = 0.75 - 1.3 * ramp(t, *t_drain, kit.smooth)
        hide = lvl < 0.02
        S["water"].set([[X0 + 0.004, -0.46], [X1 - 0.004, -0.46], [X1 - 0.004, lvl], [X0 + 0.004, lvl]], hide=hide)
    S["water_set"] = water_set

    # brachiopod shells: ribbed, two-valved, cream; settle onto the sea floor then ride with their layer
    rng = np.random.default_rng(seed)
    shell_m = kit.mat("Shell", (0.78, 0.70, 0.55), rough=0.45, spec=0.5)
    P = shell_m.node_tree.nodes["Principled BSDF"]
    tc = kit.node(shell_m, "ShaderNodeTexCoord")
    wv = kit.node(shell_m, "ShaderNodeTexWave"); wv.wave_type = "RINGS"; wv.inputs["Scale"].default_value = 3.0
    wv.rings_direction = "SPHERICAL"
    gr = kit.node(shell_m, "ShaderNodeTexGradient"); gr.gradient_type = "RADIAL"
    kit.link(shell_m, tc.outputs["Object"], gr.inputs[0])
    rib = kit.math_(shell_m, "SINE", kit.math_(shell_m, "MULTIPLY", gr.outputs["Fac"], 2 * math.pi * 22))
    bp = kit.node(shell_m, "ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.01
    kit.link(shell_m, rib, bp.inputs["Height"]); kit.link(shell_m, bp.outputs["Normal"], P.inputs["Normal"])
    shells = []
    proto = None
    for i in range(n_shells):
        front = i < n_shells * 0.4
        x = rng.uniform(X0 + 0.4, X1 - 0.4)
        y = (Y0 + rng.uniform(-0.01, 0.06)) if front else rng.uniform(Y0 + 0.2, Y1 - 0.3)
        if proto is None:
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=24, ring_count=12)
            proto = bpy.context.active_object; proto.data.materials.append(shell_m)
            ob = proto
        else:
            ob = proto.copy(); bpy.context.scene.collection.objects.link(ob)
        s = rng.uniform(0.07, 0.12)
        ob.scale = (s, s * 0.85, s * 0.42)
        ob.rotation_euler = (rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), rng.uniform(0, 6.28))
        t_land = rng.uniform(dep[0][0] - 0.9, dep[1][0] + 0.2)
        shells.append([ob, x, y, t_land, rng.uniform(0.3, 0.75)])
    S["shells"] = shells

    def shells_set(t):
        B = S["block"]
        for ob, x, y, t_land, z_start in shells:
            zf = B.top_at(np.array([x]), np.array([y]), k=SHELL_LAYER + 1)[0] + 0.02
            if t < t_land:
                k = ramp(t, t_land - 1.6, t_land)
                z = zf + (1 - k) * z_start
                ob.hide_render = k <= 0.0
            else:
                z = zf; ob.hide_render = False
            ob.location = (x, y, z)
    S["shells_set"] = shells_set

    def update(t):
        S["block"].update(t); water_set(t); shells_set(t)
    S["update"] = update
    S["uplift"] = uplift
    return S
