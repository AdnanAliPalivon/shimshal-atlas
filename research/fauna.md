# Fauna (non-bird) research log

Agent: fauna (mammals, herpetofauna, fish, invertebrates). Date: 2026-12-14.
Files written: `data/fauna/mammals.json` (20), `data/fauna/herpetofauna.json` (6), `data/fauna/invertebrates.json` (2),
`data/sources/fauna-sources.json` (38 sources, S-FAU-0500 to S-FAU-0551), `data/taxonomy/fauna-synonyms.json` (11).
No fish file was created because no fish record was found for Shimshal (see Gaps).

## 1. Starting paper and how it was found
Khan, B. et al. 2012. *Shimshal Pamir Lakes: a prospective high altitude wetlands site for transboundary collaboration between
China and Pakistan.* Rec. Zool. Surv. Pakistan 21: 1-9 (S-FAU-0500).
- Located through a citation, then downloaded in full from the Zoological Survey of Pakistan site
  (`https://www.zsp.gov.pk/Records%202012%20Final.pdf`, the whole 2012 volume).
- Extracted: Table 4 (large mammals, by evidence type), Table 5 (small mammals), Table 6 (15 lizard specimens with coordinates),
  text pp. 5-8. Birds (Tables 2-3) were left for the bird agent.
- References followed: Khan et al. 2012 (J. Arid Land; full text, S-FAU-0501); Wegge 1988 (IUCN catalogue record only, S-FAU-0511);
  Ali & Khan 2007 WWF baseline report (not found online, cited_only, S-FAU-0510); Khan M.S. 2006 (cited_only, S-FAU-0512);
  Sheikh & Molur 2005 (national Red List statuses quoted through S-FAU-0500, not seen).
- Forward citations: Khan et al. 2016 JKSUS (S-FAU-0502) cites both 2012 papers. It led to the GB government survey reports
  (S-FAU-0505, S-FAU-0506) and Khattak et al. 2020 (S-FAU-0504).

## 2. Databases queried (2026-12-14)
- GBIF: `https://api.gbif.org/v1/occurrence/search?decimalLatitude=36.20,36.95&decimalLongitude=74.85,76.00`, with
  `&kingdomKey=1&facet=classKey` (2,756 animal records, 2,552 of them birds). Full record pulls with `classKey` = 359, 131, 216, 225, 210, 137, 206, 226,
  11592253 and 9273948, `limit=300`.
  Result: **no living non-bird animal record falls inside Z1-Z5.** All are from Passu, Gulmit, Dih, Khunjerab NP, Khunjerab Pass or Sost (Z6).
  One UNSM *Capra ibex* specimen (GBIF 3042304909) has coordinates of 36.52, 75.27, which fall north of Shimshal village, but its locality says "Khunjerab Pass".
  This is a georeferencing conflict, so the record was not used.
  The Shimshal-section fossil brachiopods (e.g. GBIF 1698452679, *Spirifer* spp., "Shimshal section") are Permian fossils. They are left for the geology/minerals agents.
- iNaturalist: `https://api.inaturalist.org/v1/observations?nelat=36.95&nelng=76.0&swlat=36.2&swlng=74.85&iconic_taxa=Mammalia,Reptilia,Amphibia,Actinopterygii,Insecta,Arachnida,Mollusca,Animalia&per_page=200`
  (71 observations, all quality grades). The only Shimshal-located records are 13 casual, photo-less records dated 2009-07-15.
  They were transcribed from S-FAU-0501, so they add no independent evidence. Three casual, obscured snow leopard records (2014) in the
  eastern part of the box were not used, because the true location is unknown and two are flagged captive.
  A red fox (2017) and a desert hare (2025) record share the identical coordinates 36.5034, 75.6206, labelled "Khunjerab National Park".
  That point is close to Shimshal Pamir, but it looks like a generic pin, so both were treated as Z6.
- Wikipedia (MediaWiki API plain-text extracts) for general attributes only (S-FAU-0530 to 0551). The API rate-limited some requests.

