# Education research log

Agent: EDUCATION research agent. Date: 2026-12-14.
Outputs: `data/education/topics.json` (22 topics, EDU-001 to EDU-022, 123 key facts), `data/sources/education-sources.json` (37 sources, S-EDU-0001 to S-EDU-0037).
Validation: `python3 scripts/validate.py` gave 0 errors and 0 warnings after the final write.

## Scope and approach
- This is educational content only. There are no catalogue entries and no evidence-level grading of occurrences. The protocol's honesty, sourcing, access and Shimshal ≠ region rules were applied throughout.
- Every `key_fact` cites one source ID and has a `locator`, which is a section, table or page as available. Many locators are section headings, because page numbers were not available from the text extraction.
- `levels.child` and `levels.intermediate` contain general explanatory text. Figures and dates in `levels.advanced` are attributed to named sources. Statements about Shimshal in `shimshal_connection` come only from Shimshal-specific sources, and gaps are stated explicitly.
- Regional evidence is labelled as regional (e.g. Baltistan snow leopard diet, Khunjerab argali, Hunza rubies). It is never presented as Shimshal evidence.

## Searches (web search, 2026-12-14)
Queries used (abridged): Farinotti 2020 Karakoram anomaly; Searle Karakoram Fault / MKT / Kohistan arc collision age; Khurdopin glacier surge 2017 lake; Butz Shimshal pastoralism; Bolch 2019 HKH Assessment ch. 7; IPCC SROCC ch. 2; Shimshal Nature Trust / Khunjerab NP; snow leopard diet Pakistan; Hewitt 2005 Karakoram anomaly; Kreutzmann "Pastoralism in Shimshal"; Shimshal yak grazing Pamir; Shimshal valley geology Permian Gaetani; Zanchi & Gaetani 2011; Hunza gemstones ruby marble; Bolch 2012 Science; Copland 2011 surging; Marco Polo sheep Khunjerab/Shimshal; snow leopard Shimshal camera trap; Central Asian Flyway CMS; Yak Grazing in the Shimshal Valley MRD 2003; Shimshal flora ethnobotany; bar-headed goose Scott 2015; Körner Alpine Plant Life; Körner 2016 cold adaptation; Storz & Scott 2019; Hewitt & Liu 2010; Ali & De Boer 2007; Shimshal trophy hunting CCHA; Khunjerab birds migration; Wakhi Shimshal history.

## Sources by access level
- **full_text (13):** Farinotti 2020 (PMC; last ~10%, the references, not read); Bhambri 2017 (PMC, ~93%); Steiner 2018 (HTML); Bolch 2012 (PDF); Körner 2016; Scott 2015; Suryawanshi 2017; Nawaz & Hameed 2015 (draft report); Haider 2018 (Mammalia aop PDF); Butz 2002; Laili Shah interview, MRD 2003; CMS CAF web page; Al Jazeera 2017 photo essay.
- **partial_text (7):** Searle & Hacker 2018; Gaetani 1995 (OCR imperfect); Bolch 2019 HKH ch. 7; Hock 2019 SROCC ch. 2; Gübelin 1982 (Hunza section); GB FWP 2024 rut survey; Storz & Scott 2019 (~64%).
- **abstract_only (5):** Hewitt 2005 (via search excerpts only); Ali & De Boer 2007 (via search excerpts); Anwar 2011; Khan et al. 2011 PJB; Kreutzmann 2025.
- **metadata_only (5):** Zanchi & Gaetani 2011; Copland 2011; Imran & Ahmad 2021 (the title was NOT verified); Körner 2021 textbook; Bocci 2017 (the author list was not verified).
- **cited_only (7):** Casnedi & Nicora 1985; Hewitt & Liu 2010; Khattak 2019; Butz 1996; Knudsen 1999; MacDonald 1998; SNT 1999 plan.

Most text was read through automated PDF-to-text extraction or HTML extraction (pdftotext / WebFetch). Raw files were kept only in the scratchpad.

## Most important sources
- Searle & Hacker 2018: Karakoram–Pamir tectonics, the c. 50 Ma collision, and the Karakoram Fault offsets.
- Gaetani et al. 1995: the only geology source accessed that names the Shimshal section. It covers Permian fossils, the section from the Shimshal bridge toward Zardgar Bin, and the Gondwana-derived block.
- Steiner et al. 2018: Khurdopin surges in 1979, 1999 and 2017, and the 2017 ice-dammed lake on the Virjerab River.
- Bhambri et al. 2017: Karakoram surge inventory and the Yazghil surge cycle.
- Farinotti et al. 2020, Bolch et al. 2012 and Bolch et al. 2019: the Karakoram anomaly and glacier processes.
- Hock et al. 2019 (SROCC ch. 2): mountain climate change figures.
- Butz 2002 and the Laili Shah interview (MRD 2003): Shimshal pastoralism, SNT and KNP.
- GB FWP 2024 and Nawaz & Hameed 2015: Shimshal blue sheep, ibex and snow leopard data.

