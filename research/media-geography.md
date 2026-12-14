# Geography media — research log (2026-12-14)

Output: `data/media/geography-media.json` (M-geography-0001 … 0052), linked from the `media` field of entries in
`data/geography/*.json` (geology-structures.json not touched).

## What was searched

- **Wikimedia Commons API** (User-Agent `shimshal-atlas-research/1.0`, ≥3 s between requests, back-off on HTTP 429):
  - `Category:Shimshal Valley`, crawled recursively: Malangutti glacier, Shimshal Pass, Shimshal Lake, Shimshal River,
    Confluence of Shimshal and Hunza rivers, Shimshal Valley in Winter, Shimshal, Hunza, Meherban Karim (9 categories, 47 files).
  - Named-feature categories, one level down: Khurdopin Glacier, Distaghil Sar, Kunyang Chhish, Kanjut Sar (+ Kanjut Sar II,
    Hispar Sar, Yutmaru Sar), Trivor, Momhil Sar, Lupghar Sar, Yukshin Gardan Sar, Karun Koh, Hispar Muztagh (+ Hispar Pass).
    `Category:Shimshal`, `Category:Shimshal village`, `Category:Malangutti Sar`, `Category:Pumari Chhish`, `Category:Khunyang Chhish` are empty or redirects.
  - Full-text file/category search for 33 terms (Shimshal, Shamshal, Khurdopin, Yazghil, Virjerab, Distaghil, Kunyang/Pumari Chhish,
    Kanjut Sar, Trivor, Momhil, Malangutti/Malungutti/Mulungutti, Mingligh, Shujerab/Shuijerab, Ghujerab, Boesam, Lupghar,
    Zardgarben, Shuwert, Pamir-i-Tang, Yukshin Gardan, Bularung, Karun Koh/Pir, Yazghil Dome, Braldu glacier …).
  - `imageinfo` (url, extmetadata, 1200 px thumbnail), non-hidden categories and coordinates for 143 candidate files.
- **Wikidata** (WDQS): for every peak and glacier entry with coordinates, items within 5 km (`wikibase:around`); plus exact
  English-label matches restricted to country = Pakistan. P18 images were taken only where the item matched the entry.

## Decisions and caveats

- **Licences**: all attached images are CC0 (8), public domain (16: NASA ISS/Landsat/ASTER, US chart), CC BY 3.0 (1) or
  CC BY-SA 2.0/3.0/4.0 (27). No AI-generated images were found or used.
- **Roles**: 26 `local_evidence`, 15 `satellite` (ISS astronaut photographs, Landsat 8, ASTER), 10 `identification_reference`, 1 `map`.
- **Visser 1925 album pages (Nationaal Archief, CC0)** are the most valuable historical local evidence (Khurdopin, Virjerab,
  Yazghil and Malangutti glaciers, the Khurdopin ice-marginal lake, the Shimshal River). Each Commons file is a page of four
  prints; the record names which panel shows the feature. The Commons date "1 January 1925" is a year-only placeholder.
- **Placeholder GPS**: the camera coordinate 36.492083, 75.108464 appears on photos by different uploaders of different
  places (Zardgarben, "Pamir lake", "Sher peak", Chafchingol Pass, Maidur Pass) and was **not** treated as camera GPS.
  The village coordinate 36.435922, 75.326642 recurs across two uploaders and may also be generic (still inside Z1).
- **Shimshal Pass lakes (SA-LAK-0001)**: "Pamir lake.jpg" is identified only by its title and the Commons category
  `Shimshal Lake` (also Wikidata P18 of Q123692353 "Shimshal Pass Lake"). Treated as local evidence; worth confirming.
- Peaks seen from Aliabad / Hunza (Momhil Sar, Trivor, Lupghar Sar) are identification references (Z7 viewpoints).
- Khunyang Chhish / Pumari Chhish photo was taken "from Yazghil Sar's western slopes" (Shimshal side, Z5) → local evidence.

