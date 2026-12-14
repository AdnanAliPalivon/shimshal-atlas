# Land media (geography, minerals, rocks): research log, wave 2 (2026-12-14)

Agent: images-land. Output: `data/media/geography-media.json` (M-geography-0100 to 0138, 39 new records) and
`data/media/minerals-media.json` (M-minerals-0100 to 0112, 13 new records). Entry files were not edited, so records are
linked only through `subject`. No images were downloaded into the repo. Raw scans and API dumps stayed in the
scratchpad. The User-Agent was `ShimshalAtlasBuild/0.1`. No accounts or keys were used. No AI-generated images.

## Result

- 52 new records: 25 `map`, 16 `identification_reference`, 8 `local_evidence`, 3 `satellite`.
- 38 entries got their first media record: geography 25 (11 settlements, 4 pastures, 3 glaciers, 3 passes,
  2 rivers, 1 peak, 1 route) and minerals/rocks 13 (5 minerals, 8 rocks).
- For 21 of these 25 geography entries, the first and only media record is a labelled chart, not a photograph.
- 89 entries still have no media (see "Gaps").

## Sources and methods

1. **Wikimedia Commons API.** I read the categories `Shimshal Valley` (and its subcategories Malangutti glacier,
   Shimshal Pass, Shimshal River, Shimshal Valley in Winter and Shimshal, Hunza) plus `Shimshal Lake` and
   `Second Karakoram Expedition` (81 Visser album pages, all read). I also ran geosearch around the village (10 km),
   the Shimshal Pass (10 km) and other points, and pulled `imageinfo` and `extmetadata` for every file used.
   Full-text search (CirrusSearch) failed all session ("too busy"). Many parallel agents share one IP and one
   User-Agent, so the API answered with long runs of HTTP 429. I therefore could not repeat the 33-term full-text
   sweep of wave 1, and new files uploaded since then may have been missed. Geosearch hits near the pass and village
   were only ISS "View of Earth" frames (ISS006/013/030/033/040/045/048/049/065). These carry nadir-point coordinates
   only, and the features in them are not identified, so they were not used.
2. **NASA Earth Observatory**, article "When Glaciers and Rivers Collide" (Landsat 8 OLI, 13 May 2017). The
   720 px annotated version labels Shimshal, the Shimshal River, and the Yazghil, Yukshin Garden, Khurdopin and
   Virjerab glaciers, plus the lake basin. I used it for the Yukshin Gardan Glacier (its first image), the Virjerab
   Glacier and the Khurdopin lake. The 1600 px unlabelled scene is the same as the Commons file already in use.
   The photo of the Khurdopin snout in the same article (Waheed Anwar, Focus Pakistan) is a third-party
   photograph with no stated open licence. It was not used, and neither was its Commons copy, as in wave 1.
3. **Joint Operations Graphic (Air) NJ 43-15 "Shimshal"** (ACIC, Series 1501 AIR, edition 2, compiled 1969;
   public domain, via Commons/PAHAR). I downloaded the full 8704 x 6600 px scan to the scratchpad and read the labels
   in crops. A map record was made only where the chart prints a name that matches the entry and sits in the right
   place. The chart spellings are given in `subject_identification`. Labels are not readable on the 1280 px
   `file_url`, and the notes say so. I also checked sheet NJ 43-14 "Baltit": the Lupghar side valley is not named
   on either sheet.
   - Not attached because of doubt: "Buch" and "Boi" near Shuwart (possibly Buch Pol / Bichboi), and "GHIMGHIM
     19490±" (a 5,940 m summit, while the catalogue's Ghim Ghim is a rock pinnacle near the Zardgarben mouth).
     "Phurzin" in Ghujerab is not in the catalogue.
4. **Visser 1925 album (Nationaal Archief, CC0).** New pages used:
   - 28_67: the village of Shingshal, 20-21 July 1925. These are the oldest open photographs of the village found.
   - 28_41: porters fording the Gujirab river near Chapchingal (Z6).
   - 28_45: the Gujirab valley upstream between camps 44 and 45, and a side valley "towards a pass to Shingshal".
   Considered but not used: 28_89 (Yazghil already has 3 images; the rockfall-dust panels are unnamed), 28_81 and 28_83
   (an unnamed pass on the main ridge), and 38_38 (1935 ice towers on the Shaksgam valley floor; this does not show
   the Braldu Glacier).
