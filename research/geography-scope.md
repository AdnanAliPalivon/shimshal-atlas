# Research log — Geography & Scope (2026-12-14)

Agent brief: define the geographic scope of "Shimshal" (docs/SCOPE.md) and inventory pastures, settlements,
passes, rivers, lakes, valleys, routes and ecological zones. Peaks, glaciers and geological formations are handled
by other agents and are referred to here only by name.

## 1. Outputs
- `docs/SCOPE.md` — refined zone definitions Z1–Z7, confidence statements, revised query bbox (36.00–36.95 N, 74.85–76.05 E).
- `data/geography/{pastures,settlements,passes,rivers,lakes,valleys,routes,ecozones}.json` — 38 entries.
- `data/geojson/geography-features.geojson` — 14 point features (sourced coordinates only) + 1 `research_bbox` polygon (no id).
- `data/sources/geography-sources.json` — S-GEO-0001 … S-GEO-0017.

Counts by category (entry evidence level = strongest occurrence claim):

| Category | Entries | L1 | L2 | L3 |
|---|---|---|---|---|
| pasture | 12 | 8 | 0 | 4 (Shuraghel, Sherelik, Quz/Kuz*, Zarsunik) |
| settlement | 5 | 5 | | |
| pass | 6 | 6 | | |
| river | 5 | 5 | | |
| lake | 2 | 2 | | |
| valley | 2 | 2 | | |
| route | 4 | 4 | | |
| ecozone | 2 | 2 | | |

\*Quz/Kuz: occurrence claims are testimony (L3); Kreutzmann's mention of the Kuz military post is recorded as a history claim.

## 2. How levels were assigned
- **L1**: named and described in scholarly or credible survey/expedition literature read in full or in substantial part
  (Kreutzmann 2025; Knudsen 1999 partial; Khan 2012 thesis; Steiner et al. 2018; Schomberg 1936 — a 1934
  first-hand expedition account with heights and an appendix of Shingshali place-names).
- **L2**: OpenStreetMap features (node/way IDs as locators) — mapped existence and approximate position only; names and
  tags from OSM are not treated as verified spellings.
- **L3**: Shimshal community testimony recorded by the SNT–Panos Oral Testimony Programme (2000–2002), and
  place-name etymologies recorded by Schomberg from local informants.
- **L4**: atlas inference linking a testimony name to a mapped feature (Shireen Iloq ↔ Shirin Yailaq).
- **L5**: Wikipedia figures and anything seen only in search snippets / metadata (2012 Shimshal Pamir Lakes paper).
- Geography entries have no Level-2 "observation" in the biological sense; OSM was used as the citable coordinate
  source required by the brief (precision always "approximate"; Steiner's glacier coordinate used for the
  Khurdopin lake is "uncertain").

## 3. Sources accessed vs discovered

| ID | Source | Access |
|---|---|---|
| S-GEO-0001 | Kreutzmann 2025, *Nomadic Peoples* 29(1) — open access via ICIMOD repository | full_text |
| S-GEO-0002 | Mountain Voices (Panos/SNT) Shimshal testimonies — all 35 English transcripts downloaded and text-searched; intro and glossary read | full_text |
| S-GEO-0003 | Schomberg 1936, *Unknown Karakoram* — archive.org OCR; relevant chapters + place-name appendix + index read | full_text |
| S-GEO-0004 | Knudsen 1999, *J. Political Ecology* 6 — publisher site blocked (bot wall); Wayback copy truncated at 1 MB; text pp. 1–21 recovered | partial_text |
| S-GEO-0005 | Khan S.R. 2012 PhD thesis (U. Manitoba) | full_text (searched; Shimshal passages read) |
| S-GEO-0006 | Steiner et al. 2018, *The Cryosphere* 12 | full_text |
| S-GEO-0007 | OpenStreetMap (Overpass + OSM API) | database_query |
| S-GEO-0008/0009 | Wikipedia "Shimshal", "Shaksgam River" (revision IDs recorded) | full_text (tertiary; L5) |
| S-GEO-0010 | Khan B. et al. 2012, "Shimshal Pamir Lakes…", Rec. Zool. Surv. Pakistan 21: 1–9 | metadata_only (Academia.edu & ResearchGate: HTTP 403) |
| S-GEO-0011–0015, 0017 | Butz 1996; Ali & Butz 2003; Butz & Cook 2011; Iturrizaga 2005; Hewitt & Liu 2010; Kreutzmann 2015 | cited_only |
| S-GEO-0016 | Mason 1928, Records of the Survey of India vol. 22 (archive.org OCR) — searched; Mason did not cross the Shingshal Pass | partial_text |