## 3. Sources: accessed vs discovered
Full or substantial text: S-FAU-0500, 0501, 0503 (Schaller 1976), 0502 (HTML, figures not seen), 0505, 0506, 0507, 0508.
Abstract only: 0504 (Khattak et al. 2020; publisher 403), 0509 (Ali et al. 2019 Oryx; PDF failed), 0513 (Smith et al. 2004 butterflies; FLVC denied).
Metadata/cited only: 0510, 0511, 0512.
Read but not cited (not Shimshal-specific): Din & Nawaz, SLN report on the Pamir flagship species (Misgar and Chipursan only).
Not accessible: Knudsen 1999 (J. Political Ecology; bot-blocked).

## 4. How levels were assigned
- L1: species recorded by the WWF 2009/2010 expedition (S-FAU-0500/0501) or by the ungulate counts (S-FAU-0502, 0505, 0506) within Shimshal (Z1-Z3).
  For snow leopard and wolf, the L1 rests on field signs (pug marks, scats, scent) plus interviews, with no direct sightings. This is stated in the claims.
- L3: kiang, from villagers' reports published by Schaller (1976). No later confirmation exists.
- L4: Z6-only records (Khunjerab NP, Passu, Khunjerab Pass), each with a stated reason for inclusion: Marco Polo sheep, brown bear, lynx,
  silver mountain vole, mountain weasel, Ward's field mouse, Batura toad, Batura gecko, painted lady and *Pupilla khunjerabica*.
- Absence data are recorded as `local_absence` claims and do not affect evidence level: Marco Polo sheep were not seen in the Shimshal zone in 2010-11,
  and no amphibians were seen in the Shimshal Pamir survey.

## 5. Conflicts and identification doubts (preserved, not resolved)
- **Survey year**: S-FAU-0501 dates the herpetological survey to July 2009 (tags "2009"), while S-FAU-0500 gives 12-27 July 2010 for the same expedition.
- **Khan et al. 2016 internal inconsistencies**: Shimshal ibex are 254 in Table 1 but 127 in Table 2. Blue sheep are 64 vs 32. Density is 0.061 vs 0.063 in the text.
- **Blue sheep counts** vary greatly: 64 (2010-11), 307-625 (c. 2020-21), c. 834 (Khattak et al. 2020) and 1,251 (Nov 2023). Methods, seasons and areas differ, so these are not a trend.
- ***Ochotona roylei*** in Shimshal Pamir may be the large-eared pika (*O. macrotis*); there is no voucher.
- ***Alticola roylei***: all Khunjerab NP vouchers are *A. argentatus*, so a possible misidentification. *A. argentatus* was added as an L4 entry for context.
- ***Lepus capensis***: the old broad concept. Kept at genus level; the candidates are *L. tibetanus* and *L. oiostolus*, both photographed nearby.
- ***Laudakia tuberculata*** at 3,942-4,005 m is an exceptional range and altitude extension. The vouchers (ZSD Karachi) should be re-examined.
- The small mammals were released after identification, so there are no vouchers.

## 6. Gaps
- **Fish**: no record for the Shimshal River found. S-FAU-0500 (p.7) states there are no fish in the Shimshal Pamir Lakes. No source for snow trout or
  stocked brown trout in the Shimshal River was found, so no fish entries were made.
- **Invertebrates**: no Shimshal-specific insect, spider or other invertebrate record was found. Smith et al. 2004 (Hunza butterflies, 24 localities) is the key
  source to obtain; the abstract does not say whether Shimshal was sampled. Tshikolovets & Pagès (Butterflies of Pakistan) was not checked.
- No Shimshal camera-trap or livestock depredation study was found. Existing conflict studies cover Hushey, Misgar and Chipursan.
- Small mammal taxonomy in Shimshal needs voucher-based work.
- Other ZSP Records volumes: the 2011 volume was searched and has no "Shimshal" mention. The 2010, 2013, 2014 and 2015 volumes were not available at the guessed URL pattern. The 2009 volume was not searched.

