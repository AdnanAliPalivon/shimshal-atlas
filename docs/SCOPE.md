# Geographical Research Scope (refined, v2 — 2026-12-14)

> Status: **refined research definition**, based on the geography research in `research/geography-scope.md`.
> Boundaries here are **research boundaries**, not administrative, tenure or ecological boundaries, and take no
> position on the Shimshal–Abgerchi (Ghujerav) dispute, the Khunjerab National Park boundary, or the China–Pakistan /
> Kashmir boundary questions. Source IDs (`S-GEO-…`) refer to `data/sources/geography-sources.json`;
> entry IDs (`SA-…`) to `data/geography/*.json`.

Shimshal must not be equated with all of Hunza, Gilgit-Baltistan, the Karakoram or Khunjerab National Park (KNP).
Every record is assigned a `scope_zone`. Records from Z6/Z7 support **at most Level 4** for Shimshal.

## What "Shimshal" means in this atlas

Shimshal is a Wakhi-speaking village (a cluster of hamlets — Shimshal Centre, Khizirabad, Aminabad, Farmanabad —
S-GEO-0005 p. 86) at c. 3,000–3,350 m in the upper Shimshal valley (Gojal, Hunza District), and the community's
territory: the Shimshal River valley from the Hunza River confluence near Passu to the Virjerab/Khurdopin glaciers,
its side valleys, the Shimshal Pamir across the Shimshal Pass, and outlying grazing grounds (Ghujerav/Ghujerab,
the Braldu side). Published estimates put the territory / pasturelands at **c. 2,700 km²** (Butz 1996 via
S-GEO-0001 p. 17; S-GEO-0004 p. 12; community testimony S-GEO-0002). Two facts shape the zoning:

1. **The territory straddles the Indus–Tarim watershed.** The Shimshal Pass is a grassy saddle on the divide
   (S-GEO-0003 pp. 49, 60). The Pamir-i-Tang drains west to the Shimshal River → Hunza → Indus; the far side drains
   via the Shimshal Braldu → Shaksgam → Yarkand (Tarim basin) (S-GEO-0003 pp. 60–65; OSM S-GEO-0007). The highest
   pasture settlement, **Shuwert (c. 4,600 m)**, lies on the Braldu (Tarim) side of the pass (Schomberg's route
   description plus OSM positions; needs field confirmation).
2. **Grazing territory extends beyond the valley and overlaps protected/disputed land.** Ghujerav (Ghujerab) is a
   Shimshal pasture valley reached over the Boesam Pass, draining to the Khunjerab River; its use is contested in
   court by the Abgerchi villages (S-GEO-0001 p. 27). Large parts of Shimshal's pastures were included in KNP
   (est. 1975, c. 2,300 km²); estimates of the overlap differ ("two-thirds of KNP is Shimshal territory",
   S-GEO-0005 p. 12; pastures "extending from the KNP's western boundary eastward towards the Chinese border",
   S-GEO-0004 p. 12). No authoritative KNP boundary map was obtained; the OpenStreetMap KNP polygon
   (relation 17100149) is internally inconsistent and **was not used**.

## Zones

