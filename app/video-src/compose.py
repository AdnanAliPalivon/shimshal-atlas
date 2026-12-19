#!/usr/bin/env python3
"""Compose a seamless, cinematic lesson loop from footage clips and high-resolution photos.

Spec (JSON) per lesson, e.g. app/video-src/specs/EDU-033.json:
{
  "id": "EDU-033",
  "shots": [
    {"type": "footage", "file": ".video-cache/src/EDU-033-1.mp4", "from": 3.0, "seconds": 5.0, "speed": 1.0,
     "crop": [cx, cy, zoom_from, zoom_to],               # optional slow push inside the clip (0-1 centre, zoom >= 1)
     "src_crop": [x0, y0, x1, y1],                       # optional: cut the source first (bars, burned-in text, portrait)
     "interp": false},                                   # optional: motion-interpolated slow motion (speed < 1)
    {"type": "photo", "file": "app/public/media/full/M-fauna-0123.webp" | "url": "...", "seconds": 4.5,
     "move": [[cx, cy, zoom], [cx, cy, zoom]]}            # start and end framing, eased
  ],
  "xfade": 1.0,           # seconds of cross-dissolve between shots, and from the last shot back into the first
  "grade": "warm" | "cool" | "neutral",
  "poster_at": 2.0,
  "crf": 22 | [27, 29, 31],  # a list renders every CRF in one pass and keeps the lowest that fits "max_mb"
  "max_mb": 4.0
}
Any shot may also carry "bright" (exposure multiplier) and "sat" (saturation multiplier) trims.
Writes app/public/video/<id>.mp4 (H.264, 1600x1000, 30 fps, faststart, no audio) and <id>.webp (poster), plus a
320x200 <id>-s.webp thumbnail. Usage: python3 app/video-src/compose.py app/video-src/specs/EDU-033.json
"""
import io, json, math, os, subprocess, sys, urllib.request
import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W, H, FPS = 1600, 1000, 30
GRAIN = 0.0  # film grain is drawn by the player (CSS) so the video compresses well
OUTDIR = os.path.join(ROOT, "app", "public", "video")


def ease(t): return 0.5 - 0.5 * math.cos(math.pi * min(max(t, 0.0), 1.0))


def load_photo(shot):
    if shot.get("file"):
        im = Image.open(os.path.join(ROOT, shot["file"]))
    else:
        req = urllib.request.Request(shot["url"], headers={"User-Agent": "ShimshalAtlasBuild/0.1 (lesson video)"})
        im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=90).read()))
    return im.convert("RGB")


def frame_from(im, cx, cy, zoom):
    """Subpixel crop of a 16:10 window centred at (cx, cy) (fractions), `zoom` >= 1 relative to the largest window."""
    iw, ih = im.size
    base_w = min(iw, ih * W / H)
    cw = base_w / zoom; ch = cw * H / W
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw); y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    sx, sy = cw / W, ch / H
    return im.transform((W, H), Image.AFFINE, (sx, 0, x0, 0, sy, y0), resample=Image.BICUBIC)


