#!/usr/bin/env python3
"""Collect the lesson videos' captions, timing and credits into data/education/lesson-videos.json.

Each finished video has app/public/video/<ID>.mp4 (+ .webp poster) and research/lesson-video/meta/<ID>.json written
by its producer (Blender render, footage edit or photo motion). This checks every record against the video file
(duration, caption times inside the loop, credits present) and writes the catalogue file the app build reads.
It also makes the 320x200 list thumbnail <ID>-s.webp when a producer did not.
Usage: python3 scripts/build_lesson_videos.py
"""
import glob, json, os, subprocess, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VID = os.path.join(ROOT, "app", "public", "video")
META = os.path.join(ROOT, "research", "lesson-video", "meta")
OUT = os.path.join(ROOT, "data", "education", "lesson-videos.json")


def duration(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


videos, problems = {}, []
for mp in sorted(glob.glob(os.path.join(META, "EDU-*.json"))):
    m = json.load(open(mp)); vid = m["id"]
    f = os.path.join(VID, f"{vid}.mp4")
    if not os.path.exists(f):
        problems.append(f"{vid}: no video file"); continue
    d = duration(f)
    steps = sorted(m.get("steps") or [], key=lambda s: s["t"])
    if not 2 <= len(steps) <= 5: problems.append(f"{vid}: {len(steps)} caption steps")
    if steps and (steps[0]["t"] > 0.5 or steps[-1]["t"] >= d): problems.append(f"{vid}: caption times outside the loop ({d:.1f}s)")
    if not m.get("credits"): problems.append(f"{vid}: no credits")
    poster = os.path.join(VID, f"{vid}.webp"); small = os.path.join(VID, f"{vid}-s.webp")
    if os.path.exists(poster) and not os.path.exists(small):
        im = Image.open(poster).convert("RGB"); im.thumbnail((320, 200), Image.LANCZOS); im.save(small, "WEBP", quality=72, method=6)
    videos[vid] = {"seconds": round(d, 2), "steps": steps, "credits": m.get("credits") or [], "made_with": m.get("made_with")}

json.dump({"schema_version": 1, "note": "Looping lesson videos: captions are timed to the video; every outside asset is credited. Built by scripts/build_lesson_videos.py from research/lesson-video/meta.",
           "videos": videos}, open(OUT, "w"), indent=2, ensure_ascii=False)
open(OUT, "a").write("\n")
print(f"{len(videos)} lesson videos written to data/education/lesson-videos.json")
for p in problems: print("  !", p)
sys.exit(1 if any("caption times" in p or "no credits" in p for p in problems) else 0)
