# Geographical Research Scope (preliminary)

> Status: **preliminary**. This file is refined by the geography research (see `research/geography-scope.md`).
> Boundaries here are research boundaries, not administrative or land-tenure claims.

Shimshal must not be equated with all of Hunza, Gilgit-Baltistan or the Karakoram.
Every record is assigned a `scope_zone`:

| Zone | Name | Treatment |
|---|---|---|
| `Z1` | Shimshal village and its cultivated land | In scope — core |
| `Z2` | Shimshal Valley (Shimshal River corridor from its confluence with the Hunza River up to and beyond the village, with side valleys) | In scope |
| `Z3` | Shimshal Pamir (high plateau around Shimshal Pass, its lakes and pastures) | In scope |
| `Z4` | Traditional Shimshali grazing territories outside Z1–Z3 | In scope, boundaries need local verification |
| `Z5` | Surrounding mountains and glaciers draining into Shimshal | In scope |
| `Z6` | Adjacent Khunjerab National Park and neighbouring valleys (e.g. Ghujerab, Khunjerab, Upper Hunza at Passu/Sost, Braldu/Shaksgam side) | **Context only** — records here support at most Level 4 for Shimshal unless the locality is also in Z1–Z5 |
| `Z7` | Wider Karakoram / Gilgit-Baltistan / Pamir | **Context only** — never evidence of Shimshal occurrence |

## Provisional query bounding box
For database queries (GBIF, iNaturalist, eBird, Mindat, GLIMS) researchers use a deliberately generous box,
then assign each record to a zone by locality text and coordinates:

- latitude 36.20 – 36.95 °N
- longitude 74.85 – 76.00 °E

Records inside the box but outside Z1–Z5 (e.g. Passu, Sost, Khunjerab Pass, Chinese side) are Z6.
