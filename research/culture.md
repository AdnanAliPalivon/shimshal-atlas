# Research log: culture (people and culture of Shimshal)

Agent: culture. Date: 2026-12-14. Files: `data/culture/culture.json` (47 entries, SA-CUL-0001..0047), `data/sources/culture-sources.json` (22 sources, S-CUL-0001..0022), `data/media/culture-media.json` (9 images, M-culture-0001..0009). Raw downloads in the scratchpad only.

## Searches
- OpenAlex search "Shimshal" (all result pages, ~9), plus author trails for D. Butz, N. Cook, H. Kreutzmann, T. Fontanari, M. Sökefeld; citation trails from Kreutzmann 2025, Fontanari 2022, Ali & Butz 2003.
- Mountain Voices (Panos) site: all Pakistan testimony pages, summaries, glossary, theme pages.
- Wayback Machine: Brock University copy of the SNT Fifteen Year Vision; Mountain Forum SNT statement (2000); old SNT site (menu only).
- archive.org: Schomberg 1936 OCR. Institutional repositories: ICIMOD, LMU epub, HAL, MacSphere, MSpace, journal hosts (E&S, ACME, JPE, IUCN Policy Matters via ICCA Consortium).
- Wikimedia Commons: category and file pages for Shimshal (wikitext via action=raw because of 429s on the API).

## Sources actually read (full or the cited parts)
Kreutzmann 2025 (full); Mountain Voices 35 testimonies + glossary (full, text-searched); Ali & Butz 2003 (full); SNT plan 1999 (full main text); SNT/Mountain Forum 2000 (full); Sökefeld 2018 Scrutiny (full) and Tsantsa photo essay (skimmed); Fontanari 2022 (full); Abidi-Habib & Lawrence 2007 (full); Butz 2002 ACME (full); Butz 1993 thesis (searched, cited passages read); Khan 2012 thesis (Shimshal passages); Knudsen 1999 (Shimshal passages); Schomberg 1936 (pp. 38-44). Abstract only: Cook & Butz 2011, 2018, 2021; Butz & Cook 2011; Butz 1995, 1996, 2002 TRR. Tertiary: Wikipedia "Wakhi language" (general facts only).
Discovered but not read: Fontanari 2024 (downloaded, not read); Mock 1990 and Mock 1997 (cited by others); Hussain 2015; Bennett et al. Voices from the Mountains; Lorimer, Folk Tales of Hunza (1934); Ayub Khan, Friends Not Masters (1967, quoted by SNT only).

## How levels were assigned
- Level 1: scholarly or credible literature specific to Shimshal that was read (Kreutzmann, Ali & Butz, Sökefeld, Fontanari, Abidi-Habib & Lawrence, Butz, Khan, Knudsen, Schomberg's first-hand 1934 observations).
- Level 3: published community testimony (Mountain Voices testimonies and glossary) and community self-description (SNT plan 1999, SNT 2000 statement). Festival and food entries that rest only on these are Level 3 (14 entries).
- Level 4: claims resting only on abstracts. Wikipedia used only in `general_sources`.
- Entry evidence_level = best occurrence claim. Every Wakhi term in `wakhi_terms`/`names.wakhi` points to a claim whose statement contains the word; my own checker (scratchpad `check.py`) verifies this, claim IDs, sources and the occurrence rule, because `scripts/validate.py` does not check the culture folder.

## Conflicts kept as separate claims
- Generations since the founder Mamusing: 11 (Schomberg, 1934), 14 (Mountain Voices), 15 since Sher (SNT), 17 (Kreutzmann).
- Founder's origin: Burusho from Baltit (SNT) vs Yeshkun from Chaprot (Schomberg) vs adviser at the courts of Hunza and Nagar (testimony translator note).
- Polo-legend rivals: strangers / Kyrgyz / Sariqolis.
- Road: 40 km (Butz & Cook), 53 km (Abidi-Habib & Lawrence), 60 km (walk, Ali & Butz; Knudsen); built over 17 or 18 years (1982 or 1985 to 2003).
- Cultivated area 150 / 250 / 300 ha; households ~110 / 120 / 200 / 225 / 266; inhabitants 1,100 / 1,700.
- Gharbal: ~13 kg (glossary) vs ~22 lb (Schomberg).
- Vichhosh/Hoshigarm month (January vs February).

## Wakhi terms needing local confirmation
All Wakhi terms are printed spellings from the sources; variants: taghm/Tagam, semen/seman, ritsn/rizen, thumon/toman, kuch/kooch, pamer/pameer, nomus/nomos, shpun/shpoon, zugh/ʒuɣ̌, ktor/Kathor, skuin/sukuin. The Mountain Voices glossary does not mark which terms are Wakhi, Burushaski or Urdu, so those terms are flagged in `needs_local_confirmation`. Names of the sun-calendar positions need a calendar specialist.

## Privacy and respect
No living private person is named. Testimonies are cited by number and section only. Named people: the founder figures of oral history (Mamusing, Khodija, Sher, Shams), a former President quoted in a published source, and three climbers named in published sources for their national awards (no private details). Schomberg 1936 is openly prejudiced; only his factual observations are used. No sacred site or hunting locality is given with coordinates.

## Gaps
- No open full text yet of Cook & Butz 2011 (testimony analysis), Butz 1996 (gender and the Pamir), Kreutzmann 2003, Mock's Wakhi ethnography, or Fontanari's French nomus article.
- Music: instruments and named song genres are not documented in the read sources (only on a Commons description, not used).
- Wedding and life-cycle customs (Pergvendak, Chiragh, marriage festival in late autumn per Butz 1993 p. 319) are only in the glossary/thesis; no entry yet.
- Current state (after 2003) of Kooch festival, shartwurza/Wulyo, Kethedith; most festival detail is from 2000-2001 testimonies.
- Health care, women's organisations today, trade history (Kashgar/Yarkand), and the SNT culture museum's present status.
- Images: no openly licensed image of a traditional house interior, pasture huts, weaving or yaks in Shimshal was found on Commons (File:YakRace.jpg excluded: children are the subject).

## Next steps
Ask the community (via SNT) to confirm Wakhi spellings and current festival practice; try ICIMOD for Shah & Shah 2003; read Fontanari 2024; look for Mock 1990/1997 open copies; add entries for weddings and death rituals once a scholarly source is read.
