# Research log: Minerals, rocks and geology (Shimshal)

Agent: minerals/rocks/geology. Date of work: 2026-12-14.
Files written: `data/minerals/minerals.json` (SA-MIN-0001–0014), `data/minerals/rocks.json` (SA-ROC-0001–0010),
`data/geography/geology-structures.json` (SA-TEC-0001–0017), `data/sources/minerals-sources.json` (S-MIN-0001–0016).
Raw downloads are in the scratchpad only (`/private/tmp/claude-501/s/292579117059/scratchpad/minerals/dl/`).

## Summary
- 14 mineral entries, all Level 1 (13 in category `mineral`, plus placer gold in category `ore`). No gemstone entry: **no gemstone occurrence in Shimshal was found in any source seen.**
  Garnet and tourmaline are recorded only as metamorphic or detrital grains. Neither is gem material.
- 10 rock entries, all Level 1.
- 17 geology/tectonic entries: 16 at Level 1 and 1 at Level 4 (the Upper Hunza Fault, whose extension into Shimshal is only "possible").
- No coordinates are recorded, because no source gave any. The map sheet of Zanchi & Gaetani (1994) was not seen.

## Searches and databases (2026-12-14)
- Web searches: "mindat Shimshal Hunza Gilgit-Baltistan locality minerals"; "Shimshal valley geology Gaetani Northern Karakoram stratigraphy Permian";
  "\"Shimshal\" mineral occurrence copper OR gold OR marble OR skarn OR talc geological survey"; "Zanchi Gaetani Upper Hunza geological map Chapursan Shimshal Pass 1:150,000";
  "Casnedi Nicora Short notes on the Shimshal Valley geology"; "Shimshal granite pluton OR granodiorite Karakoram age U-Pb";
  "Shimshal Valley placer gold Karakoram Block"; "Shimshal gemstones crystals local people mining OR gold washing"; "Shimshal geology slate OR dolomite OR Gircha OR Misgar 2010..2024";
  "Zanchi Gaetani 2011 geology of the Karakoram range 1:100,000".
- **Mindat**: blocked. curl got a Cloudflare bot challenge and WebFetch got HTTP 403, so no Mindat locality data was used. The challenge was not bypassed.
  Search snippets showed no Shimshal locality page. Mindat should be checked by hand in a browser.
- Crossref API: bibliographic queries used to confirm the DOIs and abstracts of Alam et al. 2023, Zanchi 1993 and Gaetani et al. 1990.
- OpenAlex API: used for the abstracts of Gaetani et al. 1990 and Gaetani et al. 1993. Zanchi & Gritti 1996 had no abstract. Some queries returned errors, probably from rate limiting.
- webmineral.com (`/data/<Name>.shtml`): used for general properties of 11 species only (S-MIN-0010).

## Sources accessed vs discovered
Full text:
- Casnedi & Nicora 1985 (S-MIN-0001). This is a scanned PDF, OCR'd with tesseract. It is the only dedicated Shimshal geology paper. The journal site dates it v.90 (1984), but page 1 reads "Marzo 1985".
- Zanchi & Gaetani 1994 (S-MIN-0002). Only the text was read. The enclosed 1:150,000 map was not seen.
- Gaetani et al. 1995 (S-MIN-0003). Regional paper with a "Shimshal section".
- Tahirkheli et al. 1990 (S-MIN-0007).

Abstract only:
- Zanchi 1993 (S-MIN-0004). Key source for chloritoid, andalusite and garnet, and for the Shimshal Pass granites.
- Alam et al. 2023 (S-MIN-0005). Shimshal placer gold and pyrite.
- Alam et al. 2019 (S-MIN-0006).
- Gaetani et al. 1990 (S-MIN-0008).

Partial text:
- Saka 2024, Pamir Times opinion piece (S-MIN-0009). Read through a page-summary fetch.
- GSP Information Release 115 (S-MIN-0015). Only 2 pages are online, and the report does not cover Shimshal.

Metadata or cited only:
- Zanchi & Gaetani 1994 map sheet (S-MIN-0011).
- Desio 1964 map (S-MIN-0012).
- Searle 1991 (S-MIN-0013).
- Debon et al. 1987 (S-MIN-0014).
- Zanchi & Gaetani 2011 (S-MIN-0016).

## How levels were assigned
- Level 1 was given when a source names the Shimshal valley, Shimshal village, the Zardgar Bin gully, the Mulungutti moraine or the Shimshal Pass. Abstract-only sources were accepted for Level 1 when the abstract itself names Shimshal. The access type is recorded so these can be re-checked against the full text.
- Level 4 was used for unit-wide statements and for mixed localities:
  - "Passu to Shimshal" placers.
  - Andalusite around Misgar/Guhjal plutons generally.
  - Desio's correlation, which is cited only.
- Level 5 was used for the 2024 rumour of gold and minerals and the mining leases at the Yazghil–Khurdopin confluence. It is kept as a `community_report` claim, not as evidence.
- Hunza ruby/spinel, Nagar, Shigar/Skardu pegmatites and Chumar Bakhoor were **not** included. No source shows their host units passing through Shimshal.

