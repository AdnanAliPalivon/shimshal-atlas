"""EDU-049 Shimshal's Year: Earth's tilted axis keeps pointing the same way as Earth goes round the Sun; in June the
northern half leans toward the Sun (long days at Shimshal's latitude, ~36.4 N), in December away. It is not about
distance: Earth is closest to the Sun in early January (orbit drawn as a near-circle, which it is).
Earth texture: Sentinel-2 cloudless 2016 (EOX, CC BY 4.0) z3 mosaic reprojected (prep_globe.py)."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import ramp

ID = "EDU-049"; SEC = 14.0; NF = int(SEC * kit.FPS)
kit.reset(); kit.setup(NF, samples=28, look="AgX - Medium High Contrast")
sc = bpy.context.scene
w = bpy.data.worlds.new("Space"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.006, 0.009, 0.012, 1)
RO, RE, TILT, LAT = 5.6, 0.95, math.radians(23.44), math.radians(36.4)

# sun
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.05, segments=48, ring_count=24); sunb = bpy.context.active_object
sunb.data.materials.append(kit.emit_mat("SunMat", (1.0, 0.72, 0.36), 9.0)); sunb.visible_shadow = False
ld = bpy.data.lights.new("SunL", "POINT"); ld.energy = 5200; ld.shadow_soft_size = 1.0; ld.color = (1.0, 0.93, 0.85)
lo = bpy.data.objects.new("SunL", ld); sc.collection.objects.link(lo)
# faint fill so the night side is not pure black
f = bpy.data.lights.new("Fill", "SUN"); f.energy = 0.05; fo = bpy.data.objects.new("Fill", f); sc.collection.objects.link(fo)
fo.rotation_euler = (math.radians(60), 0, math.radians(200))

# orbit line
bpy.ops.mesh.primitive_torus_add(major_radius=RO, minor_radius=0.012, major_segments=256, minor_segments=8)
orb = bpy.context.active_object; orb.data.materials.append(kit.emit_mat("Orbit", (0.85, 0.75, 0.55), 0.8)); orb.visible_shadow = False

# stars
rng = np.random.default_rng(5); N = 500
d = rng.normal(size=(N, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); d[:, 2] = np.abs(d[:, 2]) * 0.8 + 0.05
c = d * 70; s = rng.uniform(0.05, 0.16, N)
V = np.concatenate([c + np.c_[s, 0 * s, 0 * s], c + np.c_[-s / 2, s, 0 * s], c + np.c_[-s / 2, -s, s * 0]], 0)
idx = np.arange(N); F = np.stack([idx, idx + N, idx + 2 * N], -1)
stars = kit.fast_mesh("Stars", V, F, smooth_shade=False); stars.data.materials.append(kit.emit_mat("Star", (0.9, 0.92, 1.0), 2.5))
stars.visible_shadow = False

# earth: tilt empty (fixed direction: north pole leans toward +x) > earth (spins) > Shimshal dot
tilt = bpy.data.objects.new("Tilt", None); sc.collection.objects.link(tilt); tilt.rotation_euler = (0, TILT, 0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=RE, segments=96, ring_count=48); earth = bpy.context.active_object
bpy.ops.object.shade_smooth()
em = kit.mat("Earth", (0.2, 0.3, 0.5), rough=0.55, spec=0.35)
tex = kit.node(em, "ShaderNodeTexImage"); tex.image = bpy.data.images.load(os.path.join(kit.REGIONS, "globe.jpg")); tex.projection = "SPHERE"
tc = kit.node(em, "ShaderNodeTexCoord"); kit.link(em, tc.outputs["Object"], tex.inputs[0])
kit.link(em, tex.outputs[0], em.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
earth.data.materials.append(em); earth.parent = tilt
gold = kit.emit_mat("Gold", (0.95, 0.55, 0.12), 3.0)
bpy.ops.mesh.primitive_torus_add(major_radius=RE * math.cos(LAT) * 1.003, minor_radius=0.008, major_segments=128, minor_segments=6,
                                 location=(0, 0, RE * math.sin(LAT) * 1.003))
ring = bpy.context.active_object; ring.data.materials.append(kit.emit_mat("Ring", (0.95, 0.70, 0.35), 1.2)); ring.parent = tilt
ring.visible_shadow = False
lon = math.radians(75.3)
p = RE * 1.01 * np.array([-math.cos(LAT) * math.cos(lon), math.cos(LAT) * math.sin(lon), math.sin(LAT)])
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=tuple(p)); dot = bpy.context.active_object
dot.data.materials.append(gold); dot.parent = earth; dot.visible_shadow = False
ax = kit.ribbon("Axis", [(0, 0, -RE * 1.45), (0, 0, RE * 1.45)], 0.018, normal=(0, 1, 0))
ax.data.materials.append(kit.emit_mat("AxisMat", (0.80, 0.85, 0.95), 1.2)); ax.parent = tilt; ax.visible_shadow = False

cam = kit.camera(lens=31, fstop=None)
W = (0.96, 0.94, 0.90); G = (0.98, 0.78, 0.45)
lj = kit.label("JUNE", (-RO, 0, 1.95), size=0.38, cam=cam, color=G, strength=2.4)
ld_ = kit.label("DECEMBER", (RO, 0, 1.95), size=0.38, cam=cam, color=(0.70, 0.84, 1.0), strength=2.4)
lt = kit.label("TILTED AXIS", (0, 0, 0), size=0.20, cam=cam, color=W, strength=2.0)
ls = kit.label("SHIMSHAL'S LATITUDE", (0, 0, 0), size=0.17, cam=cam, color=G, strength=2.2)
lsun = kit.label("SUN", (0, 0, 1.5), size=0.3, cam=cam, color=(1.0, 0.85, 0.6), strength=2.0)
TGT = (0, 0, -0.4)

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, kit.orbit(tt, SEC, TGT, 13.5, 5.6, 180, swing=5.0, h_amp=0.15), TGT)
    ph = math.radians(90 + 360 * tt / SEC)
    pos = (RO * math.cos(ph), RO * math.sin(ph), 0.0)
    tilt.location = pos
    earth.rotation_euler = (0, 0, 2 * math.pi * 3 * tt / SEC)
    near_j = max(0.0, math.cos(ph - math.pi)) ** 6; near_d = max(0.0, math.cos(ph)) ** 6
    kit.set_alpha(lj, near_j); kit.set_alpha(ld_, near_d)
    lt.location = (pos[0] + 0.75, pos[1], pos[2] + 1.55); kit.set_alpha(lt, ramp(tt, 0.3, 1.0) * (1 - ramp(tt, 2.6, 3.2)))
    ls.location = (pos[0], pos[1], pos[2] - 1.4); kit.set_alpha(ls, ramp(tt, 2.6, 3.2) * (1 - ramp(tt, 6.0, 6.6)) + ramp(tt, 9.0, 9.6) * (1 - ramp(tt, 12.6, 13.2)))
    kit.set_alpha(lsun, 1.0 - max(0.0, math.sin(ph)) ** 4)

kit.run(ID, NF, update, samples=28)
