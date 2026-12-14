#!/usr/bin/env python3
"""Generate the human-readable catalogue (docs/catalogue/*.md) and the
completion report (docs/CATALOGUE_REPORT.md) from the JSON data. Stdlib only.
"""
import json
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "docs" / "catalogue"
REPO_URL = "https://github.com/AdnanAliPalivon/shimshal-atlas"

LEVEL_NAMES = {
    1: "Scientifically documented",
    2: "Verified local observation",
    3: "Community reported",
    4: "Probable occurrence",
    5: "Unverified",
}
ACCESS_NAMES = {
    "full_text": "Full text read",
    "partial_text": "Partly read",
    "database_query": "Database queried",
    "abstract_only": "Abstract only",
    "metadata_only": "Title/metadata only",
    "cited_only": "Known only from citations",
}
SKIP_ATTRS = {"general_sources", "coordinates", "measurements", "alt_names", "geojson_ref"}

# (output file, title, predicate on entry)
SECTIONS = [
    ("flora.md", "Flora — vascular plants and bryophytes", lambda e: e["domain"] == "flora"),
    ("fungi-lichens.md", "Fungi and lichens", lambda e: e["domain"] in ("fungi", "lichen")),
    ("birds.md", "Fauna — birds", lambda e: e["domain"] == "fauna" and e.get("category") == "bird"),
    ("fauna.md", "Fauna — mammals, reptiles, amphibians, fish and invertebrates",
     lambda e: e["domain"] == "fauna" and e.get("category") != "bird"),
    ("minerals.md", "Gemstones, minerals and rocks", lambda e: e["domain"] == "mineral"),
    ("geology.md", "Geological formations and tectonic structures", lambda e: e["id"].startswith("SA-TEC-")),
    ("people.md", "People and ways of life", lambda e: e["domain"] == "culture"),
    ("geography.md", "Geography — peaks, glaciers, pastures, waters and routes",
     lambda e: e["domain"] == "geography" and not e["id"].startswith("SA-TEC-")),
]


def load_json(p):
    return json.loads(p.read_text(encoding="utf-8"))


def load_all():
    entries = []
    for sub in ("flora", "fauna", "minerals", "geography", "culture"):
        for p in sorted((DATA / sub).glob("*.json")):
            for e in load_json(p).get("entries", []):
                e["_file"] = f"{sub}/{p.name}"
                entries.append(e)
    sources = {}
    for p in sorted((DATA / "sources").glob("*-sources.json")):
        for s in load_json(p).get("sources", []):
            sources[s["id"]] = s
    media = {}
    for p in sorted((DATA / "media").glob("*.json")):
        for m in load_json(p).get("media", []):
            media[m["id"]] = m
    synonyms = []
    for p in sorted((DATA / "taxonomy").glob("*synonyms.json")):
        synonyms += load_json(p).get("synonyms", [])
    topics = []
    for p in sorted((DATA / "education").glob("*.json")):
        t = load_json(p).get("topics", [])
        # fun-facts.json keys its "topics" by topic id; only topic records are lists of dicts
        if isinstance(t, list):
            topics += [x for x in t if isinstance(x, dict) and x.get("id")]
    registry = {}
    rp = DATA / "sources" / "registry.json"
    if rp.exists():
        registry = load_json(rp)
    return entries, sources, media, synonyms, topics, registry


def cite(s):
    if not s:
        return "unknown source"
    a = (s.get("authors") or s.get("container") or "").split(";")[0].split(",")[0].strip()
    y = s.get("year") or "n.d."
    return f"{a} {y}".strip()


def display_name(e):
    n = e.get("names") or {}
    eng = n.get("english") or n.get("common")
    sci = n.get("scientific")
    if eng and sci:
        return f"{eng} — *{sci}*"
    return eng or (f"*{sci}*" if sci else e["id"])


def fmt_val(v):
    if v is None:
        return None
    if isinstance(v, str):
        return v.strip() or None
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, list):
        parts = [fmt_val(x) for x in v]
        parts = [x for x in parts if x]
        return "; ".join(parts) or None
    if isinstance(v, dict):
        if "value" in v and len(v) <= 4:
            unit = v.get("unit", "")
            return f"{v['value']} {unit}".strip()
        if set(v) >= {"min", "max"}:
            if v.get("min") is None and v.get("max") is None:
                return None
            return f"{v.get('min', '?')}–{v.get('max', '?')}"
        parts = [f"{k}: {fmt_val(x)}" for k, x in v.items() if fmt_val(x)]
        return "; ".join(parts) or None
    return str(v)


