"""Shared toolkit for the Shimshal Atlas lesson videos (Blender 5.2, EEVEE, run headless).

A lesson script does:   import kit; ... build scene ...; kit.run(update)
and is launched as:     blender -b -P edu_007.py -- [--preview 1,200,380] [--scale 50]
Frames go to $FRAMES/<ID>/####.jpg (resumable: existing frames are skipped); post.py turns them into the
contract files (mp4, webp, meta json) and deletes the frames.

Conventions: 1 Blender unit = 1 km. Terrain scenes use Web-Mercator positions scaled to km at the scene
latitude (x east, y north, z up). Elevation from Mapzen Terrarium tiles, imagery Sentinel-2 cloudless 2016 (EOX).
"""
import bpy, bmesh, json, math, os, sys, time
import numpy as np
from mathutils import Vector, Matrix, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CACHE = os.path.join(REPO, "app", ".media-cache")
REGIONS = os.path.join(CACHE, "regions")
FRAMES = os.environ.get("FRAMES", "/private/tmp/claude-501/s/848448292102/scratchpad/frames")
EARTH = 40075.016686
FPS = 30
W, H = 1600, 1000
FONT_BOLD = "/System/Library/Fonts/Avenir Next.ttc"

PAPER = (0.906, 0.880, 0.827)   # #F4F1EA in linear-ish terms (kept slightly darker for 3D)
INK = (0.006, 0.009, 0.010)
GOLD = (0.584, 0.356, 0.105)    # #C9A15B linear
ICE = (0.55, 0.78, 0.92)


# ----------------------------------------------------------------------------- args / easing

def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    o = {"preview": None, "scale": 100, "frames": None, "samples": None}
    i = 0
    while i < len(a):
        if a[i] == "--preview": o["preview"] = [int(x) for x in a[i + 1].split(",")]; i += 2
        elif a[i] == "--scale": o["scale"] = int(a[i + 1]); i += 2
        elif a[i] == "--frames": s, e = a[i + 1].split("-"); o["frames"] = (int(s), int(e)); i += 2
        elif a[i] == "--samples": o["samples"] = int(a[i + 1]); i += 2
        else: i += 1
    return o

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def smoother(x): x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10)
def ramp(t, t0, t1, f=smoother): return f((t - t0) / (t1 - t0)) if t1 != t0 else float(t >= t0)
def lerp(a, b, x): return a + (b - a) * x
def lerpv(a, b, x): return tuple(lerp(p, q, x) for p, q in zip(a, b))
def hexc(h, lin=True):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c) if lin else tuple(c)


# ----------------------------------------------------------------------------- scene

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene

def setup(nframes, samples=48, exposure=0.0, look="AgX - Medium High Contrast", raytrace=False):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = 100
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, nframes
    sc.render.image_settings.file_format = "JPEG"
    sc.render.image_settings.quality = 95
    sc.render.film_transparent = False
    sc.render.filter_size = 1.2
    e = sc.eevee
    e.taa_render_samples = samples
    e.use_shadows = True
    e.shadow_ray_count = 2
    e.shadow_step_count = 8
    e.use_raytracing = raytrace
    try:
        e.use_fast_gi = True
    except Exception:
        pass
    vs = sc.view_settings
    vs.view_transform = "AgX"
    try:
        vs.look = look
    except Exception:
        pass
    vs.exposure = exposure
    return sc

