#!/usr/bin/env python3
"""Collect identification-reference images for catalogue entries.

Strategy (conservative, reproducible):
  * Taxa (flora, fauna): Wikidata items whose taxon name (P225) exactly equals the
    entry's accepted scientific name or a recorded synonym; take the item's
    curated image (P18).
  * Minerals/rocks: Wikidata item linked by English label match restricted to
    mineral/rock classes is too ambiguous to automate safely, so only an explicit
    curated QID map (MINERAL_QIDS) is used.
  * Geography: not automated (name collisions are common) - left for manual work.
Licence, creator and attribution come from Commons `extmetadata`. Every image is
an *identification reference*, never local evidence, unless a human verifies it.

Writes data/media/<domain>-media.json and adds media IDs to entries.
Usage: python3 scripts/collect_media.py
"""
import json
import re
import time
import urllib.parse
import urllib.request
from datetime import date
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = {"User-Agent": "shimshal-atlas-research/1.0 (catalogue research; no contact)"}
TODAY = date.today().isoformat()

MINERAL_QIDS = {
    # Verified 2026-12-14 by exact English label + class (mineral species / rock type) via WDQS.
    # Rock names first so that e.g. "dolostone" is matched before "dolomite".
    "dolostone": "Q1134814", "slate": "Q207079", "limestone": "Q23757", "sandstone": "Q13085",
    "granite": "Q41177", "phyllite": "Q731880", "marble": "Q40861",
    "pyrite": "Q50769", "quartz": "Q43010", "calcite": "Q171917", "dolomite": "Q167741",
    "muscovite": "Q106532", "epidote": "Q272844", "andalusite": "Q192637", "zircon": "Q178928",
    "chloritoid": "Q531280", "gold": "Q897",
}


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if i == tries - 1:
                raise
            time.sleep(5 * (i + 1))
    return None


def sparql(q):
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    return get(url)["results"]["bindings"]


def strip_html(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return re.sub(r"\s+", " ", unescape(s)).strip()


def commons_info(filenames):
    out = {}
    names = list(filenames)
    for i in range(0, len(names), 40):
        chunk = names[i:i + 40]
        url = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo"
               "&iiprop=url|extmetadata&iiurlwidth=1200&titles=" +
               urllib.parse.quote("|".join("File:" + n for n in chunk)))
        d = get(url)
        norm = {n["to"]: n["from"] for n in d["query"].get("normalized", [])}
        for p in d["query"]["pages"].values():
            if "imageinfo" not in p:
                continue
            ii = p["imageinfo"][0]
            md = ii.get("extmetadata", {})
            title = p["title"]
            key = norm.get(title, title)[5:]
            out[key] = {
                "page": ii.get("descriptionurl"),
                "file_url": ii.get("thumburl") or ii.get("url"),
                "license": strip_html(md.get("LicenseShortName", {}).get("value")),
                "license_url": md.get("LicenseUrl", {}).get("value"),
                "artist": strip_html(md.get("Artist", {}).get("value")),
                "credit": strip_html(md.get("Credit", {}).get("value")),
                "attribution_required": md.get("AttributionRequired", {}).get("value"),
                "description": strip_html(md.get("ImageDescription", {}).get("value"))[:300],
                "gps": (md.get("GPSLatitude", {}).get("value"), md.get("GPSLongitude", {}).get("value")),
            }
        time.sleep(1)
    return out


OPEN_LICENSES = re.compile(r"^(CC0|CC BY|CC-BY|Public domain|PD|GFDL|Attribution|FAL)", re.I)


