"""EDU-001 How the Mountains Were Made: India moves north, the ocean floor slides beneath Asia, the island arc is
caught between them, the ocean closes (c. 50 Ma), the crust folds, thickens, partly melts at depth and rises into
the Karakoram; Shimshal on the Asian side; India still pushes north today (GPS). Concept diagram, not to scale."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks, collide
from kit import ramp

ID = "EDU-001"; SEC = 14.0; NF = int(SEC * kit.FPS); TAIL = 30
C = collide.build(NF)
cam = kit.camera(lens=36, fstop=9.0)
TGT = (0.6, 0.0, -0.75)
W = (0.96, 0.94, 0.90)
gold = kit.emit_mat("Gold", (0.80, 0.36, 0.05), 0.9)
arrow = kit.arrow_mesh("Push", length=1.6, width=0.16, head=0.42, head_w=0.46, thick=0.04); arrow.data.materials.append(gold)
L = {
    "india": kit.label("INDIA", (-4.4, -0.2, 0.75), size=0.36, cam=cam, color=W, strength=2.0),
    "asia": kit.label("ASIA", (5.0, -0.2, 1.05), size=0.36, cam=cam, color=W, strength=2.0),
    "ocean": kit.label("OCEAN", (-1.6, -0.6, 0.42), size=0.24, cam=cam, color=(0.75, 0.88, 1.0), strength=2.0),
    "arc": kit.label("VOLCANIC ISLANDS", (-0.95, 0.0, 0.85), size=0.22, cam=cam, color=(1.0, 0.82, 0.62), strength=2.0),
    "kara": kit.label("KARAKORAM", (2.2, -0.2, 1.95), size=0.32, cam=cam, color=W, strength=2.0),
    "melt": kit.label("ROCKS PARTLY MELT", (2.1, -1.6, -2.05), size=0.17, cam=cam, color=(1.0, 0.70, 0.45), strength=2.2),
    "ma": kit.label("ABOUT 50 MILLION YEARS AGO", (0.4, 0.0, 2.55), size=0.22, cam=cam, color=(0.95, 0.80, 0.52), strength=2.2),
    "today": kit.label("TODAY: STILL PUSHING NORTH", (-3.2, 0.0, 1.55), size=0.20, cam=cam, color=(0.95, 0.80, 0.52), strength=2.2),
}
import bpy
bpy.ops.mesh.primitive_cylinder_add(radius=0.025, depth=0.5, location=(3.3, -0.4, 0.5))
pin = bpy.context.active_object; pin.data.materials.append(gold)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(3.3, -0.4, 0.78))
pinh = bpy.context.active_object; pinh.data.materials.append(gold)
lab_s = kit.label("SHIMSHAL", (3.3, -0.4, 1.0), size=0.17, cam=cam, color=W, strength=2.0)

def update(f, t):
    tc = t % SEC; tt = min(t, SEC)
    kit.set_cam(cam, kit.orbit(tc, SEC, TGT, 11.8, 3.4, 190, swing=6.0, h_amp=0.12), TGT)
    C["update"](tt)
    sh = C["shift"](tt); r = C["rise"](tt)
    xa = C["arc_set"](tt)
    a1 = ramp(tt, 0.8, 1.5) * (1 - ramp(tt, 6.8, 7.4)); a2 = ramp(tt, 10.8, 11.6)
    a = max(a1, a2); pulse = 1 + 0.08 * math.sin(tt * 5)
    arrow.location = (-4.6 + sh, -0.3, 0.55); arrow.scale = (a * pulse, a, a); arrow.hide_render = a < 0.01
    L["india"].location = (-4.4 + sh, -0.2, 0.85)
    L["arc"].location = (xa, 0.0, 0.62)
    kit.set_alpha(L["india"], ramp(tt, 0.2, 1.0)); kit.set_alpha(L["asia"], ramp(tt, 0.2, 1.0))
    kit.set_alpha(L["ocean"], ramp(tt, 0.4, 1.2) * (1 - ramp(tt, 5.0, 5.8)))
    kit.set_alpha(L["arc"], ramp(tt, 0.8, 1.6) * (1 - ramp(tt, 5.6, 6.4)))
    kit.set_alpha(L["ma"], ramp(tt, 6.6, 7.3) * (1 - ramp(tt, 9.8, 10.5)))
    kit.set_alpha(L["kara"], ramp(tt, 9.2, 10.0))
    kit.set_alpha(L["melt"], ramp(tt, 9.0, 9.8) * (1 - ramp(tt, 12.6, 13.3)))
    kit.set_alpha(L["today"], a2)
    sp = ramp(tt, 10.0, 10.8)
    z = C["asia"].top_at(np.array([3.3]), np.array([-0.4]))[0]
    pin.location = (3.3, -0.4, z + 0.25); pinh.location = (3.3, -0.4, z + 0.5)
    pin.scale = pinh.scale = (sp, sp, sp); pin.hide_render = pinh.hide_render = sp < 0.01
    lab_s.location = (3.3, -0.4, z + 0.78); kit.set_alpha(lab_s, sp)

kit.run(ID, NF, update, samples=16, tail=TAIL)