def world_sky(horizon=(0.80, 0.74, 0.66), zenith=(0.18, 0.30, 0.50), strength=1.0, sun_dir=None, glow=(1.0, 0.75, 0.45), glow_amt=0.6, ground=None, cam_strength=None):
    """Soft graded sky (horizon haze -> zenith blue) with a warm glow toward the sun."""
    w = bpy.data.worlds.new("Sky"); bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree; N = nt.nodes; L = nt.links; N.clear()
    out = N.new("ShaderNodeOutputWorld")
    bg = N.new("ShaderNodeBackground"); bg.inputs[1].default_value = strength
    tc = N.new("ShaderNodeTexCoord")
    nrm = N.new("ShaderNodeVectorMath"); nrm.operation = "NORMALIZE"
    L.new(tc.outputs["Generated"], nrm.inputs[0])
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(nrm.outputs[0], sep.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -0.05; mr.inputs[2].default_value = 0.6
    L.new(sep.outputs[2], mr.inputs[0])
    pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 0.7
    L.new(mr.outputs[0], pw.inputs[0])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    mix.inputs["A"].default_value = (*horizon, 1); mix.inputs["B"].default_value = (*zenith, 1)
    L.new(pw.outputs[0], mix.inputs["Factor"])
    col = mix.outputs["Result"]
    if ground is not None:
        mg = N.new("ShaderNodeMapRange"); mg.inputs[1].default_value = 0.0; mg.inputs[2].default_value = -0.15
        L.new(sep.outputs[2], mg.inputs[0])
        m2 = N.new("ShaderNodeMix"); m2.data_type = "RGBA"
        L.new(mg.outputs[0], m2.inputs["Factor"]); L.new(col, m2.inputs["A"]); m2.inputs["B"].default_value = (*ground, 1)
        col = m2.outputs["Result"]
    if sun_dir is not None:
        d = Vector(sun_dir).normalized()
        dot = N.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = d
        L.new(nrm.outputs[0], dot.inputs[0])
        m = N.new("ShaderNodeMapRange"); m.inputs[1].default_value = 0.0; m.inputs[2].default_value = 1.0
        L.new(dot.outputs["Value"], m.inputs[0])
        p = N.new("ShaderNodeMath"); p.operation = "POWER"; p.inputs[1].default_value = 6.0
        L.new(m.outputs[0], p.inputs[0])
        k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = glow_amt
        L.new(p.outputs[0], k.inputs[0])
        m3 = N.new("ShaderNodeMix"); m3.data_type = "RGBA"; m3.blend_type = "ADD"
        L.new(k.outputs[0], m3.inputs["Factor"]); L.new(col, m3.inputs["A"]); m3.inputs["B"].default_value = (*glow, 1)
        col = m3.outputs["Result"]
    L.new(col, bg.inputs[0]); L.new(bg.outputs[0], out.inputs[0])
    if cam_strength is not None:
        lp = N.new("ShaderNodeLightPath")
        mm = N.new("ShaderNodeMapRange"); mm.inputs[3].default_value = strength; mm.inputs[4].default_value = cam_strength
        L.new(lp.outputs["Is Camera Ray"], mm.inputs[0]); L.new(mm.outputs[0], bg.inputs[1])
    return w

def sun(elev_deg, az_deg, strength=4.0, color=(1.0, 0.92, 0.80), angle_deg=2.0):
    """az: compass bearing the light comes FROM (0=N, 90=E)."""
    ld = bpy.data.lights.new("Sun", "SUN"); ld.energy = strength; ld.color = color
    ld.angle = math.radians(angle_deg)
    ob = bpy.data.objects.new("Sun", ld); bpy.context.scene.collection.objects.link(ob)
    el, az = math.radians(elev_deg), math.radians(az_deg)
    d = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))  # toward sun
    ob.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    return ob, tuple(d)

def area_light(loc, target, size=10, energy=1000, color=(1, 1, 1)):
    ld = bpy.data.lights.new("Area", "AREA"); ld.energy = energy; ld.size = size; ld.color = color
    ob = bpy.data.objects.new("Area", ld); bpy.context.scene.collection.objects.link(ob)
    ob.location = loc; look_at(ob, target)
    return ob

def look_at(ob, target, roll=0.0):
    d = Vector(target) - ob.location
    q = d.to_track_quat("-Z", "Y")
    ob.rotation_euler = (q @ Matrix.Rotation(roll, 4, "Z").to_quaternion()).to_euler() if roll else q.to_euler()

