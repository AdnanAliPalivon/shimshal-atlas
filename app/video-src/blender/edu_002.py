"""EDU-002 Shimshal's Ancient Sea Floor: 250-300 Ma the land was the edge of a continent next to a sea; mud, sand and
shells (brachiopods) settled layer by layer and became rock; much later India pushed into Asia, folding and
lifting the layers; rivers and glaciers then cut deep gorges through them. Concept diagram, not to scale."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, blocks, seafloor
from kit import ramp

ID = "EDU-002"; SEC = 14.0; NF = int(SEC * kit.FPS); TAIL = 30
XG = 0.9
def cut(t): return ramp(t, 10.4, 13.4, kit.smooth)
def gorge(X, Y, t):
    c = cut(t)
    if c <= 0: return None
    xc = XG + 0.15 * np.sin(Y * 1.5)
    return 3.2 - 2.75 * c + 1.15 * np.abs(X - xc) ** 1.1
S = seafloor.build(NF, t_dep=(1.0, 5.6), t_drain=(5.6, 7.0), t_up=(7.0, 10.4), gorge=gorge, n_shells=30, up_amp=1.9, seed=7)
river = kit.mat("GorgeRiver", (0.10, 0.22, 0.24), rough=0.15, spec=0.6)
ys = np.linspace(seafloor.Y0 + 0.01, seafloor.Y1 - 0.01, 80)
rv = kit.ribbon("GorgeRiverRib", np.c_[XG + 0.15 * np.sin(ys * 1.5), ys, np.zeros_like(ys)], 0.10)
rv.data.materials.append(river)
base = np.array([v.co[:] for v in rv.data.vertices])
cam = kit.camera(lens=38, fstop=8.0)
W = (0.96, 0.94, 0.90); G = (0.95, 0.80, 0.52)
L = {
    "sea": kit.label("EDGE OF A CONTINENT, NEXT TO A SEA", (0.0, 0.0, 1.25), size=0.17, cam=cam, color=(0.80, 0.92, 1.0), strength=2.0),
    "lay": kit.label("LAYER BY LAYER", (0.0, 0.0, 1.25), size=0.18, cam=cam, color=W, strength=2.0),
    "fold": kit.label("FOLDED AND LIFTED", (0.0, 0.0, 3.0), size=0.18, cam=cam, color=G, strength=2.2),
    "gorge": kit.label("A RIVER CUTS A DEEP GORGE", (XG, -1.95, 2.75), size=0.16, cam=cam, color=W, strength=2.2),
}

def update(f, t):
    tc = t % SEC; tt = min(t, SEC)
    up = ramp(tt, 7.0, 10.4)
    tg = (0.3 * up, 0.0, 0.1 + 0.6 * up)
    kit.set_cam(cam, kit.orbit(tc, SEC, tg, 10.0 - 1.2 * ramp(tt, 10.0, 13.0), 3.2 + 1.0 * up, 198, swing=8.0, h_amp=0.1), tg)
    S["update"](tt)
    c = cut(tt)
    B = S["block"]
    z = B.top_at(base[:, 0], base[:, 1]) + 0.015
    V = base.copy(); V[:, 2] = z
    rv.data.vertices.foreach_set("co", V.astype(np.float32).ravel()); rv.data.update()
    rv.hide_render = c < 0.05
    rv.scale = (1, 1, 1)
    kit.set_alpha(L["sea"], ramp(tt, 0.2, 1.0) * (1 - ramp(tt, 2.8, 3.4)))
    kit.set_alpha(L["lay"], ramp(tt, 3.4, 4.0) * (1 - ramp(tt, 6.0, 6.6)))
    kit.set_alpha(L["fold"], ramp(tt, 7.4, 8.0) * (1 - ramp(tt, 10.2, 10.8)))
    kit.set_alpha(L["gorge"], ramp(tt, 11.2, 12.0))

kit.run(ID, NF, update, samples=16, tail=TAIL)
