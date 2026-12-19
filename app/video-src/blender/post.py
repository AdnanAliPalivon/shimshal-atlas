"""Turns rendered frames into the lesson-video contract files (system python3 + ffmpeg).

  python3 post.py EDU-007 [--keep]

Reads lessons_meta.py for seconds / tail / poster frame / captions / credits. Steps:
  1. seamless loop: the first `tail` frames are cross-dissolved with the extra frames rendered after the loop end
     (the camera path is cyclic, so only the story state dissolves back to its start);
  2. H.264 High, yuv420p, 1600x1000, 30 fps, no audio, +faststart, CRF chosen to stay <= 4 MB;
  3. poster WebP (quality 80); 4. research/lesson-video/meta/<ID>.json; 5. deletes the frames.
"""
import json, os, shutil, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FRAMES = os.environ.get("FRAMES", "/private/tmp/claude-501/s/848448292102/scratchpad/frames")
sys.path.insert(0, HERE)
from lessons_meta import META, CREDITS  # noqa: E402

def thumb(lid):
    v = os.path.join(REPO, "app", "public", "video")
    Image.open(os.path.join(v, lid + ".webp")).convert("RGB").resize((320, 200), Image.LANCZOS).save(
        os.path.join(v, lid + "-s.webp"), "WEBP", quality=80, method=6)


def main(lid, keep=False):
    M = META[lid]; fps = 30
    n = int(round(M["seconds"] * fps)); tail = M.get("tail", 0)
    src = os.path.join(FRAMES, lid); loop = os.path.join(FRAMES, lid + "_loop")
    shutil.rmtree(loop, ignore_errors=True); os.makedirs(loop)
    for i in range(1, n + 1):
        p = os.path.join(src, f"{i:04d}.jpg")
        if not os.path.exists(p): sys.exit(f"missing frame {p}")
        q = os.path.join(loop, f"{i:04d}.jpg")
        if i <= tail:
            a = np.asarray(Image.open(os.path.join(src, f"{n + i:04d}.jpg")), np.float32)
            b = np.asarray(Image.open(p), np.float32)
            x = i / (tail + 1); w = x * x * (3 - 2 * x)
            Image.fromarray(np.clip(a * (1 - w) + b * w + 0.5, 0, 255).astype(np.uint8)).save(q, quality=96)
        else:
            os.link(p, q)
    out = os.path.join(REPO, "app", "public", "video", lid + ".mp4"); os.makedirs(os.path.dirname(out), exist_ok=True)
    for crf in (M.get("crf", 21), 23, 25, 27, 29):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(loop, "%04d.jpg"),
                        "-vf", "scale=in_range=pc:out_range=tv,format=yuv420p", "-color_range", "tv",
                        "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p",
                        "-tune", "film", "-x264-params", "keyint=60:min-keyint=30", "-r", str(fps), "-an", "-movflags", "+faststart", out], check=True)
        size = os.path.getsize(out)
        print(f"{lid}: crf {crf} -> {size / 1e6:.2f} MB")
        if size <= 4_000_000: break
    pf = M.get("poster", n // 2)
    Image.open(os.path.join(loop, f"{pf:04d}.jpg")).convert("RGB").save(
        os.path.join(REPO, "app", "public", "video", lid + ".webp"), "WEBP", quality=80, method=6)
    thumb(lid)
    meta = {"id": lid, "seconds": round(n / fps, 2), "steps": M["steps"],
            "credits": [CREDITS[c] for c in M["credits"]],
            "made_with": M["made_with"], "notes": M["notes"]}
    md = os.path.join(REPO, "research", "lesson-video", "meta"); os.makedirs(md, exist_ok=True)
    json.dump(meta, open(os.path.join(md, lid + ".json"), "w"), indent=1, ensure_ascii=False)
    if not keep:
        shutil.rmtree(loop, ignore_errors=True); shutil.rmtree(src, ignore_errors=True)
    else:
        shutil.rmtree(loop, ignore_errors=True)
    print("ok", out)

if __name__ == "__main__":
    main(sys.argv[1], "--keep" in sys.argv)