def camera(lens=35, clip=(0.05, 400), fstop=None, sensor=36):
    cd = bpy.data.cameras.new("Cam"); cd.lens = lens; cd.clip_start, cd.clip_end = clip; cd.sensor_width = sensor
    ob = bpy.data.objects.new("Cam", cd); bpy.context.scene.collection.objects.link(ob)
    bpy.context.scene.camera = ob
    if fstop:
        cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    return ob

def set_cam(cam, loc, target, focus=None, roll=0.0):
    cam.location = loc; look_at(cam, target, roll)
    if cam.data.dof.use_dof:
        cam.data.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length

def orbit(t, T, center, radius, height, az0, swing=20.0, rad_amp=0.0, h_amp=0.0, full=False):
    """Cyclic camera position (period T seconds). az in compass degrees of the camera FROM the center."""
    ph = 2 * math.pi * (t / T)
    az = az0 + (360.0 * t / T if full else swing * math.sin(ph))
    r = radius + rad_amp * math.sin(ph + 0.7)
    h = height + h_amp * math.sin(ph + 1.9)
    a = math.radians(az)
    return (center[0] + r * math.sin(a), center[1] + r * math.cos(a), h)


# ----------------------------------------------------------------------------- materials

def mat(name, color=(0.5, 0.5, 0.5), rough=0.6, spec=0.5, metal=0.0, emit=None, emit_str=0.0, alpha=1.0, coat=0.0, sss=0.0, trans=0.0, ior=1.45):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Specular IOR Level"].default_value = spec
    p.inputs["Metallic"].default_value = metal
    p.inputs["Coat Weight"].default_value = coat
    p.inputs["Subsurface Weight"].default_value = sss
    p.inputs["Transmission Weight"].default_value = trans
    p.inputs["IOR"].default_value = ior
    if emit is not None:
        p.inputs["Emission Color"].default_value = (*emit, 1); p.inputs["Emission Strength"].default_value = emit_str
    if alpha < 1.0:
        p.inputs["Alpha"].default_value = alpha
        m.surface_render_method = "BLENDED"
    return m

