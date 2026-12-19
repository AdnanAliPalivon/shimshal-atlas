"""Shared real-terrain scene for the Khurdopin / Shimshal valley lessons (EDU-006, 007, 009, 019, 043).
Builds: detailed 'valley' terrain (SRTM-derived Mapzen DEM, ~31 m grid) draped with Sentinel-2 cloudless 2016,
a coarser 'wide' terrain ring for the horizon, sky, low sun, and per-vertex fields used by overlays:
  khur    0..1  Khurdopin Glacier outline (data/geojson/map-layers.geojson)
  khur_s  km    distance up-glacier from Khurdopin's snout (geodesic inside the outline)
  glac    0..1  any mapped glacier outline
  riv     km    distance to the mapped Shimshal River line
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit

LON0, LAT0 = 75.45, 36.30
HAZE = (0.66, 0.71, 0.78)

class Scene: pass

def build(nframes, overlays=None, step=1, sun_el=21, sun_az=238, wide=True, samples=48, exposure=0.0, region="valley", center=(LON0, LAT0),
          haze=HAZE, haze_dist=75.0, haze_amt=0.7, haze_start=5.0, fields=("khur", "glac", "riv"), sun_strength=5.5, sky_strength=0.55):
    S = Scene()
    kit.reset(); kit.setup(nframes, samples=samples, exposure=exposure)
    fr = kit.Frame(center[0], center[1], 1.0); S.fr = fr
    R = kit.Region(region, fr, step); S.R = R
    F = kit.features(); S.F = F
    cell = abs(R.X[0, 1] - R.X[0, 0])
    S.fields = {}
    if "riv" in fields and not ("khur" in fields or "glac" in fields):
        S.riv = R.line_dist(F["Shimshal River"]["coordinates"]); S.fields["riv"] = S.riv
    if "khur" in fields or "glac" in fields:
        khur = R.poly_mask(F["Khurdopin Glacier"]["coordinates"])
        S.khur_mask = khur
        rd = R.line_dist(F["Shimshal River"]["coordinates"]); S.riv = rd
        seeds = list(zip(*np.nonzero(khur & (rd < 0.9))))
        D = kit.geodesic(khur, seeds, cell)
        D[~np.isfinite(D)] = 60.0
        S.khur_s = D
        S.fields["khur"] = kit.blur(khur.astype(float), 1)
        S.fields["khur_s"] = D
        glac = khur.copy()
        for n in ("Virjerab Glacier", "Yazghil Glacier", "Malangutti Glacier", "Momhil Glacier"):
            glac |= R.poly_mask(F[n]["coordinates"])
        S.fields["glac"] = kit.blur(glac.astype(float), 1)
        S.fields["riv"] = rd
    S.terrain = R.mesh("Terrain")
    for k, v in S.fields.items():
        kit.set_attr(S.terrain, k, v)
    sun_ob, sun_dir = kit.sun(sun_el, sun_az, strength=sun_strength, angle_deg=1.5)
    S.sun, S.sun_dir = sun_ob, sun_dir
    kit.world_sky(horizon=(0.74, 0.79, 0.86), zenith=(0.20, 0.36, 0.64), strength=sky_strength, sun_dir=sun_dir, glow_amt=0.35, cam_strength=1.0)
    S.mat = kit.terrain_material(R, haze_color=haze, haze_dist=haze_dist, haze_amt=haze_amt, overlays=overlays, haze_start=haze_start)
    S.terrain.data.materials.append(S.mat)
    if wide:
        Wd = kit.Region("wide", fr, 1)
        M = R.meta
        inside = (Wd.MX > M["mx0"] + 0.000004) & (Wd.MX < M["mx1"] - 0.000004) & (Wd.MY > M["my0"] + 0.000004) & (Wd.MY < M["my1"] - 0.000004)
        keep = ~(inside[:-1, :-1] & inside[1:, 1:] & inside[:-1, 1:] & inside[1:, :-1])
        S.wide = Wd.mesh("Wide", keep=keep, zoff=-0.04)
        wm = kit.terrain_material(Wd, name="WideMat", haze_color=haze, haze_dist=haze_dist, haze_amt=haze_amt, haze_start=haze_start)
        S.wide.data.materials.append(wm)
    return S

def ll(S, lon, lat, dz=0.0):
    x, y = S.fr.xy(lon, lat)
    return (x, y, float(S.R.height_at(np.array([x]), np.array([y]))[0]) + dz)


# ----------------------------------------------------------------------------- shared overlays

def surge_ice(S, tint_base=0.10):
    """Khurdopin surge overlay (see edu_007.py): returns dict with object, shape keys, material, set(p, fade, speed, flow, t)."""
    import math
    from kit import ramp, lerp
    R = S.R; khur = S.khur_mask; outside = ~khur
    ax, ay = S.fr.xy(75.447, 36.362); bx, by = S.fr.xy(75.491, 36.333)
    ux, uy = bx - ax, by - ay; Lab = math.hypot(ux, uy); ux, uy = ux / Lab, uy / Lab
    nxv, nyv = -uy, ux
    if nxv + nyv < 0: nxv, nyv = -nxv, -nyv
    tt_ = ((R.X - ax) * ux + (R.Y - ay) * uy) / Lab
    dd_ = (R.X - ax) * nxv + (R.Y - ay) * nyv
    cand = outside & (tt_ > -0.05) & (tt_ < 1.02) & (dd_ > -0.2) & (dd_ < 0.9)
    zfloor = np.percentile(R.Z[cand], 8)
    lobe = cand & (R.Z < zfloor + 0.07)
    s = np.where(khur, S.khur_s, np.where(lobe, -np.clip(dd_ + 0.2, 0, None), 99.0))
    dom = (khur | lobe) & (s < 27.0)
    dom_c = dom[:-1, :-1] & dom[1:, 1:] & dom[:-1, 1:] & dom[1:, :-1]
    idx = -np.ones(dom.shape, int); idx[dom] = np.arange(dom.sum())
    F = idx.ravel()[kit.grid_faces(R.nx, R.ny, dom_c)]
    Z0 = R.Z[dom]; sv = s[dom]; X = R.X[dom]; Y = R.Y[dom]
    LOBE_MAX = max(0.4, -sv.min())
    EF = np.clip((kit.blur(dom.astype(float), 3)[dom] - 0.45) * 2.6, 0, 1)
    def g(x, c, w): return np.exp(-((x - c) / w) ** 2)
    def thick(p, amp_q=0.11):
        e = p * p * (3 - 2 * p)
        c = lerp(7.5, -0.1, e); A = lerp(amp_q, 0.055, e); w = lerp(3.2, 2.4, e)
        th = 0.010 + A * g(sv, c, w) - 0.006 * np.clip((sv - c) / 6, 0, 1) * e
        front = -LOBE_MAX * ramp(p, 0.45, 1.0)
        lob = 0.05 * np.clip((sv - front) / 0.35, 0, 1) ** 0.7 * (sv < 0) * (p > 0.45)
        th = np.where(sv < 0, np.where(sv > front, lob + 0.004, -0.03), th)
        return th * EF - 0.006 * (1 - EF)
    ice = kit.fast_mesh("SurgeIce", np.stack([X, Y, Z0 + thick(0, 0.07)], -1), F, np.stack([R.U[dom], R.V[dom]], -1))
    kit.set_attr(ice, "s", sv)
    ice.shape_key_add(name="Basis")
    PK = np.linspace(0, 1, 13); keys = []
    for p in PK:
        k = ice.shape_key_add(name=f"p{p:.2f}"); k.data.foreach_set("co", np.stack([X, Y, Z0 + thick(p)], -1).astype(np.float32).ravel())
        keys.append(k)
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
        above = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", sa, crest), 0.25, True)
        ls = kit.math_(m, "MULTIPLY", speed, kit.math_(m, "SUBTRACT", 1.0, above))
        far = kit.math_(m, "MAXIMUM", kit.math_(m, "SUBTRACT", 1.0, kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", sa, 15.0), 0.15, True)), 0.0)
        frontmask = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", sa, front), 10.0, True)
        k = kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", far, fade), frontmask)
        d = kit.math_(m, "DIVIDE", kit.math_(m, "SUBTRACT", sa, crest), 1.1)
        bump = kit.math_(m, "EXPONENT", kit.math_(m, "MULTIPLY", kit.math_(m, "MULTIPLY", d, d), -1.0))
        tint = kit.math_(m, "MULTIPLY", k, kit.math_(m, "ADD", tint_base, kit.math_(m, "ADD", kit.math_(m, "MULTIPLY", ls, 0.16), kit.math_(m, "MULTIPLY", bump, kit.math_(m, "ADD", 0.12, kit.math_(m, "MULTIPLY", speed, 0.25))))))
        icecol = kit.mix_col(m, ls, (0.46, 0.66, 0.84), (0.74, 0.90, 1.0))
        out = kit.mix_col(m, tint, col, icecol)
        glow = kit.math_(m, "ADD", kit.math_(m, "MULTIPLY", streak, kit.math_(m, "MULTIPLY", ls, 0.22)), kit.math_(m, "MULTIPLY", bump, kit.math_(m, "MULTIPLY", speed, 0.18)))
        em = kit.mix_col(m, kit.math_(m, "MULTIPLY", glow, k), (0, 0, 0), (0.70, 0.88, 1.0))
        return out, em
    m = kit.terrain_material(R, name="IceOverlay", haze_color=HAZE, haze_dist=75.0, haze_amt=0.7, haze_start=5.0, overlays=ice_overlay)
    ice.data.uv_layers.remove(ice.data.uv_layers[0])
    ul = ice.data.uv_layers.new(name="UVMap"); ul.data.foreach_set("uv", np.stack([R.U[dom], R.V[dom]], -1).astype(np.float32)[F.ravel()].ravel())
    ice.data.materials.append(m)
    st = {"flow": 0.0}
    def set_state(p, fade=1.0, speed=0.04, dt=0.0, back=1.0):
        st["flow"] -= speed * dt * 1.3
        kit.setv(m, "flow", st["flow"]); kit.setv(m, "speed", speed); kit.setv(m, "fade", fade)
        kit.setv(m, "front", -LOBE_MAX * ramp(p, 0.45, 1.0) - 0.06)
        e = p * p * (3 - 2 * p); kit.setv(m, "crest", lerp(7.5, -0.1, e))
        for k in keys: k.value = 0.0
        x = p * (len(PK) - 1); i = min(int(x), len(PK) - 2); fr = x - i
        keys[i].value = (1 - fr) * back; keys[i + 1].value = fr * back
    return {"ob": ice, "mat": m, "set": set_state, "lobe": lobe, "dom": dom, "zfloor": zfloor, "s": s}


def water_material(name="Lake", color=(0.06, 0.20, 0.22), haze_on=True):
    m = kit.mat(name, color, rough=0.06, spec=0.7, coat=0.0)
    P = m.node_tree.nodes["Principled BSDF"]
    tc = kit.node(m, "ShaderNodeTexCoord")
    nz = kit.node(m, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 30.0; nz.inputs["Detail"].default_value = 3.0
    kit.link(m, tc.outputs["Object"], nz.inputs["Vector"])
    bp = kit.node(m, "ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.08
    kit.link(m, nz.outputs["Fac"], bp.inputs["Height"]); kit.link(m, bp.outputs["Normal"], P.inputs["Normal"])
    if haze_on:
        kit.with_haze(m, HAZE, 75.0, 0.7, 5.0)
    return m


def water_body(S, mask, name="Lake", mat_=None):
    """Flat water sheet over the grid cells in mask (object z = water level, set per frame)."""
    R = S.R
    dom = mask
    dom_c = dom[:-1, :-1] & dom[1:, 1:] & dom[:-1, 1:] & dom[1:, :-1]
    idx = -np.ones(dom.shape, int); idx[dom] = np.arange(dom.sum())
    F = idx.ravel()[kit.grid_faces(R.nx, R.ny, dom_c)]
    V = np.stack([R.X[dom], R.Y[dom], np.zeros(dom.sum())], -1)
    ob = kit.fast_mesh(name, V, F)
    ob.data.materials.append(mat_ or water_material(name + "Mat"))
    return ob


def line_xyz(S, coords, dz=0.01, step_km=0.05):
    """Resample a lon/lat polyline every step_km and drape it on the terrain."""
    P = np.array([S.fr.xy(lo, la) for lo, la in coords])
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    ss = np.arange(0, s[-1], step_km)
    x = np.interp(ss, s, P[:, 0]); y = np.interp(ss, s, P[:, 1])
    z = S.R.height_at(x, y) + dz
    return np.stack([x, y, z], -1), ss


def glacier_field(S, name):
    """(mask, s_km) for a mapped glacier: s = geodesic distance up-glacier from the cells nearest the river."""
    R = S.R
    mask = R.poly_mask(S.F[name]["coordinates"])
    cell = abs(R.X[0, 1] - R.X[0, 0])
    d = S.riv
    lo = np.percentile(d[mask], 0.5)
    seeds = list(zip(*np.nonzero(mask & (d < lo + 0.4))))
    D = kit.geodesic(mask, seeds, cell); D[~np.isfinite(D)] = 60.0
    return mask, D


def snowfall(S, mask, n=1600, height=1.4, period=3.5, size=0.03, seed=1, color=(0.95, 0.97, 1.0), strength=2.0):
    """Falling flakes (tiny emissive tetrahedra) above the cells in mask; loops with the given period."""
    R = S.R
    rng = np.random.default_rng(seed)
    js, is_ = np.nonzero(mask)
    k = rng.integers(0, len(js), n)
    x = R.X[js[k], is_[k]] + rng.uniform(-0.03, 0.03, n); y = R.Y[js[k], is_[k]] + rng.uniform(-0.03, 0.03, n)
    g = R.Z[js[k], is_[k]]
    ph = rng.uniform(0, 1, n); drift = rng.uniform(0.2, 0.6, n)
    off = np.array([[0, 0, size], [size, 0, -size * 0.5], [-size * 0.5, size * 0.87, -size * 0.5], [-size * 0.5, -size * 0.87, -size * 0.5]])
    idx = np.arange(n) * 4
    F = np.concatenate([np.stack([idx, idx + 1, idx + 2], -1), np.stack([idx, idx + 2, idx + 3], -1),
                        np.stack([idx, idx + 3, idx + 1], -1), np.stack([idx + 1, idx + 3, idx + 2], -1)], 0)
    ob = kit.fast_mesh("Snow", np.zeros((4 * n, 3)), F, smooth_shade=False)
    ob.data.materials.append(kit.emit_mat("SnowMat", color, strength)); ob.visible_shadow = False
    def upd(t, amount=1.0):
        f = (t / period + ph) % 1.0
        z = g + 0.02 + height * (1 - f)
        xx = x + drift * f * 0.6; yy = y + drift * f * 0.2
        sc = np.clip(amount * 1.0, 0, 1) * np.clip(np.minimum(f, 1 - f) * 8, 0, 1)
        P = np.stack([xx, yy, z], -1)[:, None, :] + off[None] * sc[:, None, None]
        ob.data.vertices.foreach_set("co", P.astype(np.float32).ravel()); ob.data.update()
        ob.hide_render = amount <= 0.005
    return ob, upd
