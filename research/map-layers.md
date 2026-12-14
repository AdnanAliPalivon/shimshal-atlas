# Research log: map layers and basemap (2026-12-14)

Agent brief: collect openly licensed map geometry (catchment, glaciers, rivers, lakes, plus a fault layer added
mid-task) for drawing over a satellite basemap, and recommend a basemap. Rule followed throughout: **no shape is drawn,
guessed or hand-traced**. Every geometry comes from a named dataset with a stable identifier. Where no dataset
had a layer, it was left out.

## 1. Output

`data/geojson/map-layers.geojson`: a FeatureCollection in WGS84 (lon/lat) with 20 features and a file size of 341 KB.
Coordinates are rounded to 5 decimals and simplified with Douglas–Peucker at 0.0001° (about 10 m) using shapely
`preserve_topology=True`. All geometries are valid. Simplification changed areas by less than 0.1 %, for example
Virjerab 151.39 km² against 151.48 km² in RGI.

Each feature has these properties: `layer`, `entry_id`, `name`, `source`, `source_id`, `licence`, `attribution`,
`retrieved` (2026-12-14) and `note`.

| layer | features | entry ids with geometry |
|---|---|---|
| valley | 1 | SA-VAL-0001 |
| glacier | 8 | SA-GLA-0001, -0002, -0003, -0004, -0005, -0006, -0008, -0009 |
| lake | 3 | SA-LAK-0001 (all three polygons) |
| river | 6 | SA-RIV-0001, -0002, -0003, -0004, -0005; plus one with `entry_id` null (Shirin Yailaq) |
| route | 1 | SA-ROU-0001 |
| fault | 1 | none (`entry_id` null, Karakoram Fault) |

No wildlife locations are included. Pastures have no layer because no open polygon dataset exists (see §6).

The raw downloads and scripts are outside the repo, in
`/private/tmp/claude-501/s/292579117059/scratchpad/maplayers/` (`raw/`, `scripts/`, `out/`). That scratchpad can be
cleared on reboot. The pipeline is `scripts/hb_upstream.py` → `scripts/osm_extract.py` → `scripts/build.py`. A visual
check of the layers drawn on EOX s2cloudless z10 tiles is in `out/render_check.png`. In that check the glaciers, rivers and catchment line up with the imagery.

## 2. Valley: Shimshal River catchment (HydroSHEDS HydroBASINS)

- **Source.** HydroSHEDS HydroBASINS v1c, standard format, Asia, level 12 (`hybas_as_lev12_v1c.zip`, 80 MB), from
  `https://data.hydrosheds.org/file/hydrobasins/standard/hybas_as_lev12_v1c.zip`.
- **Derivation.**
  1. Clip to 74.3–76.7 E, 35.6–37.4 N with `ogr2ogr -spat`.
  2. Find the basin units at the confluence. The point 36.48 N, 74.95 E (Shimshal gorge) lies in **HYBAS_ID
     4120566900** (UP_AREA 2,748.3 km²). Its NEXT_DOWN is 4121357660, the Hunza main-stem unit (UP_AREA 8,588.1 km²).
     That unit's other inflow is 4120566890, the upper Hunza (UP_AREA 5,689.4 km²). So 4120566900 is the Shimshal
     outlet unit.
  3. Collect every unit whose NEXT_DOWN chain reaches 4120566900: 20 units, listed in `source_id`.
  4. Dissolve them with `unary_union`.
- **Checks.**
  - The sum of SUB_AREA is 2,748.4 km², which matches the outlet's UP_AREA. The geodesic area of the dissolved
    polygon is 2,749 km².
  - The result is a single polygon with no holes.
  - The west edge is 0.1 km from the catalogue confluence point (36.492 N, 74.8949 E).
- **Limits.**
  - The basin is derived from a 15 arc-second DEM, so ridge lines are only good to about 500 m.
  - The lowest 1–2 km of the gorge falls inside the Hunza main-stem unit 4121357660 and is excluded.
  - The polygon covers the Indus side only. Consistent with SCOPE.md, Shuwert (SA-SET-0003), the Shimshal Braldu and
    the Braldu Glacier are outside it.
  - It is a hydrological catchment, not a community territory or administrative boundary. Published territory figures
    of about 2,700 km² include the Tarim-side pastures, so the closeness of the two numbers is a coincidence.
- **Licence.** HydroSHEDS v1 License Agreement (WWF), free for non-commercial and commercial use. It is not a Creative
  Commons licence. Exhibit B of the HydroSHEDS Technical Documentation v1.4 (Appendix A) requires a fixed copyright
  statement in the product's documentation or metadata. That statement is stored verbatim in the feature's
  `attribution`, with "Shimshal Atlas" filled in as the product name. Citation: Lehner & Grill (2013), *Hydrological
  Processes* 27(15): 2171–2186.

