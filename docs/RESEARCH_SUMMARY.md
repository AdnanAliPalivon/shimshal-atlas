# Research Summary — Step 1 (Catalogue)

*Written 2026-12-14 at the end of the first catalogue pass. Numbers are in the generated
[Completion Report](CATALOGUE_REPORT.md); this document explains what they mean, what is uncertain,
and what should happen before the catalogue is used for design.*

## 1. What was done

- Seven research agents worked in parallel: flora, birds, other fauna, minerals & geology, geography & scope, peaks & glaciers, education. A media pass and two enrichment passes (plant and animal descriptions) followed. Integration and cross-checking were done centrally.
- Every entry carries an evidence level (1–5) and claim-level sources with locators. Source access is stated honestly (`full_text`, `abstract_only`, `cited_only`, …).
- Database work: GBIF (including eBird data via GBIF), iNaturalist, Randolph Glacier Inventory/GLIMS, OpenStreetMap, World Flora Online, Wikidata/Wikimedia Commons, GBIF's IUCN checklist.
- Validation (`scripts/validate.py`) checks identifiers, claim structure, source resolution, Level-1 support, duplicate names, sensitive-location precision, media licensing roles and GeoJSON.

## 2. The geographic scope

Shimshal is treated as the village **plus the community's territory** (c. 2,700 km² in published estimates), in seven zones: village (Z1), Shimshal Valley (Z2), Shimshal Pamir (Z3), other traditional grazing territories (Z4), surrounding mountains and glaciers (Z5), and context-only zones for adjacent Khunjerab National Park / neighbouring valleys (Z6) and the wider region (Z7). Details: [SCOPE.md](SCOPE.md).

Key scope facts and uncertainties:
- The territory **straddles the Indus–Tarim watershed** at the Shimshal Pass: the Pamir-i-Tang drains to the Hunza/Indus, while Shuwert and the Shimshal Braldu drain to the Shaksgam/Yarkand.
- **Khunjerab National Park overlap is unresolved.** Sources disagree on how much of Shimshal's pasture lies in the park and on the park's area (≈2,300 km² vs ≈4,455 km²); no authoritative boundary map was obtained. No KNP polygon is published in the atlas.
- **Ghujerav (Ghujerab)** is included as a Shimshali grazing territory (Z4) without taking a position on the court dispute with the Abgerchi villages.
- During integration the **Shimshal Braldu grazing grounds (Chikar/Chikor)** were confirmed as Z4; 1991 plant specimens from there were reclassified, moving 13 plant species from Level 4 to Level 2.

## 3. Headline findings by collection

**Flora.** The largest collection. Most confirmed records are herbarium specimens (notably the 1991 G. & S. Miehe collections from Shuwert, the Shimshal Pass, Shujerab and Zardgarben, plus 1920s Visser and 2018–19 Hazara University material) and two field surveys (Khan et al. 2012; Miehe et al. 1996). Vernacular plant names appear in sources, but **no source labels any name as Wakhi**, so none is recorded as Wakhi. **No lichen, liverwort or fungus record for Shimshal was found** — a major gap.

**Birds.** The 2012 Shimshal Pamir survey is the main Level 1 source, but its bird table appears to be **copied from a 2011 park-wide table** (same rows and typos; some July "wintering" statuses), so it is treated with caution and flagged. A 1995 Shimshal Natural Resources Program report provides **12 Wakhi bird names** (Level 3, for local confirmation). An eBird location that plots in the Pamir-i-Tang appears to be a generic "Khunjerab NP" point; confirming it could raise ~20 claims to Level 2.

**Mammals and other fauna.** Snow leopard, wolf, red fox, Himalayan ibex and blue sheep are confirmed; the 2023-24 Gilgit-Baltistan wildlife department survey counted **1,251 blue sheep and 269 ibex** in the Shimshal community hunting area. **Marco Polo sheep is held at Level 4**: published ungulate counts found none in the Shimshal zone, while the 2012 paper's introduction lists it for the area citing an unpublished WWF baseline — both are recorded as separate claims. No fish record exists, and no invertebrate is confirmed inside Shimshal.

**Minerals and geology.** **No gemstone occurrence in Shimshal was found in any accessible source.** Confirmed: placer gold and gold-bearing pyrite in river sediments (from an abstract), metamorphic minerals (chloritoid, andalusite, garnet — rock-forming, not gem material), and the rocks and formations of the North Karakoram terrane mapped through the valley (Casnedi & Nicora 1985; Zanchi & Gaetani 1994; Gaetani et al. 1995). No speculation about deposits or value is included.

**Peaks and glaciers.** Glaciers are anchored to the Randolph Glacier Inventory and peer-reviewed surge studies (Khurdopin surges 1979, 1999, 2017; Yazghil surge peaks 1990/1998/2006). Every glacier measurement carries its measurement date. Peaks are placed by first-hand mountaineering reports (American Alpine Journal, Himalayan Journal). No Wakhi names for peaks or glaciers were found in print.