def footage_frames(shot, n):
    path = os.path.join(ROOT, shot["file"])
    speed = shot.get("speed", 1.0)
    src_seconds = n / FPS * speed
    # decode at higher resolution than output so a push-in stays crisp
    dw, dh = 2400, 1500
    pre = ""
    if shot.get("src_crop"):
        # [x0, y0, x1, y1] fractions of the source frame: lose burned-in strips, black bars, or pick a 16:10 window
        # out of a portrait clip before scaling
        x0, y0, x1, y1 = shot["src_crop"]
        pre = f"crop=floor(iw*{x1 - x0:.4f}/2)*2:floor(ih*{y1 - y0:.4f}/2)*2:iw*{x0:.4f}:ih*{y0:.4f},"
    if shot.get("interp"):
        # motion-interpolated slow motion for very short clips (done at source resolution, before upscaling)
        tf = f"minterpolate=fps={FPS / speed:.3f}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
    else:
        tf = f"fps={FPS / speed}"
    vf = f"{pre}{tf},scale={dw}:{dh}:force_original_aspect_ratio=increase:flags=lanczos,crop={dw}:{dh}"
    cmd = ["ffmpeg", "-v", "error", "-ss", str(shot.get("from", 0)), "-t", f"{src_seconds + 0.5:.3f}", "-i", path,
           "-vf", vf, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    c = shot.get("crop", [0.5, 0.5, 1.0, 1.06])
    # [cx, cy, z0, z1] (push-in about a fixed centre) or [cx0, cy0, z0, cx1, cy1, z1] (drift + push)
    a, b = ((c[0], c[1], c[2]), (c[0], c[1], c[3])) if len(c) == 4 else ((c[0], c[1], c[2]), (c[3], c[4], c[5]))
    size = dw * dh * 3; last = None
    for i in range(n):
        buf = proc.stdout.read(size)
        if len(buf) == size: last = np.frombuffer(buf, np.uint8).reshape(dh, dw, 3)
        t = ease(i / max(1, n - 1))
        yield np.asarray(frame_from(Image.fromarray(last), *(a[k] + (b[k] - a[k]) * t for k in range(3))))
    proc.stdout.close(); proc.kill()


def photo_frames(shot, n):
    im = load_photo(shot)
    # upscale small sources once so the moving crop never shows pixels
    if im.size[0] < W * 1.5:
        f = W * 1.5 / im.size[0]; im = im.resize((int(im.size[0] * f), int(im.size[1] * f)), Image.LANCZOS)
    (ax, ay, az), (bx, by, bz) = shot.get("move", [[0.5, 0.5, 1.0], [0.5, 0.48, 1.12]])
    for i in range(n):
        t = ease(i / max(1, n - 1))
        yield np.asarray(frame_from(im, ax + (bx - ax) * t, ay + (by - ay) * t, az + (bz - az) * t))


GRADES = {
    "warm": (np.array([1.03, 1.0, 0.95]), np.array([6, 3, -2])),
    "cool": (np.array([0.97, 1.0, 1.04]), np.array([-2, 1, 5])),
    "neutral": (np.array([1.0, 1.0, 1.0]), np.array([0, 0, 0])),
}


def finish(frames, grade, seed=7):
    gain, lift = GRADES.get(grade, GRADES["neutral"])
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vign = (1 - 0.22 * np.clip(r - 0.55, 0, 1) ** 1.6)[..., None].astype(np.float32)
    rng = np.random.default_rng(seed)
    grains = [rng.normal(0, 3.2, (H // 2, W // 2, 1)).astype(np.float32) for _ in range(8)]
    for i, f in enumerate(frames):
        x = f.astype(np.float32)
        x = 255 * (0.5 + (x / 255 - 0.5) * 1.05)              # gentle contrast
        x = x * gain + lift
        x = x * vign
        g = np.repeat(np.repeat(grains[i % 8], 2, 0), 2, 1)
        x = x + g * GRAIN
        yield np.clip(x, 0, 255).astype(np.uint8)


def trim(frames, bright, sat):
    for f in frames:
        x = f.astype(np.float32) * bright
        if sat != 1.0:
            m = x.mean(axis=2, keepdims=True); x = m + (x - m) * sat
        yield np.clip(x, 0, 255).astype(np.uint8)


def render(spec):
    sid = spec["id"]; xf = int(round(spec.get("xfade", 1.0) * FPS))
    shots = spec["shots"]
    # Each shot renders its own length plus an overlap that dissolves into the next; the last shot's overlap
    # dissolves into the head of the first shot, so the loop has no seam.
    def shot_gen(s):
        n = int(round(s["seconds"] * FPS)) + xf
        g = footage_frames(s, n) if s["type"] == "footage" else photo_frames(s, n)
        if s.get("bright", 1.0) != 1.0 or s.get("sat", 1.0) != 1.0:   # optional per-shot exposure / saturation trim
            g = trim(g, s.get("bright", 1.0), s.get("sat", 1.0))
        return g, n

    def sequence():
        head = []      # first xf frames of shot 1: shown only as the loop dissolve at the very end
        carry = None   # last xf frames of the previous shot
        for k, s in enumerate(shots):
            gen, n = shot_gen(s)
            tail = []
            for i, f in enumerate(gen):
                if i < xf:
                    if k == 0: head.append(f); continue
                    a = ease((i + 1) / (xf + 1))
                    yield (carry[i].astype(np.float32) * (1 - a) + f.astype(np.float32) * a).astype(np.uint8); continue
                if i >= n - xf: tail.append(f); continue
                yield f
            carry = tail
        for i in range(xf):
            a = ease((i + 1) / (xf + 1))
            yield (carry[i].astype(np.float32) * (1 - a) + head[i].astype(np.float32) * a).astype(np.uint8)

    seq = sequence()
    frames = finish(seq, spec.get("grade", "neutral"))
    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, f"{sid}.mp4")
    # "crf" may be a list: the frames are streamed to one encoder per CRF at once, and the lowest CRF whose file
    # fits "max_mb" (default 4.0) is kept (else the smallest file), so a size target never needs a second render.
    crfs = spec.get("crf", 22); crfs = sorted(crfs if isinstance(crfs, list) else [crfs])
    outs = [out if len(crfs) == 1 else os.path.join(OUTDIR, f".{sid}-crf{c}.mp4") for c in crfs]
    encs = [subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "slow", "-crf", str(c), "-profile:v", "high", "-pix_fmt", "yuv420p",
                              "-movflags", "+faststart", "-an", o], stdin=subprocess.PIPE) for c, o in zip(crfs, outs)]
    poster_i = int(spec.get("poster_at", 2.0) * FPS); poster = None; count = 0
    for i, f in enumerate(frames):
        if i == poster_i or poster is None: poster = f
        b = f.tobytes()
        for e in encs: e.stdin.write(b)
        count += 1
    for e in encs: e.stdin.close(); e.wait()
    if len(crfs) > 1:
        cap = spec.get("max_mb", 4.0) * 1e6
        fits = [o for o in outs if os.path.getsize(o) <= cap]
        keep = fits[0] if fits else min(outs, key=os.path.getsize)
        for o in outs:
            if o != keep: os.remove(o)
        os.replace(keep, out)
        print(f"{sid}: kept CRF {crfs[outs.index(keep)]}")
    p = Image.fromarray(poster)
    p.save(os.path.join(OUTDIR, f"{sid}.webp"), "WEBP", quality=80, method=6)
    p.resize((320, 200), Image.LANCZOS).save(os.path.join(OUTDIR, f"{sid}-s.webp"), "WEBP", quality=72, method=6)
    secs = count / FPS
    print(f"{sid}: {secs:.1f}s, {os.path.getsize(out) / 1e6:.2f} MB")
    return secs


if __name__ == "__main__":
    for p in sys.argv[1:]:
        render(json.load(open(p)))