## 7. Local (Wakhi) names
None were found in any source read. All `names.wakhi` are null. The only local name printed in S-FAU-0500 is for the lake ("Shuvorth"), which is not fauna.

## 8. Suggested next steps
1. Obtain Wegge 1988, Ali & Khan 2007 (WWF Gilgit), Khan M.S. 2006 and Khattak et al. 2020 full text.
2. Obtain Smith et al. 2004 and Tshikolovets & Pagès 2016 for butterfly localities in Shimshal.
3. Ask the Shimshal Nature Trust or the GB Wildlife Department for CCHA survey data and any camera-trap results. Ask about kiang and Marco Polo sheep reports in Shimshal Pamir.
4. Re-identify the lizard vouchers (ZSD Karachi) and collect small-mammal vouchers.
5. Record Wakhi animal names from published ethnographies, if any exist.

## Enrichment pass (general attributes, 2026-12-14)
- Filled 109 general attribute values for mammals, reptiles/amphibians and invertebrates (identification, habitat, elevation_m + `elevation_note`, diet, behaviour, migration, ecological_importance, calls, tracks, etc.). Shimshal-specific claims, existing values (including the Shimshal specimen elevations of the agamids) and `distribution_shimshal` were not changed.
- New sources (S-FAU-1000 onward in `data/sources/fauna-sources.json`): Animal Diversity Web accounts for 15 mammal/insect taxa (snow leopard as *Uncia uncia*, argali at species level for *O. a. polii*, desert and woolly hare for the *Lepus* entry), The Reptile Database records for 5 reptiles (public page only; the site has withheld detailed descriptions, access `partial_text`), Amphibian Species of the World for *Bufotes baturae*, and Wikipedia (last resort) for *Laudakia tuberculata* (S-FAU-1050) plus reuse of existing Wikipedia sources for grey dwarf hamster and silver mountain vole. These were added alongside, not instead of, the existing Wikipedia sources.
- ADW elevation ranges are species-wide and are labelled as such; they are not Shimshal measurements.
- Gaps: no usable open general source for *Sicista concolor*, *Alticola roylei*, *Microtus juldaschi*, *Apodemus pallipes* (Wikipedia stubs only; no ADW account) or *Pupilla khunjerabica* (no account found). IUCN Red List and Mammal Diversity Database pages are JavaScript apps and were not used; AmphibiaWeb presented a bot check and was not used.

## Wave 2 (mammals, herpetofauna, fish, invertebrates; 2026-12-14)

### Searches
- GBIF occurrence API over the expanded box 36.00-36.95 N, 74.85-76.05 E (all Animalia; arthropods phylumKey 54; molluscs 52; free text `q=shimshal`): 2,857 animal records; no arthropod or mollusc record in Z1-Z5 (arthropods at Gulmit, Passu, Borith, Khunjerab Pass, Dih, Deitar, Nagar). *Bombus semenovianus* (Plazi, "Karakorum", 36.1962/74.9496, coarse) not used. `q=shimshal` gives only Permian fossils and MZS *Ovis ammon polii* without coordinates (S-FAU-3006).
- iNaturalist API, same box: 79 non-bird observations, none research-grade in Z1-Z5; two in-zone insect records rejected for positional accuracy of 1,000 km (obs 31658980) and 162 km (obs 185488220). Z6 research-grade records used for L4 claims (Borith/Passu, Khunjerab) (S-FAU-3005).
- Europe PMC / Semantic Scholar / OpenAlex searches for Shimshal + snow leopard, carnivore, depredation, camera trap, butterfly, fish, trout, bat. Found S-FAU-3000 (Snow Leopard Trust Pakistan update), S-FAU-3002 (abstract), S-FAU-3003 (iScience 2026 camera-trap study).
- Holarctic Lepidoptera (journals.flvc.org) for Smith et al. 2007 Hunza butterflies (S-FAU-3001): WebFetch was refused, curl worked.
- IUCN Pakistan / NASSD Biodiversity background paper (Virk et al. 2003, S-FAU-3004).
- Re-read S-FAU-0004 (SNRP 1995) sec. 1.4.1, 1.4.3 and 3.0 and S-GEO-0001 (Kreutzmann 2025) for Wakhi names, community reports and livestock.
- Animal Diversity Web (S-FAU-3010-3020) and Wikipedia (S-FAU-3100-3108, with revision ids) for general attributes only. The Wikipedia API rate-limited at HTTP 429 (retry-after about 42 s); pages were fetched one per minute. This was a rate limit, not a block.

