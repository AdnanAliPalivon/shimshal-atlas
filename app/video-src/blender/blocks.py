"""Concept block-diagram toolkit (studio look): dark ink studio, soft key/rim lights, layered strata blocks whose
surfaces are recomputed every frame from numpy functions (folding, uplift, faulting, erosion, deposition)."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit

INK_BG = (0.010, 0.014, 0.016)

def studio(nframes, samples=40, exposure=0.0, floor_z=0.0, floor_col=(0.030, 0.036, 0.040), key=(-6, -7, 9), key_e=1800,
           rim=(7, 8, 6), rim_e=1400, fill_e=500, world=(0.016, 0.022, 0.026), look="AgX - Medium High Contrast", floor=True):
    kit.reset(); kit.setup(nframes, samples=samples, exposure=exposure, look=look)
    sc = bpy.context.scene
    sc.eevee.use_shadows = True
    w = bpy.data.worlds.new("Studio"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*world, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    if floor:
        bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, floor_z))
        fl = bpy.context.active_object; fl.name = "Floor"
        fm = kit.mat("FloorMat", floor_col, rough=0.55, spec=0.3)
        fl.data.materials.append(fm)
    kit.area_light(key, (0, 0, 0.5), size=7, energy=key_e, color=(1.0, 0.90, 0.78))
    r_ = kit.area_light(rim, (0, 0, 0.5), size=6, energy=rim_e, color=(0.70, 0.82, 1.0)); r_.data.use_shadow = False
    f_ = kit.area_light((8, -9, 3), (0, 0, 0.5), size=10, energy=fill_e, color=(0.9, 0.92, 1.0)); f_.data.use_shadow = False
    return sc

def ground_mat(name, c1=(0.16, 0.15, 0.07), c2=(0.30, 0.22, 0.11), scale=1.6, rough=0.9, snow_z=None, snow=(0.85, 0.88, 0.92)):
    """Top-surface material: patchy dry meadow / bare earth (two colours by noise), optional snow above snow_z."""
    m = kit.mat(name, c1, rough=rough, spec=0.25)
    P = m.node_tree.nodes["Principled BSDF"]
    tc = kit.node(m, "ShaderNodeTexCoord")
    nz = kit.node(m, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 8.0
    nz.inputs["Roughness"].default_value = 0.62
    kit.link(m, tc.outputs["Object"], nz.inputs["Vector"])
    f = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", nz.outputs["Fac"], 0.38), 3.0, True)
    col = kit.mix_col(m, f, c1, c2)
    if snow_z is not None:
        sep = kit.node(m, "ShaderNodeSeparateXYZ"); kit.link(m, tc.outputs["Object"], sep.inputs[0])
        sz = kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", kit.math_(m, "ADD", sep.outputs[2], kit.math_(m, "MULTIPLY", nz.outputs["Fac"], 0.25)), snow_z), 8.0, True)
        col = kit.mix_col(m, sz, col, snow)
    kit.link(m, col, P.inputs["Base Color"])
    bp = kit.node(m, "ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.02
    nz2 = kit.node(m, "ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 40.0; nz2.inputs["Detail"].default_value = 4.0
    kit.link(m, tc.outputs["Object"], nz2.inputs["Vector"])
    kit.link(m, nz2.outputs["Fac"], bp.inputs["Height"]); kit.link(m, bp.outputs["Normal"], P.inputs["Normal"])
    return m

def strata_mat(name, color, band=0.0, band_scale=14.0, rough=0.75, grain=0.06, warp=0.4, spec=0.3, emit=None):
    """Rock material: subtle fine laminations (bands in object Z) + grain noise + bump."""
    m = kit.mat(name, color, rough=rough, spec=spec)
    P = m.node_tree.nodes["Principled BSDF"]
    tc = kit.node(m, "ShaderNodeTexCoord")
    nz = kit.node(m, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 6.0
    kit.link(m, tc.outputs["Object"], nz.inputs["Vector"])
    wv = kit.node(m, "ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Z"
    wv.inputs["Scale"].default_value = band_scale; wv.inputs["Distortion"].default_value = 2.0 * warp
    wv.inputs["Detail"].default_value = 2.0
    kit.link(m, tc.outputs["Object"], wv.inputs["Vector"])
    f = kit.math_(m, "ADD", kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", nz.outputs["Fac"], 0.5), grain * 2),
                  kit.math_(m, "MULTIPLY", kit.math_(m, "SUBTRACT", wv.outputs["Fac"], 0.5), band))
    k = kit.math_(m, "ADD", 1.0, f)
    mul = kit.node(m, "ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1.0; mul.inputs["A"].default_value = (*color, 1)
    cc = kit.node(m, "ShaderNodeCombineColor"); kit.link(m, k, cc.inputs[0]); kit.link(m, k, cc.inputs[1]); kit.link(m, k, cc.inputs[2])
    kit.link(m, cc.outputs[0], mul.inputs["B"])
    kit.link(m, mul.outputs["Result"], P.inputs["Base Color"])
    bp = kit.node(m, "ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.02
    kit.link(m, nz.outputs["Fac"], bp.inputs["Height"]); kit.link(m, bp.outputs["Normal"], P.inputs["Normal"])
    if emit is not None:
        P.inputs["Emission Color"].default_value = (*emit, 1)
    return m


class Block:
    """Layered solid on an nx*ny grid over [x0,x1]x[y0,y1]. surf(X, Y, t) -> list of K+1 arrays (bottom..top);
    optional move(X, Y, t) -> (dX, dY) applied to every layer. One object per layer, materials mats[k]."""
    def __init__(self, name, x0, x1, y0, y1, nx, ny, mats, surf, move=None, sides=True, thin_hide=0.004):
        self.nx, self.ny = nx, ny
        xs = np.linspace(x0, x1, nx); ys = np.linspace(y0, y1, ny)
        self.X, self.Y = np.meshgrid(xs, ys)
        self.surf, self.move, self.thin = surf, move, thin_hide
        self.K = len(mats)
        n = nx * ny
        Ft = kit.grid_faces(nx, ny)                       # top (normals +z, since rows go +y)
        Fb = Ft[:, ::-1] + n                              # bottom, reversed
        ring = []                                         # boundary loop (counter-clockwise seen from +z)
        ring += [(0, i) for i in range(nx)]
        ring += [(j, nx - 1) for j in range(1, ny)]
        ring += [(ny - 1, i) for i in range(nx - 2, -1, -1)]
        ring += [(j, 0) for j in range(ny - 2, 0, -1)]
        ring = [j * nx + i for j, i in ring]
        Fs = []
        if sides:
            for a, b in zip(ring, ring[1:] + ring[:1]):
                Fs.append([a, a + n, b + n, b])
        F = np.concatenate([Ft, Fb, np.array(Fs, int).reshape(-1, 4)], 0)
        self.obs = []
        V = np.zeros((2 * n, 3))
        for k, m in enumerate(mats):
            ob = kit.fast_mesh(f"{name}_{k}", V, F, smooth_shade=False)
            ob.data.materials.append(m)
            self.obs.append(ob)
        self.update(0.0)

    def update(self, t):
        Z = self.surf(self.X, self.Y, t)
        X, Y = self.X, self.Y
        if self.move is not None:
            dx, dy = self.move(X, Y, t); X = X + dx; Y = Y + dy
        for k, ob in enumerate(self.obs):
            bot, top = Z[k], Z[k + 1]
            thin = (top - bot) < self.thin
            top2 = np.where(thin, bot - 0.002, top)      # hide vanished layers under their neighbour
            V = np.concatenate([np.stack([X.ravel(), Y.ravel(), top2.ravel()], -1),
                                np.stack([X.ravel(), Y.ravel(), bot.ravel()], -1)], 0)
            ob.data.vertices.foreach_set("co", V.astype(np.float32).ravel())
            ob.data.update()
        self.Z = Z

    def top_at(self, x, y, k=-1):
        """Surface k height (last computed, default top) at x, y in block coordinates (bilinear)."""
        fx = np.clip((x - self.X[0, 0]) / (self.X[0, -1] - self.X[0, 0]) * (self.nx - 1), 0, self.nx - 1.0001)
        fy = np.clip((y - self.Y[0, 0]) / (self.Y[-1, 0] - self.Y[0, 0]) * (self.ny - 1), 0, self.ny - 1.0001)
        i = np.floor(fx).astype(int); j = np.floor(fy).astype(int); a = fx - i; b = fy - j
        Z = self.Z[k]
        return Z[j, i] * (1 - a) * (1 - b) + Z[j, i + 1] * a * (1 - b) + Z[j + 1, i] * (1 - a) * b + Z[j + 1, i + 1] * a * b


def surface_line(name, xy, block, width, mat_, lift=0.02, nseg=None):
    """Ribbon draped on a block's top surface; returns (object, updater(t))."""
    P = np.asarray(xy, float)
    ob = kit.ribbon(name, np.c_[P, np.zeros(len(P))], width)
    ob.data.materials.append(mat_)
    base = np.array([v.co[:] for v in ob.data.vertices])
    def upd(dx=0.0, dy=0.0):
        z = block.top_at(base[:, 0], base[:, 1]) + lift
        V = base.copy(); V[:, 0] += dx; V[:, 1] += dy; V[:, 2] = z
        ob.data.vertices.foreach_set("co", V.astype(np.float32).ravel()); ob.data.update()
    return ob, upd


