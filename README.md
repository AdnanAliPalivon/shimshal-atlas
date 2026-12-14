# Shimshal Atlas

An evidence-graded digital atlas of the natural environment of **Shimshal**, Gilgit-Baltistan, Pakistan:
flora, fauna, minerals, mountains, glaciers, rivers, lakes, pastures, geology, ecology and
Wakhi ecological knowledge.

## Current stage: Step 1 — Scientific and geographical catalogue

The project follows three steps in strict order:

1. **Catalogue** — research, verify and document the inventory *(in progress)*
2. **Design** — high-fidelity mockups using the real catalogue *(after catalogue approval)*
3. **Build** — installable Progressive Web App *(after design approval)*

There is deliberately no application code in this repository yet.

## Repository layout

| Path | Purpose |
|---|---|
| `data/flora/`, `data/fauna/`, `data/minerals/`, `data/geography/` | Catalogue entries (JSON) |
| `data/sources/` | Source registry (per-domain files + merged `registry.json`) |
| `data/media/` | Image attribution and licensing records |
| `data/taxonomy/` | Synonym and name reconciliation |
| `data/geojson/` | Geospatial features (WGS84) |
| `data/education/` | Educational knowledge base |
| `research/` | Research logs, access notes, gaps |
| `docs/` | Schema, evidence framework, scope, human-readable catalogue and reports |
| `scripts/` | Validation and report generation (Python stdlib only) |

## Key documents
- [Evidence framework](docs/EVIDENCE_FRAMEWORK.md) — the five credibility levels
- [Schema](docs/SCHEMA.md) — data structures and identifiers
- [Scope](docs/SCOPE.md) — what counts as Shimshal
- [Catalogue](docs/catalogue/README.md) — human-readable catalogue (generated)
- [Completion report](docs/CATALOGUE_REPORT.md) — counts, gaps, validation (generated)

## Working with the data

```bash
python3 scripts/validate.py        # validate every file
python3 scripts/build_registry.py  # merge source registry
python3 scripts/build_catalogue.py # regenerate docs/catalogue/ and docs/CATALOGUE_REPORT.md
```

## Principles
- Accuracy over quantity. No invented species, names, coordinates or references.
- Confirmed totals include only evidence Levels 1–2.
- Wakhi names are recorded only where documented, and listed for local confirmation.
- Sensitive wildlife locations are generalised.
- Images are referenced with full attribution; photos taken elsewhere illustrate, never prove, occurrence.

## Ownership
All data and content in this repository belong to the repository owner.
