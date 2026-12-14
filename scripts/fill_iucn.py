#!/usr/bin/env python3
"""Fill missing global IUCN Red List categories from the IUCN checklist published in GBIF.

Only fills `conservation.iucn` where it is null; existing values that differ are
reported, not overwritten. Adds conservation.iucn_source = "S-GEN-0001".
Usage: python3 scripts/fill_iucn.py
"""
import json
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = {"User-Agent": "shimshal-atlas-research/1.0"}
CODES = {"LEAST_CONCERN": "LC", "NEAR_THREATENED": "NT", "VULNERABLE": "VU", "ENDANGERED": "EN",
         "CRITICALLY_ENDANGERED": "CR", "EXTINCT_IN_THE_WILD": "EW", "EXTINCT": "EX",
         "DATA_DEFICIENT": "DD", "NOT_EVALUATED": None}
SRC_FILE = DATA / "sources" / "general-sources.json"


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 204 or e.code == 404:
                return None
            time.sleep(3 * (i + 1))
        except Exception:  # noqa: BLE001
            time.sleep(3 * (i + 1))
    return None


def main():
    today = date.today().isoformat()
    src = json.loads(SRC_FILE.read_text()) if SRC_FILE.exists() else {"schema_version": 1, "sources": []}
    if not any(s["id"] == "S-GEN-0001" for s in src["sources"]):
        src["sources"].append({
            "id": "S-GEN-0001", "type": "dataset", "authors": "IUCN", "year": 2025,
            "title": "The IUCN Red List of Threatened Species (global categories, as published in the GBIF IUCN checklist)",
            "container": "GBIF species API, /v1/species/{key}/iucnRedListCategory",
            "url": "https://api.gbif.org/v1/species/", "doi": None,
            "access": "database_query", "accessed": today, "shimshal_specific": False,
            "notes": "Global Red List category only; regional (Pakistan) assessments not included. "
                     "Name matched via the GBIF backbone; check the category on iucnredlist.org before publication."})
    src["updated"] = today
    SRC_FILE.write_text(json.dumps(src, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    filled, conflicts, none = 0, [], 0
    for sub in ("flora", "fauna"):
        for p in sorted((DATA / sub).glob("*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            for e in d["entries"]:
                sci = (e.get("names") or {}).get("scientific")
                if not sci or len(sci.split()) < 2:
                    continue
                m = get("https://api.gbif.org/v1/species/match?strict=true&name=" + urllib.parse.quote(sci))
                if not m or m.get("matchType") not in ("EXACT",) or not m.get("usageKey"):
                    none += 1
                    continue
                key = m.get("acceptedUsageKey") or m["usageKey"]
                r = get(f"https://api.gbif.org/v1/species/{key}/iucnRedListCategory")
                code = CODES.get((r or {}).get("category")) if r else None
                if not code:
                    none += 1
                    continue
                cons = e.setdefault("conservation", {})
                cur = cons.get("iucn")
                if cur and cur != code:
                    conflicts.append((e["id"], sci, cur, code))
                    continue
                if not cur:
                    cons["iucn"] = code
                    cons["iucn_source"] = "S-GEN-0001"
                    cons["iucn_note"] = f"Global category via GBIF IUCN checklist (accessed {today}); taxon matched as '{m.get('scientificName')}'."
                    e["missing"] = [x for x in e.get("missing") or [] if x != "conservation.iucn"]
                    filled += 1
                time.sleep(0.2)
            p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"filled {filled}; no category/unmatched {none}; conflicts {len(conflicts)}")
    for c in conflicts:
        print("  conflict (kept existing)", c)


if __name__ == "__main__":
    main()
