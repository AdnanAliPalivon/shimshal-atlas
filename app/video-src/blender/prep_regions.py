"""Builds terrain regions for the Blender lesson videos (system python3: numpy + PIL).
For each region writes to app/.media-cache/regions/<name>/:
  height.npy  (float32 metres, row 0 = north), image.jpg (Sentinel-2 cloudless 2016 mosaic, same extent),
  meta.json   (Web-Mercator bounds, ground size in km, centre latitude), plus nothing else.
Elevation: Mapzen Terrain Tiles (Terrarium, z12) in app/.media-cache/terrain (see app/scripts/make_terrain.py).
Imagery: EOX s2cloudless_3857 tiles in app/.media-cache/s2 (fetch_s2.py)."""
import json, math, os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.abspath(os.path.join(HERE, "..", "..", ".media-cache"))
OUT = os.path.join(CACHE, "regions")
EARTH = 40075.016686  # km

REGIONS = {
    # name: (W, E, S, N, imagery zoom, dem scale)
    "valley": (75.20, 75.70, 36.08, 36.47, 13, 1.0),   # Khurdopin, Virjerab, Yazghil, Shimshal village
    "pamir":  (75.57, 75.80, 36.36, 36.54, 13, 1.5),   # Shimshal Pass and the Shimshal Pamir lakes
    "shuvorth": (75.59, 75.755, 36.33, 36.49, 14, 2.0),  # Shimshal Pamir lakes close-up (EDU-042)
    "gorge":  (74.86, 75.40, 36.38, 36.60, 13, 1.0),   # lower Shimshal River gorge to the Hunza
    "wide":   (74.80, 76.10, 35.98, 36.98, 12, 0.34),  # whole research box
}

def merc(lat, lon):
    return (lon + 180) / 360, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2

def mosaic(kind, z, mx0, my0, mx1, my1):
    n = 2 ** z
    X0, X1, Y0, Y1 = int(mx0 * n), int(mx1 * n), int(my0 * n), int(my1 * n)
    if kind == "dem":
        A = np.zeros(((Y1 - Y0 + 1) * 256, (X1 - X0 + 1) * 256), np.float32)
    else:
        A = np.zeros(((Y1 - Y0 + 1) * 256, (X1 - X0 + 1) * 256, 3), np.uint8)
    for X in range(X0, X1 + 1):
        for Y in range(Y0, Y1 + 1):
            if kind == "dem":
                p = os.path.join(CACHE, "terrain", f"{z}_{X}_{Y}.png")
                a = np.asarray(Image.open(p).convert("RGB")).astype(np.float64)
                t = (a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768).astype(np.float32)
            else:
                p = os.path.join(CACHE, "s2", f"{z}_{X}_{Y}.jpg")
                t = np.asarray(Image.open(p).convert("RGB"))
            A[(Y - Y0) * 256:(Y - Y0 + 1) * 256, (X - X0) * 256:(X - X0 + 1) * 256] = t
    box = ((mx0 * n - X0) * 256, (my0 * n - Y0) * 256, (mx1 * n - X0) * 256, (my1 * n - Y0) * 256)
    return A, box

for name, (W, E, S, N, iz, dscale) in REGIONS.items():
    if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
    mx0, my0 = merc(N, W); mx1, my1 = merc(S, E)
    latc = (S + N) / 2
    wkm = (mx1 - mx0) * EARTH * math.cos(math.radians(latc))
    hkm = (my1 - my0) * EARTH * math.cos(math.radians(latc))
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    A, box = mosaic("dem", 12, mx0, my0, mx1, my1)
    gw = int(round((box[2] - box[0]) * dscale)); gh = int(round((box[3] - box[1]) * dscale))
    H = np.asarray(Image.fromarray(A, "F").resize((gw, gh), Image.BICUBIC, box=box), np.float32)
    np.save(os.path.join(d, "height.npy"), H)
    I, ibox = mosaic("img", iz, mx0, my0, mx1, my1)
    iw = int(round(ibox[2] - ibox[0])); ih = int(round(ibox[3] - ibox[1]))
    Image.fromarray(I).resize((iw, ih), Image.LANCZOS, box=ibox).save(os.path.join(d, "image.jpg"), quality=93)
    meta = dict(name=name, W=W, E=E, S=S, N=N, mx0=mx0, my0=my0, mx1=mx1, my1=my1, latc=latc,
                width_km=wkm, height_km=hkm, grid=[gw, gh], image=[iw, ih],
                zmin=float(H.min()), zmax=float(H.max()))
    json.dump(meta, open(os.path.join(d, "meta.json"), "w"), indent=1)
    print(name, meta)