def zone_of(e):
    return (e.get("attributes") or {}).get("scope_zone")


def render_entry(e, sources, media):
    L = []
    n = e.get("names") or {}
    lvl = e.get("evidence_level")
    L.append(f"#### {display_name(e)}")
    meta = [f"`{e['id']}`", f"**Level {lvl} — {LEVEL_NAMES.get(lvl, '?')}**"]
    if e.get("category"):
        meta.append(e["category"] + (f" / {e['subcategory']}" if e.get("subcategory") else ""))
    if n.get("rank") and n["rank"] != "species":
        meta.append(n["rank"])
    cons = e.get("conservation") or {}
    if cons.get("iucn"):
        meta.append(f"IUCN {cons['iucn']}")
    if zone_of(e):
        meta.append(f"zone {zone_of(e)}")
    if e.get("sensitive_location"):
        meta.append("location generalised (sensitive)")
    L.append(" · ".join(meta))
    L.append("")
    if e.get("occurrence_summary"):
        L.append(f"> {e['occurrence_summary']}")
        L.append("")
    names_bits = []
    if n.get("authority"):
        names_bits.append(f"Authority: {n['authority']}")
    alt = n.get("english_alt") or []
    if alt:
        names_bits.append("Also: " + ", ".join(alt))
    claims_by_id = {c["id"]: c for c in e.get("claims", [])}
    for k, label in (("wakhi", "Wakhi"), ("urdu", "Urdu")):
        v = n.get(k)
        if isinstance(v, dict):
            c = claims_by_id.get(v.get("claim"), {})
            names_bits.append(f"{label}: *{v['value']}* (Level {c.get('level', '?')})")
        else:
            names_bits.append(f"{label}: not documented")
    L.append("**Names.** " + " · ".join(names_bits))
    L.append("")
    attrs = e.get("attributes") or {}
    coords = attrs.get("coordinates")
    if isinstance(coords, dict) and coords.get("lat") is not None:
        L.append(f"**Coordinates.** {coords['lat']}, {coords['lon']} ({coords.get('precision', 'unspecified precision')})")
        L.append("")
    shown = 0
    for k, v in attrs.items():
        if k in SKIP_ATTRS or k == "scope_zone":
            continue
        s = fmt_val(v)
        if s:
            if len(s) > 600:
                s = s[:600].rsplit(" ", 1)[0] + " …"
            L.append(f"- **{k.replace('_', ' ').capitalize()}:** {s}")
            shown += 1
    meas = attrs.get("measurements") or []
    for m in meas:
        if isinstance(m, dict):
            L.append(f"- **{m.get('quantity', 'Measurement')}:** {m.get('value')} {m.get('unit', '')} "
                     f"(measured {m.get('date_measured', 'date not recorded')})")
            shown += 1
    if shown:
        L.append("")
    L.append("**Evidence and claims**")
    L.append("")
    for c in sorted(e.get("claims", []), key=lambda c: (c.get("level", 9), c["id"])):
        refs = []
        for s in c.get("sources") or []:
            src = sources.get(s.get("source"))
            r = f"{cite(src)} [{s.get('source')}]"
            if s.get("locator"):
                r += f", {s['locator']}"
            refs.append(r)
        ref_txt = "; ".join(refs) if refs else "no source"
        L.append(f"- L{c.get('level')} · *{c.get('field', 'claim')}* — {c.get('statement', '').strip()} "
                 f"<sub>({ref_txt})</sub>")
    L.append("")
    gs = attrs.get("general_sources") or []
    if gs:
        L.append("General references: " + "; ".join(f"{cite(sources.get(s))} [{s}]" for s in gs))
        L.append("")
    ms = [media[m] for m in e.get("media") or [] if m in media]
    if ms:
        L.append("**Images.** " + " · ".join(
            f"[{m.get('kind', 'image')}]({m['source_url']}) by {m['creator']} ({m['license']}"
            f"{', photographed in Shimshal' if m.get('photographed_in_shimshal') else ', reference only'})"
            for m in ms))
        L.append("")
    if e.get("missing"):
        L.append("*Missing information:* " + ", ".join(e["missing"]))
        L.append("")
    if e.get("needs_local_confirmation"):
        L.append("*Needs local confirmation:* " + "; ".join(map(str, e["needs_local_confirmation"])))
        L.append("")
    return "\n".join(L)


