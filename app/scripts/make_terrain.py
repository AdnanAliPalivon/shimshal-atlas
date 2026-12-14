"""Renders the map's Altitude and Relief views for Shimshal as two images in Web Mercator.

Source: Mapzen Terrain Tiles (Terrarium encoding) on AWS Open Data; elevation from SRTM, GMTED2010
and ETOPO1 (see the attribution in public/map/terrain.json). Run occasionally; outputs are committed:
  python3 scripts/make_terrain.py
"""
import io, json, math, os, time, urllib.request
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "public", "map")
CACHE = os.path.join(HERE, "..", ".media-cache", "terrain")
UA = {"User-Agent": "ShimshalAtlasBuild/0.1 (terrain render)"}
Z = 12
S, N, W, E = 35.98, 36.98, 74.80, 76.10  # research box (docs/SCOPE.md) plus a small margin

def txy(lat, lon, z=Z):
    n = 2 ** z
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
def tlat(y, z=Z):
    return math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / 2 ** z))))
def tlon(x, z=Z):
    return x / 2 ** z * 360 - 180

def get(x, y):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, f"{Z}_{x}_{y}.png")
    if not os.path.exists(p):
        url = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png"
        for a in range(5):
            try:
                open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()); break
            except Exception:
                time.sleep(3 * (a + 1))
        time.sleep(0.1)
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float64)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768

x0, y0 = txy(N, W); x1, y1 = txy(S, E)
X0, X1, Y0, Y1 = int(x0), int(x1), int(y0), int(y1)
H = np.zeros(((Y1 - Y0 + 1) * 256, (X1 - X0 + 1) * 256))
for X in range(X0, X1 + 1):
    for Y in range(Y0, Y1 + 1):
        H[(Y - Y0) * 256:(Y - Y0 + 1) * 256, (X - X0) * 256:(X - X0 + 1) * 256] = get(X, Y)
bounds = [[tlat(Y1 + 1), tlon(X0)], [tlat(Y0), tlon(X1 + 1)]]  # whole tiles, so the image is exact in Mercator

gy, gx = np.gradient(H)
res = 40075016.7 * math.cos(math.radians((S + N) / 2)) / (256 * 2 ** Z)  # metres per pixel
slope = np.arctan(np.hypot(gx, gy) / res); aspect = np.arctan2(-gx, gy)
az, alt = math.radians(315), math.radians(40)
hs = np.clip(np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect), 0, 1)

stops = [(2000, (196, 168, 120)), (3000, (222, 196, 146)), (3600, (214, 206, 160)), (4200, (170, 184, 150)), (4800, (128, 152, 140)),
         (5400, (150, 170, 182)), (6000, (198, 212, 224)), (6800, (236, 242, 247)), (8000, (255, 255, 255))]
band = np.floor(H / 500) * 500 + 250
col = np.stack([np.interp(band, [s[0] for s in stops], [s[1][c] for s in stops]) for c in range(3)], -1) * (0.80 + 0.20 * hs[..., None])
fl = np.floor(H / 500)
edge = (np.abs(np.diff(fl, axis=0, prepend=fl[:1])) > 0) | (np.abs(np.diff(fl, axis=1, prepend=fl[:, :1])) > 0)
col[edge] *= 0.55
Image.fromarray(np.clip(col, 0, 255).astype("uint8")).save(os.path.join(OUT, "altitude.webp"), quality=72, method=6)

paper = np.array([244, 241, 234], float)
rel = paper * (0.55 + 0.45 * hs[..., None])
snow = H > 5200
rel[snow] = rel[snow] * 0.5 + np.array([250, 252, 253]) * 0.5
Image.fromarray(np.clip(rel, 0, 255).astype("uint8")).save(os.path.join(OUT, "relief.webp"), quality=72, method=6)

json.dump({"bounds": bounds, "zoom": Z, "bands_m": 500, "min_m": round(float(H.min())), "max_m": round(float(H.max())),
           "attribution": "Elevation: Mapzen Terrain Tiles (AWS Open Data) from SRTM (NASA), GMTED2010 (USGS) and ETOPO1 (NOAA)"},
          open(os.path.join(OUT, "terrain.json"), "w"), indent=1)
print("terrain", H.shape, bounds, round(H.min()), round(H.max()))
