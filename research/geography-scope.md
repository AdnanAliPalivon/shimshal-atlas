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

---

# Wave 2 (geo agent, 2026-12-14)

## What was added
- **34 new settlement entries** (SA-SET-0006 … SA-SET-0039): seasonal pasture settlements and camps of the Shimshal Pamir, the Braldu/Shaksgam winter grounds, the Pamir-i-Tang route, the Yazghil–Khurdopin side and Ghujerav.
- **3 new passes** (SA-PSS-0007 Spodeen/Ishpardin, -0008 Mai Dur, -0009 Khurdopin Pass), **4 new water features** (SA-LAK-0003 Boesam Pass lake; -0004 Malangutti hot spring "Cuk"; -0005 Pamir-i-Tang warm-spring grotto; -0006 Norisho Kook spring), **1 valley** (SA-VAL-0003 Mai Dur).
- Enrichment of 26 existing entries (37 new claims): elevations from Kreutzmann's map for Shimshal village, Shuijerab, Zardgarben, Zardgarben/Shatchmerk/Boesam/Shimshal passes, Kuz; locations for Shuraghel, Sherelik (Sher-a Lik, Shirinlokh), Ganj-i-dur (Gunjidur), Kuz; seasonal calendar for the Pamir (Fig. 2); Chinese-control period 1946–49/1951–63 "according to local sources"; route stage lists for the old and new Pamir routes and the Braldu migration route.
- `summary_plain` (2–3 short sentences, no citations) on every geography, mineral and rock entry (171 entries).
- 8 new point features in `data/geojson/geography-features.geojson` with `source` and `licence` per feature (OSM points ODbL; RGI terminus CC BY 4.0; AAJ-printed peak coordinates).

## Key source: Kreutzmann (2025) Figures 1 and 2 (S-GEO-0001)
Wave 1 used Kreutzmann's text but not the place names on his figures. The PDF figures are raster images; they were rendered at 250–700 dpi (`pdftoppm`) and read visually. Fig. 1 (p. 16, "after Kreutzmann 2015: 481") marks ~40 named pasture settlements/camps, passes with heights and the yak / sheep-goat migration routes; Fig. 2 (p. 18, "after Kreutzmann 2015: 188") is an altitude-by-month chart of flock movements with stage names. Only clearly legible numbers were used; Gozkhun's map height is partly illegible, so the chart value (c. 3,750–3,770 m) is given as approximate. Small heights on the north-east part of the map (Sher-a Lik, Khor-e Sar, Sher Bulak) were illegible; chart values used instead where available. No coordinates were derived from the map (no georeferencing).

**Levels:** a label on Kreutzmann's published map with the legend symbol "pasture settlement and camp" was treated as Level 1 (scholarly, full text). Identifications between his names and testimony/Schomberg names (e.g. Sherkhun ↔ "Shev Khon", Sar-i Laksh ↔ "Sher Lakhash", Bichboi ↔ "Bochboya sar", Qomush ↔ Schomberg's "Kámush", Khor-e Sar ↔ "Kor-i-sar") are Level 4 claims (`name_identification`). OSM camp nodes (Garsar, pasth furzin, Purien e ben, Chikhor) are Level 2 and supply the only coordinates.

