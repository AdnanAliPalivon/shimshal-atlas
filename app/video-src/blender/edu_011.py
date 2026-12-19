"""EDU-011 How Crystals Grow: atoms in a neat repeating pattern; heat and squeezing deep down change rocks
(metamorphism) - in the Hunza valley near Karimabad (not Shimshal) limestone became white marble and red rubies grew
in it (gems formed at about 600 C); hot water flowing through cracks leaves crystals on the crack walls.
Concept diagram, not to scale."""
import math, os, sys
import numpy as np
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks
from kit import ramp

ID = "EDU-011"; SEC = 14.0; NF = int(SEC * kit.FPS); TAIL = 30
blocks.studio(NF, samples=28, floor_z=-1.62, key=(-7, -8, 9), key_e=1900)
def surf(X, Y, t):
    w = 0.06 * np.sin(X * 1.3 + Y * 0.7)
    return [np.full_like(X, -1.6), -1.05 + w, -0.80 + w, -0.12 + w, 0.35 + w * 0.5, 0.62 + w * 0.3 + 0.05 * np.sin(X * 3 + Y * 2),
            0.70 + w * 0.3 + 0.05 * np.sin(X * 3 + Y * 2)]
cols = [(0.06, 0.055, 0.06), (0.12, 0.10, 0.11), None, (0.10, 0.09, 0.10), (0.16, 0.13, 0.12), None]
mats = []
for k, c in enumerate(cols):
    if k == 2:
        marble = blocks.strata_mat("Marble", (0.30, 0.30, 0.29), band=0.10, band_scale=40, warp=1.4, rough=0.5)
        mats.append(marble)
    elif k == 5:
        mats.append(blocks.ground_mat("Top", c1=(0.16, 0.13, 0.08), c2=(0.28, 0.22, 0.13)))
    else:
        mats.append(blocks.strata_mat(f"G{k}", c, band=0.16, band_scale=50, warp=0.9))
B = blocks.Block("Rock", -3.0, 3.0, -1.6, 1.6, 100, 60, mats, surf)
mul = [n for n in marble.node_tree.nodes if n.type == "MIX" and n.blend_type == "MULTIPLY"][0]

# heat glow from below
heat = kit.area_light((0.0, -0.4, -2.2), (0, -0.4, 0), size=5, energy=0, color=(1.0, 0.45, 0.15))
hm = kit.emit_mat("HeatBand", (1.0, 0.25, 0.03), 0.0)
heatband = kit.fast_mesh("HeatBand", np.array([[-3, -1.62, -1.6], [3, -1.62, -1.6], [3, -1.62, -1.25], [-3, -1.62, -1.25]]), np.array([[0, 1, 2, 3]]))
heatband.data.materials.append(hm); heatband.visible_shadow = False

