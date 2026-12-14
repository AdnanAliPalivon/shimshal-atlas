# Research log: peaks and glaciers (PEAKS & GLACIERS agent)

Date: 2026-12-14. Files: `data/geography/peaks.json` (SA-PEA-0001…0019), `data/geography/glaciers.json` (SA-GLA-0001…0011), `data/geojson/peaks-glaciers.geojson` (26 points), `data/sources/glaciers-peaks-sources.json` (S-GEO-0500…0546).

## Databases queried (exact queries)
- **RGI 7.0 via GLIMS GeoServer WFS** (`GLIMS:RGI2000-v7.0-G-14_south_asia_west_epsg3857`):
  - `CQL_FILTER=cenlat>35.95 AND cenlat<36.95 AND cenlon>74.85 AND cenlon<76.0 AND area_km2>15` (attributes only)
  - `CQL_FILTER=termlat>36.25 AND termlat<36.75 AND termlon>74.95 AND termlon<75.95 AND area_km2>2`
  - `CQL_FILTER=BBOX(the_geom,74.95,36.10,75.75,36.75,'EPSG:4326') AND area_km2>2` with geometry, `srsName=EPSG:4326` (128 outlines; used only for the proximity check below; outlines NOT published in the GeoJSON).
- **RGI 6.0 via GLIMS WFS** (`GLIMS:RGI_SouthAsiaWest`): `CENLAT 36.2–36.95, CENLON 74.85–76.0, AREA>3` (141 records) and `CENLAT 35.9–36.25, CENLON 75.0–76.0, AREA>20` (12 records).
- **Wikidata SPARQL** (`wikibase:box` 74.85,35.95 – 76.0,36.95; classes mountain Q8502 / glacier Q35666). Used only as a pointer to candidate names and approximate coordinates.
- **OpenAlex / Crossref / Europe PMC** for bibliographic metadata, abstracts and the Bhambri et al. (2017) full text (PMC5684366).
- **Overpass (OSM)**: failed (server at capacity); peakbagger.com blocked automated access (Cloudflare challenge – not bypassed); SummitPost, Wiley, ScienceDirect, Tandfonline, BioOne returned 403.

## Sources accessed vs. discovered
- Full text read (36): Steiner et al. 2018; Quincey & Luckman 2014; Bhambri et al. 2017; Rankl et al. 2014; Bazai et al. EGU22 abstract; NASA Earth Observatory 2017; peaklist.org ultras list; 20 American Alpine Journal reports (1960–2026); Himalayan Journal vols 22, 27, 31, 42, 48; Alpine Journal 1961 (Noyce) and 2007 (Griffin); Express Tribune 2011.
- Abstract only (4): Copland et al. 2011; Quincey et al. 2011; Hewitt & Liu 2010; Imran & Ahmad 2021.
- Metadata only (4): Iturrizaga 2005 (JAES), Iturrizaga 1997 (GeoJournal), Bazai et al. 2022 (GPC), Lund et al. 2023 (WRR – Shimshal catchment study, open access but blocked to automated fetch).
- Not accessed: Supplements of Bhambri 2017 and Rankl 2014 (per-glacier tables); Japan Alpine News #3 (2003); Wala orographic sketch maps; Soviet 1:100,000 sheets; Landsat/Sentinel scenes themselves (only scenes cited by papers are listed).