## Other sources used (new IDs S-GEO-0600 … 0605)
| ID | Source | Access | Used for |
|---|---|---|---|
| S-GEO-0600 | Venables 1988, HJ 44 "Picnic on a glacier" | full_text | Khurdopin Pass (c. 5,750 m; 1939 Shipton; first crossing by two Canadians 47 years later) |
| S-GEO-0601 | Seers 2018, AAJ "Peaks around Boesam Pass" | full_text | Boesam Pass height; Koh-e-Brobar; 2017 Khurdopin advance |
| S-GEO-0602 | Hurndall Smith 2023, AJ 127 "Yawash Sar I" (PDF, pdftotext) | full_text | Mandikshlakh (4,129 m), West Ghidims glacier, Boisum pass |
| S-GEO-0603 | Davidson 2018, AAJ "Yad Sar and Peak 5,855m" | full_text | Gunj-e Dur glaciers, Yad Sar, Halshamas Sar, Shuijerab Glacier |
| S-GEO-0604 | Rodzynkiewicz 2026, AAJ "Tumladen Sar" | full_text | West Virjerab glaciers, Tumladen Sar |
| S-GEO-0605 | Mount Everest Foundation, Virjerab 2015 summary | full_text (summary page only) | Harjoldur Sar (Peak 6104) |
Re-mined (already registered): Schomberg 1936 (S-GEO-0003) narrative and place-name appendix (hot springs pp. 36 and 194; Chikar, Ghoskhun, Darband/Jang-i-dur, Phurzin-i-dasht, Mai Dur, Ishpardin Pass, Put Put, Ghim Ghim, Showertsar); Mountain Voices transcripts (S-GEO-0002), searched with a script that returns PAKISTAN number, id and section; OSM Overpass (S-GEO-0007), re-queried 2026-12-14 for all named nodes and named natural/waterway/place ways in 36.00–36.95 N, 74.85–76.05 E (`out tags center`).

Testimony locators in Wave 2 give PAKISTAN number, id and section only (no narrator names).

## Scope notes for the scope owner
- **Furzin-e Dasht** (Braldu–Shaksgam confluence) is assigned Z4 because Kreutzmann maps it as a Shimshal pasture settlement on the yak route; SCOPE.md currently lists the confluence as Z6 context.
- **Kuz (SA-PAS-0011)** moved Z3 → Z4: Kreutzmann places it in the Braldu valley below Chikor.
- Ghorjerav, Sher Bulak, Khor-e Sar, Sher-a Lik lie along the Shaksgam on the Pakistan side of the 1963–65 boundary (Z4 per SCOPE "winter yak pastures towards the Chinese border").

## Conflicts preserved (new)
- Shimshal Pass height: add 4,726 m (Kreutzmann map) to 4,846 / 4,735 / 4,700 m.
- Shatchmerk Pass 4,621 m (Kreutzmann) vs c. 4,407 m (Schomberg); Boesam Pass 5,090 m (Kreutzmann) / ca 5,000 m (AAJ 2018, AJ 2023) vs c. 4,785 m (Schomberg).
- Shimshal village 3,080 m (Kreutzmann map) vs 3,000 m (his text) and earlier values.
- Shuijerab 4,350 m (Kreutzmann) vs 13,620 ft ≈ 4,151 m (Schomberg).
- "Rech": Kreutzmann maps it east of the Khurdopin snout; one testimony implies a Rech west of the village. Possibly two places.
- Spodeen Pass (Kreutzmann: between Spodeen and Zardgarben) vs Schomberg's Ishpardin Pass (Ishpardin → South Mai Dur): may be different passes.

## Names still needing a Shimshali reader
Spellings of all Fig. 1 names (Wuljo, Buch Pol, Bichboi, Shtür Qomush, Lamars Keshk, Baruchit Gaz, Cheng Cheng, Past Jilga, Chashkin, Bipardapert, Yazian); whether "Past/Wuch Furzeen" mean lower/upper birch grove; Odversal/Ardver Sar = Shimshal Whitehorn?; Showertsar = which summit?; what "Abdullah Khan Maidan" and "Norisho Kook" commemorate (not assumed).

## Not entered (and why)
- Ziarat / shrine of Shams-i-Tabriz (Schomberg pp. 34–35; testimony; OSM hamlet node 772484612): a sacred site, left for the culture agent.
- Kut Dūr-i-Dasht (OSM hamlet node 772503880) — possibly Schomberg's "Kut-i-dur" above the Mulungutti glacier; unconfirmed.
- Dikut gorge and bridge, Murad Shipurgah (Schomberg pp. 32–33): minor route features.
- Yarzeen/Ween (Fig. 1 labels on the old route) recorded inside SA-ROU-0003 only.
- OSM-only peaks (Ambarin Sar, Sirkish Sar, Chapchingal Sar) and OSM glaciers whose drainage into Shimshal is unclear (Abdegar Dur, South Lupghur — the latter lies inside the Gharesa outline, Hunza side).
- Peaks named after living private individuals in a 2018 report (not entered).
