#!/usr/bin/env python3
"""Find high-quality, openly licensed photos for every organism in the catalogue.

Source: iNaturalist (research-grade observations, ranked by community faves, plus the taxon's curated photos).
Only photos whose own licence is CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA are kept; the licence, creator and
attribution are taken from the API record of that exact photo. Names must match the catalogue's accepted scientific
name or a recorded synonym exactly (iNaturalist's own synonym resolution is followed only to an exact name).

Writes research/photo-candidates/taxa.json (candidates in the shared schema; see BRIEF.md). Re-runs are incremental.
Usage: python3 scripts/harvest_taxa_photos.py
"""
import json, os, time, urllib.parse, urllib.request
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
GROUPS_ARG = sys.argv[1:] or ["birds", "mammals", "plants", "small"]
OUT = os.path.join(ROOT, "research", "photo-candidates", f"taxa-{'-'.join(GROUPS_ARG)}.json")
UA = {"User-Agent": "ShimshalAtlasResearch/1.0 (field guide photo selection)"}
LIC = {"cc0": ("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/"),
       "cc-by": ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
       "cc-by-sa": ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
       "cc-by-nc": ("CC BY-NC 4.0", "https://creativecommons.org/licenses/by-nc/4.0/"),
       "cc-by-nc-sa": ("CC BY-NC-SA 4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/")}
GROUPS = GROUPS_ARG
PER_ENTRY = 4


def get(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if i == 4: raise
            time.sleep(10 * (i + 1) if "429" in str(e) else 3)


def finally_sleep():
    time.sleep(1.1)  # iNaturalist asks for about one request per second


def api(path, **q):
    r = get("https://api.inaturalist.org/v1/" + path + "?" + urllib.parse.urlencode(q))
    finally_sleep()
    return r


def find_taxon(names):
    for n in names:
        if not n: continue
        res = api("taxa", q=n, per_page=10).get("results", [])
        for t in res:
            if t["name"].lower() == n.lower() and t.get("is_active", True):
                return t
        # inactive synonym pointing at an accepted taxon whose name we also accept
        for t in res:
            if t["name"].lower() == n.lower():
                return t
    return None


def big(url):
    for s in ("square", "small", "medium", "large", "thumb"):
        url = url.replace(f"/{s}.", "/original.")
    return url


def photo_rec(entry, p, obs=None, curated=False):
    code = (p.get("license_code") or "").lower()
    if code not in LIC: return None
    dims = p.get("original_dimensions") or {}
    w, h = dims.get("width") or 0, dims.get("height") or 0
    if max(w, h) < 1000: return None
    lic, lurl = LIC[code]
    creator = (p.get("attribution") or "").split(",")[0].replace("(c)", "").strip() or "iNaturalist user"
    place = (obs or {}).get("place_guess") or ""
    sensitive = entry.get("sensitive")
    sci = entry.get("scientific")
    return {
        "subject": entry["id"],
        "file_url": big(p["url"]),
        "source_url": f"https://www.inaturalist.org/photos/{p['id']}",
        "creator": creator,
        "license": lic, "license_url": lurl,
        "attribution": f"{creator}, {lic}, via iNaturalist",
        "width": w, "height": h,
        "subject_identification": (f"iNaturalist research-grade observation {obs['id']} identified as {sci} by the community"
                                   if obs else f"Curated photo on the iNaturalist taxon page for {sci}"),
        "photographed_in_shimshal": False,
        "location_taken": "Not recorded (sensitive species)" if sensitive else (place or "Not stated"),
        "kind": "photograph",
        "quality": None,
        "faves": (obs or {}).get("faves_count", 0),
        "observer": (obs or {}).get("user", {}).get("login") if obs else None,
        "curated": curated,
        "retrieved": date.today().isoformat(),
        "notes": "iNaturalist photo licence as recorded on the photo itself.",
    }


def harvest(entry):
    names = [entry.get("scientific")] + list(entry.get("synonyms") or [])
    t = find_taxon(names)
    if not t: return [], "no exact iNaturalist name match"
    tid = t["id"]
    out, seen_obs = [], set()
    # 1. best-loved research-grade observations, one photo each, different observers
    obs = api("observations", taxon_id=tid, quality_grade="research", photos="true",
              photo_license="cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa", order_by="votes", per_page=30).get("results", [])
    users = set()
    for o in obs:
        if o.get("user", {}).get("login") in users: continue
        for p in o.get("photos", [])[:1]:
            r = photo_rec(entry, p, o)
            if r:
                out.append(r); users.add(o["user"]["login"]); seen_obs.add(p["id"])
        if len(out) >= PER_ENTRY: break
    # 2. curated taxon photos
    try:
        full = api(f"taxa/{tid}")["results"][0]
        for tp in full.get("taxon_photos", []):
            p = tp["photo"]
            if p["id"] in seen_obs: continue
            r = photo_rec(entry, p, curated=True)
            if r: out.append(r)
            if len(out) >= PER_ENTRY + 3: break
    except Exception:  # noqa: BLE001
        pass
    return out, f"iNaturalist taxon {tid} {t['name']}"


def synonyms():
    syn = {}
    d = os.path.join(ROOT, "app", "public", "data", "entries")
    for f in os.listdir(d):
        x = json.load(open(os.path.join(d, f)))
        for e in (x if isinstance(x, list) else x.values()):
            syn[e["id"]] = [s if isinstance(s, str) else s.get("name") for s in ((e.get("taxonomy") or {}).get("synonyms") or [])]
    return syn


def main():
    syn = synonyms()
    done = json.load(open(OUT)) if os.path.exists(OUT) else {"candidates": [], "log": {}}
    for g in GROUPS:
        wl = json.load(open(os.path.join(ROOT, "research", "photo-candidates", f"worklist-{g}.json")))
        for e in wl:
            if e["id"] in done["log"]: continue
            if not e.get("scientific"):
                done["log"][e["id"]] = "no scientific name"; continue
            e = dict(e, synonyms=[x for x in syn.get(e["id"], []) if x])
            try:
                c, why = harvest(e)
            except Exception as ex:  # noqa: BLE001
                c, why = [], f"error {ex}"
            done["candidates"] += c
            done["log"][e["id"]] = f"{len(c)} photos; {why}"
            print(g, e["id"], e.get("scientific"), len(c), why, flush=True)
            json.dump(done, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("done", len(done["candidates"]))


if __name__ == "__main__":
    main()