def sort_key(e):
    n = e.get("names") or {}
    return (e.get("evidence_level", 9), (n.get("english") or n.get("scientific") or e["id"]).lower())


def write_section(fname, title, ents, sources, media):
    L = [f"# {title}", "",
         f"*Generated {date.today().isoformat()} from the JSON catalogue. "
         "Entries are ordered from strongest to weakest evidence. "
         "Confirmed totals count only Levels 1–2.*", ""]
    lv = Counter(e.get("evidence_level") for e in ents)
    L.append("| Level | Meaning | Entries |")
    L.append("|---|---|---|")
    for i in range(1, 6):
        L.append(f"| {i} | {LEVEL_NAMES[i]} | {lv.get(i, 0)} |")
    L.append(f"| | **Total listed** | **{len(ents)}** |")
    L.append(f"| | **Confirmed (L1–2)** | **{lv.get(1, 0) + lv.get(2, 0)}** |")
    L.append("")
    by_cat = defaultdict(list)
    for e in ents:
        by_cat[e.get("category") or "other"].append(e)
    for cat in sorted(by_cat):
        L.append(f"## {cat.replace('-', ' ').capitalize()} ({len(by_cat[cat])})")
        L.append("")
        cur = None
        for e in sorted(by_cat[cat], key=sort_key):
            if e.get("evidence_level") != cur:
                cur = e.get("evidence_level")
                L.append(f"### Level {cur} — {LEVEL_NAMES.get(cur, '?')}")
                L.append("")
            L.append(render_entry(e, sources, media))
    (OUT / fname).write_text("\n".join(L) + "\n", encoding="utf-8")


