# Living-things media (images-living agent) — research log (2026-12-14)

Output: new records `M-fauna-0200`… and `M-flora-0200`… appended to `data/media/fauna-media.json` and `data/media/flora-media.json` (schema §7). Existing records (IDs < 0200) were not changed. No images were downloaded into the repo; `file_url` points at a ≤1280 px rendition.

## Result

- New media records: **336** (161 iNaturalist, 131 GBIF, 44 Wikimedia Commons).
- Entries that got their **first** picture: **220** — birds 26, bryophytes 4, herpetofauna 2, invertebrates 22, mammals 12, vascular-plants 154.
- Entries that already had a picture and got a **second** one: **79** — birds 29, invertebrates 1, mammals 5, vascular-plants 44.
- Herbarium/museum specimen images: 93. Historical plates (`kind: illustration`, `role: illustration`): 5.
- Non-commercial licences (`license_noncommercial: true`): 38, used only where no CC0/CC BY/CC BY-SA image of the taxon was found (mostly a live photo added next to a CC BY specimen sheet).
- `photographed_in_shimshal: true`: 0. Two specimens were **collected in Shimshal** (Astragalus falconeri, Visser's 2nd Karakoram Expedition 1925, Naturalis U.1263888; Mentha royleana, Hazara University HUP0004049, 2019) — flagged in `notes`, but `photographed_in_shimshal` stays false because the image was made in the herbarium.
- Entries still without any picture: **11** (see the end of this file).

## Method

1. **iNaturalist API** (`/v1/observations`, `quality_grade=research`, `photo_license=cc0,cc-by,cc-by-sa`, ordered by votes), first in a box around the Pamir–Karakoram–Hindu Kush–W Himalaya (lat 33–41, lon 66–81), then worldwide. The community taxon had to equal the entry name (or a listed synonym); first openly licensed photo per observation; `large` size (1024 px).
2. **Wikimedia Commons API**: files in `Category:<scientific name>` (curated); if empty, a quoted full-text file search, accepted only when the title/description/categories name the taxon. Rejected automatically: NC/ND, non-image files, maps, stamps, < 220 px, and any file whose own title/description names a *different* species of the same genus (this caught a Greenish Warbler filed under Hume's Warbler, and a Flora Danica plate of Halimolobus mollis filed under Eutrema edwardsii).
3. **GBIF occurrence images** (`/v1/occurrence/search?scientificName=…&mediaType=StillImage`) for entries with nothing in 1–2: herbarium/museum specimens (Kew, NY, MW, US, E, Naturalis, Hazara Univ., …) and observations; recorded name had to match the entry name/synonym; licence CC0/CC BY/CC BY-SA, NC only as fallback. `file_url` uses GBIF's resized image cache (`api.gbif.org/v1/image/cache/fit-in/1280x/…`). Determiner names are not repeated in the records.
4. **Wikidata SPARQL** (P225 → P373/P18) to decide which late-added taxa needed a Commons pass (Commons was heavily rate-limited, HTTP 429, for most of the run).
5. **Ranking**: photo > plate > specimen; Shimshal > Gojal/Hunza/Khunjerab/Pamir/Karakoram (or < 200 km) > wider region (text match or lat 34–39.5, lon 70–79) > elsewhere; Commons before iNaturalist at equal rank; GBIF last.
6. **Visual check by the atlas**: every chosen image was looked at on contact sheets; poor or misleading picks were replaced or dropped (e.g. far-off flight silhouettes, a dead bird, a habitat shot with no visible plant, a Carex observation showing a purple Allium-like flower, NHM/USNM ledger-page scans).
7. **Second images** (entries that already had one): only a clear photo from the wider region, or a live photo where the existing one is a herbarium sheet. Weak bird seconds (tiny, blurred, silhouettes) were dropped deliberately; 79 kept.

## Special cases

- SA-MAM-0012 *Lepus* (genus; species in Shimshal unknown): tolai hare photo, with a note that it is a stand-in.
- SA-PLA-0287 *Morus* (genus): white mulberry (*Morus alba*) from Varzob, Tajikistan, with a note.
- SA-PLA-0002 *Hymenidium stellatum*: Royle's Illustrations pl. 52 (BHL), two figures; Commons category says this species — check the caption.
- SA-PLA-0055 *Hymenidium lindleyanum*: Commons file titled *Hymenolaena pimpinellifolia*, a synonym per GBIF Backbone (checked).
- SA-INV-0013/0014/0024: Seitz plates showing many species (noted). SA-INV-0003: only a 241 px Oberthür plate crop exists.
- SA-MAM-0018 *Alticola argentatus*: only a CC BY-NC iNaturalist photo (via GBIF); specimen images were ledger pages.

## Notes for the build / owner

- **Entries' `media` lists were not edited** (this agent may write only the media files). The app reads `entry.media`, so the new IDs must be linked to entries (e.g. by subject) before they appear.
- **`app/scripts/fetch_media.py` only understands Wikimedia URLs.** 161 records use iNaturalist open-data URLs (`inaturalist-open-data.s3.amazonaws.com/photos/<id>/large.*`) and 131 use the GBIF image cache; the script needs a branch that fetches non-Commons `file_url`s directly.
- Records with `license_noncommercial: true` must not be used commercially; all others are CC0 / PD / CC BY / CC BY-SA.

## Entries still without a picture

- SA-INV-0002 *Pupilla khunjerabica* (invertebrates): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-INV-0020 *Albulina asiatica* (invertebrates): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-INV-0022 *Plebejus bellona* (invertebrates): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-INV-0023 *Polyommatus stoliczkana* (invertebrates): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-MAM-0015 *Alticola roylei* (mammals): only GBIF images are museum ledger-page scans; nothing else open
- SA-MAM-0016 *Microtus juldaschi* (mammals): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-BRY-0004 *Didymodon tectorum* (bryophytes): only specimen-packet label scans (no plant visible)
- SA-PLA-0072 *Artemisia santolinifolia* (vascular-plants): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-PLA-0214 *Salix linearifolia* (vascular-plants): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-PLA-0281 *Oxytropis macrophylla* (vascular-plants): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence
- SA-PLA-0282 *Pedicularis alba* (vascular-plants): no research-grade iNaturalist photo, no Commons file, no usable GBIF image under an acceptable licence

## Per-entry list of new records

| Entry | Media ID | Source | Licence | Where taken |
|---|---|---|---|---|
| SA-BRD-0001 | M-fauna-0200 | Commons | CC BY 4.0 | — |
| SA-BRD-0007 | M-fauna-0208 | iNaturalist | CC BY 4.0 | Туракурганский район, Узбекистан |
| SA-BRD-0008 | M-fauna-0209 | iNaturalist | CC0 1.0 | Nalter Valley |
| SA-BRD-0009 | M-fauna-0210 | iNaturalist | CC BY 4.0 | Urango 194201 |
| SA-BRD-0010 | M-fauna-0211 | iNaturalist | CC0 1.0 | Northern Areas, PK-NA-NA, PK |
| SA-BRD-0011 | M-fauna-0212 | iNaturalist | CC BY 4.0 | Туракурганский район, Узбекистан |
| SA-BRD-0012 | M-fauna-0213 | iNaturalist | CC0 1.0 | Northern Areas, PK-NA-NA, PK |
| SA-BRD-0013 | M-fauna-0214 | iNaturalist | CC0 1.0 | Northern Areas, PK-NA-NA, PK |
| SA-BRD-0016 | M-fauna-0215 | iNaturalist | CC BY 4.0 | Karakul, Tajikistan |
| SA-BRD-0017 | M-fauna-0216 | iNaturalist | CC BY 4.0 | Шурообод, Таджикистан |
| SA-BRD-0020 | M-fauna-0226 | iNaturalist | CC0 1.0 | Nalter Valley |
| SA-BRD-0021 | M-fauna-0217 | iNaturalist | CC BY 4.0 | Darshai, Таджикистан |
| SA-BRD-0025 | M-fauna-0218 | iNaturalist | CC BY 4.0 | Рӯшон, Таджикистан |
| SA-BRD-0028 | M-fauna-0219 | iNaturalist | CC BY 4.0 | Горно-Бадахшанская автономная область, Таджикистан |
| SA-BRD-0029 | M-fauna-0220 | iNaturalist | CC0 1.0 | Islamabad, Islamabad Capital Territory, Pakistan |
| SA-BRD-0030 | M-fauna-0221 | iNaturalist | CC0 1.0 | Ayni, Tajikistan |
| SA-BRD-0031 | M-fauna-0222 | iNaturalist | CC BY 4.0 | TJ-BK, TJ (observer obscured the exact location) |
| SA-BRD-0035 | M-fauna-0223 | iNaturalist | CC BY 4.0 | Ишкашимский район, Таджикистан |
| SA-BRD-0041 | M-fauna-0224 | iNaturalist | CC BY 4.0 | Nookat District, Kyrgyzstan |
| SA-BRD-0042 | M-fauna-0225 | iNaturalist | CC BY 4.0 | Сурхандарья, Узбекистан |
| SA-BRD-0050 | M-fauna-0283 | iNaturalist | CC0 1.0 | Nalter Valley |
| SA-BRD-0055 | M-fauna-0284 | iNaturalist | CC BY 4.0 | Арнасайский район, Узбекистан |
| SA-BRD-0062 | M-fauna-0285 | iNaturalist | CC BY 4.0 | 4CJV+9JF, Leh, 194101 |
| SA-BRD-0067 | M-fauna-0286 | iNaturalist | CC0 1.0 | Astore |
| SA-BRD-0071 | M-fauna-0287 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN (observer obscured the exact location) |
| SA-BRD-0072 | M-fauna-0288 | iNaturalist | CC BY 4.0 | Uzgen District, Kyrgyzstan |
| SA-BRD-0074 | M-fauna-0289 | iNaturalist | CC BY 4.0 | Фаришский район, Джизакская область, Узбекистан |
| SA-BRD-0081 | M-fauna-0290 | iNaturalist | CC BY 4.0 | Сурхандарья, Узбекистан |
| SA-BRD-0083 | M-fauna-0291 | iNaturalist | CC BY 4.0 | 194101 |
| SA-BRD-0085 | M-fauna-0227 | iNaturalist | CC BY 4.0 | Uzbekistan (observer obscured the exact location) |
| SA-BRD-0086 | M-fauna-0228 | Commons | CC BY-SA 4.0 | — |
| SA-BRD-0087 | M-fauna-0229 | iNaturalist | CC BY 4.0 | Chong-Alay District, Kirgisistan |
| SA-BRD-0088 | M-fauna-0230 | iNaturalist | CC0 1.0 | Mansehra, Khyber Pakhtunkhwa, Pakistan |
| SA-BRD-0089 | M-fauna-0231 | iNaturalist | CC BY 4.0 | Ishkoshim, Tajikistan |
| SA-BRD-0090 | M-fauna-0232 | iNaturalist | CC BY 4.0 | Фаришский район, Джизакская область, Узбекистан |
| SA-BRD-0091 | M-fauna-0233 | Commons | CC BY-SA 2.0 | — |
| SA-BRD-0092 | M-fauna-0234 | iNaturalist | CC BY 4.0 | Шурообод, Таджикистан |
| SA-BRD-0093 | M-fauna-0235 | iNaturalist | CC BY 4.0 | Шугнанский район, Таджикистан |
| SA-BRD-0094 | M-fauna-0236 | iNaturalist | CC BY 4.0 | Murghab, Tajikistan |
| SA-BRD-0095 | M-fauna-0237 | iNaturalist | CC0 1.0 | Northern Areas, PK-NA-NA, PK |
| SA-BRD-0096 | M-fauna-0238 | iNaturalist | CC BY 4.0 | Горно-Бадахшанская автономная область, Таджикистан |
| SA-BRD-0097 | M-fauna-0239 | iNaturalist | CC BY 4.0 | Alay District, Kyrgyzstan |
| SA-BRD-0098 | M-fauna-0240 | iNaturalist | CC BY 4.0 | Murghab, Tajikistan |
| SA-BRD-0099 | M-fauna-0241 | iNaturalist | CC BY 4.0 | Горно-Бадахшанская автономная область, Таджикистан |
| SA-BRD-0100 | M-fauna-0242 | iNaturalist | CC BY 4.0 | Зааминский район, Джизакская область, Узбекистан |
| SA-BRD-0101 | M-fauna-0243 | Commons | CC BY-SA 2.0 | — |
| SA-BRD-0102 | M-fauna-0244 | iNaturalist | CC BY 4.0 | Ishkoshim, Tajikistan |
| SA-BRD-0103 | M-fauna-0245 | iNaturalist | CC BY 4.0 | St. Oswald-Riedlhütte, Deutschland |
| SA-BRD-0104 | M-fauna-0246 | iNaturalist | CC0 1.0 | FJR4+PM6, Panjakent, Tajikistan |
| SA-BRD-0105 | M-fauna-0247 | iNaturalist | CC BY 4.0 | Кашкадарья, Узбекистан |
| SA-BRD-0106 | M-fauna-0248 | iNaturalist | CC BY 4.0 | Мингбулакский район, Узбекистан |
| SA-BRD-0107 | M-fauna-0249 | iNaturalist | CC BY 4.0 | Арнасайский район, Узбекистан |
| SA-BRD-0108 | M-fauna-0250 | iNaturalist | CC BY 4.0 | Jilikul, Tajikistan |
| SA-BRD-0109 | M-fauna-0251 | iNaturalist | CC BY-SA 4.0 | Душанбе, Тәжікстан |
| SA-BRD-0110 | M-fauna-0252 | iNaturalist | CC BY 4.0 | Leh |
| SA-BRY-0001 | M-flora-0200 | iNaturalist | CC0 1.0 | Cumbria, England, GB (observer obscured the exact location) |
| SA-BRY-0002 | M-flora-0201 | Commons | CC0 | — |
| SA-BRY-0005 | M-flora-0202 | GBIF | CC BY 4.0 | Piipa, Porsanger, Fi, Finnmark, Norway |
| SA-BRY-0010 | M-flora-0203 | Commons | CC BY 2.0 | — |
| SA-HER-0002 | M-fauna-0201 | GBIF | CC BY-SA 4.0 | F.A.N.A., Hadar (Chilas), Pakistan |
| SA-HER-0002 | M-fauna-0202 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-HER-0005 | M-fauna-0203 | iNaturalist | CC BY 4.0 | Tajikistan, Gorno-Badakhshan Region, Rivak Village |
| SA-INV-0001 | M-fauna-0292 | iNaturalist | CC BY 4.0 | Aybak, Afghanistan |
| SA-INV-0003 | M-fauna-0253 | Commons | Public domain | — |
| SA-INV-0004 | M-fauna-0254 | iNaturalist | CC BY 4.0 | Шахрисабский район, Узбекистан |
| SA-INV-0005 | M-fauna-0255 | iNaturalist | CC BY 4.0 | Чон-Алайский район, Кыргызстан |
| SA-INV-0006 | M-fauna-0256 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN |
| SA-INV-0007 | M-fauna-0257 | Commons | CC BY 4.0 | — |
| SA-INV-0008 | M-fauna-0258 | iNaturalist | CC BY 4.0 | Kizilsu Kirghiz, CN-XJ, CN (observer obscured the exact location) |
| SA-INV-0009 | M-fauna-0259 | iNaturalist | CC BY 4.0 | Чон-Алайский район, Кыргызстан |
| SA-INV-0010 | M-fauna-0260 | iNaturalist | CC BY 4.0 | 4CJV+9JF, Leh, 194101 |
| SA-INV-0011 | M-fauna-0261 | Commons | CC BY 4.0 | — |
| SA-INV-0012 | M-fauna-0262 | iNaturalist | CC BY 4.0 | 4CJV+9JF, Leh, 194101 |
| SA-INV-0013 | M-fauna-0263 | Commons | Public domain | — |
| SA-INV-0014 | M-fauna-0264 | Commons | Public domain | — |
| SA-INV-0015 | M-fauna-0265 | Commons | CC BY 4.0 | — |
| SA-INV-0016 | M-fauna-0266 | Commons | Public domain | — |
| SA-INV-0017 | M-fauna-0267 | Commons | CC BY-SA 4.0 | — |
| SA-INV-0018 | M-fauna-0268 | iNaturalist | CC BY 4.0 | Айнинский район, Таджикистан |
| SA-INV-0019 | M-fauna-0269 | Commons | Public domain | — |
| SA-INV-0021 | M-fauna-0270 | Commons | CC BY 4.0 | — |
| SA-INV-0024 | M-fauna-0271 | Commons | Public domain | — |
| SA-INV-0025 | M-fauna-0272 | iNaturalist | CC BY 4.0 | 4CJV+9JF, Leh, 194101 |
| SA-INV-0026 | M-fauna-0273 | Commons | CC BY 4.0 | — |
| SA-INV-0027 | M-fauna-0274 | Commons | CC BY 4.0 | — |
| SA-MAM-0003 | M-fauna-0293 | iNaturalist | CC BY 4.0 | Мингбулакский район, Узбекистан |
| SA-MAM-0005 | M-fauna-0294 | iNaturalist | CC BY 4.0 | Chang La Pass |
| SA-MAM-0006 | M-fauna-0295 | iNaturalist | CC BY 4.0 | IN-JK, IN |
| SA-MAM-0007 | M-fauna-0296 | iNaturalist | CC BY 4.0 | TJ-BK, TJ (observer obscured the exact location) |
| SA-MAM-0011 | M-fauna-0204 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN |
| SA-MAM-0012 | M-fauna-0205 | Commons | CC0 | — |
| SA-MAM-0013 | M-fauna-0206 | Commons | CC0 | — |
| SA-MAM-0018 | M-fauna-0207 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-MAM-0019 | M-fauna-0297 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN (observer obscured the exact location) |
| SA-MAM-0021 | M-fauna-0275 | Commons | CC BY-SA 4.0 | — |
| SA-MAM-0022 | M-fauna-0276 | Commons | CC BY-SA 4.0 | — |
| SA-MAM-0023 | M-fauna-0277 | iNaturalist | CC BY 4.0 | Shughnon, Tajikistan |
| SA-MAM-0024 | M-fauna-0278 | iNaturalist | CC0 1.0 | Thiksey 194201 |
| SA-MAM-0025 | M-fauna-0279 | iNaturalist | CC BY 4.0 | X673+3CR Changthang Cold Desert Wildlife Sanctuary, Pangong Lake Rd, Merak, Erad, 194201 |
| SA-MAM-0026 | M-fauna-0280 | iNaturalist | CC BY-SA 4.0 | 2W5V+M7, Purana Daroor, Ban Ganga, 182301 |
| SA-MAM-0027 | M-fauna-0281 | iNaturalist | CC BY 4.0 | Shey |
| SA-MAM-0028 | M-fauna-0282 | iNaturalist | CC BY 4.0 | Leh |
| SA-PLA-0001 | M-flora-0394 | iNaturalist | CC BY 4.0 | Айнинский район, Таджикистан |
| SA-PLA-0002 | M-flora-0204 | Commons | Public domain | — |
| SA-PLA-0003 | M-flora-0205 | Commons | CC BY 4.0 | — |
| SA-PLA-0004 | M-flora-0206 | GBIF | CC BY 4.0 | Northwestern India. Debring, Rupshu, Kashmir, India |
| SA-PLA-0004 | M-flora-0207 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0007 | M-flora-0395 | iNaturalist | CC BY 4.0 | Алайский район, Кыргызстан |
| SA-PLA-0008 | M-flora-0208 | GBIF | CC BY 4.0 | Karakoram, Haramosh Range, between Camp 1 and Haramosh La, near Camp 1, Pakistan |
| SA-PLA-0008 | M-flora-0209 | GBIF | CC BY-NC 4.0 (NC) | Mid-Western, Nepal |
| SA-PLA-0011 | M-flora-0210 | GBIF | CC BY 4.0 | Pamir, ad declivia lapidosa secus; in loco Dzhamantal, Tajikistan |
| SA-PLA-0011 | M-flora-0211 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0012 | M-flora-0396 | iNaturalist | CC BY 4.0 | Shahrinav, Tadzhikistan Territories, Tajikistan |
| SA-PLA-0014 | M-flora-0212 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0015 | M-flora-0213 | iNaturalist | CC0 1.0 | Distretto di At-Bašy, Kirghizistan |
| SA-PLA-0016 | M-flora-0214 | GBIF | CC0 1.0 | Kashmir. Das Kirim to Shankargarh. Astor Dist., Jammu and Kashmir, India |
| SA-PLA-0017 | M-flora-0215 | iNaturalist | CC BY 4.0 | 4CJV+9JF, Leh, 194101 |
| SA-PLA-0018 | M-flora-0397 | iNaturalist | CC BY 4.0 | Urango 194201 |
| SA-PLA-0020 | M-flora-0216 | GBIF | CC0 1.0 | Bauhijhal (Kashmir)., India |
| SA-PLA-0021 | M-flora-0217 | GBIF | CC0 1.0 | XINJIANG UYGUR ZIZHIQU; Northeast slopes of Tien Shan in the Hutubi River drainage, ridge and canyon rising to the east beginning 7.1 road km east of the Nan Shan Forest Station., China |
| SA-PLA-0021 | M-flora-0218 | GBIF | CC BY-NC 4.0 (NC) | Gorno-Altay, Russian Federation |
| SA-PLA-0023 | M-flora-0398 | iNaturalist | CC BY 4.0 | Джамбайский район, Самаркандская область, Узбекистан |
| SA-PLA-0024 | M-flora-0219 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0025 | M-flora-0220 | iNaturalist | CC0 1.0 | Sakti 194201 |
| SA-PLA-0026 | M-flora-0221 | iNaturalist | CC BY 4.0 | Кош-Агачский р-н, Респ. Алтай, Россия |
| SA-PLA-0027 | M-flora-0222 | GBIF | CC BY 4.0 | Pamir and Thian Shan |
| SA-PLA-0027 | M-flora-0223 | GBIF | CC BY-NC 4.0 (NC) | Gorno-Badakhshan, Tajikistan |
| SA-PLA-0028 | M-flora-0224 | GBIF | CC BY-SA 4.0 | Prov. Badakhshan: Wakhan, östlicher Oberlauf des Darya-e Istmoch (Toli Bay Tal); 37°06`N 72°59`E, Afghanistan |
| SA-PLA-0028 | M-flora-0225 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0030 | M-flora-0226 | GBIF | CC BY 4.0 | Shimshal Valley, Pakistan |
| SA-PLA-0032 | M-flora-0399 | iNaturalist | CC BY 4.0 | Northern Areas, Northern Areas, Pakistan |
| SA-PLA-0034 | M-flora-0227 | GBIF | CC BY 4.0 | Karakoram Glaciers; near Pool Camp |
| SA-PLA-0034 | M-flora-0228 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0035 | M-flora-0229 | GBIF | CC BY 4.0 | Kashmir; Karakoram Range, Baltistan; East side of Hushe Valley, c. 1 mi. south of Shahircho,; Upper end of Husher Valley, Ghondakoro Glacier basin at the foot of the Masherbrum., Pakistan |
| SA-PLA-0035 | M-flora-0230 | GBIF | CC BY-NC 4.0 (NC) | Osh, Kyrgyzstan |
| SA-PLA-0037 | M-flora-0231 | iNaturalist | CC BY 4.0 | Khanbogd, Ömnögovi, Mongolia |
| SA-PLA-0038 | M-flora-0232 | GBIF | CC BY 4.0 | On Sarymeki River N.E of Kashgar!; In regione jugi Thian-Schan., China |
| SA-PLA-0039 | M-flora-0233 | iNaturalist | CC BY 4.0 | Dachigam, IN-JK-BL, IN-JK, IN |
| SA-PLA-0040 | M-flora-0234 | GBIF | CC BY 4.0 | Kashmir; Karakoram Range, Baltistan; Upper end of Hushe Valley, Ghondakoro Glacier basin at the foot of the Masherbrum., India |
| SA-PLA-0041 | M-flora-0400 | iNaturalist | CC BY 4.0 | Наманган, Узбекистан |
| SA-PLA-0042 | M-flora-0235 | GBIF | CC0 1.0 | Baltistan, Dras; W. Himalaya: |
| SA-PLA-0042 | M-flora-0236 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0043 | M-flora-0237 | GBIF | CC BY 4.0 | Bhutan |
| SA-PLA-0044 | M-flora-0238 | Commons | CC BY 4.0 | — |
| SA-PLA-0047 | M-flora-0239 | iNaturalist | CC0 1.0 | At-Bashi, KG-NA, KG |
| SA-PLA-0048 | M-flora-0401 | iNaturalist | CC BY 4.0 | Алайский район, Кыргызстан |
| SA-PLA-0049 | M-flora-0402 | iNaturalist | CC0 1.0 | CXGM+RPV, Naryn, Kirghizistan |
| SA-PLA-0054 | M-flora-0240 | GBIF | CC BY 4.0 | Karakoram galciers, at Baltoro Camp. |
| SA-PLA-0054 | M-flora-0241 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0055 | M-flora-0242 | Commons | CC BY-SA 2.0 | — |
| SA-PLA-0056 | M-flora-0243 | Commons | CC BY 4.0 | — |
| SA-PLA-0057 | M-flora-0244 | GBIF | CC BY 4.0 | Gorge to S. of the Minaret of Djam, Afghanistan |
| SA-PLA-0057 | M-flora-0245 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0058 | M-flora-0246 | iNaturalist | CC BY 4.0 | Uttarakhand 246443, India |
| SA-PLA-0059 | M-flora-0403 | iNaturalist | CC BY 4.0 | Balkh, Afghanistan |
| SA-PLA-0062 | M-flora-0247 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0063 | M-flora-0248 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0064 | M-flora-0249 | GBIF | CC BY 4.0 | Karakoram, Haramosh Range, Mani Basin, Camp 1, Pakistan |
| SA-PLA-0064 | M-flora-0250 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0065 | M-flora-0251 | GBIF | CC BY 4.0 | Karakoram, Haramosh Range, between Camp 1 and Haramosh La, Pakistan |
| SA-PLA-0065 | M-flora-0252 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0066 | M-flora-0253 | iNaturalist | CC BY 4.0 |  Kazakhstan, Almaty SE environs, Zailiyskiy Alatau Mts, the Makaya Almatinka River valley left slope upstreams of the Mynzhylky Reservoir |
| SA-PLA-0067 | M-flora-0254 | GBIF | CC BY 4.0 | Afghanistan, Badakhshan-Wakhan, 1 mile E of Qala Panj, c. 2900 m, Afghanistan |
| SA-PLA-0067 | M-flora-0255 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0069 | M-flora-0404 | iNaturalist | CC BY 4.0 | Dushanbe, TJ |
| SA-PLA-0070 | M-flora-0256 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0071 | M-flora-0257 | Commons | CC BY 4.0 | — |
| SA-PLA-0073 | M-flora-0405 | iNaturalist | CC BY 4.0 | Самарканд, Самаркандская область, Узбекистан |
| SA-PLA-0074 | M-flora-0258 | GBIF | CC BY 4.0 | Pakistan |
| SA-PLA-0076 | M-flora-0259 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN |
| SA-PLA-0078 | M-flora-0260 | GBIF | CC BY 4.0 | India |
| SA-PLA-0081 | M-flora-0261 | GBIF | CC BY 4.0 | Tadschikistan, Berg-Badakhshan; Pamir  Distrikt Shughnon; etwa 22 km SSW Khorugh in der Panj-Schlucht nahe Nishusp; 2190 m Seehöhe; 71°29'58"E 37°18'13"N ±50 m, Tajikistan |
| SA-PLA-0081 | M-flora-0262 | GBIF | CC BY-NC 4.0 (NC) | N.W.F.P., Pakistan |
| SA-PLA-0082 | M-flora-0406 | iNaturalist | CC BY 4.0 | Нарпайский район, Самаркандская область, Узбекистан |
| SA-PLA-0083 | M-flora-0263 | Commons | CC BY 4.0 | — |
| SA-PLA-0084 | M-flora-0264 | Commons | CC BY 4.0 | — |
| SA-PLA-0085 | M-flora-0265 | GBIF | CC BY 4.0 | W. himalaya, District. Baltistan. |
| SA-PLA-0087 | M-flora-0266 | iNaturalist | CC BY 4.0 |  Kazakhstan, Almaty SE environs, Zailiyskiy Alatau Mts, the Makaya Almatinka River valley left slope upstreams of the Mynzhylky Reservoir |
| SA-PLA-0088 | M-flora-0267 | GBIF | CC BY 4.0 | Karakorum, Zwischen Gasherbrum und Shigar,   zwischen Bardumal und Askole. 3500 m., Pakistan |
| SA-PLA-0089 | M-flora-0268 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0090 | M-flora-0269 | GBIF | CC BY 4.0 | Above Baltit, Hunza, India |
| SA-PLA-0090 | M-flora-0270 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0091 | M-flora-0271 | Commons | CC BY 4.0 | — |
| SA-PLA-0092 | M-flora-0272 | GBIF | CC BY-SA 4.0 | Sweden |
| SA-PLA-0093 | M-flora-0273 | GBIF | CC0 1.0 | Tana Xiang: Beng Ge Tong, Xizang, China |
| SA-PLA-0094 | M-flora-0274 | Commons | CC BY 4.0 | — |
| SA-PLA-0095 | M-flora-0275 | Commons | CC BY 4.0 | — |
| SA-PLA-0096 | M-flora-0276 | GBIF | CC BY 4.0 | Pipting, Zanskar district, Jammu and Kashmir State, India |
| SA-PLA-0097 | M-flora-0277 | GBIF | CC BY 4.0 | Nepal |
| SA-PLA-0099 | M-flora-0278 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0101 | M-flora-0279 | GBIF | CC BY 4.0 | Karakorum |
| SA-PLA-0102 | M-flora-0280 | GBIF | CC BY-SA 4.0 | Karakoram, Gharesa glacier base camp, 13 miles East of nagar., Pakistan |
| SA-PLA-0102 | M-flora-0281 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0104 | M-flora-0282 | Commons | CC BY 4.0 | — |
| SA-PLA-0105 | M-flora-0283 | GBIF | CC0 1.0 | Yecheng Xian[Kargilik]. N and below pass, N of Mazar along route 219 from Yecheng to Mazar, Kunlun Shan., Xinjiang, China |
| SA-PLA-0106 | M-flora-0284 | Commons | CC BY 4.0 | — |
| SA-PLA-0108 | M-flora-0285 | Commons | CC BY 4.0 | — |
| SA-PLA-0109 | M-flora-0286 | iNaturalist | CC BY 4.0 | Yukon, Canada |
| SA-PLA-0110 | M-flora-0287 | GBIF | CC0 1.0 | Yecheng[Kargilik]; N side of pass N of Mazar along route 219 from Yecheng to Mazar, Kunlun Shan., Xinjiang, China |
| SA-PLA-0111 | M-flora-0288 | GBIF | CC BY 4.0 | Baltistan, Tal nördlich vom Skoro La, Moränenschutt, Pakistan |
| SA-PLA-0111 | M-flora-0289 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0112 | M-flora-0290 | GBIF | CC BY 4.0 | Buryatia, Russian Federation |
| SA-PLA-0112 | M-flora-0291 | GBIF | CC BY-NC 4.0 (NC) | Gorno-Altay, Russian Federation |
| SA-PLA-0113 | M-flora-0292 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0113 | M-flora-0293 | GBIF | CC BY-NC 4.0 (NC) | Leninabad, Tajikistan |
| SA-PLA-0114 | M-flora-0294 | GBIF | CC BY 4.0 | Wakhan Province. Side valley to the E. of the Tergan Qurum Valley; S. of Lake Bishutik., Afghanistan |
| SA-PLA-0115 | M-flora-0295 | iNaturalist | CC BY 4.0 | Медеуский район, Алматы, Казахстан |
| SA-PLA-0116 | M-flora-0296 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN |
| SA-PLA-0117 | M-flora-0297 | GBIF | CC BY-SA 4.0 | — |
| SA-PLA-0118 | M-flora-0407 | iNaturalist | CC BY 4.0 | Khudzhand, TJ |
| SA-PLA-0119 | M-flora-0408 | iNaturalist | CC BY 4.0 | PW6H+37C, Samarqand, Samarqand viloyati, Oʻzbekiston |
| SA-PLA-0120 | M-flora-0298 | GBIF | CC BY 4.0 | Kazakhstan |
| SA-PLA-0121 | M-flora-0409 | iNaturalist | CC BY 4.0 | Gagarin Street, Dushanbe, Dushanbe, TJ |
| SA-PLA-0122 | M-flora-0299 | GBIF | CC BY 4.0 | Kyrgyzstan |
| SA-PLA-0123 | M-flora-0300 | GBIF | CC BY-SA 4.0 | — |
| SA-PLA-0124 | M-flora-0410 | iNaturalist | CC BY 4.0 | Алайский район, Кыргызстан |
| SA-PLA-0126 | M-flora-0301 | GBIF | CC BY 4.0 | Pakistan |
| SA-PLA-0129 | M-flora-0411 | iNaturalist | CC BY 4.0 | Urango 194201 |
| SA-PLA-0131 | M-flora-0412 | iNaturalist | CC BY 4.0 | Dushanbe, TJ |
| SA-PLA-0132 | M-flora-0302 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0132 | M-flora-0303 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0133 | M-flora-0304 | GBIF | CC BY 4.0 | Kashmir. Baltistan. Thalle La, Pakistan |
| SA-PLA-0134 | M-flora-0305 | GBIF | CC BY 4.0 | Natter Lakes., Pakistan |
| SA-PLA-0135 | M-flora-0306 | iNaturalist | CC BY 4.0 | Murghob, TJ-BK, TJ |
| SA-PLA-0136 | M-flora-0307 | GBIF | CC0 1.0 | 2e Karakoroem-Expeditie, Shimshal., unknown or invalid |
| SA-PLA-0137 | M-flora-0308 | GBIF | CC BY 4.0 | Padum, Zanskar district, India |
| SA-PLA-0137 | M-flora-0309 | GBIF | CC BY-NC 4.0 (NC) | Himachal Pradesh, India |
| SA-PLA-0138 | M-flora-0310 | iNaturalist | CC BY 4.0 | 5CFW+7X3, Тосор, Кыргызстан |
| SA-PLA-0139 | M-flora-0311 | GBIF | CC0 1.0 | Hattar Bandi Hills, Kyber Pakhtunkhwa, Pakistan |
| SA-PLA-0140 | M-flora-0312 | GBIF | CC BY 4.0 | Karakoram, Haramosh Range, Mani Basin, right bank, Pakistan |
| SA-PLA-0140 | M-flora-0313 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0141 | M-flora-0413 | iNaturalist | CC BY 4.0 | Stok Palace, Stok, 194101 |
| SA-PLA-0142 | M-flora-0314 | iNaturalist | CC0 1.0 | Distretto di Ak-Suu, Kirghizistan |
| SA-PLA-0143 | M-flora-0315 | GBIF | CC BY 4.0 | Pamir and Thian Shan Journey |
| SA-PLA-0144 | M-flora-0414 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN (observer obscured the exact location) |
| SA-PLA-0145 | M-flora-0316 | GBIF | CC BY 4.0 | Kashmir (Prov. Ladakh), in montibus Karakorum, camp. 726. - Expeditio centrali-asiatica sub duce D:ris Sven Hedin |
| SA-PLA-0145 | M-flora-0317 | GBIF | CC BY-NC 4.0 (NC) | Gorno-Altay, Russian Federation |
| SA-PLA-0146 | M-flora-0318 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0147 | M-flora-0319 | iNaturalist | CC BY 4.0 | Urango 194201 |
| SA-PLA-0148 | M-flora-0320 | GBIF | CC0 1.0 | Western Himalayas, Ke La, Ladak, Kashmir. Along lake, Ladakh, India |
| SA-PLA-0148 | M-flora-0321 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0149 | M-flora-0322 | Commons | CC BY 4.0 | — |
| SA-PLA-0151 | M-flora-0323 | iNaturalist | CC BY 4.0 | 中国青海省玉树藏族自治州玉树市 |
| SA-PLA-0154 | M-flora-0324 | Commons | CC BY 4.0 | — |
| SA-PLA-0155 | M-flora-0325 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0156 | M-flora-0415 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0158 | M-flora-0326 | GBIF | CC BY 4.0 | Lulusar road, Khyber Pakhtunkhwa, Pakistan |
| SA-PLA-0158 | M-flora-0327 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0159 | M-flora-0328 | iNaturalist | CC BY 4.0 | Urango 194201 |
| SA-PLA-0160 | M-flora-0329 | GBIF | CC BY 4.0 | upper hunza, Khyber Pakhtunkhwa, Pakistan |
| SA-PLA-0160 | M-flora-0330 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0162 | M-flora-0331 | iNaturalist | CC BY 4.0 | Алайский район, Кыргызстан |
| SA-PLA-0164 | M-flora-0332 | GBIF | CC0 1.0 | Khunjerab Valley. |
| SA-PLA-0164 | M-flora-0333 | GBIF | CC BY-NC 4.0 (NC) | Gorno-Badakhshan, Tajikistan |
| SA-PLA-0165 | M-flora-0334 | GBIF | CC BY 4.0 | Kashmir [India/Pakistan] |
| SA-PLA-0166 | M-flora-0335 | GBIF | CC BY 4.0 | Punjab, Pakistan |
| SA-PLA-0168 | M-flora-0336 | GBIF | CC BY 4.0 | Dan Chene, Khyber Pakhtunkhwa, Pakistan |
| SA-PLA-0170 | M-flora-0337 | GBIF | CC0 1.0 | Tadzhikistania, Pamir Centralis, in praticulo salsuginoso in valle fl. Murgab prope ostium, fl. Pschart Zapadnyj., Tajikistan |
| SA-PLA-0172 | M-flora-0338 | GBIF | CC BY 4.0 | Gorno-Altay, Russian Federation |
| SA-PLA-0173 | M-flora-0339 | GBIF | CC BY 4.0 | Kolohoi [Kolhoi, Kolahoi] valley; pass "14422 ft.", Jammu and Kashmir, India |
| SA-PLA-0174 | M-flora-0340 | GBIF | CC BY 4.0 | Ladakh; Rungoum, 1 km. W. of Zuildo, Mountain slope facing east., India |
| SA-PLA-0175 | M-flora-0341 | GBIF | CC BY 4.0 | Karakoram, Pakistan |
| SA-PLA-0176 | M-flora-0342 | GBIF | CC0 1.0 | Bumburet; Sublocality: Bumburet Batrik., KhyberPashtunkwa, Pakistan |
| SA-PLA-0177 | M-flora-0343 | GBIF | CC0 1.0 | Kyrgyzstan (Central Asia) |
| SA-PLA-0178 | M-flora-0344 | GBIF | CC BY 4.0 | Pamir and Thian Shan. |
| SA-PLA-0179 | M-flora-0345 | GBIF | CC BY 4.0 | Central Himalaya, Canja La (N flaule), India |
| SA-PLA-0181 | M-flora-0346 | iNaturalist | CC BY 4.0 | Bayanzürkh, Hövsgöl, Mongolia |
| SA-PLA-0182 | M-flora-0416 | iNaturalist | CC BY 4.0 | Central Avenue, Dushanbe, TJ |
| SA-PLA-0183 | M-flora-0347 | GBIF | CC BY 4.0 | Salang Pass, Afghanistan |
| SA-PLA-0183 | M-flora-0348 | GBIF | CC BY-NC 4.0 (NC) | Gorno-Altay, Russian Federation |
| SA-PLA-0186 | M-flora-0349 | GBIF | CC BY 4.0 | Pamir region |
| SA-PLA-0188 | M-flora-0350 | GBIF | CC BY 4.0 | S side of Pamir Pass: near Shuwart, Pakistan |
| SA-PLA-0189 | M-flora-0351 | iNaturalist | CC0 1.0 | Saundkoti, Uttarakhand  |
| SA-PLA-0190 | M-flora-0352 | Commons | CC BY 4.0 | — |
| SA-PLA-0191 | M-flora-0353 | GBIF | CC BY 4.0 | Kashmir, Baltistan,, Pakistan |
| SA-PLA-0191 | M-flora-0354 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0192 | M-flora-0355 | iNaturalist | CC BY 4.0 | Gayskiy rayon, Orenburg, Russia |
| SA-PLA-0193 | M-flora-0356 | iNaturalist | CC BY 4.0 | Chakseruwa, Uttarakhand 263136, India |
| SA-PLA-0195 | M-flora-0417 | iNaturalist | CC BY 4.0 | Leh (Ladakh), IN-JK, IN |
| SA-PLA-0196 | M-flora-0357 | GBIF | CC BY-SA 4.0 | — |
| SA-PLA-0199 | M-flora-0358 | Commons | CC BY 4.0 | — |
| SA-PLA-0201 | M-flora-0418 | iNaturalist | CC BY 4.0 | Leh |
| SA-PLA-0202 | M-flora-0359 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0202 | M-flora-0360 | GBIF | CC BY-NC 4.0 (NC) | Namangan, Uzbekistan |
| SA-PLA-0203 | M-flora-0361 | iNaturalist | CC BY 4.0 | Hemis 194201 |
| SA-PLA-0207 | M-flora-0362 | GBIF | CC0 1.0 | Kashmir. Mt. Apharwat., Jammu and Kashmir, India |
| SA-PLA-0207 | M-flora-0363 | GBIF | CC BY-NC 4.0 (NC) | Qinghai, China |
| SA-PLA-0208 | M-flora-0364 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0208 | M-flora-0365 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0209 | M-flora-0419 | iNaturalist | CC BY 4.0 | BOGDANG NOBRA, Bogdang, 194401 |
| SA-PLA-0210 | M-flora-0420 | iNaturalist | CC BY 4.0 | Urango 194201 |
| SA-PLA-0211 | M-flora-0366 | GBIF | CC BY 4.0 | Tadschikistan, Berg-Badakhshan; Pamir  Distrikt Darvoz; etwa 15 km E Qala-i Khumb und 6,5 km E Kevron in der Schlucht des Panj; 1350 m Seehöhe; 70°57'32"E 38°27'33"N ±50 m, Tajikistan |
| SA-PLA-0212 | M-flora-0367 | GBIF | CC BY 4.0 | Kashmir; Karakoram Range, Baltistan; Upper end of Hushe Valley, Ghondakoro Glacier basin at the foot of the Masherbrum., India |
| SA-PLA-0212 | M-flora-0368 | GBIF | CC BY-NC 4.0 (NC) | Jammu and Kashmir, India |
| SA-PLA-0224 | M-flora-0369 | GBIF | CC BY 4.0 | Borit Jil (a small Salie lake PH. 89) Hunza Valley, Karakoram mountains, Pakistan |
| SA-PLA-0224 | M-flora-0370 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0225 | M-flora-0371 | GBIF | CC0 1.0 | Kashi city, Xinjiang, China |
| SA-PLA-0226 | M-flora-0421 | iNaturalist | CC BY 4.0 | X673+3CR Changthang Cold Desert Wildlife Sanctuary, Pangong Lake Rd, Merak, Erad, 194201 |
| SA-PLA-0227 | M-flora-0422 | iNaturalist | CC BY 4.0 | Pamir Highway, Dushanbe, TJ |
| SA-PLA-0229 | M-flora-0423 | iNaturalist | CC BY 4.0 | Ayni, TJ-LE, TJ |
| SA-PLA-0230 | M-flora-0372 | iNaturalist | CC0 1.0 | ул. Степанищева, Волгоград, Волгоградская обл., Россия, 400062 |
| SA-PLA-0231 | M-flora-0373 | iNaturalist | CC BY 4.0 | Dushanbe, TJ |
| SA-PLA-0234 | M-flora-0424 | iNaturalist | CC BY 4.0 | JW7Q+37, Самарканд, Самаркандская область, Узбекистан |
| SA-PLA-0235 | M-flora-0425 | iNaturalist | CC BY 4.0 | Hissor, TJ-RR, TJ |
| SA-PLA-0238 | M-flora-0426 | iNaturalist | CC BY 4.0 | 56VP+XMV Mutnyye Ozora, Tajikistan |
| SA-PLA-0239 | M-flora-0374 | Commons | CC0 | — |
| SA-PLA-0241 | M-flora-0427 | iNaturalist | CC BY 4.0 | Jomboy District, Samarqand Region, Uzbekistan |
| SA-PLA-0243 | M-flora-0428 | iNaturalist | CC BY 4.0 | 65FG+F3F, Alchi, 194106 |
| SA-PLA-0244 | M-flora-0375 | GBIF | CC BY 4.0 | Kashmir: stony slopes above the road near the bridge, Sonamarg., India |
| SA-PLA-0244 | M-flora-0376 | GBIF | CC BY-NC 4.0 (NC) | Northern Areas, Pakistan |
| SA-PLA-0245 | M-flora-0429 | iNaturalist | CC BY 4.0 | Чон-Алайский район, Кыргызстан |
| SA-PLA-0246 | M-flora-0430 | iNaturalist | CC BY 4.0 | H2XX+CRX, Самарканд, Самаркандская область, Узбекистан |
| SA-PLA-0249 | M-flora-0431 | iNaturalist | CC BY 4.0 | Taylak District, Samarqand Region, Uzbekistan |
| SA-PLA-0251 | M-flora-0432 | iNaturalist | CC BY 4.0 | Aybak, Afghanistan |
| SA-PLA-0252 | M-flora-0433 | iNaturalist | CC BY 4.0 | Самарканд, Самаркандская область, Узбекистан |
| SA-PLA-0255 | M-flora-0434 | iNaturalist | CC BY 4.0 | Kargil, IN-JK, IN |
| SA-PLA-0256 | M-flora-0435 | iNaturalist | CC BY 4.0 | Tasmachi, Samarqand Region, Uzbekistan |
| SA-PLA-0257 | M-flora-0377 | Commons | CC BY 4.0 | — |
| SA-PLA-0258 | M-flora-0378 | GBIF | CC BY 4.0 | Nearest Named Place: Karakoram |
| SA-PLA-0260 | M-flora-0379 | GBIF | CC BY 4.0 | Ulter nullah, Hunza, Gilgit, Pakistan |
| SA-PLA-0262 | M-flora-0380 | GBIF | CC BY 4.0 | Kashmir; north of Joche Phirché, India |
| SA-PLA-0263 | M-flora-0381 | GBIF | CC BY 4.0 | Tajikistan |
| SA-PLA-0265 | M-flora-0436 | iNaturalist | CC BY 4.0 | Чон-Алайский район, Кыргызстан |
| SA-PLA-0268 | M-flora-0382 | GBIF | CC BY 4.0 | India |
| SA-PLA-0271 | M-flora-0383 | iNaturalist | CC BY 4.0 | Urango 194201 |
| SA-PLA-0274 | M-flora-0384 | iNaturalist | CC BY 4.0 | Узгенский район, Кыргызстан |
| SA-PLA-0276 | M-flora-0385 | Commons | CC BY 4.0 | — |
| SA-PLA-0277 | M-flora-0386 | GBIF | CC BY 4.0 | Gorno-Badakhshan, Tajikistan |
| SA-PLA-0278 | M-flora-0387 | GBIF | CC0 1.0 | Mehnain, North-West Frontier, Pakistan |
| SA-PLA-0279 | M-flora-0437 | iNaturalist | CC BY 4.0 | Пайарыкский район, Самаркандская область, Узбекистан |
| SA-PLA-0280 | M-flora-0388 | iNaturalist | CC0 1.0 | Do'rvoljin, Zavkhan, Mongolia |
| SA-PLA-0283 | M-flora-0389 | iNaturalist | CC BY 4.0 | Shahrinav, Tadzhikistan Territories, Tajikistan |
| SA-PLA-0284 | M-flora-0390 | iNaturalist | CC BY 4.0 | Karasayskiy, Almaty, Kazakhstan |
| SA-PLA-0285 | M-flora-0391 | iNaturalist | CC BY 4.0 | Leh (Ladakh), Jammu and Kashmir, India |
| SA-PLA-0286 | M-flora-0392 | iNaturalist | CC BY 4.0 | Jammu and Kashmir, IN (observer obscured the exact location) |
| SA-PLA-0287 | M-flora-0393 | iNaturalist | CC BY 4.0 | Варзобский район, Таджикистан |