def hexcrystal(name, mat_, r=1.0, h=2.0, tip=0.5):
    bm = __import__("bmesh").new()
    ring_lo = [bm.verts.new((r * math.cos(a), r * math.sin(a), -h / 2)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
    ring_hi = [bm.verts.new((r * math.cos(a), r * math.sin(a), h / 2)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
    top = bm.verts.new((0, 0, h / 2 + tip)); bot = bm.verts.new((0, 0, -h / 2 - tip))
    for i in range(6):
        j = (i + 1) % 6
        bm.faces.new([ring_lo[i], ring_lo[j], ring_hi[j], ring_hi[i]])
        bm.faces.new([ring_hi[i], ring_hi[j], top]); bm.faces.new([ring_lo[j], ring_lo[i], bot])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); ob.data.materials.append(mat_)
    return ob

ruby = kit.mat("Ruby", (0.55, 0.02, 0.04), rough=0.12, spec=0.9, emit=(0.6, 0.02, 0.04), emit_str=0.0, coat=1.0)
quartz = kit.mat("Quartz", (0.85, 0.90, 0.95), rough=0.08, spec=0.9, coat=1.0)
rng = np.random.default_rng(11)
rubies = []
for i in range(16):
    x = rng.uniform(-2.6, 1.0); z = rng.uniform(-0.75, -0.2)
    ob = hexcrystal(f"Ruby{i}", ruby, r=1, h=0.9, tip=0.25)
    s = rng.uniform(0.07, 0.13)
    ob.location = (x, -1.6 + rng.uniform(-0.02, 0.03), z); ob.rotation_euler = (rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3))
    rubies.append((ob, s, 4.6 + rng.uniform(0, 2.2)))
# the crack (vein) through the upper rock near x = 1.9, with hot water and quartz on its walls
XV = 1.9
crack_m = kit.mat("Crack", (0.01, 0.012, 0.015), rough=0.9)
crack = blocks.Prism("Crack", 6, -1.64, 1.64, crack_m)
crack.set([[XV - 0.05, -0.85], [XV + 0.05, -0.85], [XV + 0.13, -0.2], [XV + 0.10, 0.8], [XV - 0.10, 0.8], [XV - 0.12, -0.2]])
water = kit.emit_mat("HotWater", (0.25, 0.65, 1.0), 0.0)
wr = kit.ribbon("WaterRib", [(XV, -1.655, -0.85), (XV + 0.02, -1.655, -0.2), (XV, -1.655, 0.75)], 0.08, normal=(0, 1, 0))
wr.data.materials.append(water); wr.visible_shadow = False
quartzes = []
for i in range(14):
    side = -1 if i % 2 else 1
    z = rng.uniform(-0.7, 0.6)
    ob = hexcrystal(f"Qz{i}", quartz, r=1, h=1.6, tip=0.6)
    s = rng.uniform(0.035, 0.06)
    xw = XV + side * (0.12 - 0.03 * abs(z + 0.2))
    ob.location = (xw, -1.6 - 0.02, z); ob.rotation_euler = (0, side * -1.35 + rng.uniform(-0.3, 0.3), rng.uniform(-0.4, 0.4))
    quartzes.append((ob, s, 9.6 + rng.uniform(0, 2.4)))
# atom lattice (repeating pattern) floating at the left
atom_m = kit.mat("Atom", (0.85, 0.55, 0.20), rough=0.3, spec=0.6, emit=(0.85, 0.55, 0.20), emit_str=0.3)
atoms = []
for i in range(4):
    for j in range(4):
        for k in range(4):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(-1.6 + i * 0.28, -2.3 + j * 0.28, 1.0 + k * 0.28), segments=16, ring_count=8)
            ob = bpy.context.active_object; ob.data.materials.append(atom_m)
            atoms.append((ob, 0.25 + 0.035 * (i + j * 4 + k * 16) / 1.0 * 0.6))
cam = kit.camera(lens=38, fstop=7.0)
W = (0.96, 0.94, 0.90); G = (0.95, 0.80, 0.52)
L = {
    "atoms": kit.label("ATOMS IN A NEAT, REPEATING PATTERN", (-1.2, -2.0, 2.12), size=0.16, cam=cam, color=G, strength=2.2),
    "heat": kit.label("HEAT AND SQUEEZING: LIMESTONE BECOMES MARBLE", (-0.3, -1.0, 1.25), size=0.15, cam=cam, color=(1.0, 0.72, 0.45), strength=2.2),
    "ruby": kit.label("RUBIES, LIKE THOSE NEAR KARIMABAD (HUNZA)", (-0.8, -1.7, 1.05), size=0.14, cam=cam, color=(1.0, 0.62, 0.62), strength=2.2),
    "vein": kit.label("HOT WATER IN A CRACK: CRYSTALS ON THE WALLS", (1.6, -1.7, 1.35), size=0.14, cam=cam, color=(0.70, 0.86, 1.0), strength=2.2),
}
TGT = (-0.1, -0.4, -0.2)

def update(f, t):
    tc = t % SEC; tt = min(t, SEC)
    kit.set_cam(cam, kit.orbit(tc, SEC, TGT, 9.0, 2.6, 196, swing=8.0, h_amp=0.1), TGT)
    B.update(tt)
    a_on = 1 - ramp(tt, 3.6, 4.4)
    for ob, t0 in atoms:
        sc_ = ramp(tt, t0, t0 + 0.5) * a_on
        ob.scale = (sc_,) * 3; ob.hide_render = sc_ < 0.01
    hh = ramp(tt, 3.6, 5.0) * (1 - ramp(tt, 9.0, 10.0))
    heat.data.energy = 900 * hh
    hm.node_tree.nodes["Emission"].inputs[1].default_value = 1.3 * hh
    mb = ramp(tt, 4.2, 6.5)
    c = kit.lerpv((0.26, 0.27, 0.28), (0.78, 0.76, 0.72), mb)
    mul.inputs["A"].default_value = (*c, 1)
    for ob, s, t0 in rubies:
        g = ramp(tt, t0, t0 + 1.6, kit.smooth); ob.scale = (s * g, s * g, s * g); ob.hide_render = g < 0.01
    ruby.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.6 * hh
    wv = ramp(tt, 9.0, 9.8)
    water.node_tree.nodes["Emission"].inputs[1].default_value = wv * (2.0 + 0.6 * math.sin(tt * 6))
    wr.hide_render = wv < 0.01
    for ob, s, t0 in quartzes:
        g = ramp(tt, t0, t0 + 1.5, kit.smooth); ob.scale = (s * g, s * g, s * g); ob.hide_render = g < 0.01
    kit.set_alpha(L["atoms"], ramp(tt, 0.4, 1.0) * (1 - ramp(tt, 3.6, 4.2)))
    kit.set_alpha(L["heat"], ramp(tt, 3.8, 4.4) * (1 - ramp(tt, 6.8, 7.3)))
    kit.set_alpha(L["ruby"], ramp(tt, 6.6, 7.2) * (1 - ramp(tt, 9.8, 10.3)))
    kit.set_alpha(L["vein"], ramp(tt, 10.0, 10.6))

kit.run(ID, NF, update, samples=16, tail=TAIL)