## 3. Glaciers: RGI 7.0 via the GLIMS WFS

- **Source.** The GLIMS GeoServer WFS (`https://www.glims.org/geoserver/ows`) hosts RGI 7.0 layers. Layer used:
  `GLIMS:RGI2000-v7.0-G-14_south_asia_west_epsg3857`. Request: GetFeature with
  `CQL_FILTER=rgi_id IN (…)` and the eight RGI 7.0 ids from `attributes.rgi_ids.rgi7` in `glaciers.json`.
- **Matched by id, not by name.** All 8 ids were returned.
- **Coordinate precision.** When asked for EPSG:4326, the WFS rounds output to 4 decimals, and 7 of the 8 outlines
  became self-intersecting. The outlines were therefore requested in native EPSG:3857 and reprojected with pyproj.
  The reprojected outlines are all valid, and their geodesic areas match RGI `area_km2` to 0.01 km².
- **Cross-check.** RGI `termlat`/`termlon` are identical to the catalogue coordinates for all 8 glaciers.
- **Licence.** CC BY 4.0. Attribution: RGI 7.0 Consortium (2023), Randolph Glacier Inventory v7.0, NSIDC,
  doi:10.5067/f6jmovy5navz.

| entry | catalogue name | RGI 7.0 id | RGI glac_name | outline date | area km² | share inside catchment |
|---|---|---|---|---|---|---|
| SA-GLA-0001 | Khurdopin | RGI2000-v7.0-G-14-21665 | Khurdopin Glacier | 1997-08-10 | 189.65 | 95 % |
| SA-GLA-0002 | Virjerab | RGI2000-v7.0-G-14-21595 | Virjerab Glacier | 1997-08-10 | 151.48 | 98 % |
| SA-GLA-0003 | Yazghil | RGI2000-v7.0-G-14-21865 | Yazgil Glacier | 1997-08-10 | 115.60 | 91 % |
| SA-GLA-0004 | Malangutti | RGI2000-v7.0-G-14-21842 | Mulungutti Glacier | 1997-08-10 | 90.13 | 99 % |
| SA-GLA-0005 | Momhil | RGI2000-v7.0-G-14-21955 | Momhil Glacier | 1997-08-10 | 66.94 | 97 % |
| SA-GLA-0006 | Lupghar Yaz | RGI2000-v7.0-G-14-21947 | Lupghar Yaz Glacier | 1997-08-10 | 18.87 | 99 % |
| SA-GLA-0008 | Shuwert | RGI2000-v7.0-G-14-12537 | Shuwart I Yaz Glacier | 1997-08-10 | 24.92 | 4 % |
| SA-GLA-0009 | Braldu (Shaksgam side) | RGI2000-v7.0-G-14-21584 | Braldu Glacier | 2002-07-10 | 163.73 | 1 % |

The shares of 1–9 % outside the catchment for the Shimshal glaciers are mismatches between the coarse HydroBASINS
divide and the RGI ice divides at the accumulation areas. They are not errors in either dataset.

Not mapped, because the catalogue entries have no RGI id or coordinates and matching by name or position was not
allowed:
- **SA-GLA-0007** Yukshin Gardan
- **SA-GLA-0010** East Joi-Dur
- **SA-GLA-0011** West Joi-Dur

## 4. Rivers, lakes and the road: OpenStreetMap via Overpass

- **Queries.** Two queries were run one at a time, with pauses and backoff between attempts. overpass-api.de and
  overpass.private.coffee were at capacity for the first query, so the index query was answered by the
  maps.mail.ru mirror. The geometry query was answered by overpass-api.de.
- **OSM data timestamp:** 2026-12-14T13:30:50Z.
- **Licence:** ODbL 1.0. Attribution: "© OpenStreetMap contributors".
- **Selection.** Features were chosen by the OSM ids already cited in the catalogue claims. They are not new
  name-matches.

