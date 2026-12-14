# Flora research log (FLORA agent)

Date of work: 2026-12-14. Scope: vascular plants, bryophytes, lichens, fungi.
Outputs: data/flora/vascular-plants.json (282 entries), data/flora/bryophytes.json (10),
data/sources/flora-sources.json (S-FLO-0001..0025), data/taxonomy/flora-synonyms.json (94).
No lichen or fungi files were created because no valid records were found.

## Starting paper and reference chain
- S-FLO-0001 Khan B. et al. 2012, Records of the Zoological Survey of Pakistan 21: 1-9. Read in full (the whole volume PDF).
  The vegetation results are on p. 3 and Table 1 on p. 4. The paper reports 58 species but names only about 26.
  The full list is presumably in Ali & Khan 2007 (S-FLO-0017, cited_only, not found online).
- References followed: Khan et al. 2011 (Pak J Bot 43(5), medicinal plants of KNP, full text) and Qureshi et al. 2011 (Pak J Bot 43(2), KNP biodiversity, Table 1 p. 852, full text).
  Also Miehe et al. 1996 (Erdkunde 50, full text; p. 201 sect. 5.4 says the eu-arid sequence was studied completely only in the Shimshal valley) and S. R. Khan 2012 (PhD thesis, Manitoba, partial read: pp. 109, 124, 126-127).
  Panos Mountain Voices testimonies (Qandoon, Roshan, Chughbai) were read online.
- Background sources read but not used for claims (Hunza, Khunjerab valley and Batura only): Eberhardt et al. 2007 (S-FLO-0023) and Shedayi et al. 2016 (S-FLO-0024). Alam et al. 2023 (Hunza) was also read and not added.
- Cited only or not accessible: Qureshi 2006, Khan A. A. 1996 (KNP management plan), Butz 1996 (paywalled), Pampanini 1930 and Dickoré 1995 (holds the Shimshal monocot vouchers).
  The 2003 yak-grazing article (S-FLO-0025) is metadata only; BioOne blocked access. The Saida Begum soil thesis was found as metadata only and not added.
- Searches that returned nothing usable:
  - Google Scholar, ResearchGate and the web for "Shimshal" with flora, vegetation, rangeland, ethnobotany, lichen, moss or fungi.
  - KIU theses on Shimshal flora.
  - A Shimshal Nature Trust plant list.

## Databases queried (2026-12-14)
- GBIF occurrence API:
  - Plantae and Fungi in the box 36.2-36.9 N, 74.8-76.0 E: 2675 plant records and 3 fungal records.
  - Full-text q=Shimshal: 312 records.
  - Records were classified by locality text. IN = Shimshal, Shuwart, Zardgarbin, Shachmirk, Shujerab, Pamir-tang, the Shimshal/Pamir Pass and Shimshal gorge, plus two coordinate-only datasets.
  - The upper Braldu tributary above Chikor (49 HUP records, 1 NOBIS record) was treated as Z6, so Level 4.
- iNaturalist API: 47 research-grade plant observations in the box, all in Z6 (Khunjerab). The Shimshal sub-box (36.33-36.65 N, 74.93-75.90 E) has 0 plant or fungus observations. None were used as claims.
- WFO matching API (list.worldfloraonline.org, classification 2026-06): all names were matched here.
  The POWO API was blocked by Cloudflare, so names were reconciled to WFO only.

## Level assignment
- L1: species named for the Shimshal localities by Khan et al. 2012, Miehe et al. 1996, or Khan et al. 2011 where the account names Shimshal.
- L2: GBIF specimens with an in-scope locality. Each is one claim with the GBIF occurrence keys as locators and per-record notes.
- L3: crops and uses known only from published Shimshal oral testimony.
- L4: KNP-wide lists (Qureshi 2011; Khan 2011 accounts without a Shimshal mention) and Braldu specimens.
  Reason for inclusion: these surveys explicitly sampled Shimshal or the adjacent Pamir, but no Shimshal locality is given per species.