def write_education(topics, sources):
    L = ["# Educational knowledge base", "",
         f"*Generated {date.today().isoformat()}. Content only — no lessons or app components yet.*", ""]
    for t in topics:
        L.append(f"## {t.get('id')} · {t.get('title')}")
        L.append(f"*Theme: {t.get('theme')}*")
        L.append("")
        lv = t.get("levels") or {}
        for k, label in (("child", "For children"), ("intermediate", "For students and adults"),
                         ("advanced", "Advanced")):
            if lv.get(k):
                L.append(f"**{label}.** {lv[k]}")
                L.append("")
        if t.get("shimshal_connection"):
            L.append(f"**In Shimshal.** {fmt_val(t['shimshal_connection'])}")
            L.append("")
        kf = t.get("key_facts") or []
        if kf:
            L.append("**Key facts**")
            for f in kf:
                if isinstance(f, dict):
                    L.append(f"- {f.get('fact')} <sub>({cite(sources.get(f.get('source')))} [{f.get('source')}])</sub>")
                else:
                    L.append(f"- {f}")
            L.append("")
        for k, label in (("misconceptions", "Common misconceptions"),
                         ("visual_explanation_ideas", "Visual explanation ideas"),
                         ("open_questions", "Open questions")):
            v = fmt_val(t.get(k))
            if v:
                L.append(f"**{label}.** {v}")
                L.append("")
        if t.get("sources"):
            L.append("Sources: " + "; ".join(f"{cite(sources.get(s))} [{s}]" for s in t["sources"]))
            L.append("")
    (OUT / "education.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def write_sources(registry, sources):
    works = registry.get("works") or [dict(s, aliases=[]) for s in sources.values()]
    L = ["# Sources", "",
         f"*Generated {date.today().isoformat()}. Cross-domain duplicates are merged; "
         "the access column states honestly what was actually read.*", ""]
    acc = Counter(w.get("access") for w in works)
    L.append("| Access | Works |")
    L.append("|---|---|")
    for k, v in ACCESS_NAMES.items():
        L.append(f"| {v} | {acc.get(k, 0)} |")
    L.append(f"| **Total distinct works** | **{len(works)}** |")
    L.append("")
    for w in sorted(works, key=lambda w: (str(w.get("authors") or w.get("container") or ""), str(w.get("year")))):
        link = w.get("url") or (f"https://doi.org/{w['doi']}" if w.get("doi") else None)
        t = f"[{w.get('title')}]({link})" if link else w.get("title")
        ids = ", ".join([w["id"]] + (w.get("aliases") or []))
        bits = [b for b in (w.get("authors"), f"({w.get('year')})" if w.get("year") else None, t,
                            f"*{w['container']}*" if w.get("container") else None) if b]
        L.append(f"- {' '.join(bits)}. — {ACCESS_NAMES.get(w.get('access'), w.get('access'))}"
                 f"{' · Shimshal-specific' if w.get('shimshal_specific') else ''} · `{ids}`")
    (OUT / "sources.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def run_validation():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate.py")], capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def write_report(entries, sources, media, synonyms, topics, registry, sec_counts):
    rc, vout = run_validation()
    L = ["# Catalogue Completion Report — Step 1", "",
         f"*Generated {date.today().isoformat()} by `scripts/build_catalogue.py`. "
         "Counts are computed from the data; narrative sections live in `docs/RESEARCH_SUMMARY.md`.*", "",
         "## Project", "",
         f"- Repository: {REPO_URL} (private)",
         f"- Local project: `{ROOT}`",
         "- Scope: see [SCOPE.md](SCOPE.md)",
         "- Human-readable catalogue: [catalogue/README.md](catalogue/README.md)", ""]

    L += ["## Inventory by evidence level", "",
          "| Collection | L1 | L2 | L3 | L4 | L5 | Listed | **Confirmed (L1–2)** |",
          "|---|---|---|---|---|---|---|---|"]
    tot = Counter()
    for title, ents in sec_counts:
        c = Counter(e.get("evidence_level") for e in ents)
        tot.update(c)
        L.append(f"| {title} | " + " | ".join(str(c.get(i, 0)) for i in range(1, 6)) +
                 f" | {len(ents)} | **{c.get(1, 0) + c.get(2, 0)}** |")
    L.append("| **All** | " + " | ".join(str(tot.get(i, 0)) for i in range(1, 6)) +
             f" | {sum(tot.values())} | **{tot.get(1, 0) + tot.get(2, 0)}** |")
    L.append("")

    L += ["## Inventory by category", "", "| Domain / category | Listed | Confirmed (L1–2) | L3 | L4–5 |", "|---|---|---|---|---|"]
    cat = defaultdict(Counter)
    for e in entries:
        cat[f"{e['domain']} / {e.get('category')}"][e.get("evidence_level")] += 1
    for k in sorted(cat):
        c = cat[k]
        L.append(f"| {k} | {sum(c.values())} | {c[1] + c[2]} | {c[3]} | {c[4] + c[5]} |")
    L.append("")

    works = registry.get("works") or []
    acc = Counter(w.get("access") for w in works)
    accessed = sum(acc.get(k, 0) for k in ("full_text", "partial_text", "database_query", "abstract_only"))
    L += ["## Sources", "",
          f"- Source records across domains: {len(sources)}",
          f"- Distinct works after de-duplication: {len(works)}",
          f"- Accessed in some form (full, partial, abstract or database query): {accessed}",
          f"- Full text read: {acc.get('full_text', 0)} · partly read: {acc.get('partial_text', 0)} · "
          f"database queries: {acc.get('database_query', 0)} · abstract only: {acc.get('abstract_only', 0)}",
          f"- Discovered but not accessed (metadata or citation only): {acc.get('metadata_only', 0) + acc.get('cited_only', 0)}",
          f"- Shimshal-specific works: {sum(1 for w in works if w.get('shimshal_specific'))}",
          "- Full list: [catalogue/sources.md](catalogue/sources.md)", ""]

    with_media = [e for e in entries if e.get("media")]
    roles = Counter(m.get("role") for m in media.values())
    lic = Counter(m.get("license") for m in media.values())
    L += ["## Images and licensing", "",
          f"- Entries with at least one image record: {len(with_media)} of {len(entries)}",
          f"- Image records: {len(media)} (local evidence: {roles.get('local_evidence', 0)}, "
          f"identification reference: {roles.get('identification_reference', 0)}, other: "
          f"{len(media) - roles.get('local_evidence', 0) - roles.get('identification_reference', 0)})",
          f"- Photographed in Shimshal: {sum(1 for m in media.values() if m.get('photographed_in_shimshal'))}",
          "- Licences: " + (", ".join(f"{k} ({v})" for k, v in lic.most_common()) or "none"), ""]

    rel = Counter(s.get("relationship") for s in synonyms)
    L += ["## Taxonomy reconciliation", "",
          f"- Name reconciliation records: {len(synonyms)} — " +
          (", ".join(f"{k}: {v}" for k, v in rel.most_common()) or "none"),
          "- Duplicate scientific names across files: checked by `scripts/validate.py` (see below)",
          f"- Cross-domain duplicate source records merged: {len(sources) - len(works) if works else 'registry not built'}", ""]

    L += ["## Educational knowledge base", "",
          f"- Topics: {len(topics)}"]
    for t in topics:
        lv = t.get("levels") or {}
        have = [k for k in ("child", "intermediate", "advanced") if lv.get(k)]
        L.append(f"  - {t.get('id')} {t.get('title')} — levels: {', '.join(have) or 'none'}; "
                 f"sources: {len(t.get('sources') or [])}")
    L.append("")

    L += ["## Data validation", "", "```", vout, "```", "",
          "Validation result: " + ("**passed**" if rc == 0 else "**FAILED — see errors above**"), ""]

    L += ["## Wakhi and local names requiring confirmation", ""]
    wk = []
    for e in sorted(entries, key=lambda e: e["id"]):
        n = e.get("names") or {}
        w = n.get("wakhi")
        if isinstance(w, dict):
            lvl = next((c.get("level") for c in e.get("claims", []) if c["id"] == w.get("claim")), "?")
            wk.append(f"| `{e['id']}` | {display_name(e)} | *{w['value']}* | L{lvl} |")
        for x in n.get("local_alt") or []:
            wk.append(f"| `{e['id']}` | {display_name(e)} | {fmt_val(x)} | — |")
    if wk:
        L += ["| Entry | Subject | Recorded name | Name claim level |", "|---|---|---|---|"] + wk
    else:
        L.append("No Wakhi names recorded yet.")
    L.append("")
    nlc = [(e["id"], display_name(e), x) for e in entries for x in e.get("needs_local_confirmation") or []]
    if nlc:
        L.append("**Items flagged for local confirmation**")
        L.append("")
        for i, nm, x in sorted(nlc):
            L.append(f"- `{i}` {nm}: {fmt_val(x)}")
        L.append("")

    L += ["## Unresolved claims (Level 5)", ""]
    unres = [(e["id"], display_name(e), c) for e in entries for c in e.get("claims", []) if c.get("level") == 5]
    for i, nm, c in sorted(unres, key=lambda x: x[0]):
        L.append(f"- `{c['id']}` {nm} — *{c.get('field')}*: {c.get('statement')}")
    if not unres:
        L.append("None recorded.")
    L.append("")

    L += ["## Most frequently missing fields", ""]
    miss = Counter(m for e in entries for m in e.get("missing") or [])
    for k, v in miss.most_common(20):
        L.append(f"- `{k}` — missing in {v} entries")
    L.append("")
    L += ["## Research logs (gaps, access notes, next steps)", ""]
    for p in sorted((ROOT / "research").glob("*.md")):
        L.append(f"- [{p.stem}](../research/{p.name})")
    L.append("")
    (ROOT / "docs" / "CATALOGUE_REPORT.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    entries, sources, media, synonyms, topics, registry = load_all()
    sec_counts = []
    index = ["# Shimshal Atlas — Catalogue", "",
             f"*Generated {date.today().isoformat()}. Read [the evidence framework](../EVIDENCE_FRAMEWORK.md) "
             "and [the scope](../SCOPE.md) first.*", "",
             "| Section | Listed | Confirmed (L1–2) | L3 | L4 | L5 |", "|---|---|---|---|---|---|"]
    for fname, title, pred in SECTIONS:
        ents = [e for e in entries if pred(e)]
        sec_counts.append((title, ents))
        if not ents:
            continue
        write_section(fname, title, ents, sources, media)
        c = Counter(e.get("evidence_level") for e in ents)
        index.append(f"| [{title}]({fname}) | {len(ents)} | {c[1] + c[2]} | {c[3]} | {c[4]} | {c[5]} |")
    if topics:
        write_education(topics, sources)
        index.append(f"| [Educational knowledge base](education.md) | {len(topics)} topics | | | | |")
    write_sources(registry, sources)
    index += ["", "- [All sources](sources.md)", "- [Completion report](../CATALOGUE_REPORT.md)", ""]
    (OUT / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    write_report(entries, sources, media, synonyms, topics, registry, sec_counts)
    print(f"Wrote docs/catalogue/ ({len(entries)} entries, {len(topics)} topics) and docs/CATALOGUE_REPORT.md")


if __name__ == "__main__":
    main()
