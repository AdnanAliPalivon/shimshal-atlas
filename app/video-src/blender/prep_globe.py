"""Equirectangular Earth texture for EDU-049 from the EOX Sentinel-2 cloudless 2016 z3 tiles (CC BY 4.0).
Writes app/.media-cache/regions/globe.jpg (2048x1024). Polar caps beyond the Mercator limit are filled with ice."""
import math, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.abspath(os.path.join(HERE, "..", "..", ".media-cache"))
z = 3; n = 2 ** z
M = np.zeros((256 * n, 256 * n, 3), np.uint8)
for x in range(n):
    for y in range(n):
        M[y * 256:(y + 1) * 256, x * 256:(x + 1) * 256] = np.asarray(Image.open(os.path.join(CACHE, "s2", f"{z}_{x}_{y}.jpg")).convert("RGB"))
Wd, Hd = 2048, 1024
lat = 90 - (np.arange(Hd) + 0.5) / Hd * 180
my = (1 - np.arcsinh(np.tan(np.radians(np.clip(lat, -85, 85)))) / math.pi) / 2
rows = np.clip((my * 256 * n).astype(int), 0, 256 * n - 1)
cols = np.clip(((np.arange(Wd) + 0.5) / Wd * 256 * n).astype(int), 0, 256 * n - 1)
E = M[rows][:, cols].astype(np.float32)
ice = np.array([235, 240, 245], np.float32)
w = np.clip((np.abs(lat) - 80) / 5, 0, 1)[:, None, None]
w = np.where(lat[:, None, None] < 0, w, w * 0.85)
E = E * (1 - w) + ice * w
Image.fromarray(E.astype(np.uint8)).save(os.path.join(CACHE, "regions", "globe.jpg"), quality=92)
print("ok")
