#!/usr/bin/env python3
"""Add the best researched photos to the catalogue so every entry has at least two good, high-resolution pictures.

Reads candidates from research/photo-candidates/{taxa,places,people,rocks}.json (shared schema, see BRIEF.md),
downloads the strongest ones, checks size and exposure, writes the app's WebP copies (1600 px and 420 px) and adds
media records (data/media/<domain>-media.json) with creator, licence, source and attribution. Each entry's media list
is then ordered best first: good photographs, then herbarium sheets, maps-as-photos and small pictures.

Pictures that a researcher marked as replaced, or that are clearly poor (tiny, or herbarium sheets when two good
photos exist), are dropped from the entry and their record is moved to research/photo-candidates/retired.json.

Usage: python3 scripts/merge_photo_candidates.py [--dry-run] [--only SA-XXX-0001,...]
"""
import io, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import date
from PIL import Image, ImageStat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
CAND = os.path.join(ROOT, "research", "photo-candidates")
OUT = os.path.join(ROOT, "app", "public", "media")
MAN = os.path.join(OUT, "manifest.json")
UA = {"User-Agent": "ShimshalAtlasBuild/0.1 (offline field guide; image resize script)"}
SIZES = {"full": (1600, 74), "thumb": (420, 62)}
TARGET_GOOD = 3        # aim for three strong pictures; the hard minimum is two
MIN_LONG = 1200        # source long side, pixels
DRY = "--dry-run" in sys.argv
ONLY = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
ALLOWED = re.compile(r"^(cc0|public domain|pd|cc by(-sa)?( \d(\.\d)?)?|cc by-nc(-sa)?( \d(\.\d)?)?|pexels license|unsplash license|pixabay content license|attribution)", re.I)


def load(p): return json.load(open(p))
def save(p, d):
    if not DRY: json.dump(d, open(p, "w"), indent=2, ensure_ascii=False); open(p, "a").write("\n")


# ---- catalogue
files = {}   # path -> json
where = {}   # entry id -> (path, entry dict, domain)
for dom in ("fauna", "flora", "minerals", "geography", "culture"):
    for fn in sorted(os.listdir(os.path.join(DATA, dom))):
        if not fn.endswith(".json"): continue
        p = os.path.join(DATA, dom, fn); d = load(p); files[p] = d
        for e in d.get("entries", []):
            where[e["id"]] = (p, e, dom)
media_files = {dom: os.path.join(DATA, "media", f"{dom}-media.json") for dom in ("fauna", "flora", "minerals", "geography", "culture")}
mdocs = {dom: load(p) for dom, p in media_files.items()}
recs = {m["id"]: (dom, m) for dom, d in mdocs.items() for m in d["media"]}
manifest = load(MAN) if os.path.exists(MAN) else {}
retired_p = os.path.join(CAND, "retired.json")
retired = load(retired_p) if os.path.exists(retired_p) else []


def is_herbarium(m):
    t = " ".join(str(m.get(k) or "") for k in ("subject_identification", "notes", "kind")).lower()
    return "herbarium" in t or ("specimen" in t and "gbif" in (m.get("file_url") or "")) or "preserved specimen" in t


def good(mid):
    m = recs[mid][1]
    if m.get("kind") in ("map",) or m.get("role") == "map": return False
    if is_herbarium(m): return False
    s = manifest.get(mid)
    if not s: return False
    return min(s["w"], s["h"]) >= 640 and max(s["w"], s["h"]) >= 1000


def key_of(url):
    """A stable identity for a picture across sources, to avoid adding the same photo twice."""
    u = urllib.parse.unquote(url or "").split("?")[0]
    m = re.search(r"inaturalist[^/]*/photos/(\d+)", u) or re.search(r"/photos/(\d+)/", u)
    if m and "inaturalist" in u: return "inat:" + m.group(1)
    m = re.search(r"File:(.+)$", u)
    if m: return "commons:" + m.group(1).replace(" ", "_").lower()
    if "/commons/" in u:
        parts = u.split("/commons/")[1].split("/")
        name = parts[-2] if "thumb" in u else parts[-1]
        return "commons:" + name.replace(" ", "_").lower()
    m = re.search(r"flickr\.com/photos/[^/]+/(\d+)", u) or re.search(r"staticflickr\.com/\d+/(\d+)_", u)
    if m: return "flickr:" + m.group(1)
    return u.lower()


def fetch_url(c):
    u = c["file_url"].split("?")[0]  # drop tracking queries (utm_...), which break thumbnail URLs
    if "upload.wikimedia.org/wikipedia/commons/" in u and "/thumb/" not in u:
        parts = u.split("/commons/")[1].split("/")
        if len(parts) == 3 and not parts[2].lower().endswith((".svg",)):
            ext = ".png" if parts[2].lower().endswith((".tif", ".tiff")) else ""
            t = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{parts[0]}/{parts[1]}/{parts[2]}"
            # standard thumbnail sizes are served (and cached) far more freely than originals
            return [f"{t}/1920px-{parts[2]}{ext}", f"{t}/1280px-{parts[2]}{ext}", u]
    return [u]


