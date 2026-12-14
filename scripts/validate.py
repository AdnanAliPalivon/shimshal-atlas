#!/usr/bin/env python3
"""Validate the Shimshal Atlas catalogue (stdlib only).

Usage: python3 scripts/validate.py [--quiet]
Exit code 0 = no errors (warnings allowed), 1 = errors.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

PREFIXES = {
    "PLA": "flora", "BRY": "flora", "LIC": "lichen", "FUN": "fungi",
    "BRD": "fauna", "MAM": "fauna", "HER": "fauna", "FSH": "fauna", "INV": "fauna",
    "MIN": "mineral", "ROC": "mineral",
    "PEA": "geography", "GLA": "geography", "PAS": "geography", "PSS": "geography",
    "RIV": "geography", "LAK": "geography", "VAL": "geography", "SET": "geography",
    "ROU": "geography", "TEC": "geography", "ECO": "geography",
    "CUL": "culture",
}
ENTRY_RE = re.compile(r"^SA-([A-Z]{3})-(\d{4})$")
CLAIM_RE = re.compile(r"^(SA-[A-Z]{3}-\d{4})/C(\d+)$")
SOURCE_RE = re.compile(r"^S-(FLO|FAU|MIN|GEO|EDU|GEN|CUL)-\d{4}$")
ACCESS = {"full_text", "partial_text", "abstract_only", "metadata_only", "cited_only", "database_query"}
WEAK_ACCESS = {"metadata_only", "cited_only"}
SOURCE_TYPES = {"journal_article", "report", "book", "book_chapter", "thesis", "dataset",
                "database_record", "map", "web_page", "expedition_record", "local_publication", "news"}
MEDIA_ROLES = {"local_evidence", "identification_reference", "illustration", "map", "satellite"}

errors, warnings = [], []


def err(where, msg):
    errors.append(f"ERROR {where}: {msg}")


def warn(where, msg):
    warnings.append(f"warn  {where}: {msg}")


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(path.relative_to(ROOT), f"cannot parse JSON: {e}")
        return None


def collection_files():
    for sub in ("flora", "fauna", "minerals", "geography", "culture"):
        for p in sorted((DATA / sub).glob("*.json")):
            yield p


def main():
    quiet = "--quiet" in sys.argv

    # ---- sources
    sources = {}
    for p in sorted((DATA / "sources").glob("*-sources.json")):
        d = load(p)
        if not d:
            continue
        for s in d.get("sources", []):
            sid = s.get("id", "?")
            w = f"{p.name}:{sid}"
            if not SOURCE_RE.match(sid):
                err(w, "bad source id")
            if sid in sources:
                err(w, "duplicate source id")
            if s.get("access") not in ACCESS:
                err(w, f"access must be one of {sorted(ACCESS)}")
            if s.get("type") not in SOURCE_TYPES:
                err(w, f"type '{s.get('type')}' not in allowed types")
            if not s.get("title"):
                err(w, "missing title")
            if not (s.get("url") or s.get("doi")) and s.get("access") not in WEAK_ACCESS:
                warn(w, "no url or doi")
            sources[sid] = s

    # ---- media
    media = {}
    for p in sorted((DATA / "media").glob("*.json")):
        d = load(p)
        if not d:
            continue
        for m in d.get("media", []):
            mid = m.get("id", "?")
            w = f"{p.name}:{mid}"
            if mid in media:
                err(w, "duplicate media id")
            for k in ("creator", "source_url", "license", "attribution", "subject"):
                if not m.get(k):
                    err(w, f"missing {k}")
            if m.get("role") not in MEDIA_ROLES:
                err(w, f"role must be one of {sorted(MEDIA_ROLES)}")
            if m.get("ai_generated"):
                if m.get("role") == "local_evidence":
                    err(w, "AI-generated media cannot be local evidence")
            if m.get("role") == "local_evidence" and not m.get("photographed_in_shimshal"):
                err(w, "local_evidence requires photographed_in_shimshal: true")
            media[mid] = m

    # ---- entries
    entries = {}
    stats = defaultdict(Counter)
    sci_names = defaultdict(list)
    for p in collection_files():
        d = load(p)
        if not d:
            continue
        if "entries" not in d:
            err(p.name, "missing 'entries'")
            continue
        for e in d["entries"]:
            eid = e.get("id", "?")
            w = f"{p.parent.name}/{p.name}:{eid}"
            m = ENTRY_RE.match(eid)
            if not m:
                err(w, "bad entry id")
                continue
            if m.group(1) not in PREFIXES:
                err(w, f"unknown prefix {m.group(1)}")
            if eid in entries:
                err(w, "duplicate entry id")
            entries[eid] = e
            names = e.get("names") or {}
            for k in ("wakhi", "urdu"):
                v = names.get(k)
                if v is not None:
                    if not isinstance(v, dict) or "value" not in v or "claim" not in v:
                        err(w, f"names.{k} must be null or {{value, claim}}")
            claims = e.get("claims") or []
            claim_ids = set()
            occ_levels = []
            for c in claims:
                cid = c.get("id", "?")
                cm = CLAIM_RE.match(cid)
                if not cm or cm.group(1) != eid:
                    err(w, f"claim id '{cid}' must be '{eid}/C<n>'")
                if cid in claim_ids:
                    err(w, f"duplicate claim {cid}")
                claim_ids.add(cid)
                lvl = c.get("level")
                if lvl not in (1, 2, 3, 4, 5):
                    err(w, f"{cid}: level must be 1-5")
                    continue
                if not c.get("statement"):
                    err(w, f"{cid}: missing statement")
                srcs = c.get("sources") or []
                if not srcs and lvl <= 4:
                    err(w, f"{cid}: level {lvl} claim needs at least one source")
                strong = False
                for s in srcs:
                    sid = s.get("source")
                    if sid not in sources:
                        err(w, f"{cid}: unknown source {sid}")
                    elif sources[sid].get("access") not in WEAK_ACCESS:
                        strong = True
                    if s.get("locator") in (None, "") and lvl <= 2:
                        warn(w, f"{cid}: no locator for {sid}")
                if lvl == 1 and srcs and not strong:
                    err(w, f"{cid}: Level 1 supported only by cited_only/metadata_only sources")
                if c.get("field") == "occurrence":
                    occ_levels.append(lvl)
            if not occ_levels:
                err(w, "no occurrence claim")
            elif e.get("evidence_level") != min(occ_levels):
                err(w, f"evidence_level {e.get('evidence_level')} != strongest occurrence claim {min(occ_levels)}")
            for k in ("wakhi", "urdu"):
                v = names.get(k)
                if isinstance(v, dict) and v.get("claim") not in claim_ids:
                    err(w, f"names.{k}.claim not found among claims")
            for mid in e.get("media") or []:
                if mid not in media:
                    err(w, f"unknown media {mid}")
            if not isinstance(e.get("missing", []), list):
                err(w, "missing must be a list")
            attrs = e.get("attributes") or {}
            for sid in attrs.get("general_sources") or []:
                if sid not in sources:
                    err(w, f"attributes.general_sources: unknown source {sid}")
            coords = attrs.get("coordinates")
            if e.get("sensitive_location") and isinstance(coords, dict) and coords.get("lat") is not None:
                for k in ("lat", "lon"):
                    val = coords.get(k)
                    if isinstance(val, (int, float)) and round(val, 1) != val:
                        err(w, "sensitive_location entry has coordinates finer than 0.1°")
            if isinstance(coords, dict) and coords.get("lat") is not None:
                lat, lon = coords.get("lat"), coords.get("lon")
                if not (35.5 <= lat <= 37.5 and 74.0 <= lon <= 77.0):
                    warn(w, f"coordinates {lat},{lon} far outside the Shimshal region")
            sci = (names.get("scientific") or "").strip()
            if sci and e.get("domain") != "geography":
                sci_names[sci.lower()].append(eid)
            stats[e.get("domain", "?")][f"L{e.get('evidence_level')}"] += 1
            stats[e.get("domain", "?")]["total"] += 1
            stats["_category"][f"{e.get('domain')}/{e.get('category')}"] += 1

    for name, ids in sci_names.items():
        if len(ids) > 1:
            err("duplicates", f"scientific name '{name}' used by {ids}")

    # ---- referenced media subjects
    for mid, mrec in media.items():
        if mrec.get("subject") not in entries and not str(mrec.get("subject", "")).startswith("EDU-"):
            warn(mid, f"media subject {mrec.get('subject')} is not a catalogue entry")

    # ---- synonyms
    for syn_path in sorted((DATA / "taxonomy").glob("*synonyms.json")):
        d = load(syn_path) or {}
        for s in d.get("synonyms", []):
            if s.get("entry") and s["entry"] not in entries:
                err("synonyms", f"{s.get('name_in_source')}: unknown entry {s['entry']}")
            if s.get("source") and s["source"] not in sources:
                err("synonyms", f"{s.get('name_in_source')}: unknown source {s['source']}")

    # ---- geojson
    for p in sorted((DATA / "geojson").glob("*.geojson")):
        d = load(p)
        if not d:
            continue
        if d.get("type") != "FeatureCollection":
            err(p.name, "must be a FeatureCollection")
            continue
        for f in d.get("features", []):
            fid = (f.get("properties") or {}).get("id")
            if fid and fid not in entries:
                err(p.name, f"feature id {fid} is not a catalogue entry")
            g = f.get("geometry")
            if g and g.get("type") == "Point":
                lon, lat = g["coordinates"][:2]
                if not (74.0 <= lon <= 77.0 and 35.5 <= lat <= 37.5):
                    err(p.name, f"{fid}: point {lon},{lat} outside region (check lon/lat order)")
            if fid in entries and entries[fid].get("sensitive_location") and g:
                err(p.name, f"{fid}: sensitive location must not be published in GeoJSON")

    # ---- education
    for p in sorted((DATA / "education").glob("*.json")):
        d = load(p)
        if not d:
            continue
        topics = d.get("topics", [])
        if not isinstance(topics, list):  # e.g. fun-facts.json, keyed by topic id
            continue
        for t in topics:
            for sid in t.get("sources") or []:
                if sid not in sources:
                    err(f"education/{p.name}:{t.get('id')}", f"unknown source {sid}")

    # ---- report
    if not quiet:
        print(f"Sources: {len(sources)}   Media: {len(media)}   Entries: {len(entries)}")
        for dom, c in sorted(stats.items()):
            if dom == "_category":
                continue
            lv = "  ".join(f"L{i}:{c.get(f'L{i}', 0)}" for i in range(1, 6))
            print(f"  {dom:<10} total {c['total']:>4}   {lv}")
    for w_ in warnings if not quiet else []:
        print(w_)
    for e_ in errors:
        print(e_)
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