def main():
    files = {}
    entries = []
    for sub in ("flora", "fauna", "minerals"):
        for p in sorted((DATA / sub).glob("*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            files[p] = d
            for e in d["entries"]:
                entries.append((p, e))

    # ---- taxa
    taxa = {}
    syn = {}
    for p in (DATA / "taxonomy").glob("*synonyms.json"):
        for s in json.loads(p.read_text(encoding="utf-8")).get("synonyms", []):
            if s.get("entry"):
                syn.setdefault(s["entry"], []).append(s.get("name_in_source") or "")
    for p, e in entries:
        if e["domain"] == "mineral":
            continue
        sci = (e.get("names") or {}).get("scientific")
        if not sci or len(sci.split()) < 2:
            continue
        cands = [" ".join(sci.split()[:3 if (e["names"].get("rank") == "subspecies") else 2])]
        for s in syn.get(e["id"], []):
            words = re.findall(r"[A-Z][a-z]+ [a-z\-]+", s)
            if words:
                cands.append(words[0])
        taxa[e["id"]] = list(dict.fromkeys(cands))

    all_names = sorted({n for v in taxa.values() for n in v})
    found = {}
    for i in range(0, len(all_names), 150):
        vals = " ".join(json.dumps(n) for n in all_names[i:i + 150])
        q = f"""SELECT ?name ?item ?img WHERE {{ VALUES ?name {{ {vals} }}
                ?item wdt:P225 ?name; wdt:P18 ?img. }}"""
        for b in sparql(q):
            found.setdefault(b["name"]["value"], (b["item"]["value"].rsplit("/", 1)[1],
                                                 urllib.parse.unquote(b["img"]["value"].rsplit("/", 1)[1])))
        time.sleep(2)

    picks = {}
    for eid, cands in taxa.items():
        for n in cands:
            if n in found:
                picks[eid] = (n, *found[n])
                break

    # ---- minerals
    for p, e in entries:
        if e["domain"] != "mineral":
            continue
        label = ((e.get("names") or {}).get("english") or (e.get("names") or {}).get("scientific") or "").lower()
        for k, qid in MINERAL_QIDS.items():
            if re.search(rf"\b{k}\b", label):
                picks.setdefault(e["id"], (k, qid, None))
                break
    mq = [v[1] for k, v in picks.items() if v[2] is None]
    if mq:
        q = "SELECT ?item ?img WHERE { VALUES ?item { " + " ".join("wd:" + x for x in set(mq)) + " } ?item wdt:P18 ?img. }"
        qimg = {}
        for b in sparql(q):
            qimg.setdefault(b["item"]["value"].rsplit("/", 1)[1], urllib.parse.unquote(b["img"]["value"].rsplit("/", 1)[1]))
        for eid, v in list(picks.items()):
            if v[2] is None:
                if v[1] in qimg:
                    picks[eid] = (v[0], v[1], qimg[v[1]])
                else:
                    del picks[eid]

    info = commons_info({v[2] for v in picks.values()})

    media_by_domain = {}
    counters = {}
    skipped = []
    for p, e in entries:
        if e["id"] not in picks:
            continue
        name, qid, fn = picks[e["id"]]
        ii = info.get(fn)
        if not ii or not ii["license"] or not OPEN_LICENSES.search(ii["license"]):
            skipped.append((e["id"], fn, ii and ii["license"]))
            continue
        dom = "minerals" if e["domain"] == "mineral" else ("flora" if e["domain"] in ("flora", "fungi", "lichen") else "fauna")
        counters[dom] = counters.get(dom, 0) + 1
        mid = f"M-{dom}-{counters[dom]:04d}"
        creator = ii["artist"] or ii["credit"] or "See Commons file page"
        rec = {
            "id": mid,
            "subject": e["id"],
            "kind": "photograph",
            "creator": creator[:200],
            "source_url": ii["page"],
            "file_url": ii["file_url"],
            "license": ii["license"],
            "license_url": ii["license_url"],
            "attribution": f"{creator[:200]}, {ii['license']}, via Wikimedia Commons",
            "subject_identification": f"Image designated (P18) for Wikidata item {qid} ('{name}'); identification as given by Wikidata/Commons, not verified by the atlas",
            "photographed_in_shimshal": False,
            "location_taken": None,
            "role": "identification_reference",
            "ai_generated": False,
            "retrieved": TODAY,
            "notes": ("Commons description: " + ii["description"]) if ii["description"] else "",
        }
        if ii["gps"][0]:
            rec["notes"] += f" Camera GPS in Commons metadata: {ii['gps'][0]}, {ii['gps'][1]}."
        media_by_domain.setdefault(dom, []).append(rec)
        e["media"] = [m for m in (e.get("media") or []) if not m.startswith(f"M-{dom}-")] + [mid]

    for dom, recs in media_by_domain.items():
        out = {"schema_version": 1, "updated": TODAY,
               "note": "Generated by scripts/collect_media.py. Identification references only - images are linked, not redistributed.",
               "media": recs}
        (DATA / "media" / f"{dom}-media.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, d in files.items():
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    total = sum(len(v) for v in media_by_domain.values())
    print(f"taxa queried: {len(taxa)}; images matched: {len(picks)}; recorded: {total}; skipped (licence): {len(skipped)}")
    for s in skipped[:20]:
        print("  skipped", s)


if __name__ == "__main__":
    main()