5. **Flickr.** The public search page HTML has embedded JSON, which needs no key. I searched 18 terms with only
   commercial-use licences (CC BY, BY-SA, CC0, PDM, US Gov, No known restrictions). Every hit was a bird photo by
   "Birds of Gilgit-Baltistan" (CC BY-SA 2.0). Those were left for the images-living agent. The NC search found one
   village photo, "Shimshal-e-Baymisaal" (mbukhari, CC BY-NC-SA). It was not used, because free village images exist.
6. **Minerals and rocks.** I used Wikidata P18 or the Wikipedia lead image where it shows the right thing;
   otherwise I picked a Commons category specimen (clinochlore for the chlorite group, stromatolitic dolostone).
   The source locality is stated in `location_taken`. All are `identification_reference`, and none are from
   Shimshal. Mindat photos were not used, because their licence is not open by default.

## Judgement calls

- `YakRace.jpg` (public domain, 2009) has only the Commons description "Yak Race - Shimshal Pass" as its place.
  I treated it as local evidence for the Shimshal Pamir and the Shimshal Pass, and the note says so.
- `Sher_peak.jpg` and `Shimshal Pass Hdr Ib` were reused for SA-PAS-0001 (Shimshal Pamir), with the same caveats as
  M-geography-0052 and 0036. The "Pamir lake" / "Sher peak" GPS (36.492084, 75.108464) is a placeholder.
- Fix to an earlier record: M-geography-0052 `file_url` was 1280 x 1707 px. I changed it to the 960 px thumbnail
  to meet the 1600 px limit. The ID did not change.
- Village through the seasons now covers 1925 (July), spring (After rain, May 2015), late summer (Landscape in
  Shashal, Aug 2016), autumn (existing) and winter (existing; plus `Shimshal Winter.jpg`, Dec 2008, for the valley).
  Strongly processed colours are flagged in the notes.
- Ghujerab photographs (Visser 28_41 and 28_45) are `identification_reference` with `photographed_in_shimshal: false`.
  The crossing is in the lower valley (Z6), and the camp 44-45 reach cannot be placed inside the Shimshali pastures.
- Plagioclase is shown in thin section, and gneiss and quartzite as hand specimens. The diabase is fresh, and its note
  explains that Shimshal dykes are altered.

## Gaps (89 entries without media)

- **Geology structures and formations (17 SA-TEC):** no open photograph is tied to a named unit near Shimshal.
  A published geological map would need a licence check.
- **Peaks (14):** Yazghil Domes, Shimshal Whitehorn, Yazghil Sar, Mingligh Sar, Virjerab Sar, Putput, Ghim Ghim,
  Showertsar, Yad Sar, Halshamas, Harjoldur, Tumladen and Koh-e-Brobar have no open photo with a named
  identification. Most also have no label on the 1:250k chart.
- **Glaciers (8), passes (5), pastures (7), lakes and springs (4), Pamir-i-Tang, Lupghar stream, Ishpardin, Mai Dur
  valley, two routes:** no open photos were found and the chart does not name them.
- **Settlements (27),** mostly new Braldu, Shaksgam and Pamir camp entries: no photos, and the chart does not name them.
- **Dolomitic breccia:** the Wikidata image is a jasper breccia, which would mislead, so nothing was attached.

## Suggested next steps

- Re-run the Commons full-text sweep when CirrusSearch is not overloaded. Use the terms from `media-geography.md`
  plus the new place names (Gozkhun, Chikor, Qomush, Furzin, Mandiqshlaq, Mai Dur, Gunj-e Dur, Yad Sar, Boesam lake).
- Ask Shimshal photographers to upload pasture and peak photos under CC BY-SA. Most of the gaps are high pastures
  that are rarely photographed with open licences.
- Check the NASA EO / Focus Pakistan Khurdopin photograph with the rights holder.
