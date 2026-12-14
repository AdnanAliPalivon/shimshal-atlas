# Evidence and Credibility Framework

Accuracy is more important than quantity. Every entry and every significant claim carries an evidence level.

| Level | Name | Meaning |
|---|---|---|
| **1** | Scientifically documented | Credible scientific literature, an authoritative survey, or reliable scientific records **specifically attributable to Shimshal** (within the scope zones in `SCOPE.md`). |
| **2** | Verified local observation | Geographically attributable photograph, specimen or observation with reliable identification (e.g. research-grade iNaturalist record, reviewed eBird checklist, herbarium specimen, GBIF occurrence with coordinates inside scope). |
| **3** | Community reported | Local observation, oral knowledge or community testimony that is documented (published interview, ethnographic study, local publication) but not independently verified. |
| **4** | Probable occurrence | Recorded in neighbouring regions (e.g. Khunjerab NP outside Shimshal, Hunza, Taxkorgan) and scientifically plausible in Shimshal, but no confirmed local evidence. |
| **5** | Unverified | Insufficient evidence, disputed identification, or uncertain geographic attribution. |

## Rules

1. Entries are ordered from strongest to weakest evidence in every listing.
2. **Confirmed totals count only Levels 1–2.** Level 3 is reported separately. Levels 4–5 are never included in biodiversity totals.
3. A verifiable source accompanies every significant occurrence claim, with a page / table / record locator wherever possible.
4. Evidence of *local occurrence* is kept separate from *general scientific information*.
5. Conflicting evidence is preserved as separate claims, not resolved silently.
6. Outdated names and synonyms are reconciled to a stated accepted taxonomy and recorded in `data/taxonomy/synonyms.json`.
7. Species and subspecies are distinguished (`names.rank`).
8. Local names, references, coordinates and measurements are never fabricated. Missing information is explicitly marked.
9. Claims are graded individually: a plant may be Level 1 for occurrence and Level 3 (or unconfirmed) for its Wakhi name or medicinal use.
10. A source that was only discovered through a citation (`cited_only`) or seen only as a title (`metadata_only`) cannot alone support a Level 1 claim. Its claims are capped at Level 4/5 until accessed, with a note.
11. "Gilgit-Baltistan", "Hunza", "Karakoram" or "Khunjerab NP" records do **not** prove Shimshal occurrence unless the locality falls inside the scope zones.
12. Sensitive wildlife localities (nests, dens, threatened-species sites) are generalised.

## Grading checklist for researchers
- Does the source name Shimshal (village, valley, Pamir, a named Shimshal pasture/glacier/lake) or give coordinates inside the scope? → candidate Level 1 (literature) or 2 (record).
- Is the observation identified reliably (expert survey, research-grade, specimen)? If not → Level 5.
- Is it only recorded nearby? → Level 4, and name the nearby locality.
- Is it local testimony as published? → Level 3.