def emit_mat(name, color, strength=1.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; N.clear()
    o = N.new("ShaderNodeOutputMaterial"); e = N.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    if alpha < 1.0:
        tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
        mx.inputs[0].default_value = alpha
        L.new(tr.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
        m.surface_render_method = "BLENDED"
    else:
        L.new(e.outputs[0], o.inputs[0])
    return m

def node(m, kind, **kw):
    n = m.node_tree.nodes.new(kind)
    for k, v in kw.items():
        setattr(n, k, v)
    return n

def link(m, a, b):
    if hasattr(a, "outputs") and not hasattr(a, "is_output"): a = a.outputs[0]
    m.node_tree.links.new(a, b)

def haze(m, shader_socket, color, dist=40.0, amount=0.85, start=0.0):
    """Aerial perspective: mix the surface toward an emissive haze colour with view distance (km)."""
    cd = node(m, "ShaderNodeCameraData")
    sub = node(m, "ShaderNodeMath", operation="SUBTRACT"); sub.inputs[1].default_value = start
    link(m, cd.outputs["View Distance"], sub.inputs[0])
    mx0 = node(m, "ShaderNodeMath", operation="MAXIMUM"); mx0.inputs[1].default_value = 0.0
    link(m, sub.outputs[0], mx0.inputs[0])
    dv = node(m, "ShaderNodeMath", operation="DIVIDE"); dv.inputs[1].default_value = -dist
    link(m, mx0.outputs[0], dv.inputs[0])
    ex = node(m, "ShaderNodeMath", operation="EXPONENT"); link(m, dv.outputs[0], ex.inputs[0])
    inv = node(m, "ShaderNodeMath", operation="SUBTRACT"); inv.inputs[0].default_value = 1.0
    link(m, ex.outputs[0], inv.inputs[1])
    k = node(m, "ShaderNodeMath", operation="MULTIPLY"); k.inputs[1].default_value = amount
    link(m, inv.outputs[0], k.inputs[0])
    em = node(m, "ShaderNodeEmission"); em.inputs[0].default_value = (*color, 1); em.inputs[1].default_value = 1.0
    ms = node(m, "ShaderNodeMixShader")
    link(m, k.outputs[0], ms.inputs[0]); link(m, shader_socket, ms.inputs[1]); link(m, em.outputs[0], ms.inputs[2])
    return ms.outputs[0]

def with_haze(m, color, dist=40.0, amount=0.85, start=0.0):
    out = m.node_tree.nodes["Material Output"]
    src = out.inputs[0].links[0].from_socket
    link(m, haze(m, src, color, dist, amount, start), out.inputs[0])
    return m

def value_node(m, name, v=0.0):
    n = node(m, "ShaderNodeValue"); n.name = name; n.label = name; n.outputs[0].default_value = v
    return n

def setv(m, name, v): m.node_tree.nodes[name].outputs[0].default_value = v


# ----------------------------------------------------------------------------- meshes

def fast_mesh(name, V, F, uv=None, smooth_shade=True, link_to_scene=True):
    V = np.asarray(V, np.float32); F = np.asarray(F, np.int32)
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(V)); me.vertices.foreach_set("co", V.ravel())
    k = F.shape[1]
    me.loops.add(F.size); me.loops.foreach_set("vertex_index", F.ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set("loop_start", np.arange(0, F.size, k, dtype=np.int32))
    me.update(calc_edges=True)
    if uv is not None:
        ul = me.uv_layers.new(name="UVMap")
        ul.data.foreach_set("uv", np.asarray(uv, np.float32)[F.ravel()].ravel())
    if smooth_shade:
        me.shade_smooth()
    ob = bpy.data.objects.new(name, me)
    if link_to_scene:
        bpy.context.scene.collection.objects.link(ob)
    return ob

def set_attr(ob, name, values, domain="POINT"):
    me = ob.data
    a = me.attributes.get(name) or me.attributes.new(name, "FLOAT", domain)
    a.data.foreach_set("value", np.asarray(values, np.float32).ravel())

def grid_faces(nx, ny, keep=None):
    """Quad indices of an nx*ny vertex grid (row-major, row = y index). keep: (ny-1, nx-1) bool."""
    i = np.arange(nx - 1); j = np.arange(ny - 1)
    I, J = np.meshgrid(i, j)
    a = J * nx + I
    F = np.stack([a, a + nx, a + nx + 1, a + 1], -1)
    if keep is not None:
        F = F[keep]
    return F.reshape(-1, 4)

def add_obj(ob, m=None):
    if m is not None:
        ob.data.materials.append(m)
    return ob


# ----------------------------------------------------------------------------- geography

class Frame:
    """Local km frame centred on (lon0, lat0)."""
    def __init__(self, lon0, lat0, ex=1.0):
        self.mx0, self.my0 = merc(lat0, lon0); self.C = EARTH * math.cos(math.radians(lat0)); self.ex = ex
    def xy(self, lon, lat):
        mx, my = merc(lat, lon); return ((mx - self.mx0) * self.C, -(my - self.my0) * self.C)
    def xy_m(self, mx, my):
        return ((mx - self.mx0) * self.C, -(my - self.my0) * self.C)

def merc(lat, lon):
    return (lon + 180) / 360, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2

class Region:
    def __init__(self, name, frame, step=1, crop=None):
        d = os.path.join(REGIONS, name)
        self.meta = json.load(open(os.path.join(d, "meta.json")))
        self.Hm = np.load(os.path.join(d, "height.npy"))  # metres, row0 = north
        self.image_path = os.path.join(d, "image.jpg")
        self.fr = frame; self.step = step
        gh, gw = self.Hm.shape
        M = self.meta
        jj = np.arange(0, gh, step); ii = np.arange(0, gw, step)
        if crop is not None:   # (W, E, S, N) in lon/lat
            cw, ce, cs, cn = crop
            mxw, myn = merc(cn, cw); mxe, mys = merc(cs, ce)
            fx = (np.arange(gw) + 0.5) / gw * (M["mx1"] - M["mx0"]) + M["mx0"]
            fy = (np.arange(gh) + 0.5) / gh * (M["my1"] - M["my0"]) + M["my0"]
            ii = ii[(fx[ii] >= mxw) & (fx[ii] <= mxe)]; jj = jj[(fy[jj] >= myn) & (fy[jj] <= mys)]
        self.ii, self.jj = ii, jj
        mx = (ii + 0.5) / gw * (M["mx1"] - M["mx0"]) + M["mx0"]
        my = (jj + 0.5) / gh * (M["my1"] - M["my0"]) + M["my0"]
        self.MX, self.MY = np.meshgrid(mx, my)
        self.X = (self.MX - frame.mx0) * frame.C
        self.Y = -(self.MY - frame.my0) * frame.C
        self.Z = self.Hm[np.ix_(jj, ii)] / 1000.0 * frame.ex
        self.U = (np.meshgrid((ii + 0.5) / gw, 0)[0]) * np.ones_like(self.X)
        self.V = 1.0 - np.meshgrid(0, (jj + 0.5) / gh)[1] * np.ones_like(self.X)
        self.ny, self.nx = self.X.shape
        self.lon = self.MX * 360 - 180
        self.lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * self.MY))))

    def height_at(self, x, y):
        """Bilinear terrain height (km, exaggerated) at local x, y."""
        x = np.asarray(x, np.float64); y = np.asarray(y, np.float64)
        fx = (x - self.X[0, 0]) / (self.X[0, -1] - self.X[0, 0]) * (self.nx - 1)
        fy = (y - self.Y[0, 0]) / (self.Y[-1, 0] - self.Y[0, 0]) * (self.ny - 1)
        fx = np.clip(fx, 0, self.nx - 1.001); fy = np.clip(fy, 0, self.ny - 1.001)
        i0 = np.floor(fx).astype(int); j0 = np.floor(fy).astype(int); ax = fx - i0; ay = fy - j0
        Z = self.Z
        return (Z[j0, i0] * (1 - ax) * (1 - ay) + Z[j0, i0 + 1] * ax * (1 - ay) + Z[j0 + 1, i0] * (1 - ax) * ay + Z[j0 + 1, i0 + 1] * ax * ay)

    def mesh(self, name, keep=None, zoff=0.0):
        V = np.stack([self.X.ravel(), self.Y.ravel(), self.Z.ravel() + zoff], -1)
        UV = np.stack([self.U.ravel(), self.V.ravel()], -1)
        F = grid_faces(self.nx, self.ny, keep)
        return fast_mesh(name, V, F, UV)

    def poly_mask(self, rings):
        """Boolean (ny, nx) mask of points inside polygon rings (lon/lat lists), even-odd rule, scanline."""
        M = np.zeros((self.ny, self.nx), bool)
        lat_rows = self.lat[:, 0]; lon_cols = self.lon[0, :]
        for ring in rings:
            P = np.asarray(ring, np.float64)
            x0, y0 = P[:-1, 0], P[:-1, 1]; x1, y1 = P[1:, 0], P[1:, 1]
            for j, la in enumerate(lat_rows):
                c = ((y0 <= la) & (y1 > la)) | ((y1 <= la) & (y0 > la))
                if not c.any(): continue
                xs = np.sort(x0[c] + (la - y0[c]) / (y1[c] - y0[c]) * (x1[c] - x0[c]))
                for a, b in zip(xs[0::2], xs[1::2]):
                    M[j] ^= (lon_cols >= a) & (lon_cols < b)
        return M

    def line_dist_s(self, coords):
        """(distance km, along-line km) from every grid point to a lon/lat polyline."""
        P = np.array([self.fr.xy(lo, la) for lo, la in coords])
        seg = np.linalg.norm(np.diff(P, axis=0), axis=1); cum = np.concatenate([[0], np.cumsum(seg)])
        X = self.X.ravel(); Y = self.Y.ravel(); D = np.full(X.shape, 1e9); A = np.zeros(X.shape)
        for k in range(len(P) - 1):
            ax, ay = P[k]; bx, by = P[k + 1]; dx, dy = bx - ax, by - ay
            L2 = dx * dx + dy * dy or 1e-12
            t = np.clip(((X - ax) * dx + (Y - ay) * dy) / L2, 0, 1)
            d = np.hypot(X - ax - t * dx, Y - ay - t * dy)
            b = d < D; D[b] = d[b]; A[b] = cum[k] + t[b] * seg[k]
        return D.reshape(self.X.shape), A.reshape(self.X.shape)

    def line_dist(self, coords):
        """Distance (km) from every grid point to a lon/lat polyline (vectorised over segments in chunks)."""
        P = np.array([self.fr.xy(lo, la) for lo, la in coords])
        X = self.X.ravel(); Y = self.Y.ravel(); D = np.full(X.shape, 1e9)
        for k in range(len(P) - 1):
            ax, ay = P[k]; bx, by = P[k + 1]; dx, dy = bx - ax, by - ay
            L2 = dx * dx + dy * dy or 1e-12
            t = np.clip(((X - ax) * dx + (Y - ay) * dy) / L2, 0, 1)
            D = np.minimum(D, np.hypot(X - ax - t * dx, Y - ay - t * dy))
        return D.reshape(self.X.shape)

