"""EDU-043 A Glacier Makes a Lake: Khurdopin (about 41 km long) surged in 2017 (over 5 km/yr in May), its ice blocked
the Virjerab River, a lake grew from early May to a peak of about 2 million m3 on 28 June, then drained from about
21 July to 5 August under the ice. Real terrain (2016 imagery, before the surge); ice, lake depth and timing are
stylised and compressed."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, valley
from kit import ramp, lerp

ID = "EDU-043"; SEC = 14.0; NF = int(SEC * kit.FPS)
S = valley.build(NF, samples=28, sun_el=26, sun_az=230)
R = S.R
SG = valley.surge_ice(S, tint_base=0.08)
basin = (~S.khur_mask) & (~SG["lobe"]) & (R.lon > 75.474) & (R.lon < 75.55) & (R.lat > 36.322) & (R.lat < 36.352) & (S.riv < 0.75)
LAKE_LO = float(np.percentile(R.Z[basin], 2)) - 0.004
LAKE_HI = LAKE_LO + 0.050
basin &= R.Z < LAKE_HI + 0.02
lake = valley.water_body(S, basin, "Lake", valley.water_material("LakeMat", (0.07, 0.20, 0.21)))

cam = kit.camera(lens=32, fstop=80)
tgt = valley.ll(S, 75.488, 36.334)
W = (1, 0.98, 0.94); G = (1.0, 0.86, 0.55)
L = {
    "kh": kit.label("KHURDOPIN GLACIER", valley.ll(S, 75.478, 36.305, 0.55), size=0.30, color=W, strength=1.6),
    "surge": kit.label("2017: THE ICE SURGES", valley.ll(S, 75.478, 36.305, 0.22), size=0.28, color=G, strength=1.8),
    "may": kit.label("MAY 2017: A LAKE BEGINS", valley.ll(S, 75.515, 36.352, 0.40), size=0.28, color=W, strength=1.6),
    "june": kit.label("28 JUNE: ABOUT 2 MILLION m³", valley.ll(S, 75.515, 36.352, 0.40), size=0.28, color=(0.80, 0.93, 1.0), strength=1.8),
    "july": kit.label("LATE JULY: IT DRAINS UNDER THE ICE", valley.ll(S, 75.515, 36.352, 0.40), size=0.28, color=G, strength=1.8),
    "riv": kit.label("VIRJERAB RIVER", valley.ll(S, 75.535, 36.338, 0.25), size=0.26, color=W, strength=1.5),
}
for o in L.values():
    c = o.constraints.new("COPY_ROTATION"); c.target = cam

def update(f, t):
    tt = t % SEC
    kit.set_cam(cam, kit.orbit(tt, SEC, tgt, 7.5, 12.2, 330, swing=9.0, h_amp=0.15), tgt)
    p = ramp(tt, 0.3, 3.6, kit.smooth)
    sp = 0.04 + 0.96 * ramp(tt, 0.2, 1.0) * (1 - ramp(tt, 3.4, 5.0))
    fade = ramp(tt, 0.0, 0.6) * (1 - ramp(tt, 12.6, 13.3))
    back = 1 - ramp(tt, 13.3, 13.97, kit.smooth)
    SG["set"](p, fade=fade, speed=sp, dt=1 / kit.FPS, back=back)
    fill = ramp(tt, 3.8, 7.2, kit.smooth); drain = ramp(tt, 10.6, 12.4, kit.smooth)
    lake.location.z = lerp(LAKE_LO, LAKE_HI, fill * (1 - drain)); lake.hide_render = fill * (1 - drain) < 0.01
    kit.set_alpha(L["kh"], ramp(tt, 0.2, 0.9) * (1 - ramp(tt, 12.6, 13.3)))
    kit.set_alpha(L["surge"], ramp(tt, 0.6, 1.2) * (1 - ramp(tt, 3.4, 4.0)))
    kit.set_alpha(L["may"], ramp(tt, 3.8, 4.4) * (1 - ramp(tt, 6.4, 6.9)))
    kit.set_alpha(L["june"], ramp(tt, 6.9, 7.4) * (1 - ramp(tt, 10.2, 10.6)))
    kit.set_alpha(L["july"], ramp(tt, 10.6, 11.1) * (1 - ramp(tt, 12.8, 13.4)))
    kit.set_alpha(L["riv"], ramp(tt, 0.4, 1.0) * (1 - ramp(tt, 3.6, 4.0)))

kit.run(ID, NF, update, samples=28)
