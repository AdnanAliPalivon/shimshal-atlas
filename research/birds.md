# Birds — research log (Shimshal Atlas)

Agent: BIRDS research agent. Date of work: 2026-12-14.
Files: `data/fauna/birds.json` (SA-BRD-0001…0084), `data/sources/birds-sources.json` (S-FAU-0001…0022), `data/taxonomy/birds-synonyms.json`.

## Taxonomy
Accepted names, English names, order/family and global breeding/non-breeding ranges follow the **IOC World Bird List v15.2** (2026, doi:10.14344/IOC.ML.15.2; S-FAU-0019), read from `IOC_Names_File_Plus-15.2.xlsx`. All entries are rank `species`; subspecies mentioned in sources (M. alba personata, L. excubitor pallidirostris, M. maxima holdereri, A. nisus melaschistos) are recorded as claims or synonyms, not as separate entries. Names that sources use differently (old genera, misspellings, splits/lumps) are listed in `birds-synonyms.json`. Notable cases:
- *Oriolus oriolus* in the surveys → **O. kundoo** (IOC split; kundoo is the breeding oriole of northern Pakistan).
- *Phylloscopus collybita* ("Eurasian Chiffchaff", status "Wintering" in a July survey) → assigned to **P. sindianus** (Mountain Chiffchaff, the breeding form), with those claims held at Level 5. The Level 2 evidence for P. sindianus is an eBird record from 2006.
- *Sylvia curruca* → **Curruca curruca** (IOC 15.2 tentatively lumps Hume's Whitethroat *althaea* here).
- *Chaimarrornis leucocephalus* → **Phoenicurus leucocephalus**. *Porzana pusilla* → **Zapornia pusilla**. *Anas clypeata* → **Spatula clypeata**.
IUCN categories were read from GBIF's species API (S-FAU-0020). Assessment years were not returned, so `iucn_assessed` is null.

## Sources accessed
| ID | Source | Access |
|---|---|---|
| S-FAU-0001 | Khan, B. et al. 2012, Rec. Zool. Surv. Pakistan 21:1–9. The starting paper. PDF of the whole 2012 volume from zsp.gov.pk | full_text |
| S-FAU-0002 | Qureshi et al. 2011, Pak. J. Bot. 43(2):849–861 (KNP survey, May–June 2006) | full_text |
| S-FAU-0003 | Khan, W.A., Khan, B. & Iqbal 2012, Pak. J. Zool. 44(6):1462–1464 (Tibetan Lark) | full_text |
| S-FAU-0004 | Shimshal Natural Resources Program 2nd Annual Report (1995), Wakhi bird lists, transl. J. Mock (mockandoneil.com) | full_text |
| S-FAU-0005/6/8/9 | GBIF datasets: eBird EOD, iNaturalist RG, GalliForm, BirdMap GPS | database_query |
| S-FAU-0007 | iNaturalist API | database_query |
| S-FAU-0017 | Avibase checklist, Khunjerab NP | full_text (context) |
| S-FAU-0018 | xeno-canto search | database_query |
| S-FAU-0019 | IOC v15.2 | full_text |
| S-FAU-0020 | GBIF species API (IUCN) | database_query |
| S-FAU-0021 | English Wikipedia species articles (general sex and plumage attributes only) | full_text |
| S-FAU-0016 | Pakistan Wildlife Foundation web note on the "Tibetan Lark" | abstract_only (search excerpt only; the page now has no text and there is no Wayback copy) |

Discovered but not accessed (`cited_only`): Ali & Khan 2007, *Baseline survey of Shimshal Pamir Lake* (WWF-Pakistan, 32 pp.; S-FAU-0010; this is the key missing Shimshal-specific source, not found online); Roberts 1991/1992 *Birds of Pakistan* (S-FAU-0011/0012); Khan, W.A. 2006, *Wildlife survey of KNP* (S-FAU-0013); Blumstein 1996, *Ecotourist's guide to KNP*, 86 bird species (S-FAU-0014); Khan, A.A. 1996, *KNP management plan*, 87 species (S-FAU-0015); Grimmett et al. 2008 (S-FAU-0022).

## Database queries (all 2026-12-14)
- GBIF: `https://api.gbif.org/v1/occurrence/search?decimalLatitude=36.20,36.95&decimalLongitude=74.85,76.00&classKey=212` (paged, 300 per page). This returned 2,552 records, 206 species: eBird 2,464; iNaturalist 60; BirdMap 11; GalliForm 10; Observation.org 5; naturgucker 2.
- iNaturalist: `/v1/observations?nelat=36.95&nelng=76.0&swlat=36.2&swlng=74.85&iconic_taxa=Aves&per_page=200` returned 63 observations.
- xeno-canto: `box:36.2,74.85,36.95,76.0` and `loc:shimshal` returned **no recordings**. Species pages were checked (HTTP 200) and linked in `attributes.calls` as general references only.
- eBird hotspot pages (ebird.org/hotspot/L…) returned a bot-check page, and the eBird API needs a key. Neither was bypassed, so **eBird location names are unknown**.
- OSM Nominatim: Shimshal village 36.437 N 75.317 E; Shimshal Pass (saddle) 36.434 N 75.688 E; Pamir-i-Tang river 36.479 N 75.640 E; Passu 36.466 N 74.894 E.

## Zone assignment of database records
- **In scope (used as Level 2):** eBird L51922755 (36.437 N 75.324 E, Shimshal village, Z1; checklist S269038369, 20 Aug 2025, 16 spp.); L25765229 (36.431 N 75.401 E, upper valley, Z2; 8 Jul 2023); L26230287 (36.437 N 75.684 E, Shimshal Pass, Z3; 16 Jul 2023); L16675471 (36.493 N 75.106 E, lower Shimshal valley road, Z2; 2 Jun 2006); iNaturalist 229230403 and 229230720 (36.387 N 75.407 E, ±450–500 m, Z2; Jul 2024); GalliForm Snow Partridge "Shimshal Valley" (via Roberts); BirdMap Osprey GPS fix at 36.50 N 75.84 E (east of the pass, Z3/Z4, needs checking against the refined scope map).
- **Generic locations (Level 5):** eBird **L11363442** (36.492 N 75.585 E; 7 observers, 2006–2025) and **L28744466** / iNaturalist pins at 36.5034 N 75.6206 E. The coordinates fall in Shimshal's Pamir-i-Tang valley, but: (a) the iNaturalist records at the same coordinates carry the place guess "Khunjerab National Park, Khunjerab"; (b) the same observer posted records from Borit Lake on the same days; (c) L11363442's unusual species (Ground Tit, Red Crossbill, Plumbeous Redstart, Black-winged Snowfinch) match the Avibase KNP checklist. **Inference:** this is a generic "Khunjerab National Park" point, and the true localities are unknown. If someone with eBird access confirms the hotspot name and position, these claims could move up to Level 2.
- **Z6 (Level 4 at most):** everything at lat ≥ 36.75 (Khunjerab valley and pass), the Passu–Borit Lake–Hussaini cluster around 36.39–36.52 N, 74.85–74.90 E, the Sost/Khyber area (36.6 N, 74.85 E), and eBird L1301596 (36.56 N 75.01 E, lower Ghujerab/Khunjerab side, 2000).
- **Excluded:** iNaturalist 241625837 (*Carduelis caniceps*, uncertainty 15.6 km, centroid in the lower Shimshal valley but the circle includes Passu). Osprey fixes in China and on the Braldu side were mentioned in notes only.

## How levels were assigned
- **Level 1:** species in S-FAU-0001 Table 2 (Shimshal valley to Shimshal Pamir, 12–27 Jul 2010, with counts) and S-FAU-0002 Table 5 rows naming Shimshal (May–June 2006).
- **Important caveat:** S-FAU-0001 Table 2 reproduces S-FAU-0002's KNP-wide Table 3 **row for row, including the same typographical errors** (e.g. "Motcilla alba", "Accipter nisus", "Cucliformes"). The changes are that Tibetan Lark was inserted, Radde's Accentor and Oriental Hawk Cuckoo were dropped, and four species were appended. The template was reused, so attribution rests on the counts reported for 2010. Some statuses are impossible in July ("Wintering" Desert Wheatear and chiffchaff). Most birds were identified without binoculars. Level 1 was kept for plausible species, with notes. It was downgraded to **Level 5** where the identification is specifically doubtful:
  - **Tibetan Lark**: an undocumented first national record. The description is not diagnostic, dates conflict (abstract July 2009 vs text 26 July 2010, while the paper was "received 11 June 2010"), and flock size conflicts (5 vs 8).
  - **European Turtle Dove** (VU): probably Oriental Turtle Dove, which is recorded in Shimshal in 2023 and 2025.
  - **Olive-backed Pipit**: the same pipit is called *A. novaeseelandiae* in 2011 and *A. hodgsoni* in 2012.
  - Little Stint (47 in July) and Common Moorhen (the 2011 paper places it at Dhee, not Shimshal) were kept at Level 1 but flagged.
- **Level 2:** in-scope eBird and iNaturalist records, the GalliForm record citing Roberts, and the GPS track.
- **Level 3:** the Shimshal community list of 1995 (S-FAU-0004). This gives Level 3 occurrence and Wakhi-name claims for 13 species, and is the only evidence for Griffon Vulture (tazqara).
- **Level 4:** species with no Shimshal evidence that are recorded in Z6, included only when there was a specific reason. Reasons were a record pinned in Shimshal at the generic KNP point, an unsupported statement about Shimshal Pamir waterbirds in S-FAU-0001 (p. 2), or (for Tibetan Snowcock) records at Khunjerab Pass plus matching habitat.
- **Level 5:** generic-point records with no Z6 record (Red Crossbill, White-throated Dipper, Great Grey Shrike, Rock Sparrow, Black-winged Snowfinch); Marbled Duck (named in the S-FAU-0001 introduction only); and the doubtful identifications above.

## Wakhi names (all Level 3; need confirmation by Wakhi speakers)
These come from S-FAU-0004 with the source's own English glosses: yirgot (Bearded Vulture), kirgus (Himalayan Griffon), tazqara (Eurasian Griffon), dunglik (grey heron; also used for crane), chilbobuk (hoopoe), kirzhepch (magpie), bospur (golden eagle), chukar (chukor), khirz ("ram chukor"), qarting (snow partridge), shend (raven), qarga (chough, species not specified).
- Assigning *khirz* to Himalayan Snowcock is an inference: "ram chukor" is a regional name for snowcocks.
- Names in the source that could not be matched to a species were not entered: e.g. tapinisht (birds in general), batbat (goose), yoch (duck), qrich (falcon), bos (medium raptors), kim (owl), liboy (starling), sheed (lark/finch), tsus (thrushes and pipits), legleg/tarnai (cranes), and zharzh wingus ("possibly a dipper, seen in Shimshal Pamir").

## Conflicts preserved
- Bearded Vulture and Himalayan Griffon: "Resident" in S-FAU-0001 vs "migratory" in the community list.
- Tibetan Lark dates and counts.
- Common Moorhen locality.
- The pipit identity.
- S-FAU-0003 says Khan (2006) and Qureshi et al. (2011) "reported 40 bird species from Shimshal", but Qureshi et al.'s list is KNP-wide.

## Sensitive locations
Bearded Vulture, Himalayan Vulture, Griffon Vulture and Golden Eagle are set to `sensitive_location: true`. Their record coordinates in claim notes are rounded to 0.1°, and no nest sites are published. No GeoJSON was produced.

## Gaps and next steps
1. Obtain Ali & Khan 2007 (WWF-Pakistan Gilgit), Khan W.A. 2006, Blumstein 1996 and Roberts 1991/92 (Shimshal mentions, e.g. Snow Partridge).
2. Confirm the name and location of eBird hotspot L11363442 (needs an eBird login or API key). This could raise ~20 claims to Level 2.
3. Field-verify the doubtful records (Tibetan Lark, turtle dove, pipit, Little Stint, Moorhen) and record Shimshal Pamir waterbirds in spring/autumn passage, because no waterfowl count exists for the lakes.
4. Confirm the Wakhi names and their species with Shimshal residents.
5. Seasonality in Shimshal is known almost only from one July survey and a few summer and winter checklists. Breeding evidence (nests, juveniles) is absent for every species.
6. General descriptive attributes (habitat, identification, breeding biology) are mostly left null; sex and plumage notes (46 of 84 species) come from Wikipedia and should be checked against a field guide. Wikipedia rate-limited the fetch: 14 species were not retrieved, others had no usable text, and Myophonus was skipped because the Wikipedia article follows a different species concept.

## Enrichment pass (general attributes, 2026-12-14)
- Filled general (non-Shimshal) attributes for 83 of 84 birds: description 83, identification 76, habitat 79, diet 71, breeding 67, migration 66, size 61, behaviour 55, weight 43, elevation_m 24 (each with `elevation_note` naming the region), ecological_importance 17, sex_differences 13, seasonal_plumage 9. Existing values, claims, seasonality and `distribution_shimshal` were not touched; filled fields were removed from `missing`.
- Sources: Animal Diversity Web species accounts for 24 species (S-FAU-1000 to S-FAU-1035 range, see `fauna-sources.json`; ADW accounts are species-wide and often based on European/North American populations). Wikipedia (last resort; S-FAU-0021, with article URL + revision ID in `attributes.wikipedia_article`, fetched by revision via the MediaWiki API with 3 s spacing and back-off on 429) for the rest.
- Not accessible: BirdLife DataZone factsheets (Vercel bot checkpoint, not bypassed), eBird species pages (bot check), IUCN Red List pages (JS/API key). HBW/Birds of the World is paywalled.
- Gaps: *Myophonus caeruleus* left empty (Wikipedia article covers only the split Chinese whistling thrush). Thin stub-based entries: *Leucosticte brandti*, *Phylloscopus sindianus*, *Trochalopteron lineatum*, *Himantopus himantopus*, *Melanocorypha maxima*, *Montifringilla adamsi*. Two ADW figures judged erroneous were not used (cuckoo weight in text, grey heron weight). All text should be checked against a regional field guide (e.g. Grimmett et al.).

## Wave 2 (2026-12-14)

### Queries
- **GBIF, revised box** (36.00–36.95 N, 74.85–76.05 E, class Aves): 2,577 records, 208 species (S-FAU-2003). **No new record falls inside Z1–Z5.** The additions compared with wave 1 were not usable for Shimshal:
  - 36.0358 N 75.0092 E "Northern Areas" (2022-10-29; GBIF 4056798942, 4056847914, 4459371961, 4885379578) is a generic point.
  - MCZ specimens of 1873–1880 at 36.0 N 75.0 E carry "[no specific locality data]".
  - Osprey GPS fixes 3765650646 and 3765651623 (36.12 N 75.86 E; 36.03 N 75.81 E) are on the Braldu/Shaksgam side, outside the grazing land. 3765859358 (36.747 N 75.949 E) is a migration fix and was not used.
- **Uncited eBird checklist at location L1301596** (36.5626 N 75.0092 E, 2000-05-30; lower Ghujerab–Khunjerab confluence area, Z6). It holds 8 species that are new to the catalogue, plus 11 species already listed. It was used for Level 4 claims only.
- **Khunjerab valley and pass** (lat ≥ 36.75, Z6): records of a further 18 species. **Passu–Sost** (Z6) records were used as supporting context.
- **iNaturalist** re-query (same box): 74 observations, nothing new. Gyps himalayensis 147896575 (32 km uncertainty) and Carduelis caniceps 241625837 (15.6 km) stay excluded.
- **Literature:**
  - OpenAlex "Shimshal" (410 works): no new bird paper.
  - Web searches (surveys, camera traps, Pamir Times, Dawn): nothing new.
  - Snow Leopard Foundation "Flagship species of Pamir" PDF: mammals only.
  - Two new usable sources:
    - **S-FAU-2000**, Ahmed et al. 2025 (PJZ 57(6)): KNP point counts 2021–23, Table II, 51 species. There are no localities inside the park, so this is context only, at most Level 4.
    - **S-FAU-2001**, Baker, *Fauna of British India, Birds*, 2nd ed., vols I–VI (archive.org OCR). Full-text search found no mention of Shimshal or Khunjerab. Used for regional elevations, nests and habits. Figures in feet were converted to metres and flagged as "1920s account".
  - **S-FAU-2002** (naturgucker via GBIF): White-winged Snowfinch at "Khunjerab Pass", 1992.

### New species (26, all Level 4; SA-BRD-0085–0110)
- **Recorded at L1301596 (lower Ghujerab, 2000):**
  - Cinereous Vulture (NT; marked sensitive)
  - Alpine Accentor
  - Rufous-breasted Accentor
  - Rosy Pipit
  - Tree Pipit
  - White-browed Tit-warbler
  - Pied Wheatear
  - White-capped Bunting
- **Khunjerab valley or pass:**
  - Altai Accentor
  - Northern Wheatear
  - Isabelline Wheatear
  - Ruddy Shelduck
  - White-winged Snowfinch
  - Hill Pigeon
  - Mongolian Finch
  - Eversmann's Redstart
  - Hume's Leaf Warbler
  - Sulphur-bellied Warbler
  - Red-breasted Flycatcher
  - European Roller
  - Booted Eagle (sensitive)
  - Peregrine Falcon (sensitive)
  - Eurasian Skylark
  - Barn Swallow
  - Eurasian Chaffinch
  - Cinereous Tit
- **Reason for inclusion:** each species has a Z6 record next to Shimshal's grazing land, and habitat or elevation matching Shimshal. Each entry states its reason in `attributes.inclusion_reason`. No new species reached Level 1–3.
- **Not added:**
  - Passu-only waterbirds and vagrants (e.g. Eurasian Collared Dove).
  - KNP-only species from Ahmed et al. that look doubtful for the park, such as Gull-billed Tern, Black-crowned Night Heron and Spanish Sparrow.
  - Radde's Accentor and Oriental Hawk Cuckoo (S-FAU-0002, Z6 localities, doubtful).

### Enrichment
- Empty attributes of the 84 existing entries were filled from Wikipedia (S-FAU-0021), ADW and Baker (S-FAU-2001). 139 fields were filled in 71 entries.
- Missing counts before → after:

| Attribute | Before | After |
|---|---|---|
| ecological_importance | 67 | 8 |
| elevation_m | 59 | 33 |
| behaviour | 29 | 7 |
| migration | 18 | 10 |
| breeding | 17 | 8 |
| diet | 13 | 8 |
| size | 23 | 17 |
| habitat | 5 | 3 |
| description | 1 | 0 |

- Source names were removed from attribute text. Historical figures are now marked "(1920s account)", and sources stay in `general_sources`.
- All 110 entries now have `summary_plain`. Summaries were checked against each record, and unsupported details were removed (e.g. "most common bird in 2010" became the count reported).
- 21 synonyms were added: Baker-era names, each checked in the OCR text, and *Oriolus oriolus* from S-FAU-2000.

### Gaps
- Weight (41 existing entries) and seasonality in Shimshal (30) are still empty. Shimshal-specific phenology needs local observation.
- Still unobtained: Ali & Khan 2007 (WWF-P), Roberts 1991–92 (Google Books quota and bot checks), and the eBird hotspot pages (location names unknown).
- The Wikimedia Commons search for Shimshal bird photos was not completed because of rate limits.
- Wikipedia's Myophonus caeruleus article now covers the split "Chinese whistling thrush". The Baker temminckii account was used instead.
- Sulphur-bellied Warbler and Black-winged Snowfinch have only stub articles, so their attributes stay sparse.