## Conflicts preserved
- **Dyke composition:** Casnedi & Nicora's abstract calls the dykes "ultrabasic", but their text gives about 50% SiO2 with high alkalis (SA-ROC-0010).
- **Structural framework:** Tahirkheli et al. 1990 put Shimshal on the SW flank of a Sost mega-anticline and drop the names Misgar Slate and Kilik Fm. Gaetani et al. 1995 explicitly do not follow this (SA-TEC-0009).
- **Lower-gorge dolomites:** Desio (1964, cited) mapped them as Triassic Gujhal Dolomites. Casnedi & Nicora named them Karum Kush Dolomites and doubted that correlation. Zanchi & Gaetani 1994 describe Guhjal Unit dolomitic marbles ending in the lowermost valley (SA-TEC-0015, -0017; SA-ROC-0003). Whether these are the same body is not stated.
- **Shimshal Slates:** Casnedi & Nicora call them Carboniferous(?). Later workers assign the regional slates to the Gircha Fm/Pasu Slates and the Misgar Slates (SA-TEC-0014).

## Units checked but not included
- **Kilik Formation:** only known in Shimshal from Desio's 1964 map, cited via Casnedi & Nicora. Tahirkheli et al. withdrew the name.
- **Wirokhun and Borom formations, Aghil Fm, Ashtigar/Yashkuk/Reshit/Tupop/Darband formations:** described in the Sost Unit, but no Shimshal-specific locality was found in the text read.
- **Main Karakoram Thrust and Karakoram Fault:** no source seen places either one in or bounding Shimshal. The MKT lies south of the batholith. The Karakoram Fault lies further east and north-east, on the Chinese side, and is not mentioned in any Shimshal context.
- **Rakaposhi:** not relevant.

## Gaps and next steps
1. Obtain the Zanchi & Gaetani 1994 1:150,000 map sheet. It is the key source for unit boundaries and any coordinates in Shimshal.
2. Obtain the full text of Zanchi 1993 (GSL SP 74) for the exact Shimshal Pass granite and contact-aureole localities and the garnet species.
3. Obtain the full text of Alam et al. 2023 for the sample sites, the heavy-mineral list and any coordinates.
4. Check Zanchi & Gaetani 2011 and Zanchi & Gritti 1996 (Tectonophysics 260) for coverage of Shimshal.
5. Check Mindat by hand.
6. Check Geological Survey of Pakistan reports for the Shimshal/Gojal areas. The online GSP report covers only the Karakoram Highway corridor.
7. No Shimshal Pamir (Z3) geology was found beyond the "near Shimshal Pass" granites and phyllites.
8. Wakhi names for rocks and minerals, and community knowledge of gold washing or specimen collecting in Shimshal, are entirely missing and need local input.

---

# Wave 2 (geo agent, 2026-12-14)

**New entries (7, all Level 1, from full texts already registered):**
- SA-MIN-0015 Plagioclase (sodic "acid plagioclase"): detrital grains in Shimshal Slates sandstones and relics in altered dykes (Casnedi & Nicora 1985 pp. 465–466); subarkoses in the Zardgar Bin gully (Gaetani et al. 1995 p. 133). General properties from webmineral (oligoclase page); Mohs left null because the webmineral value (7) looks unreliable for plagioclase.
- SA-ROC-0011 Siltstone (Shimshal Slates; Panjshah Fm at Lupghar), SA-ROC-0012 Marl (green marls in the Karum Kush section, Fig. 3; Lupghar Fm Member 2 ~130 m in the Shimshal valley, p. 133), SA-ROC-0013 Dolomitic breccia (Fig. 3b), SA-ROC-0014 Stromatolitic dolomite (Fig. 3), SA-ROC-0015 Quartzite (Pasu Slates p. 468; boudinaged quartzitic layers, Zanchi & Gaetani 1994 p. 129), SA-ROC-0016 Gneiss — as pebbles only (Gircha Fm conglomerates "further to the south in Shimshal", Gaetani et al. 1995 p. 113).
- SA-MIN-0001 Gold: historical claim added — gold washers met by Schomberg in June 1934 found the river too high for washing and "very little gold" by the Shimshal Pass (pp. 35–36, 72). No statement on quantity or value.

**Mindat:** still blocked (HTTP 403 for `search.php?search=Shimshal` and locality pages) — logged in `research/blocked/geo.md`. Web search found no Shimshal locality page.

**Not entered:** Permian brachiopods from the Shimshal section (e.g. *Trigonotreta paucicostulata*, *Hunzina tenuisulcata*; Gaetani et al. 1995 p. 115 plate captions) and fusulinids/dasycladacean algae from the Zardgar Bin gully — fossils have no category in the current schema; suggest a future "fossil" category. No gemstones, no commercial-deposit statements.

**Still missing:** the Zanchi & Gaetani (1994) 1:150,000 map sheet — the ITU Istanbul digital-collection page loads, but the image is served only through a JavaScript viewer (see blocked log). Zanchi 1993 full text (garnet species, Shimshal Pass granite localities) and Alam et al. 2023 full text still not obtained.