def geodesic(mask, seeds, cell_km):
    """8-neighbour Dijkstra-like distance (km) inside mask from seed cells [(j, i)]; outside = inf."""
    import heapq
    ny, nx = mask.shape; D = np.full(mask.shape, np.inf)
    h = []
    for j, i in seeds:
        if mask[j, i]: D[j, i] = 0.0; h.append((0.0, j, i))
    nb = [(-1, 0, 1), (1, 0, 1), (0, -1, 1), (0, 1, 1), (-1, -1, 1.4142), (-1, 1, 1.4142), (1, -1, 1.4142), (1, 1, 1.4142)]
    while h:
        d, j, i = heapq.heappop(h)
        if d > D[j, i]: continue
        for dj, di, w in nb:
            a, b = j + dj, i + di
            if 0 <= a < ny and 0 <= b < nx and mask[a, b]:
                nd = d + w * cell_km
                if nd < D[a, b]: D[a, b] = nd; heapq.heappush(h, (nd, a, b))
    return D

def blur(A, r=2):
    """Separable box blur (repeated twice ~ gaussian)."""
    A = A.astype(np.float64)
    for _ in range(2):
        for ax in (0, 1):
            k = 2 * r + 1
            P = np.pad(A, [(r, r) if a == ax else (0, 0) for a in (0, 1)], mode="edge")
            c = np.cumsum(P, axis=ax)
            c = np.concatenate([np.zeros_like(c.take([0], axis=ax)), c], axis=ax)
            A = (c.take(np.arange(k, c.shape[ax]), axis=ax) - c.take(np.arange(0, c.shape[ax] - k), axis=ax)) / k
    return A