Discovered but not used / not accessible: Ali & Butz (2003) MRD "Yak grazing in the Shimshal Valley" page (BioOne,
blocked — authorship not confirmed, so not recorded); Asif et al. 2022 *Pastoralism* (GB-wide; Springer blocked);
Rashid et al. 2020 *Animals* (KNP trophy hunting; full text fetch failed; snippet said Shimshal covers 3/4 of KNP —
not used); Cook & Butz 2011 MRD; Shipton 1938 and Visser 1926 (cited by Kreutzmann; Shipton OCR exists on archive.org
— not read in detail); WWF-Pakistan high-altitude wetland reports; "Understanding the Transboundary Karakoram-Pamir
Landscape" (ResearchGate, blocked). **Shimshal Nature Trust "Fifteen-Year Vision and Management Plan" — not located
online**; no citation recorded because full bibliographic details could not be verified.
Historical maps: Survey of India / AMS U502 sheets were not obtained in this session (the UT Austin AMS index page did
not list the relevant sheets in a quick check); Mason's 1926 survey map not examined.

## 4. Databases and queries (2026-12-14)
- Overpass API (`overpass-api.de`, with public mirrors tried when the main server was at capacity), User-Agent `shimshal-atlas-research`:
  1. named nodes (excluding peaks/glaciers), waterways, water bodies, highways, places, boundary relations in 36.20,74.85,36.95,76.00 (`out tags center`) — 348 elements;
  2. named ways/relations + `natural=water` in 36.25–36.70 N, 75.00–75.95 E and selected way IDs (`out tags geom`) — 131 elements;
  3. OSM API `relation/17100149/full` (KNP multipolygon);
  4. bounding boxes of glacier/region relations (Khurdopin, Virjerab, Yazghil, Momhil, Mulungutti, Braldu Glacier, Lupghur, Shuijerab, Shimshal River relation).
- Derived values computed by the atlas (not source statements, flagged in claims): OSM lake areas (≈28.5, 6.7, 0.5 ha), Shimshal Valley Road mapped length (≈52.7 km), Shimshal River mapped length (≈78 km), KNP multipolygon area (≈4,460 km²).
- Europe PMC search "shimshal" (19 hits; none geographic beyond those listed).
- archive.org advancedsearch for Shaksgam / Shimshal / "Unknown Karakoram".

## 5. Scope reasoning (summary)
- **Village (Z1)**: OSM node + four named hamlets (Khan 2012). Elevation sources conflict (3,000 / 3,100 / 3,113 / ~3,352 m) — preserved.
- **Valley (Z2)**: Shimshal River from the Hunza confluence near Passu (OSM way 75641507 end ≈36.492 N, 74.895 E; Schomberg p. 24) to the Khurdopin/Virjerab snouts.
- **Pamir (Z3)**: Shimshal Pass is on the Indus–Tarim divide (Schomberg p. 49 "watershed between Central Asia and India"); two lakes below the crest without visible outflow (p. 60–61; OSM polygons). Shuijerab lies on the Indus (Pamir-i-Tang) side; **Shuwert lies beyond the pass on the Braldu side** (Schomberg p. 62; OSM node east/south-east of the pass node). Therefore the Pamir zone deliberately spans both drainages. This answers the brief's question: yes, part of the Shimshal Pamir drains across the watershed via the Shimshal Braldu to the Shaksgam/Yarkand (Tarim). Field confirmation recommended.
- **Grazing territories (Z4)**: Ghujerav (Kreutzmann; Schomberg: "winter settlements and summer pastures of the Shingshalis"); the Braldu valley grazing grounds with huts (Schomberg p. 75); winter pastures "on the Chinese border side" (testimony). The Ghujerav dispute with Abgerchi villages is pending in court (Kreutzmann p. 27). Raskam (fields lost in the 1963 demarcation) is Z6 context.
- **KNP overlap**: original KNP c. 2,300 km² (Knudsen p. 1); Shimshal territory c. 2,700 km² (Butz 1996 via Kreutzmann; Knudsen p. 12); "two-thirds of KNP is Shimshal territory" (Khan 2012 p. 12). Wikipedia states the Shimshal Pass is not part of KNP (unreferenced). The OSM KNP polygon (~4,460 km², alt_name "Central Karakoram National Park" in Urdu; excludes Ghujerab and Khunjerab Pass; includes Shuwert/Shuijerab) is unreliable and was not used.
- **Bbox**: extended south to 36.00 N and east to 76.05 E (glacier heads and Braldu–Shaksgam confluence); see SCOPE.md.

## 6. Conflicts preserved
- Village elevation (four values); households (~120 c. 1990, 179 in 2006–08, 266 in 2025); generations since Mamusing (14 vs 17).
- Road: 17 vs 20 years to build; length 62 km (Khan), 56 km (Wikipedia), ≈52.7 km mapped in OSM; the pre-road hike "60 km" (Knudsen).
- Shimshal Pass height: 15,900 ft ≈ 4,846 m (Schomberg) vs 4,735 m (Wikipedia) vs 4,700 m (OSM tag).
- Ghujerav herd sizes within Kreutzmann 2025 (p. 19 vs p. 27).
- River name: Steiner et al. call the reach dammed by Khurdopin the "Vijerab River"; OSM labels it Shimshal River.
- Shimshal Pamir lake size: 32 km² vs 29 ha (both seen only in snippets; OSM largest lake ≈28.5 ha) — not accepted.