## Skipped candidates (and why)

| File | Reason |
|---|---|
| Khurdopin glacier & Shimshal River.jpg | Photo by Waheed Anwar (Focus Pakistan) republished by NASA Earth Observatory; Commons "public domain" tag is doubtful for a third-party photograph. Excellent 2017 surge view — re-check licence before use. |
| Khurdopin2017 (ASTER).jpg | Duplicate of the ASTER pair already used. |
| Glaciers of Shimsal Valley from space.jpg | Used for river/valley only; glaciers are not labelled in the image, so not attached to Yukshin Gardan / Yazghil / Malangutti entries. |
| Trip to the North 2.jpg (Wikidata P18 of Q20664412 "Shimshal") | Camera GPS 36.5002, 74.8973 is at the Hunza–Shimshal confluence; cannot tell which river is shown. |
| Shimshal-Hunza.JPG | Description ("last Pakistani village to the border with Tajikistan") contradicts the categories; subject unclear. |
| Landscape in Shashal.jpg, Landscape in shamshal.jpg, Mountain with orange kiss of light.jpg, Moon and mountain.jpg, Shimshal Valley.jpg, Shimshal View.JPG, After rain in Shimshal.jpg, Shimshal Bemisaal (Unique).JPG, Shimshal Winter.jpg, Shimshal village- … 2013-12-15 18-40/18-43.jpg, Shimshal, Hunza–Nagar District.jpg, Trip to the North-On the way to Shimshal Valley.jpg, Wv Shimshal banner.JPG | Generic Shimshal landscapes without a named feature; usable as further valley/village images if needed (all CC BY-SA 3.0/4.0). Valley and settlement entries were capped at 3 images. "Landscape of Shamshal.jpg" says Hunza valley in its description. |
| Desending from Maidur pass 5700m.jpg | "Looking toward Gujreb valley" — feature not identifiable; GPS is the placeholder. |
| The view from Chafchingol Pass.jpg | Chapchingol is Z6; peaks unnamed. |
| Mariya Seema Peak Summit.jpg | Summit view; peak not in the catalogue, nothing identifiable. |
| Visser 28_81 (views from the pass above camp 54), 28_89 (Yazghil downstream, porters dancing) | Peaks unnamed (28_81); Yazghil already has 3 images (28_89). |
| Summit view from Spantik; Hispar Muztagh labels.png; ESC large ISS014-E-6851/6852; Malangutti Sar (3to4).JPG; Karakorams.jpg; Kanjut Sar (3to4)/cropped; Yukshin Garden Sar variants; Sleeping Beauty in Hunza; Hunza-city; KHUDABAD HUNZA; PkHunzaKarakorum06; MorgendlKarakorum; Autumn color in Hunza Valley | Duplicates/crops of images used, or wide views in which the target peak is unmarked. |
| Ian Welsted climbing.jpg, Traverse of first ledge of Kunyang Chhish East.jpg | Climbing close-ups, little landscape information. |
| Map India and Pakistan 1-250,000 Tile NJ 43-15 Shimshal.jpg (US AMS 1955, PD) | Alternative to the chart sheet attached to SA-VAL-0001; useful for the map layer. |
| Hispar Pass, Passu, Sost, Khunjerab, North/South Ghujerab Mountains files | Outside Z1–Z5 or no catalogue entry. |

Wikidata items within 5 km whose P18 depicts a *different* feature (e.g. Q1552106 Yukshin Gardan Sar → Kanjut Sar.jpg;
Q19758010 Yazghil Glacier → Hispar Muztagh labels.png; Q49152197 Shimshal Pass → Mariya Seema Peak Summit.jpg) were not used as such.

## Good Shimshal photographs of non-geography subjects (listed, not attached)