## Conflicts preserved (not resolved)
- **Khurdopin surge date:** Steiner et al. give 1999, while Imran & Ahmad 2021 (metadata/summary only) reportedly give 2000.
- **Shyok suture closure:** Bouilhol et al. 2013 give c. 40.4 Ma (as reported by Searle & Hacker 2018), while other authors argue for Late Cretaceous docking (not accessed).
- **Karakoram Fault offset:** estimates range from 17–25 km to c. 120 km for the central segment, and c. 150 km has been proposed for the north.
- **Karakoram glacier area and volume differ by inventory:** area ranges from about 17,946 to 22,800 km², and volume from about 1,683 to 2,200 km³.
- **Khunjerab NP area:** 2,300 km² as interpreted by administrators (Butz 2002) versus about 4,400 km² (Nawaz & Hameed 2015).
- **Shimshal yaks:** about 1,000 in 1995 (SEEP survey cited by Butz) versus about 800 around 2001 (Laili Shah).
- **Bhambri 2017 surge counts:** the abstract and the results section differ (221 vs 223 phenomena).
- **CMS page:** the number of Central Asian Flyway range states is given as both 30 and 37.
- **Timing of summer migration:** unverified web accounts give mid-May or mid-June, so no month was stated in topics.
- **Gender roles in summer herding:** Al Jazeera 2017 says it is women-led, Laili Shah describes male yak herders, and Kreutzmann 2025 describes responsibilities shifting. Possibly different livestock types or periods are involved, so this is flagged as an open question.

## Local and Wakhi terms needing confirmation
These terms come from the Laili Shah interview as published in English transcription. They need local confirmation before use as names:
- Terms: shpun (herder), shpunig (herding), qurut (cheese), rogan (butter), pulos (rugs), youzeen (breeding season), nomus (sponsored community project), chat kala (cows, goats and sheep).
- Pasture and place names: Ganjdoor, Shuraghel/Suraghel, Sheralik/Shirilik/Sher Lakhash, Arab-a-Door, Rost-a-Door, Chap-a-Door, Ghorsuw, Ghor Zerav, Shireen Iloq, Chikorben, Shuwert, Shuijerav, Khizrabad, Aminabad.
- Channel names: Shevkhoon, Goz Khoon.
- The interview spells some names inconsistently.