class Prism:
    """Closed prism: a 2D outline in x-z (polygon, counter-clockwise, N points) extruded along y in [y0, y1].
    set(outline) updates the shape each frame (N must stay the same)."""
    def __init__(self, name, n, y0, y1, mat_):
        self.n, self.y0, self.y1 = n, y0, y1
        F = [[k, (k + 1) % n, n + (k + 1) % n, n + k] for k in range(n)]
        self.ob = kit.fast_mesh(name, np.zeros((2 * n + 2, 3)), np.array(F), smooth_shade=False)
        # caps as n-gons
        me = self.ob.data
        me.polygons.add(2)
        me.loops.add(2 * n)
        lp = np.zeros(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", lp)
        lp[-2 * n:-n] = np.arange(n)[::-1]; lp[-n:] = np.arange(n) + n
        me.loops.foreach_set("vertex_index", lp)
        ls = np.zeros(len(me.polygons), np.int32); me.polygons.foreach_get("loop_start", ls)
        ls[-2] = 4 * n; ls[-1] = 5 * n
        me.polygons.foreach_set("loop_start", ls)
        me.update(calc_edges=True)
        self.ob.data.materials.append(mat_)

    def set(self, xz, hide=False):
        xz = np.asarray(xz, float)
        V = np.zeros((2 * self.n + 2, 3))
        V[:self.n, 0] = xz[:, 0]; V[:self.n, 2] = xz[:, 1]; V[:self.n, 1] = self.y0
        V[self.n:2 * self.n, 0] = xz[:, 0]; V[self.n:2 * self.n, 2] = xz[:, 1]; V[self.n:2 * self.n, 1] = self.y1
        self.ob.data.vertices.foreach_set("co", V.astype(np.float32).ravel()); self.ob.data.update()
        self.ob.hide_render = hide


def band(top, bot):
    """Outline from a top polyline (left->right) and bottom polyline (left->right)."""
    top = np.asarray(top, float); bot = np.asarray(bot, float)
    return np.concatenate([bot, top[::-1]], 0)


def cone(name, loc, r, h, mat_, seg=40, crater=0.25):
    import bpy
    bpy.ops.mesh.primitive_cone_add(vertices=seg, radius1=r, radius2=r * crater * 0.4, depth=h, location=(loc[0], loc[1], loc[2] + h / 2))
    ob = bpy.context.active_object; ob.name = name; ob.data.materials.append(mat_)
    bpy.ops.object.shade_smooth()
    return ob