| File (https://commons.wikimedia.org/wiki/File:…) | Subject | Creator / licence | Location evidence |
|---|---|---|---|
| Brandt's_Mountain_Finch_(Leucosticte_brandti)_(51339963128).jpg | Bird: *Leucosticte brandti* | Imran Shah, CC BY-SA 2.0 | "captured at Khurdopin, Shimshal", camera GPS 36.3148, 75.4851 (Z2/Z5), 27 Dec 2020 — candidate fauna local evidence |
| Sher_peak.jpg | Domestic yak on pasture by the Shimshal Pass lake (attached to SA-ECO-0002 only) | Parvaiz Amin, CC BY-SA 4.0 | Category Shimshal Lake, Yaks of Pakistan |
| YakRace.jpg | Yak race, Shimshal Pass (pastoral culture) | Pm.pfeiffer, public domain | Description "Yak Race - Shimshal Pass", 2009 |
| Afroze_Numa_(Taseer_Beyg).jpg | Woman herder counting yaks at Shuwert (pastoral activity; portrait of a named person — consent/privacy check before use) | Taseer Beyg, CC BY-SA 4.0 | "at Shuwwurth, Shimshal Pass", 2023 |
| Flock_over_Shimshal.JPG | Flock (birds) over the village | Goharanwar14, CC BY-SA 4.0 | Village GPS, Oct 2015 |
| Malangoti_Bridge.jpg | Trekker on makeshift footbridge, locals holding ropes | Maaz Kamal, CC BY-SA 4.0 | Shimshal Valley category, Jan 2017 |
| Silk_Route_Caravan_of_Shimshal_Valley.jpg | Cultural performance | Spiture, CC BY-SA 4.0 | Shimshal |
| Traditional_Dance_of_Shimshal.jpg | Traditional dance, musicians | Spiture, CC BY-SA 4.0 | Shimshal |
| School_at_3,100_m_altitude.jpg | Primary school in Shimshal | Ahmad Nafees Torwali, CC BY-SA 4.0 | Shimshal |
| Shimshali_Mountaineers.jpg | Shimshali mountaineers on first ascent of Yeer Gatak peak | Hasil Shah, CC BY-SA 3.0 | "in Shimshal" |
| Shaheen_Baig_at_Malanguti_Glacier.jpg | Portrait of mountaineer Shaheen Baig | Abdullah Bin Abbas, CC BY-SA 4.0 | Title: Malangutti Glacier |
| Meherban_Karim_from_Shimshal_on_K2.jpg (+ crops), Meherban_karim_on_summit_of_Nanga_Parbat.jpg, Qudrat_Ali,_Pakistani_Mountaineer.jpg | Shimshali mountaineers (taken outside Shimshal) | CC BY-SA 4.0 | Not in Shimshal |
| Boibar_Valley.jpg | Boibar valley, alternative Shimshal route via "Qorun pass" (Avgarch pasture, Z6) | Basharatwakhani, CC BY-SA 4.0 | Description |
| Albumblad … Bestanddeelnr 28 85 / 28 95 / 28 71 (Visser 1925) | Panels also show porters and the Tibetan mastiff "Patiala" | Nationaal Archief, CC0 | Expedition record |

## Gaps

No usable open images found for: Shimshal Whitehorn, Yazghil Domes N/S, Yazghil Sar, Mingligh Sar, Virjerab Sar,
Khurdopin Sar, Malangutti Sar (ground view), Karun Koh (only a category-tagged Passu view); Lupghar Yaz, Yukshin Gardan,
Shuwert, Braldu and Joi-Dur glaciers; all passes except Shimshal Pass; pastures other than Zardgarben (Shimshal Pamir,
Ghujerav, Lupghar, Malangutti, Momhel, Yazghil, Ganj-i-dur, Shuraghel, Sherelik, Quz, Zarsunik); Shuijerab, Shuwert
(only a portrait), Raskam, Ferok-i-deor; Pamir-i-Tang, Braldu, Ghujerab and Lupghar rivers; Ishpardin valley; routes other
than the road. Flickr/Geograph/iNaturalist were not searched. No Commons category exists for Shuwert/Shuijerab/Ghujerav.
