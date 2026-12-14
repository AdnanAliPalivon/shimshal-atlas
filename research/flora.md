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