## 7. Names: verification against the brief's examples
| Brief name | Result |
|---|---|
| Shuwert | Verified (Kreutzmann; Schomberg; testimony). Variants: Shuvert (OSM), Showert (Schomberg), Shevvert (testimony translation). |
| Pamir-e-Tung | Verified as **Pamir-e Tang** (Kreutzmann), Pamir-i-tang (Schomberg), Pamir-i-Tang (OSM). "Tung" spelling not found. |
| Gujerab | Verified as Ghujerav (Kreutzmann), Ghujerab (Schomberg, testimony), Gujerav (Wikipedia). |
| Lupgar | Verified: Lupgar (Khan 2012), Lupghar (Kreutzmann, testimony), Lupghur, Loopghar. |
| Zardgarbin | **Not found as spelled.** Sources: Zardgarben (Kreutzmann), Zard-i-gar (Schomberg), Zerth garben (testimony), Zardgarbeen (OSM). |
| Abdullah Khan Maidan | **Not found** in any source consulted (only Mir Abdullah Khan as a person in testimony). Not entered. |
| Arbab Purin | Found as **Arbab-i-purien** ("the Headman's Ladder"), a steep nullah on the old Pamir route (Schomberg p. 55) — recorded in SA-ROU-0003, not as a pasture. |
| Shpodeen | Found as Ishpardin / Shipodin (Schomberg p. 138) and Shpodin (testimony) — entered as SA-VAL-0002. |
| Ghar Sabz | **Not found.** (Testimony mentions a viewpoint "Ghar Sar".) Not entered. |
| Boesam/Boisam Pass | Boesam (Kreutzmann, Schomberg), Boisum (OSM); "Boisam" not found. |
| Chafchingol Pass | OSM node 14429874501 "Chapchingol Pass" (ele 5255) only; no Shimshal-specific source → not entered (Z6 context). |
| Karun Pir | Verified (Schomberg); testimony "Qoroon/Qaroon pass" probably the same (unconfirmed). |
| Qachqar | **Not found.** |
| Momhil | Found as a pasture valley (Momhel, Kreutzmann; Momhil "summer pasture of the old woman", Schomberg) — not a pass. |

Other names found and entered: Shuijerab/Shujerab, Ganj-i-dur/Ganjdoor, Shuraghel, Sherelik (+ Shireen Iloq, Arab-a-Door, Rost-a-Door, Chap-a-Door, Ghorsuw, Sherbuloq), Quz/Kuz, Zarsunik, Malangutti/Malungodi/Mulungūtti, Yazghil, Shach Mirk/Shatchmerk, Shuijerab-i-dest Pass, Ferok-i-deor/Farukh-e-Deyor, Darband/Durband, Chikar/Chikhor, Raskam.
Names seen but not entered (insufficient context): Mandiqshlaq (huts in Ghujerav), Waraow and Gulchinwashk (passes in the polo legend), Okhar sar, Targeen, Peryen, Yarzeen, Waeen sar, Dut, Ziarat, Rech, Afdeghar, Cuk hot spring, Zhit Badav, South Mai Dur, Purien e ben/pasth furzin/Willudesh camps (OSM).

## 8. Gaps and needs for local verification
- Wakhi spellings: all toponyms are given as printed; a Shimshali speaker should confirm standard spellings and whether translation variants (Shuzerav, Shevjerab, Shevvert, Shur) denote Shuijerab/Shuwert.
- Watershed position of Shuwert; outflow of the pass lakes; local name of the lakes ("Shuvorth" unverified).
- Locations of Shuraghel, Sherelik/Shireen Iloq, Quz, Zarsunik, Mandiqshlaq; current use of Momhel, Malangutti, Yazghil, Braldu pastures.
- Authoritative KNP boundary map (gazette notification / WDPA polygon) to quantify Shimshal–KNP overlap.
- Seasonal calendar per pasture (beyond Shimshal Pamir/Ghujerav/Lupghar).

## 9. Suggested next steps
1. Obtain Butz 1996, Ali & Butz 2003 (IUCN Policy Matters 12 is often online), Butz & Cook 2011, Iturrizaga 2005 and the 2012 Shimshal Pamir Lakes paper through library access.
2. Request the SNT management plan / Fifteen-Year Vision from Shimshal Nature Trust.
3. Examine AMS U502 sheets (e.g. via UT Austin PCL) and Mason's 1926 map for historical toponyms; compare with Schomberg's appendix.
4. Fetch the WDPA KNP polygon (Protected Planet) for a defensible KNP overlay.
5. Ask a Shimshali collaborator to review the name table in §7.