def get(url):
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and a < 2:  # short waits, then let the caller try the next size
                time.sleep(min(int(e.headers.get("Retry-After") or 0) or 15 * (a + 1), 60)); continue
            raise
        except Exception:  # noqa: BLE001
            if a == 5: raise
            time.sleep(4 * (a + 1))


def download(c):
    last = None
    for u in fetch_url(c):
        try:
            b = get(u)
            time.sleep(1.5 if "wikimedia" in u else 0.3)
            im = Image.open(io.BytesIO(b)); im.load()
            return im
        except Exception as e:  # noqa: BLE001
            last = e
    raise last


def dhash(im, n=8):
    g = im.convert("L").resize((n + 1, n), Image.LANCZOS)
    px = list(g.getdata())
    return sum(1 << i for i in range(n * n) if px[(i // n) * (n + 1) + i % n] > px[(i // n) * (n + 1) + i % n + 1])


def hash_of(mid):
    p = os.path.join(OUT, "thumb", mid + ".webp")
    try: return dhash(Image.open(p))
    except Exception: return None  # noqa: BLE001


def near(a, b): return a is not None and b is not None and bin(a ^ b).count("1") <= 14


REJ_P = os.path.join(CAND, "rejects.json")
REJECT = set(load(REJ_P)) if os.path.exists(REJ_P) else set()   # candidate keys or media ids judged unsuitable on review
HERO_P = os.path.join(CAND, "hero.json")
HERO = load(HERO_P) if os.path.exists(HERO_P) else {}            # entry id -> media ids to show first (visual review)


def acceptable(im, c):
    w, h = im.size
    big = max(w, h, int(c.get("width") or 0), int(c.get("height") or 0))
    if max(w, h) < MIN_LONG and big < MIN_LONG: return f"too small {w}x{h}"
    g = im.convert("L"); g.thumbnail((256, 256))
    st = ImageStat.Stat(g)
    if st.mean[0] < 25 or st.mean[0] > 240: return "badly exposed"
    if st.stddev[0] < 12: return "flat / blank"
    return None


def write_webp(im, mid):
    if im.mode not in ("RGB", "L"): im = im.convert("RGB")
    for s, (w, q) in SIZES.items():
        r = im.copy(); r.thumbnail((w, w * 4), Image.LANCZOS)
        if not DRY: r.save(os.path.join(OUT, s, mid + ".webp"), "WEBP", quality=q, method=6)
    manifest[mid] = {"w": im.size[0], "h": im.size[1]}


def next_id(dom):
    n = max(int(m["id"].rsplit("-", 1)[1]) for m in mdocs[dom]["media"]) if mdocs[dom]["media"] else 0
    return f"M-{dom}-{n + 1:04d}"


def score(c):
    q = c.get("quality")
    try: q = float(q)
    except (TypeError, ValueError): q = 3.5
    s = q * 10
    # iNaturalist's curated taxon photos are chosen to show the species plainly; much-faved observations are often
    # "interesting" shots (prey, odd settings), so faves only break ties
    s += 12 if c.get("curated") else 0
    s += min(int(c.get("faves") or 0), 20) * 0.1
    s += 3 if c.get("photographed_in_shimshal") else 0
    s += min(max(int(c.get("width") or 0), int(c.get("height") or 0)), 4000) / 1000
    if c.get("kind") == "satellite_image": s -= 6
    return s


def lic_ok(c):
    l = (c.get("license") or "").strip()
    return bool(ALLOWED.match(l)) and " nd" not in l.lower() and "-nd" not in l.lower()


cands = {}
import glob as _glob
for fn in sorted(os.path.basename(x) for x in _glob.glob(os.path.join(CAND, "taxa-*.json"))) + ["places.json", "people.json", "rocks.json"]:
    p = os.path.join(CAND, fn)
    if not os.path.exists(p): continue
    d = load(p)
    for c in (d["candidates"] if isinstance(d, dict) else d):
        if c.get("subject") in where and c.get("file_url") and lic_ok(c) and not c.get("ai_generated"):
            cands.setdefault(c["subject"], []).append(c)

report = {"added": 0, "retired": 0, "entries_touched": 0, "failed": [], "below_two": []}
today = date.today().isoformat()
def process(eid, path, e, dom):
    own = [mid for mid in (e.get("media") or []) if mid in recs]
    linked = [mid for mid, (d2, m) in recs.items() if m.get("subject") == eid and mid not in own]
    cur = [mid for mid in own + linked if recs[mid][1].get("role") != "map" and recs[mid][1].get("kind") != "map"]
    have = {key_of(recs[m][1].get("source_url")) for m in cur} | {key_of(recs[m][1].get("file_url")) for m in cur}
    replace = set()
    for c in cands.get(eid, []):
        replace |= set(c.get("replaces") or [])
    replace |= {m for m in cur if m in REJECT}
    hashes = []
    for m in list(cur):   # the same photo recorded twice counts once
        h = hash_of(m)
        if any(near(h, x) for x in hashes) and recs[m][1].get("role") != "local_evidence": replace.add(m)
        else: hashes.append(h)
    n_good = sum(1 for m in cur if good(m) and m not in replace)
    need = max(0, TARGET_GOOD - n_good)
    added = []
    for c in sorted(cands.get(eid, []), key=score, reverse=True):
        if len(added) >= need: break
        k = key_of(c.get("source_url")) if c.get("source_url") else key_of(c["file_url"])
        if k in have or key_of(c["file_url"]) in have or k in REJECT or key_of(c["file_url"]) in REJECT: continue
        try:
            im = download(c)
        except Exception as ex:  # noqa: BLE001
            report["failed"].append([eid, c["file_url"], str(ex)[:120]]); continue
        why = acceptable(im, c)
        h = dhash(im)
        if not why and any(near(h, hs) for hs in hashes): why = "duplicate of a picture already there"
        if why:
            report["failed"].append([eid, c["file_url"], why]); continue
        mid = next_id(dom)
        sens = bool(e.get("sensitive_location"))
        in_sh = bool(c.get("photographed_in_shimshal"))
        rec = {
            "id": mid, "subject": eid, "kind": c.get("kind") or "photograph",
            "creator": c.get("creator") or "Unknown", "source_url": c.get("source_url") or c["file_url"], "file_url": c["file_url"],
            "license": c["license"], "license_url": c.get("license_url"),
            "attribution": c.get("attribution") or f"{c.get('creator')}, {c['license']}",
            "subject_identification": c.get("subject_identification") or "",
            "photographed_in_shimshal": in_sh,
            "location_taken": "Not recorded (sensitive species)" if sens else (c.get("location_taken") or "Not stated"),
            "role": "local_evidence" if (in_sh and dom in ("geography", "culture")) else ("satellite" if c.get("kind") == "satellite_image" else "identification_reference"),
            "ai_generated": False, "retrieved": c.get("retrieved") or today,
            "notes": ((c.get("notes") or "") + " Added in the 2026-12 photo upgrade (high-resolution pass).").strip(),
        }
        write_webp(im, mid)
        mdocs[dom]["media"].append(rec); recs[mid] = (dom, rec)
        added.append(mid); have.add(k); hashes.append(h); report["added"] += 1
        print(eid, "+", mid, c["license"], c.get("creator"), im.size, flush=True)
    # order best first; drop replaced or clearly poor pictures once two good ones exist
    allm = cur + added
    goodm = [m for m in allm if good(m) and m not in replace]
    def rank(m):
        r = recs[m][1]
        # good photographs first; within them keep the curated order (existing pictures, then new ones best first)
        txt = " ".join(str(r.get(k) or "") for k in ("source_url", "title", "caption", "notes")).lower()
        archival = bool(re.search(r"albumblad|bestanddeelnr|album page|photo album", txt))
        return (0 if good(m) and m not in replace else 1,
                1 if archival else 0,  # old album pages are history, not the picture to lead with
                0 if r.get("kind") == "photograph" else 1,
                allm.index(m))
    ordered = sorted(allm, key=rank)
    lead = [m for m in HERO.get(eid, []) if m in ordered and m not in replace]
    ordered = lead + [m for m in ordered if m not in lead]
    drop = []
    if len(goodm) >= 2:
        for m in ordered:
            r = recs[m][1]
            s = manifest.get(m, {"w": 0, "h": 0})
            if m in replace or (max(s["w"], s["h"]) < 640):
                if r.get("role") == "local_evidence" and m not in replace: continue  # keep proof of occurrence
                drop.append(m)
    for m in drop:
        d2, r = recs[m]
        mdocs[d2]["media"] = [x for x in mdocs[d2]["media"] if x["id"] != m]
        retired.append(dict(r, retired=today, retired_because="replaced by a better picture" if m in replace else "too small"))
        if not DRY:
            for sz in SIZES:
                f = os.path.join(OUT, sz, m + ".webp")
                if os.path.exists(f): os.remove(f)
        report["retired"] += 1
    final = [m for m in ordered if m not in drop]
    # keep any map-sheet links the entry already had
    maps = [m for m in own if m in recs and (recs[m][1].get("role") == "map" or recs[m][1].get("kind") == "map")]
    newlist = final + maps
    if newlist != (e.get("media") or []):
        e["media"] = newlist; report["entries_touched"] += 1
    if sum(1 for m in final if good(m)) < 2:
        report["below_two"].append(eid)



try:
    for eid, (path, e, dom) in where.items():
        if ONLY and eid not in ONLY: continue
        process(eid, path, e, dom)
finally:
    # always write what was done, so a crash never leaves pictures on disk without their records
    for p, d in files.items(): save(p, d)
    for dom, p in media_files.items(): save(p, mdocs[dom])
    if not DRY:
        json.dump(manifest, open(MAN, "w"), indent=0, sort_keys=True)
        save(retired_p, retired)
        json.dump(report, open(os.path.join(CAND, "merge-report.json"), "w"), indent=1)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in report.items()}))