| entry | OSM source | mapped length / area | notes |
|---|---|---|---|
| SA-RIV-0001 Shimshal River | relation 15426183 (ways 75641507, 682021794, 75641541, 7917421, 682021793, 347985649) | 77.5 km | wikidata Q20664412; ends 0.1 km west of the HydroBASINS outlet; upper end runs onto the Virjerab/Khurdopin ice |
| SA-RIV-0002 Pamir-i-Tang | ways 645052355, 1244219109, 645052370, 1244219110 | 32.9 km | no OSM relation; merged into one line |
| SA-RIV-0003 Shimshal Braldu River | ways 681738362, 368789299, 202062120 | 40.1 km (MultiLineString) | 681738362 is "Shimshal Braldu River" (pass-side stream); the other two are "Braldu River" = relation 19265190 ("Nördlicher Braldu"); grouping follows claim SA-RIV-0003/C3 |
| SA-RIV-0004 Ghujerab River | relation 19272673 (ways 28778967, 682024177) | 58.8 km | wikidata Q109738904; whole river, only the upper part is Z4 |
| SA-RIV-0005 Lupghar stream | way 61964477 "Lupghar Yaz Stream" | 7.2 km | |
| (null) Shirin Yailaq | way 1433935879 | 10.3 km | possible link to SA-PAS-0010 is a Level-4 spelling inference, so `entry_id` is null |
| SA-LAK-0001 Shimshal Pass lakes | ways 645052302 (28.5 ha), 645052307 (6.7 ha), 645052142 (0.5 ha) | 35.7 ha total | unnamed `natural=water`; as cited in claim SA-LAK-0001/C2 |
| SA-ROU-0001 Shimshal Valley Road | relation 20362381 (18 ways) | 52.5 km | `route=road`; condition not verified |

## 5. Fault (added on coordinator request)

- **Source.** GEM Global Active Faults Database, GitHub `GEMScienceTools/gem-global-active-faults`, pinned to commit
  `56816508ad92fd6846dad1163b1c8c01376a2cd1` (2021-06-24), file `geojson/gem_active_faults_harmonized.geojson`.
- **Licence.** CC BY-SA 4.0 (confirmed by the repository licence via the GitHub API). Attribution: Styron & Pagani
  (2020), *Earthquake Spectra* 36(1_suppl). The originating catalogue is HimaTibetMap (Styron et al. 2010).
- **Coverage.** Only one trace in the whole database crosses the research box: **GAF_175, Karakoram Fault**
  (dextral, net slip rate (6,1,11) mm/yr). Two other traces, GAF_194 (reverse) and GAF_872 (anticline), lie within
  0.3° of the box but do not enter it.
- **Position.** Within the box the Karakoram Fault trace only crosses the north-east corner, from about
  75.59 E, 36.95 N to 76.05 E, 36.48 N, near the Shaksgam/Braldu confluence. It does not cross the Shimshal catchment.
- **Clipping and accuracy.** The trace was clipped to 74.35–76.55 E, 35.5–37.45 N. It is a small-scale regional
  compilation trace, accurate only to kilometres, and should not be read as a field-located fault.
- **Catalogue links.** No catalogue fault matched by name, so `entry_id` is null. SA-TEC-0006 Upper Hunza Fault,
  SA-TEC-0007 (an unnamed N–S fault) and SA-TEC-0008 (the Shimshal valley folds and strike-slip faults) appear in no
  open dataset found.
- **Not covered.** The Main Karakoram Thrust is not in GEM inside the box. It lies further south-west.

## 6. Not obtained, and why

- **Pastures (SA-PAS-…).** No open polygon dataset exists. In OSM they are at most point nodes. Drawing outlines
  would be invention, so they were left out.
- **Other routes (SA-ROU-0002/0003/0004).** No identifiable OSM relation or way was cited in the catalogue.
  Matching paths by name or position was not done.
- **SA-LAK-0002, the Khurdopin ice-dammed lake.** It is a transient lake. No OSM water polygon lies near the catalogue
  point (36.3383 N, 75.4675 E). Small unnamed `natural=water` polygons exist near the Virjerab snout (ways 645052423
  and 645052426) and on the glaciers (ways 1568060501–518). They were **not** attached because nothing ties them to a
  catalogue entry.
- **SA-VAL-0002 Ishpardin (Shipodin).** No sub-basin was derived, because identifying the right HydroBASINS unit would
  rely on a location the catalogue does not give.
- **KNP boundary.** Deliberately not used. SCOPE.md records OSM relation 17100149 as unreliable.

## 7. Mismatches with catalogue and SCOPE

- **Catalogue coordinates.** All catalogue coordinates that come from OSM or RGI reproduce exactly:
  - river end points SA-RIV-0001 to -0005
  - lake centroid SA-LAK-0001 at 36.4394 N, 75.6857 E
  - glacier termini
- **Pass lakes and the divide.** SCOPE says "two lakes below the pass crest", but OSM maps three water polygons.
  On the HydroBASINS divide:
  - the largest lake is 82 % inside the Indus catchment;
  - the north-west lake is fully inside;
  - the south-east pond is outside, on the Tarim side.

  At this resolution the divide cannot settle which side the lakes drain to.