- L5: Oxytropis macrophylla and Pedicularis alba (Khan et al. 2012). These names are not in WFO and their identity is unverified.
- Traditional uses are written "Reported traditional use" (Level 3, Khan 2011, KNP interviews in Shimshal and Khunjerab valleys that are not separated by valley).

## Conflicts preserved
- Khan et al. 2012: the text names Carex stenocarpa as the dominant, while Table 1 gives C. stenophylla as the top IVI species. Both entries are kept.
- Khan et al. 2012: the Astragalus saratagius IVI is 8.7635 in the text and 38.7635 in Table 1.
- Juniperus: the Pakistani literature uses J. excelsa, the 1991 HUP specimens are J. semiglobosa, and Miehe 1996 mentions J. turkestanica relicts.
  J. turkestanica was not catalogued because only a secondary mention exists. Expert voucher checks are needed.
- Myricaria squamosa is treated by WFO as a synonym of M. germanica. The sources use both names.
- Salix linearifolia E.L.Wolf: WFO maps it to the North American S. interior, which is implausible here. The name is kept as unresolved.
- Hammada thomsonii vs Haloxylon thomsonii: both are unplaced in WFO and are treated as one species.

## Local names (all need local confirmation)
- Names.wakhi is null everywhere. No source labels a plant name as Wakhi.
  Khan 2011 and Qureshi 2011 give "vernacular" names without stating the language. There are 96 such names, stored in local_alt with language null.
- Testimony and thesis terms:
  - Catalogued: "chomorow" (thyme, Panos/Qandoon), linked to Thymus linearis by inference.
  - Not catalogued, logged only: "minderich" (a grass); "sholmwush" (a yellow streamside flower); "qeech" (a medicinal root for chest and back pain). These came from Panos and are unidentified.
  - Also logged only: "mon" (artemisia), "chash" (rose), "gal"/"gulgul" (juniper) and Pistacia khinjuk incense, from S. R. Khan 2012 pp. 109 and 124. These are identified to genus only or are ambiguous.

## Excluded records
- Aerva lanata and Punica granatum (Khan 2011): lowland or cultivated plants that are implausible in KNP.
- BPI fungi "Chikar" 1963: probable misgeoreference (Chikar in Chitral or elsewhere).
- Crop wild relative and Bioversity crop records: coarse "Hunza" coordinates or "Pano Pindi near Chikar" at 1500 m.
- Ribes "Satpara": this is in Skardu.
- GBIF records identified only to genus or family.
- Unidentified, genus-level thesis items (Salix sp., Artemisia sp., juniper as fuel wood).

## Gaps and next steps
- No lichen, liverwort or fungus records for Shimshal exist in GBIF, iNaturalist or the literature found. This is a major gap.
- Obtain the Ali & Khan 2007 WWF baseline species list (58 species) and the Qureshi 2006 KNP floral baseline.
- Check the Karachi (KUH) and Hazara vouchers. Check Dickoré 1995 and Pampanini 1930 for the Visser 1922/1925 Shimshal collections.
- Resolve whether Braldu (above Chikor) belongs in a Shimshal zone; if so, 13 entries that are L4 only because of Braldu specimens would become L2.
- Confirm all vernacular names and their language with Wakhi speakers in Shimshal.
- Add life forms, habitats, elevations, IUCN status and English names (most entries list these in `missing`).

## Enrichment pass (2026-12-14)

Goal: fill general (non-Shimshal) descriptive attributes for flora entries. Occurrence claims, levels, names (scientific/Wakhi/Urdu), media and conservation were not touched.

**Sources used.** World Flora Online taxon pages (`https://www.worldfloraonline.org/taxon/wfo-…`). Their "Local Descriptions" section reproduces the morphological descriptions of **Flora of Pakistan** (via Tropicos) and **Flora of China @ efloras.org**. One source record per species page: S-FLO-0100 to S-FLO-0177 (78 records, access `full_text`, `discovered_via` S-FLO-0016). Names were matched to WFO IDs with the WFO matching API. Homonyms were resolved by the entry's authority.

