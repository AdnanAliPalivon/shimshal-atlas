"""Fetch Sentinel-2 cloudless 2016 (EOX, CC BY 4.0) tiles politely into app/.media-cache/s2/.
Credit: "Sentinel-2 cloudless 2016 by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016)".
Run: python3 fetch_s2.py   (sequential, small sleep, skips cached tiles)"""
import math, os, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "..", "..", ".media-cache", "s2")
URL = "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg"
UA = {"User-Agent": "ShimshalAtlasBuild/0.1"}
def txy(lat, lon, z):
    n = 2 ** z
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
JOBS = [  # (zoom, S, N, W, E)
    (12, 35.98, 36.98, 74.80, 76.10),   # whole research box
    (13, 36.04, 36.62, 74.85, 75.85),   # Shimshal valley, Khurdopin, Shimshal Pamir
    (3, -85.0, 85.0, -180.0, 179.99),  # whole Earth (globe for EDU-049)
    (14, 36.33, 36.49, 75.59, 75.755),  # Shimshal Pamir lakes close-up (EDU-042)
]
os.makedirs(CACHE, exist_ok=True)
n = 0
for z, S, N, W, E in JOBS:
    x0, y0 = txy(N, W, z); x1, y1 = txy(S, E, z)
    for x in range(int(x0), int(x1) + 1):
        for y in range(int(y0), int(y1) + 1):
            p = os.path.join(CACHE, f"{z}_{x}_{y}.jpg")
            if os.path.exists(p) and os.path.getsize(p) > 0: continue
            for a in range(4):
                try:
                    data = urllib.request.urlopen(urllib.request.Request(URL.format(z=z, x=x, y=y), headers=UA), timeout=40).read()
                    open(p, "wb").write(data); n += 1; break
                except Exception as e:
                    print("retry", z, x, y, e); time.sleep(3 * (a + 1))
            time.sleep(0.15)
print("fetched", n)