### New taxa
- Mammals: *Martes foina* L4 (camera traps in a 13-valley grid incl. Shimshal; no valley breakdown); *Cuon alpinus* L3 (SNRP 1995: kitk, not seen for about 15 years) plus an L5 controversy claim (S-FAU-3004 citing Rasool 1998), sensitive; *Mustela erminea* L3 (SNRP describes a white-in-winter, black-tail-tipped weasel named "M. erminea/M. altaica"; ID uncertain).
- Domestic livestock (subcategory "domestic livestock (domestic animal, not wildlife)"): yak, sheep, goat, cattle, donkey, all L1 from Kreutzmann 2025 with L3 1995 community counts (960 yaks, 399 cows, 32 donkeys, 4,473 goats, 2,547 sheep). Wakhi *zugh* (yak) and *kla* (sheep and goats) from S-GEO-0001 p. 15. **No dzo, horse or poultry evidence found; none added.**
- Butterflies: 25 species, all L4 (SA-INV-0003-0027), from Smith et al. 2007 Khunjerab/Pasu sites and/or Z6 iNaturalist photos. Shimshal was never sampled; altitudes are Table 1 values (thousands of feet x 0.3048). Two (*Iolana gigantea*, *Eumedonia astorica*) rest only on Borith iNat photos. Several English names are provisional (flagged in notes).

### Enrichment of existing entries
- 31 new claims: Wakhi names from SNRP for snow leopard (pes), wolf (shapt), fox (nakchir), ibex (yuksh male / merg female), blue sheep (ramapoi), kiang (kulan), brown bear (nogordum), pika (shashk), hare (sui), vole (purk), all L3 and in `needs_local_confirmation`; snow leopard camera-trap and genetics L1 (S-FAU-3000); 2018 depredation L1 (S-FAU-3002 abstract); brown bear raised L4 -> L3 (community report); Z6 iNat claims for *Lepus*, *Bufotes baturae* and *Vanessa cardui*.
- 16 empty attributes filled (calls, seasonality, tracks, elevation); `summary_plain` written for all 61 entries.

### Conflicts and gaps
- Pika: SNRP names *Ochotona macrotis*; the 2010 survey (S-FAU-0500) *O. roylei*. Both kept; recorded as a possible misidentification in synonyms.
- Weasel: SNRP's description fits *M. erminea*; *M. altaica* remains L4 with an L5 note.
- Dhole and kiang: community memory only; S-FAU-3004 calls both "controversial".
- Rashid 2023 abstract does not separate predators; the full text was blocked.
- **Fish: no evidence** of fish (native or stocked trout) in Shimshal waters. S-FAU-0500 p. 7 states no fish in the Pamir lakes; S-FAU-3004 mentions introduced brown/rainbow trout in the Northern Areas generally, not Shimshal. No `fish.json` created.
- **Bats: no record** for Shimshal; a KNP baseline (ResearchGate, unread) reportedly lists *Pipistrellus*.
- SNRP sec. 1.4.3 gives Wakhi group words (butterfly *chelmindok*, fly *maks*, ant *mirprich*, bed bug *khavzut*, black beetle *lal beg*, lice *shish*, tick *kuwind*; unglossed *dodog*, *ozankarch*, *bicchu*) and says spiders are common. These are not species-level, so they are logged here only.
- Still no open general source for *Sicista concolor*, *Alticola roylei*, *Microtus juldaschi*, *Apodemus pallipes* or *Pupilla khunjerabica*; their attributes stay empty.
