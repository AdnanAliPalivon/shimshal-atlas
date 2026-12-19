"""EDU-046 Seashells in the Mountains: Permian sea floor (c. 290-260 Ma) with brachiopod shells; buried by mud and
sand which harden into rock; much later India pushes into Asia (c. 50 Ma) and the old sea floor folds and rises;
fossil shells now sit high in Shimshal's mountains. Concept diagram, not to scale."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks, seafloor
from kit import ramp

ID = "EDU-046"; SEC = 14.0; NF = int(SEC * kit.FPS); TAIL = 30
S = seafloor.build(NF, t_dep=(1.6, 6.4), t_drain=(6.4, 7.8), t_up=(7.8, 11.6), up_amp=2.3)
cam = kit.camera(lens=38, fstop=8.0)
W = (0.96, 0.94, 0.90); G = (0.95, 0.80, 0.52)
L = {
    "sea": kit.label("SEA FLOOR, ABOUT 290-260 MILLION YEARS AGO", (0.0, 0.0, 1.25), size=0.17, cam=cam, color=(0.80, 0.92, 1.0), strength=2.0),
    "mud": kit.label("SHELLS BURIED IN MUD AND SAND", (0.0, 0.0, 1.25), size=0.17, cam=cam, color=W, strength=2.0),
    "push": kit.label("MUCH LATER: INDIA PUSHES INTO ASIA", (0.0, 0.0, 3.35), size=0.17, cam=cam, color=G, strength=2.2),
    "fos": kit.label("FOSSIL SHELLS, HIGH IN THE MOUNTAINS", (0.2, -1.95, 2.75), size=0.15, cam=cam, color=W, strength=2.2),
}
gold = kit.emit_mat("Gold", (0.80, 0.36, 0.05), 0.9)
aL = kit.arrow_mesh("PushL", length=1.0, width=0.12, head=0.3, head_w=0.34, thick=0.03); aL.data.materials.append(gold)
aR = kit.arrow_mesh("PushR", length=1.0, width=0.12, head=0.3, head_w=0.34, thick=0.03); aR.data.materials.append(gold)
aL.rotation_euler = (math.pi / 2, 0, 0); aR.rotation_euler = (math.pi / 2, 0, math.pi)
TGT = (0.0, 0.0, 0.2)

def update(f, t):
    tc = t % SEC; tt = min(t, SEC)
    up = kit.ramp(tt, 7.6, 11.0)
    tg = (0.0, 0.0, 0.1 + 0.6 * up)
    kit.set_cam(cam, kit.orbit(tc, SEC, tg, 10.4, 3.4 + 0.9 * up, 200, swing=8.0, h_amp=0.1), tg)
    S["update"](tt)
    kit.set_alpha(L["sea"], ramp(tt, 0.2, 1.0) * (1 - ramp(tt, 3.0, 3.6)))
    kit.set_alpha(L["mud"], ramp(tt, 3.6, 4.3) * (1 - ramp(tt, 6.8, 7.4)))
    a = ramp(tt, 7.6, 8.2) * (1 - ramp(tt, 11.2, 11.8))
    kit.set_alpha(L["push"], a)
    for ob, x in ((aL, -4.9), (aR, 4.9)):
        ob.location = (x, -1.92, 0.2); ob.scale = (a, a, a); ob.hide_render = a < 0.01
    aR.location = (4.9, -1.92, 0.2)
    kit.set_alpha(L["fos"], ramp(tt, 11.2, 12.0))

kit.run(ID, NF, update, samples=16, tail=TAIL)