**Not reachable.** eFloras.org and legacy.tropicos.org, the primary Flora of Pakistan and Flora of China pages, both returned a Cloudflare bot-verification page, by script and in a browser. The check was not bypassed. POWO was already known to be blocked. WFO carries only the morphology paragraph, not the habitat, elevation or distribution paragraphs. Midway through the pass the WFO portal began resetting connections, and it stayed down for more than 30 minutes, so the pass was stopped.

**Coverage.** 78 of 282 vascular entries (31 at Level 1, 47 at Level 2) received:
- `life_form`, `description` (plain-language paraphrase, 2–3 sentences) and `identification`: 78 each
- `flowering`: 52, taken from the Flora of China phenology statement and labelled as such

`names.english` was filled only where WFO lists an English nationally preferred name or the treatment gives one. All such entries already had an English name, so none were added. Filled fields were removed from `missing`.

**Gaps.**
- `habitat` and `elevation_m`: 0 filled, because no reachable source gave them.
- `toxicity_safety`: unchanged.
- No WFO description exists for many taxa, including several Asteraceae, Apiaceae and *Hymenidium*.
- WFO pages were never fetched for about 115 entries because of the outage. This covers most of the Fabaceae, Gentianaceae, Lamiaceae and Poaceae and all Level 3–5 entries.
- 57 names had no unique WFO match and were not re-matched.
- Bryophytes (10): none done.

**Next steps.** Re-run the fetch when the WFO portal is back. Scripts and raw pages are in the session scratchpad (`flora-enrich/`). For habitat, elevation and flowering in Pakistan, use the Flora of Pakistan treatments on Tropicos or eFloras, which need manual access from a normal browser session.

## Wave 2 (2026-12-14)

Brief: complete and deepen the plant catalogue (vascular plants, mosses, lichens, fungi), enrich empty attributes, and add a plain-language `summary_plain` to every entry. Protocol, schema and evidence rules from `docs/RESEARCH_WAVE2.md` were followed. Pages that could not be read are listed in `research/blocked/flora.md`.

### Searches (all 2026-12-14)
- GBIF occurrence API over the SCOPE v2 box (36.00–36.95 N, 74.85–76.05 E): 2,970 plant records, 4 fungal records; plus `q=Shimshal` (312). Every record classified into Z1–Z5 was already catalogued. No new taxa.
- GBIF/iNaturalist for lichens (Lecanoromycetes etc.) and fungi in the box: none inside Shimshal zones. Nearest lichen records are from Kilik Pass, Naltar, Baghrot and Chapiot (Z6/Z7, not catalogued). Fungi: wheat smut (*Tilletia*) from Hunza and soil-DNA samples (Naltar/Hunza), all Z7.
- Rejected: three BPI (US National Fungus Collections) 1963 records labelled "Chikar" (*Phomopsis* on okra, *Puccinia* on *Hordeum*, *Eutypella*). An okra host is impossible at Chikor's altitude; the locality is almost certainly another Chikar (Azad Kashmir). Not used.
- Bryophytes: no further Shimshal records found (Gruber 2010 Herzogia paper blocked).
- Literature: Qureshi 2011 (Pak. J. Bot. 43(2)) already in as S-FLO-0003. Haider & Ibrahim 2022 (IJIST 4(2): 459–475) lists 155 species for Khunjerab National Park but gives no Shimshal localities and includes implausible lowland taxa (e.g. *Saccharum spontaneum*, *Sorghum halepense*, *Cymbopogon*, *Peganum*); judged unreliable and not used. Comparative ethnobotany of Wakhi and Kyrgyz in the Afghan Wakhan (PMC4702329): Wakhi names from Afghanistan, not transferred to Shimshal; kept as a lead.