## How levels were assigned
- **Glaciers**: Level 1 when a named RGI record (authoritative inventory) and/or peer-reviewed paper places the glacier in the Shimshal system (Khurdopin, Virjerab, Yazghil, Malangutti, Momhil, Lupghar Yaz, Shuwert). Level 2 for features known only from first-hand expedition/outreach reports (Yukshin Gardan Glacier – NASA EO; East/West Joi-Dur – AAJ 2003). Braldu (Shaksgam side) is Z6 → Level 4.
- **Peaks**: Level 2 when a first-hand expedition report (AAJ/HJ/AJ) places the peak on a Shimshal-side glacier or approach (e.g. Yukshin Gardan Sar climbed from Yazghil; Pumari Chhish north ridge on the upper Yazghil; Distaghil Sar north face at the head of the Malangutti; Trivor/Momhil Sar from the Momhil valley; Karun Koh's SE glacier reached from Ziarat). Kanjut Sar is Level 2 on the basis of peaklist summit coordinates falling on the RGI 7.0 Khurdopin/Hispar boundary. Lupghar Sar is Level 5: its Shimshal attribution rests on Wikipedia/Wikidata coordinates plus the overlay.
- **Proximity check (derived, not published)**: planar distance from summit coordinates to RGI 7.0 outlines. Used as supporting evidence only; stated in each entry's notes.
- Expedition-report climbing claims are Level 2. Dates where the AAJ report does not print the year are marked "inferred from volume year".
- Coordinates: peaklist (Distaghil, Kunyang, Kanjut, Karun Kuh) and AAJ-printed coordinates (Virjerab Sar, Khurdopin Sar) are Level 2 "approximate"; Wikidata/Wikipedia values are Level 5 "uncertain". Glacier points = RGI 7.0 terminus points (reference location only).

## Conflicts preserved
- Khurdopin length: ~41 km (Quincey 2014; Steiner 2018) vs RGI 7.0 Lmax 38.3 km vs RGI 6.0 Lmax 31.6 km; Steiner also mentions a 25 km main tongue.
- Khurdopin 2017 lake: formed late April (Steiner) vs March (NASA EO); drained by 5 August (Steiner) vs 3 August (NASA EO).
- Surge status: RGI 6.0 SURGING=0 for Yazghil, Malangutti, Momhil, Shuwert vs RGI 7.0 surge_type=3 and Bhambri et al. 2017 (Yazghil ID 42, Momhil ID 41 surge-type).
- Heights: Momhil Sar 24,090 ft/7343 m (AAJ 1965, HJ 1966), 7345 m (AAJ 1989), 7,414 m (AAJ 2019); Trivor 25,370 ft (Noyce 1961) vs 7,728 m (AAJ 2024); Yazghil Dome South 7400 m (AAJ 1981, 1989) vs 7324 m (AJ 2007); Malangutti Sar c. 7025 m (AAJ 1986) vs 7207 m (Wikipedia, not used); Lupghar Sar: West summit highest (AAJ 1980) vs central quoted highest (AAJ 2019); Virjerab Sar 6,601/6,635/6,616 m; Khurdopin Sar 6,310/6,477/6,458 m.
- Yazghil Dome South first ascent: AAJ 1981 report implies 1980 season; Wikipedia says 1981.

## Candidates examined but not included
- Kunyang Chhish East (7400 m; first ascent 2013, Auer/Auer/Anthamatten per news): lies inside the Yazgil outline by pointer coordinates, but no primary source tying it to the Shimshal side was read.
- Yutmaru Sar (7283/7330 m): on the Hispar/Khurdopin outline boundary by pointer coordinates; climbing reports are Hispar-side only.
- Madhil Sar peaks, Corner Peak, Peak 6,247 m, Skirish Sar, Pozeve Sar, Shams Sar, Mashallah Sar, Chashkin Sar (Samina Peak), Mungarig-Sar (Lupjoi-Sar), Kuz-Sar, Halshamas-Sar, Chot-Pert group peaks: minor or ambiguously located; noted in sources.
- Glaciers: Madhil Glacier (flows SE into Malangutti, AAJ 1989), Shuijerab and East Shuijerab glaciers, Phurzin-i-Dur (AAJ 2003), Gharesa and Balt Bare (Hispar/Hunza side, out of scope), unnamed Ghujerab-side RGI glaciers incl. a Rankl et al. 2014 surge-type glacier at 36.730 N 75.219 E (drainage unknown).
- Kanjut Sar II: on the Hispar side by coordinates.

## Unresolved / gaps
- Iturrizaga (1997, 2005) and Hewitt & Liu (2010) – the core Shimshal glacier-lake histories – were not readable; the Khurdopin flood years (1901/1904, 1923, 1944, 1960) are second-hand (Level 4).
- Lund et al. 2023 should define the Shimshal catchment and its glacier cover – would settle membership of Lupghar Yaz, Shuwert and the bounding peaks.
- No Wakhi names for any peak or glacier were found in a printed source; none recorded. Several names end in Wakhi-looking elements (e.g. "Yaz", "Dur", "Sar") but no meanings are given.
- Reported local name swap Kanjut Sar / Yukshin Gardan Sar (Wikipedia only) and local name "Adver Sar" for Shimshal Whitehorn (SummitPost, not accessed) need local confirmation.
- Mingligh Sar vs. Mungarig-Sar (Lupjoi-Sar) identity unresolved; first ascent (1988, Nazir Sabir per Wikipedia) unsourced.
- Shimshal Mountaineering School founding year not found in a source read.
- Drainage of Shuwert and Joi-Dur glaciers (Shimshal vs Braldu/Shaksgam side) not verified.

## Next steps
1. Obtain Iturrizaga 1997/2005, Hewitt & Liu 2010, Bazai et al. 2022, Lund et al. 2023 (library access).
2. Read Bhambri 2017 Table S1 and Rankl 2014 supplement for per-glacier surge classes (Virjerab, Malangutti, Momhil).
3. Use Jerzy Wala's Karakoram sketch maps / Japanese Miyamori map for peak positions and heights; ask Shimshal informants for Wakhi names of glaciers and peaks.
4. Retrieve dated Landsat/Sentinel scenes for terminus histories of Yazghil, Malangutti and Momhil.

---

# Wave 2 (geo agent, 2026-12-14)

**New glaciers (5):** SA-GLA-0012 Shuijerab Glacier (L1: Kreutzmann 2025 Fig. 1 "Shuijerab Yaz" + RGI 7.0 RGI2000-v7.0-G-14-22339, unnamed in RGI, 39.99 km², 4,660–6,182 m, Lmax 10,987 m, surge_type 2, outline 1997-08-10; matched by OSM relation 17583965 centroid falling inside the outline); SA-GLA-0013 Mai Dur Yaz (L1, map label only); SA-GLA-0014 Gunj-e Dur glaciers (L2, AAJ 2018); SA-GLA-0015 Ghidims Glacier (L2, AJ 2023); SA-GLA-0016 West Virjerab glaciers (L2, AAJ 2026).

**New peaks (8):** SA-PEA-0020 Putput 5,029 m (L1; Schomberg + Kreutzmann), -0021 Ghim Ghim (L1; Schomberg), -0022 Showertsar (L1; Schomberg appendix; summit not identified), -0023 Yad Sar 6,015 m, -0024 Halshamas Sar / Peak 5,855 m, -0025 Harjoldur Sar (Peak 6104), -0026 Tumladen Sar 6,232 m, -0027 Koh-e-Brobar 6,008 m (all L2, first-hand reports). Plus pass SA-PSS-0009 Khurdopin Pass (L2; HJ 1988 + OSM).

**Enriched:** Yazghil Sar (now L1 via Kreutzmann map; OSM coordinates), Shimshal Whitehorn (names Odversal / Ardver Sar, L4 identification), Mingligh Sar (OSM "Mungalig Sar"), Distaghil Sar (testimony "Dastagir"; Schomberg meaning "the sheepfold in the hill"), Khurdopin Glacier (2017 ~1 km advance blocking Virjerab access, AAJ 2018).

**RGI 7.0 re-query** (GLIMS WFS, `cenlat 36.0–36.95, cenlon 74.85–76.05, area_km2>1`, 377 records): no further *named* glaciers draining to Shimshal beyond those already entered. Several large unnamed outlines on the Pamir/Braldu side (e.g. G075772E36156N 36.5 km², G075638E36616N 25.9 km², G075664E36371N 11.4 km²) remain unentered because no name or Shimshal-specific source was found.

**Gaps:** Wala's sketch maps (cited by AAJ 2023/2026) not seen; Japan Alpine News (2002 Shuijerab/Halshamas attempt) not seen; SummitPost Harjoldur Sar page not read; summit coordinates for Tumladen Sar uncertain (printed for "lower Peak 48").