## Gaps and items not accessed
- **No Shimshal-specific data was found for:**
  - climate station records
  - river discharge or sediment
  - glacier mass balance or ELA
  - seismicity or fault proximity
  - bird migration routes or timing
  - snow leopard or wolf diet
  - vegetation communities on the Shimshal Pamir
  - plant or animal physiology
  - gem or mineral localities (the minerals agent's remit)
- **High-priority unread sources:**
  - Butz 1996 (Canadian Geographer)
  - Kreutzmann 2025 full text (CC BY; the FU Berlin repository returned HTTP 429)
  - Knudsen 1999 (the JPE site blocked access with a bot check)
  - Hewitt & Liu 2010 (the Khurdopin flood chronology)
  - Casnedi & Nicora 1985
  - Zanchi & Gaetani 2011 (map)
  - Khattak et al. 2019 (blue sheep, Shimshal)
  - Körner 2021 textbook
  - CMS 2023 CAF Situation Analysis
- **Access failures:** BioOne pages (Hewitt 2005, Copland 2011) returned empty content. The Springer and Nature landing pages redirected to authentication. CORE returned 403, and the arizona.edu JPE site returned a bot-check page.
- **Animal adaptation sources:** I found no accessible source on the physiology of snow leopard, ibex, blue sheep or yak, so EDU-014 relies on deer mice and bar-headed goose studies.

## Suggested next steps
1. Obtain Kreutzmann 2025 and Butz 1996 to firm up EDU-020 and EDU-021 (months, gender roles, current herd sizes).
2. Have the geography agent confirm which glaciers drain to the Shimshal River (Yazghil, Momhil, Malangutti, Virjerab) and the locations of the pasture names.
3. Have the fauna agent check eBird/GBIF for migrants in the Shimshal bounding box before EDU-015 makes any local claim.
4. Look for post-2017 studies of Khurdopin and Yazghil, and 2020s geodetic mass balance for Hunza and Shimshal.
5. Look for a published geological map or description of the units along the Shimshal gorge.

## Wave 2 (stories agent, 2026-12-14)

### What changed
- **Child texts:** `levels.child` was rewritten for all 22 existing topics in the plain-language style from `docs/RESEARCH_WAVE2.md`. Each is 120–220 words in short paragraphs, with no citations. `intermediate` and `advanced` are unchanged.
- **New topics:** 29 were added, EDU-023 to EDU-051. Each has the full schema, plus `title_plain` (at most 5 words) and `art`. There are now 51 topics and 325 key facts.
- **Art briefs:** every topic now has an `art` object `{type, scene, accuracy_notes}`. The accuracy notes cite source IDs. 21 topics are animations (processes) and 30 are stills. Any source cited in the accuracy notes was added to that topic's `sources`.
- **EDU-015:** one key fact and one sentence in `shimshal_connection` were added from the 2010 Shimshal Pamir bird survey (S-FLO-0001).
- **Fun facts:** `fun-facts.json` has 3–5 facts per new topic, each traced to a key fact. `meta.minutes` was recalculated for all topics as (child words + fun-fact words) / 110 words per minute, rounded, with a minimum of 1. This is a slow reading pace, chosen for young readers. Every topic now comes out at 2 minutes.
- **Sources:** 58 new sources were added, S-EDU-0100 to S-EDU-0157. Existing sources were reused: S-FLO-0001 (Khan et al. 2012, Shimshal Pamir Lakes), S-FLO-0005 (Khan 2012 thesis), S-FLO-0006 and S-FLO-0007 (Mountain Voices testimonies), and several S-EDU sources. Three existing records were upgraded:
  - S-EDU-0035 (Kreutzmann 2025) is now full_text, read from the ICIMOD PDF.
  - S-EDU-0029 (Khan et al. 2011) is now full_text.
  - S-EDU-0028 (Khattak) is now abstract_only.

### Method
Three research sub-agents read the sources and recorded facts with locators in the scratchpad. These are the only basis for the new text.
- **Access types:** most sources were read in full (PDF or HTML extraction). Six are abstract-only: Rashid 2023, Ali 2019, Blumstein & Arnold 1998, Hawkes 2011, Tsukaya 2002 and Khattak. The two GBIF API queries are marked `database_query`.
- **People:** no living private person is named in reader text. Testimony is attributed to the published collection.
- **Local words:** only words printed in sources are used. Only "pamer" is explicitly labelled Wakhi (Kreutzmann 2025). Other terms (kuch, qurut, nomus, rajaki, Mirgichig, razh and others) are given as printed, and their language is not claimed.
- **Traditional plant uses:** these are written as "reported traditional use", with the place where they were documented.

### New topics
| ID | Story |
|---|---|
| 023 | Pamir journey |
| 024 | Dairy work at the huts |
| 025 | Pasture festivals |
| 026 | The road |
| 027 | Wakhi language |
| 028 | Wakhi house |
| 029 | Porters and mountaineers |
| 030 | Shimshal Nature Trust zones |
| 031 | Nomus and rajaki |
| 032 | Meltwater irrigation |
| 033 | Snow leopard |
| 034 | Marco Polo sheep |
| 035 | Ibex |
| 036 | Blue sheep |
| 037 | Golden marmot |
| 038 | Bearded vulture |
| 039 | Yaks |
| 040 | Living with predators |
| 041 | Migrating birds |
| 042 | Shuvorth (the Pamir lake) |
| 043 | Khurdopin 2017 |
| 044 | Cold plants |
| 045 | Useful plants |
| 046 | Sea fossils |
| 047 | Hunza rubies (regional, not Shimshal) |
| 048 | Night sky |
| 049 | Seasons |
| 050 | Learning together |
| 051 | Kind visitor |

### Conflicts preserved
- **Road:** sources give 17, 18 or 20 years of construction, and a length of 55 km or 62 km.
- **Mountaineering school:** founded in 2007 or 2009.
- **Pamir dates:** the departure is mid-May, the first week of May, or 16 May 2023. The return is by 10 September or on 10 October (2023).
- **Yaks:** about 1,000 in 1995, about 800 around 2001, and more than 5,000 grazing around the Pamir lakes in 2010.
- **Shimshal population:** about 1,400 (2003), about 1,500 (2012 thesis), about 2,400 (2018 news) and about 2,500 (2012 article).
- **Khurdopin lake:** the 2017 lake started in late April (Steiner) or in March (NASA). It finished draining on 5 August or 3 August.
- **Blue sheep:** 834 ± 356 in 2014 and 1,251 in 2023. The methods differ, so these are not presented as a trend.
- **Khunjerab rainfall:** about 141 mm or about 190 mm per year, from different sources and stations.
- **Kreutzmann licence:** CC BY-NC in the article, but CC BY in the ICIMOD record.

### Gaps
- Months when the Pamir lakes are frozen; climate or sky data for Shimshal itself; Shimshal irrigation calendar and water-sharing rules.
- No Shimshal-specific study of Wakhi houses; Pamiri (Tajik) symbolism is kept out.
- No crane records for Shimshal; bearded vulture biology comes from European studies; the marmot study in the Khunjerab region was abstract-only.
- Current SNT rules and visitor guidance; whether the SEEP reports still exist; Wakhi names for plants and animals.
- **Blocked:** Cook & Butz 2011 (MRD road paper, bot check), MacDonald 1998, the Rashid et al. 2023 full text, the ELP, UNESCO and Ethnologue Wakhi records, and Mindat. All are listed in `research/blocked/stories.md`.
