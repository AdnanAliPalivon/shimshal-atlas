"""EDU-003 The Lost Island Chain: the Kohistan volcanic island arc stands in the ocean between India and Asia, is
caught between them like the filling in a sandwich, and meets the Asian side along the Main Karakoram Thrust.
Tilting and wearing away have opened it like a sliced cake, deep rock at the bottom, old lava at the top.
Shimshal lies north of this line, on the Asian side. Concept diagram (same model as EDU-001), not to scale."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks, collide
from kit import ramp

ID = "EDU-003"; SEC = 14.0; NF = int(SEC * kit.FPS); TAIL = 30
C = collide.build(NF, t_move=(0.8, 6.6), t_rise=(6.2, 10.4))
C["arc_tilt"] = lambda t: 0.42 * ramp(t, 8.0, 11.0, kit.smoother)
C["arc_extra"] = lambda t: ramp(t, 7.0, 10.0)
C["cone_erode"] = 1.0
cam = kit.camera(lens=40, fstop=8.0)
TGT = (0.15, 0.0, -0.55)
W = (0.96, 0.94, 0.90); G = (0.95, 0.80, 0.52)
L = {
    "arc": kit.label("KOHISTAN ISLAND ARC", (-0.95, 0.0, 0.95), size=0.20, cam=cam, color=(1.0, 0.82, 0.62), strength=2.0),
    "india": kit.label("INDIA", (-3.6, -0.2, 0.75), size=0.28, cam=cam, color=W, strength=2.0),
    "asia": kit.label("ASIA", (3.6, -0.2, 1.25), size=0.28, cam=cam, color=W, strength=2.0),
    "lava": kit.label("OLD LAVA", (0.0, -1.62, 0.25), size=0.13, cam=cam, color=W, strength=2.2),
    "deep": kit.label("DEEP ROCK", (0.0, -1.62, -1.25), size=0.13, cam=cam, color=W, strength=2.2),
    "mkt": kit.label("MAIN KARAKORAM THRUST", (1.2, -1.62, -1.55), size=0.13, cam=cam, color=G, strength=2.4),
}
mline = kit.ribbon("MKT", [(0, 0, 0), (0, 0, -1)], 0.035, normal=(0, 1, 0))
mline.data.materials.append(kit.emit_mat("MKTmat", (0.95, 0.62, 0.22), 2.0, alpha=0.999))
gold = kit.emit_mat("Gold", (0.80, 0.36, 0.05), 0.9)
import bpy
bpy.ops.mesh.primitive_cylinder_add(radius=0.022, depth=0.45, location=(2.0, -1.3, 0.5)); pin = bpy.context.active_object; pin.data.materials.append(gold)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(2.0, -1.3, 0.75)); pinh = bpy.context.active_object; pinh.data.materials.append(gold)
lab_s = kit.label("SHIMSHAL (ASIAN SIDE)", (1.6, -1.3, 1.0), size=0.16, cam=cam, color=(1.0, 0.70, 0.25), strength=3.0)

def update(f, t):
    tc = t % SEC; tt = min(t, SEC)
    kit.set_cam(cam, kit.orbit(tc, SEC, TGT, 8.6, 2.6, 196, swing=7.0, h_amp=0.1), TGT)
    C["update"](tt)
    sh = C["shift"](tt)
    xa = C["arc_set"](tt)
    L["india"].location = (-3.8 + sh, -0.2, 0.8)
    L["arc"].location = (xa, 0.0, 0.95 + 0.4 * C["rise"](tt))
    kit.set_alpha(L["arc"], ramp(tt, 0.2, 1.0) * (1 - ramp(tt, 10.4, 11.0)))
    kit.set_alpha(L["india"], ramp(tt, 0.3, 1.1)); kit.set_alpha(L["asia"], ramp(tt, 0.3, 1.1) * (1 - ramp(tt, 10.6, 11.0)))
    lay = ramp(tt, 10.0, 10.8)
    th = C["arc_tilt"](tt)
    L["lava"].location = (xa - 0.25, -1.62, 0.15); L["deep"].location = (xa + 0.15, -1.62, -1.05)
    kit.set_alpha(L["lava"], lay); kit.set_alpha(L["deep"], lay)
    m = ramp(tt, 8.6, 9.4)
    x0 = xa + 0.32
    mline.location = (x0, -1.535, 0.25); mline.rotation_euler = (0, -0.32, 0); mline.scale = (1, 1, 1.75 * m + 1e-3)
    kit.set_alpha(mline, m); L["mkt"].location = (x0 + 0.55, -1.62, -1.55); kit.set_alpha(L["mkt"], m)
    sp = ramp(tt, 11.0, 11.8)
    z = C["asia"].top_at(np.array([2.0]), np.array([-1.3]))[0]
    pin.location = (2.0, -1.3, z + 0.22); pinh.location = (2.0, -1.3, z + 0.45)
    pin.scale = pinh.scale = (sp, sp, sp); pin.hide_render = pinh.hide_render = sp < 0.01
    lab_s.location = (1.55, -1.3, z + 0.62); kit.set_alpha(lab_s, sp)

kit.run(ID, NF, update, samples=16, tail=TAIL)