- **SA-GLA-0008 "Shuwert Glacier"** (RGI name "Shuwart I Yaz Glacier"). The catalogue lists its drainage as "not
  verified". 96 % of the outline lies outside the Indus-side catchment, which suggests it drains to the Braldu (Tarim)
  side. This is evidence from DEM-derived basins and needs checking against imagery or in the field.
- **Glacier extents.** SCOPE quotes "OSM glacier outlines" reaching about 36.07–36.10 N for Virjerab and Khurdopin.
  RGI 7.0 gives Virjerab a minimum latitude of about 36.07 and Yazghil about 36.20. These are consistent; the layer
  uses RGI, not OSM, glaciers.
- **Shimshal River upper end.** OSM's river line continues onto the glacier tongue. The catalogue describes the river
  as running up to the snouts.

## 8. Basemap recommendation

**Recommended layer: EOX Sentinel-2 cloudless 2016, `s2cloudless_3857`.**

```
https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg
```

- **Tile scheme.** Web Mercator (GoogleMapsCompatible), 256 px JPEG, no API key. Note the `{y}/{x}` order (WMTS
  TileRow/TileCol).
- **Verified tile.** The z12 tile covering Shimshal village (36.4375 N, 75.3167 E) is x=2904, y=1602.
  `.../s2cloudless_3857/default/g/12/1602/2904.jpg` returns HTTP 200, `image/jpeg`, 256×256. It shows the village
  fields. The 2025 layer returns the same tile at the same address. z12–z18 all return 200.
- **Useful zoom.** Native detail ends at **z14**, which is about 7.7 m/px at 36° N against Sentinel-2's 10 m pixels.
  z15 is soft, and z16 and above are server-side upsampled blur. Set `maxNativeZoom: 14` and let the client over-zoom
  to about 16.
- **Licence (2016 layer).** CC BY 4.0. EOX's FAQ explicitly allows even commercial apps to use the free 2016
  endpoint "provided traffic is reasonable". EOX also advises caching tiles "on your own CDN or device", so caching
  tiles a user has already viewed for offline use is fine.
- **Required attribution** must be visible whenever the imagery is shown, and embedded in any screenshot or export.
  Text from the WMTS capabilities and the EOX FAQ:
  > EOxCloudless https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016)
  > released under CC BY 4.0
- **Why 2016 rather than 2025.**
  - Layers from 2018 onwards are CC BY-NC-SA 4.0. EOX's FAQ says using their public endpoints for commercial
    production apps is "strictly prohibited".
  - The share-alike clause could reach exported or printed map products.
  - The 2016 layer carries no such constraints, it combines cleanly with the ODbL, CC BY and CC BY-SA overlays, and it
    stays usable if the atlas is later printed, partnered or sold.
  - Downside: the 2016 mosaic has more snow on the slopes and is ten years older. Glacier snouts and the road have
    changed since then.
- **Optional second imagery layer.** `s2cloudless-2025_3857` (same URL pattern) is visibly cleaner and more recent. It
  is CC BY-NC-SA 4.0 and only for strictly non-commercial use, with the attribution "EOxCloudless
  https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2025)".

**Optional hillshade / terrain overlay.** Tilezen/Mapzen Terrain Tiles on AWS Open Data, Terrarium encoding, no key:
`https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`.
- **Verified.** The z12 tile returns HTTP 200 PNG. Decoded elevation at the village pixel is 3,067 m, within the
  catalogue's 3,000–3,350 m range. z15 also returns 200; the source here is SRTM/GMTED at about 30–90 m.
- **Use.** In MapLibre this is a `raster-dem` source with `encoding: "terrarium"` and a `hillshade` layer. Leaflet
  would need a plugin.
- **Attribution.** It must include the data-source list in tilezen/joerd `docs/attribution.md`. For this region that
  is "Global ETOPO1 … NOAA" and "global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey".
- **Not recommended as an overlay.** EOX also offers `terrain-light_3857`, but it is a full rendered basemap built on
  OSM data, not a transparent overlay.

## 9. Attribution block for the app (all layers)

> Imagery: EOxCloudless https://cloudless.eox.at by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016), CC BY 4.0 ·
> Glaciers: RGI 7.0 Consortium (2023), CC BY 4.0 · Rivers, lakes, road: © OpenStreetMap contributors, ODbL ·
> Catchment: HydroSHEDS v1 © World Wildlife Fund, Inc. (2006–2022), used under license (full statement in layer metadata) ·
> Fault: GEM Global Active Faults Database (Styron & Pagani 2020), CC BY-SA 4.0

Licence interaction to note: under ODbL, the OSM-derived features form a "derivative database" that stays under
ODbL. The GEM fault feature is CC BY-SA 4.0. Both licences attach to their own features and do not affect the other
layers.