**Pastures and places.** 12 pastures, plus passes, rivers, lakes, settlements and routes, built largely from Schomberg (1936), Knudsen (1999), Kreutzmann (2025), Steiner et al. (2018) and 35 published Shimshali oral testimonies. Four pastures are known only from testimony (Level 3). Several names suggested at the outset could not be found in any source and were **not** entered (Abdullah Khan Maidan, Ghar Sabz, Qachqar).

**Education.** 22 topics at three reading levels, each fact cited. Where no Shimshal-specific data exists (climate records, river discharge, glacier mass balance, bird migration timing), the explanations stay general and say so.

**Images.** Openly licensed images are linked (not redistributed) with creator, licence and attribution. Most are identification references photographed elsewhere. Local photographic evidence comes chiefly from **CC0 album pages of the 1925 Visser expedition** (Dutch National Archives) showing the Khurdopin, Virjerab, Yazghil and Malangutti glaciers, plus recent Commons photographs from the valley.

## 4. Conflicts preserved (not resolved)

- Shimshal Pamir lake area: **32 km²** (Khan et al. 2012) vs **≈28.5 ha** largest mapped water body (OpenStreetMap); the paper also places the lake north-*west* of the village (it is north-east) and gives a lake elevation above its own study-area maximum.
- 2012 survey date: July 2009 vs July 2010 (two papers on the same expedition).
- Khurdopin length (≈41 km in papers; 38.3 / 31.6 km in RGI 7.0 / 6.0) and surge classification (RGI 6.0 vs 7.0 vs Bhambri et al. 2017).
- Khurdopin surge year (1999 vs 2000 in different sources); historic flood years only second-hand.
- Peak heights (e.g. Momhil Sar 7,343 / 7,345 / 7,414 m).
- Village elevation (3,000 / 3,100 / 3,113 / ≈3,352 m).
- Juniper identity (*Juniperus excelsa* vs *J. semiglobosa* vs *J. turkestanica*).
- Doubtful identifications: Tibetan Lark, European vs Oriental Turtle Dove, Royle's vs Large-eared Pika, Royle's vs Silver Mountain Vole, the hare species.
- Dyke rock described as "ultrabasic" with ≈50% silica; the Sost anticline interpretation disputed.

## 5. Highest-value next steps

**Sources to obtain (library or author requests):**
1. Ali & Khan 2007, *Baseline survey of Shimshal Pamir Lake* (WWF-Pakistan Gilgit) — likely holds the full 58-species plant list and bird and mammal data.
2. Butz 1996 and other Butz papers; Knudsen 1999 (full); Shimshal Nature Trust *Fifteen-Year Vision and Management Plan*.
3. Iturrizaga 1997/2005, Hewitt & Liu 2010 (Khurdopin lake/flood history); Lund et al. 2023 (catchment); Bhambri 2017 supplement.
4. Zanchi & Gaetani 1994 map sheet; full texts of Zanchi 1993 and Alam et al. 2023.
5. Smith et al. 2004 (Hunza butterflies); Qureshi 2006 (KNP flora baseline).

**Checks that need a person in a browser** (blocked for automated access, not bypassed): Mindat Shimshal locality page; eBird hotspot L11363442; Peakbagger.

**Local verification with Shimshal residents** (see the Completion Report's list):
- All Wakhi names (birds, plants, places), spellings and referents — e.g. "Shuvorth" for the Pamir lake vs the pasture Shuwert; the reported swap of Kanjut Sar / Yukshin Gardan Sar; "Adver Sar".
- Present extent of grazing territories and seasonal calendar; pasture locations.
- Whether Marco Polo sheep still visit the Shimshal Pamir; kiang and brown bear reports.
- Local knowledge of fish, lichens/fungi (e.g. edible mushrooms), and gold washing or specimen collecting.

**Fieldwork that would most improve the catalogue:** spring/autumn waterbird counts at the Pamir lakes; lichen, moss and fungus collections; butterfly survey; documented photographs (with date and GPS) of species already listed, to convert Level 4 entries to Level 2.

## 6. Is the catalogue complete?

No. It is a **credible first inventory**, strongest for vascular plants, larger mammals, glaciers and geology, and weakest for invertebrates, fish, lichens/fungi, Wakhi terminology and seasonal data. Confirmed totals are reported only for Levels 1–2 and should be read as *documented so far*, not as the true biodiversity of Shimshal.

## 7. Paused work (to resume after Step 2)

- **Plant description enrichment** — general descriptions, identification and life form are filled for 78 of 282 vascular plants (flowering for 52); 204 plants and all 10 mosses remain without descriptions, and habitat/elevation are empty. Paused on 2026-12-14 because eFloras/Tropicos (Flora of Pakistan) sit behind bot checks (not bypassed) and World Flora Online was dropping connections. Resumable scripts: `scratchpad/flora-enrich/` (session-local; re-create if cleared). This affects descriptive text only — occurrence evidence and levels are complete.