### New source and new taxa
- **S-FLO-0200** Shimshal Natural Resources Program, 2nd Annual Report (1995), full text at mockandoneil.com. Section 1.4.4 lists Shimshal plant names in Wakhi; section 1.2.1 gives crops by settlement (wheat at Spey and at Chukor/Gozkhun/Shaukhun/Ferokh Diyor; barley only at Dih).
- Wakhi local names (Level 3, community-reported via the report; all in `needs_local_confirmation`) added to 9 existing entries: furz (SA-PLA-0012 birch), yarz (0019, 0124 junipers), targ (0050 *Myricaria*), chrir (0209 wild rose), wunik (0213, 0276 willows), targoq (0275 poplar), chamuru (0161 thyme).
- 5 new cultivated taxa, Level 3: SA-PLA-0283 apricot (chuan), 0284 apple (mur), 0285 walnut (tar), 0286 peach (shaft alu), 0287 mulberry, genus *Morus* (branzh). Occurrence claims added for wheat (0221) and barley (0036).
- Names in the report that could not be matched to a species (no gloss given) were not entered: native — algun, kangr, shaw, zolg; cultivated — cherry, safida (poplar), sariqoli (willow type); wild flowers — amber, banafsha, chir jos, dunspreg, gul marwoi, gul siri, mimon spreg, nwich, sat berg, shadon bayt, sharwishn, shilm, shog shog, tal khating, yirogn, zart spreg. These need identification with Shimshal residents.
- Lichens and fungi: **0** entries (no Shimshal evidence). `lichens.json` and `fungi.json` were not created.

### Enrichment method
eFloras is behind a bot check, so the eFloras texts were read through the Encyclopedia of Life API (`eol.org/api/pages/1.0`), which republishes Flora of Pakistan, Flora of China, the Nepal checklist, Flora of North America and Moss Flora of China (CC BY-NC-SA 3.0; all text paraphrased, never copied). World Flora Online pages were refetched after the earlier outage. One source record per species page (S-FLO-0201 onward, `database_record` or `web_page`, access `full_text`), added to `general_sources`. Elevation ranges are general ranges with the flora named in `elevation_m.note`, not Shimshal measurements.

### Counts
- 198 of 297 entries received new attribute values: life_form 151, description 151, identification 84, habitat 132, elevation_m 116, flowering 69, ecological_significance 9, toxicity_safety 3 (*Ephedra* ×2 — ephedrine; potato — solanine), growing_season 1.
- `summary_plain` written for all 297 entries (287 vascular, 10 mosses). Wording follows the evidence level; no summary suggests eating or medicinal use.
- 13 Braldu-upgraded Level 2 entries had a contradictory occurrence_summary; reworded.
- 200 new source records (S-FLO-0200 to S-FLO-0399).

### Anomalies
- SA-PLA-0081 *Lactuca dissecta*: one specimen gives 895 m, impossible for the region; probably a transcription error (e.g. 2,895 or 3,895 m). Not changed.

### Gaps
- No Shimshal lichens or fungi in any source found. Fieldwork or herbarium checks (e.g. Pakistan lichen checklist) are needed.
- `growing_season` is almost empty: no source gives it per species.
- 68 entries still have no `description` because no reachable source has one: e.g. 5 *Taraxacum*, 5 *Carex*, 3 *Saussurea*, 2 *Hymenidium*, *Haloxylon thomsonii*, *Cicer microphyllum*, *Lagotis globosa*, *Potentilla sinonivea*, *Tenaxia cachemyriana*, some common introduced plants and crops (apricot, apple, peach, pea, juniper, Russian olive), and 3 mosses. Their summaries use only general, well-known traits.
- Leads still open: Ali & Khan 2007 WWF baseline; the 2025 longdom KNP ethnobotany survey (blocked); the Chapursan medicinal-plant paper (blocked); the Afghan Wakhan Wakhi plant names, to compare with Shimshal Wakhi.