def features(*files):
    out = {}
    for fn in files or ("map-layers", "geography-features", "peaks-glaciers"):
        for f in json.load(open(os.path.join(REPO, "data", "geojson", fn + ".geojson")))["features"]:
            n = f["properties"].get("name")
            out.setdefault(n, f["geometry"])
    return out


# ----------------------------------------------------------------------------- terrain material

def terrain_material(region, name="Terrain", haze_color=(0.78, 0.74, 0.68), haze_dist=45.0, haze_amt=0.8,
                     sat=0.92, gamma=1.08, gain=0.86, snow_soft=0.16, overlays=None, haze_start=0.0):
    """Sentinel-2 imagery draped on the terrain with a gentle grade; returns (material, base_color_socket_hook).
    overlays: callable(m, color_socket) -> (color_socket, emission_socket or None) to paint lesson overlays."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; P = N["Principled BSDF"]
    tex = node(m, "ShaderNodeTexImage"); tex.image = bpy.data.images.load(region.image_path, check_existing=True)
    tex.interpolation = "Cubic"; tex.extension = "EXTEND"
    uvn = node(m, "ShaderNodeUVMap"); uvn.uv_map = "UVMap"; link(m, uvn.outputs[0], tex.inputs[0])
    g = node(m, "ShaderNodeGamma"); g.inputs[1].default_value = gamma; link(m, tex.outputs[0], g.inputs[0])
    hs = node(m, "ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat
    hs.inputs["Value"].default_value = gain; link(m, g.outputs[0], hs.inputs["Color"])
    # soft highlight roll-off so snowfields keep their relief
    sep = node(m, "ShaderNodeRGBToBW"); link(m, tex.outputs[0], sep.inputs[0])
    mr = node(m, "ShaderNodeMapRange"); mr.inputs[1].default_value = 0.6; mr.inputs[2].default_value = 1.0
    link(m, sep.outputs[0], mr.inputs[0])
    k = node(m, "ShaderNodeMath", operation="MULTIPLY"); k.inputs[1].default_value = snow_soft
    link(m, mr.outputs[0], k.inputs[0])
    dk = node(m, "ShaderNodeMix"); dk.data_type = "RGBA"; dk.blend_type = "MULTIPLY"
    link(m, k.outputs[0], dk.inputs["Factor"]); link(m, hs.outputs[0], dk.inputs["A"]); dk.inputs["B"].default_value = (0.62, 0.68, 0.78, 1)
    col = dk.outputs["Result"]; emis = None
    if overlays:
        col, emis = overlays(m, col)
    link(m, col, P.inputs["Base Color"])
    if emis is not None:
        link(m, emis, P.inputs["Emission Color"]); P.inputs["Emission Strength"].default_value = 1.0
    P.inputs["Roughness"].default_value = 0.92
    P.inputs["Specular IOR Level"].default_value = 0.25
    with_haze(m, haze_color, haze_dist, haze_amt, haze_start)
    return m

def attr(m, name):
    a = node(m, "ShaderNodeAttribute"); a.attribute_name = name; a.attribute_type = "GEOMETRY"
    return a.outputs["Factor"] if "Factor" in a.outputs else a.outputs[2]

def mix_col(m, fac, a, b, blend="MIX"):
    mx = node(m, "ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = blend
    if isinstance(fac, (int, float)): mx.inputs["Factor"].default_value = fac
    else: link(m, fac, mx.inputs["Factor"])
    for s, v in (("A", a), ("B", b)):
        if isinstance(v, tuple): mx.inputs[s].default_value = (*v, 1) if len(v) == 3 else v
        else: link(m, v, mx.inputs[s])
    return mx.outputs["Result"]

def math_(m, op, a, b=None, clamp_=False):
    n = node(m, "ShaderNodeMath", operation=op); n.use_clamp = clamp_
    for idx, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[idx].default_value = v
        else: link(m, v, n.inputs[idx])
    return n.outputs[0]


# ----------------------------------------------------------------------------- labels & arrows

_font = None
def font():
    global _font
    if _font is None:
        _font = bpy.data.fonts.load(FONT_BOLD)
    return _font

def label(text, loc, size=0.5, color=(1, 1, 1), cam=None, strength=1.0, align="CENTER", spacing=1.25, mat_=None, name=None):
    cu = bpy.data.curves.new(name or ("lbl_" + text[:12]), "FONT"); cu.body = text; cu.font = font()
    cu.size = size; cu.align_x = align; cu.align_y = "CENTER"; cu.space_character = spacing
    ob = bpy.data.objects.new(cu.name, cu); bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    m = mat_ or emit_mat("lblmat_" + text[:10], color, strength, alpha=0.999)
    ob.data.materials.append(m)
    ob.visible_shadow = False
    if cam is not None:
        c = ob.constraints.new("COPY_ROTATION"); c.target = cam
    return ob

def set_alpha(ob, a):
    """Fade an emissive label/object made with emit_mat(alpha<1)."""
    for m in ob.data.materials:
        for n in m.node_tree.nodes:
            if n.type == "MIX_SHADER": n.inputs[0].default_value = a
    ob.hide_render = a <= 0.003

def ribbon(name, pts, width, z_up=0.0, normal=(0, 0, 1)):
    """Flat ribbon mesh along a 3D polyline (for roads, rivers, arrows). UV.x = along (0..len km), UV.y = across."""
    P = np.asarray(pts, np.float64); n = len(P)
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
    Nn = np.array(normal, np.float64)
    S = np.cross(T, Nn); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-12
    w = np.broadcast_to(np.asarray(width, np.float64), (n,))[:, None]
    L = P + S * w / 2; R = P - S * w / 2
    V = np.empty((2 * n, 3)); V[0::2] = L; V[1::2] = R; V[:, 2] += z_up
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    UV = np.empty((2 * n, 2)); UV[0::2, 0] = s; UV[1::2, 0] = s; UV[0::2, 1] = 0; UV[1::2, 1] = 1
    F = np.array([[2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2] for k in range(n - 1)])
    return fast_mesh(name, V, F, UV, smooth_shade=True)

def arrow_mesh(name, length=1.0, width=0.18, head=0.32, head_w=0.42, thick=0.04, half=None):
    """Flat 3D arrow along +X starting at origin (extruded slab). half='L'/'R' gives a half-arrow."""
    sw, hw = width / 2, head_w / 2
    body = length - head
    if half == "L":
        pts = [(0, 0), (body, 0), (body, 0), (length, 0), (body, hw), (body, sw), (0, sw)]
        pts = [(0, 0), (length, 0), (body, hw), (body, sw), (0, sw)]
    elif half == "R":
        pts = [(0, 0), (0, -sw), (body, -sw), (body, -hw), (length, 0)]
    else:
        pts = [(0, -sw), (body, -sw), (body, -hw), (length, 0), (body, hw), (body, sw), (0, sw)]
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, 0)) for x, y in pts]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]:
        v.co.z += thick
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    return ob


# ----------------------------------------------------------------------------- rendering loop

def run(lesson_id, nframes, update, samples=48, tail=0):
    """Render frames 1..nframes+tail (tail frames are for the crossfade loop) calling update(frame, t)."""
    o = args(); sc = bpy.context.scene
    sc.eevee.taa_render_samples = o["samples"] or samples
    if o["preview"]:
        outdir = os.path.join(FRAMES, lesson_id + "_preview"); frames = o["preview"]
        sc.render.resolution_percentage = o["scale"]
    else:
        outdir = os.path.join(FRAMES, lesson_id); frames = list(range(1, nframes + tail + 1))
        if o["frames"]: frames = [f for f in frames if o["frames"][0] <= f <= o["frames"][1]]
    os.makedirs(outdir, exist_ok=True)
    t0 = time.time(); n = 0
    for f in frames:
        p = os.path.join(outdir, f"{f:04d}.jpg")
        if os.path.exists(p) and not o["preview"]: continue
        sc.frame_set(f)
        update(f, (f - 1) / FPS)
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        n += 1
        if n == 1 or n % 30 == 0:
            print(f"[{lesson_id}] frame {f} ({(time.time() - t0) / n:.2f}s/frame)", flush=True)
    print(f"[{lesson_id}] DONE {n} frames in {time.time() - t0:.0f}s -> {outdir}", flush=True)