| Zone | Name | Included (examples, with atlas entries) | Defining features | Key evidence | Confidence |
|---|---|---|---|---|---|
| `Z1` | Shimshal village and its cultivated land | Hamlets of Shimshal (SA-SET-0001), irrigated fields, channels and village pens (SA-ECO-0001) | Permanent settlement; c. 300 ha irrigated cropland at c. 3,000–3,300 m; one crop/year | S-GEO-0001 pp. 15–17; S-GEO-0004 p. 12; S-GEO-0005 p. 86; OSM node 737315377 | **Confirmed** (existence, location). Exact cultivated-land outline **needs local verification**; elevation figures conflict (3,000 / 3,100 / 3,113 / ~3,352 m). |
| `Z2` | Shimshal Valley | Shimshal River (SA-RIV-0001) from the Hunza confluence (≈36.49 N, 74.89 E) upstream past the village to the Khurdopin/Virjerab glacier snouts (≈36.34 N, 75.47–75.53 E); side valleys Lupghar (SA-PAS-0003), Malangutti (SA-PAS-0005), Momhel (SA-PAS-0006), Yazghil (SA-PAS-0007), Zardgarben (SA-PAS-0004), Ishpardin/Shipodin (SA-VAL-0002), lower Pamir-i-Tang (SA-RIV-0002); road and old footpath (SA-ROU-0001/0002); old Pamir route and passes (SA-ROU-0003, SA-PSS-0003/0004); Karun Pir rim pass (SA-PSS-0006); Khurdopin ice-dammed lake (SA-LAK-0002) | Indus-side valley of the Shimshal River; arid gorge with glacier-fed tributaries; recurrent glacier-dam outburst floods | S-GEO-0003; S-GEO-0006; S-GEO-0001; OSM | **Confirmed** for the river corridor and named side valleys. Lateral limits (ridge crests) **approximate**. |
| `Z3` | Shimshal Pamir | Upper Pamir-i-Tang, Shimshal Pass (SA-PSS-0001), the pass lakes (SA-LAK-0001), Shuijerab (SA-SET-0002), Shuwert (SA-SET-0003), Ganj-i-dur (SA-PAS-0008), Shuraghel (SA-PAS-0009), Quz/Kuz (SA-PAS-0011), Zarsunik (SA-PAS-0012), Shuijerab-i-dest Pass (SA-PSS-0002); the pasture complex SA-PAS-0001 | High pasture plateau/meadows (c. 4,100–4,850 m) on **both sides** of the Indus–Tarim divide around the Shimshal Pass; main summer pastures; two lakes below the pass crest | S-GEO-0001 pp. 17–25; S-GEO-0003 pp. 56–62; S-GEO-0002 testimonies; OSM | Core places **confirmed**; outer limit of "the Pamir" as used locally **approximate / needs local verification** (especially on the Braldu side: how far down-valley the Pamir is reckoned). |
| `Z4` | Traditional Shimshali grazing territories outside Z1–Z3 | Ghujerav/Ghujerab pastures and upper Ghujerab River (SA-PAS-0002, SA-RIV-0004), Boesam Pass (SA-PSS-0005); Shimshal Braldu valley grazing grounds (Chikar/Chikhor, Zhit Badav, Darband, Ferok-i-deor — SA-RIV-0003, SA-SET-0005); winter yak pastures towards the Chinese border (Sherelik, Shireen Iloq — SA-PAS-0010) | Pastures used by Shimshal herders outside the valley and Pamir; partly within/adjoining KNP; partly disputed (Ghujerav) or historically contested with China | S-GEO-0001 pp. 17–27; S-GEO-0003 pp. 63–80, 118–139; S-GEO-0002 testimonies; S-GEO-0009 (L5) | Ghujerav and Braldu use **confirmed** (historical and recent); present extent and boundaries **need local verification**; winter pastures near the border **approximate**. Inclusion here is not a tenure ruling. |
| `Z5` | Surrounding mountains and glaciers draining into Shimshal | Glaciers and peaks whose meltwater reaches Z1–Z4: e.g. Khurdopin, Virjerab, Yazghil, Momhil, Malangutti (Mulungutti), Lupghar, Shuijerab glaciers and the peaks above them (inventory: peaks/glaciers agent); the Braldu Glacier at the head of the Shimshal Braldu | Ice and rock above the pastures; upper limit of the territory | OSM glacier relations (bounding boxes reach ≈36.03–36.10 N); S-GEO-0006 | **Approximate**: membership decided by drainage into Z1–Z4; ridge-line boundaries not mapped here. |
| `Z6` | Adjacent KNP and neighbouring valleys | Khunjerab valley and plateau, lower Ghujerab at the Khunjerab confluence, Upper Hunza villages (Passu, Gulmit, Morkhun, Sost, Avgarch/Abgerchi), Chapchingol/Oprang area, Shaksgam (Braldu–Shaksgam confluence and below; Chinese-administered side), Raskam (former Shimshali fields, SA-SET-0004), Taxkorgan side | Neighbouring land not used (or no longer used) by Shimshal, or of uncertain use | — | **Context only** — at most Level 4 for Shimshal unless the locality also lies in Z1–Z5. |
| `Z7` | Wider Karakoram / Gilgit-Baltistan / Pamir | Everything else (incl. Hispar/Nagar side south of the Shimshal–Hispar divide) | — | — | **Context only** — never evidence of Shimshal occurrence. |

Notes on zone assignment:
- Shimshal Pamir places on the **Tarim side** (e.g. Shuwert) are Z3, not Z6: the Pamir is defined by Shimshal use, not by drainage.
- The Ghujerab valley is Z4 (upper, used by Shimshal) but its lowest reach and confluence near the KKH are Z6.
- Khunjerab National Park as such is **not** a zone; KNP records must be located (Z2–Z4 if inside Shimshal-used areas, otherwise Z6).
- Passes on the rim (Karun Pir, Boesam) belong to the Shimshal-side zone; records described only as "Khunjerab Pass" are Z6.

## Provisional query bounding box (revised)

For database queries (GBIF, iNaturalist, eBird, Mindat, GLIMS) researchers use a deliberately generous box,
then assign each record to a zone by locality text and coordinates:

- latitude **36.00 – 36.95 °N** (was 36.20)
- longitude **74.85 – 76.05 °E** (was 76.00)

Why it changed: OSM glacier outlines show the Shimshal-draining glaciers extending south of 36.20 °N (Khurdopin to
≈36.10, Virjerab to ≈36.07, Yazghil to ≈36.19 °N) and the Braldu Glacier at the head of the Shimshal Braldu to
≈36.03 °N; the Braldu–Shaksgam confluence lies at ≈76.02 °E. The old box therefore cut off parts of Z4/Z5.
Queries already run with the old box remain valid for everything north of 36.20 °N; agents may re-query the
36.00–36.20 °N strip. That strip also contains Hispar/Nagar-side glaciers (Z6/Z7), so zone assignment is essential.
The box is also published (as a labelled `research_bbox` feature, not a boundary) in
`data/geojson/geography-features.geojson`.

Records inside the box but outside Z1–Z5 (e.g. Passu, Sost, Khunjerab Pass, Chinese side, Hispar side) are Z6.

### Quick locality guide for zone assignment
- "Shimshal" + village/fields → Z1; "Shimshal valley", Lupghar, Malangutti/Mulungutti, Yazghil, Momhil, Zardgarben, Khurdopin snout, Passu–Shimshal road → Z2.
- "Shimshal Pamir", "Shimshal Pass", Shuijerab/Shujerab, Shuwert/Shuvert, Pamir lakes → Z3.
- Ghujerab/Ghujerav (upper), Boesam/Boisum Pass, Braldu (Pakistan side), Chikar/Chikhor → Z4 (record the exact locality; needs verification).
- Glacier/peak localities draining into the above → Z5.
- Khunjerab Pass/plateau, Sost, Passu village, Gulmit, Morkhun, Misgar, Chapursan, Oprang, Shaksgam, Taxkorgan → Z6.
