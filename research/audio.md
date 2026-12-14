# Sounds log — wave 2 (sounds agent)

Date: 2026-12-14. Output: `data/audio/audio.json` (121 records, IDs M-audio-0001 to M-audio-0121) and
`app/public/audio/*.m4a` (16.9 MB in total). Raw downloads kept only in the scratchpad.

## Method
- Taxa: every entry in `data/fauna/birds.json`, `mammals.json`, `herpetofauna.json` as of 2026-12-14
  (110 at first pass, 144 after the birds and fauna-other agents added SA-BRD-0085–0110 and SA-MAM-0021–0028).
- xeno-canto: public search pages only (`xeno-canto.org/explore?query=...`), no account, no API key
  (API v2 is switched off; v3 needs a key). Per taxon: searches `lic:PD`, `lic:BY`, `lic:BY-SA`, a Central/South Asia box
  (`box:23,58,45,95`), and a plain search when nothing free was found. Licence read again on each recording page
  (`xeno-canto.org/<id>`), and the citation line copied from there into `attribution`.
- Ranking: licence first (CC0 / CC BY / CC BY-SA before CC BY-NC-SA; ND never used), then quality (A–E), then nearness to
  Pakistan / Afghanistan / Tajikistan / India / China / Central Asia, with penalties for very short files, noisy remarks,
  "ID under discussion" and uncertain sound types. A free recording shorter than 8 s or rated D/E counted as unusable.
  Hand checks changed a few picks (see notes in each record).
- Wikimedia Commons (API, no login) searched by scientific name and Commons audio categories for mammals; used for
  wolf, sheep and goat (public domain). Commons API rate-limited us (HTTP 429) at times; we waited and retried.
- Downloads: original file via `xeno-canto.org/<id>/download`. The server was very slow (about 18 KB/s, transfers stalling),
  so from about record 40 on the xeno-canto MP3 copy of the same recording (`xeno-canto.org/sounds/uploaded/...mp3`,
  same licence) was fetched with resumable curl. The cuckoo WAV (XC1143461) arrived only in part (106 of 223 s); its clip
  comes from that part.
- Processing (ffmpeg): window of up to 20 s with the most sound energy above the noise floor (picked automatically,
  silence at the edges trimmed; three windows set by hand), 60 Hz high-pass, 0.3 s fade in/out, mono, 44.1 kHz,
  `loudnorm` I=-18 LUFS TP=-1.5, AAC 64 kb/s in .m4a. One very quiet first pick (Common Rosefinch, XC446039,
  peak -34 dB) was replaced by XC909220.
- No recording was made in Shimshal (`recorded_in_shimshal: false` for all). Recordings of sensitive species come from
  far away and carry no Shimshal coordinates.

## Licences used
- CC BY-NC-SA 4.0: 42
- CC BY-SA 4.0: 38
- CC0 1.0: 28
- CC BY-NC-SA 3.0: 6
- CC BY 4.0: 3
- Public domain: 3
- CC BY-SA 3.0: 1

Non-commercial (flagged `license_noncommercial: true`, 48): SA-BRD-0002 *Phoenicurus leucocephalus*, SA-BRD-0003 *Myophonus caeruleus*, SA-BRD-0005 *Oenanthe deserti*, SA-BRD-0006 *Phoenicurus erythrogastrus*, SA-BRD-0008 *Serinus pusillus*, SA-BRD-0009 *Carpodacus rubicilla*, SA-BRD-0010 *Leucosticte nemoricola*, SA-BRD-0019 *Cinclus pallasii*, SA-BRD-0026 *Tichodroma muraria*, SA-BRD-0029 *Pycnonotus leucogenys*, SA-BRD-0031 *Gyps himalayensis*, SA-BRD-0034 *Alectoris chukar*, SA-BRD-0035 *Tetraogallus himalayensis*, SA-BRD-0036 *Columba leuconota*, SA-BRD-0040 *Calidris minuta*, SA-BRD-0046 *Leucosticte brandti*, SA-BRD-0020 *Phylloscopus sindianus*, SA-BRD-0050 *Saxicola maurus*, SA-BRD-0053 *Streptopelia orientalis*, SA-BRD-0054 *Lerwa lerwa*, SA-BRD-0065 *Phoenicurus fuliginosus*, SA-BRD-0067 *Trochalopteron lineatum*, SA-BRD-0072 *Pastor roseus*, SA-BRD-0078 *Calidris temminckii*, SA-BRD-0082 *Pseudopodoces humilis*, SA-BRD-0084 *Tetraogallus tibetanus*, SA-BRD-0023 *Melanocorypha maxima*, SA-BRD-0083 *Montifringilla adamsi*, SA-MAM-0001 *Panthera uncia*, SA-MAM-0005 *Pseudois nayaur*, SA-MAM-0008 *Ursus arctos*, SA-MAM-0009 *Lynx lynx*, SA-BRD-0086 *Prunella collaris*, SA-BRD-0087 *Prunella himalayana*, SA-BRD-0088 *Prunella strophiata*, SA-BRD-0089 *Anthus roseatus*, SA-BRD-0091 *Leptopoecile sophiae*, SA-BRD-0094 *Oenanthe isabellina*, SA-BRD-0095 *Emberiza stewarti*, SA-BRD-0097 *Montifringilla nivalis*, SA-BRD-0098 *Columba rupestris*, SA-BRD-0099 *Bucanetes mongolicus*, SA-BRD-0100 *Phoenicurus erythronotus*, SA-BRD-0102 *Phylloscopus griseolus*, SA-MAM-0021 *Martes foina*, SA-MAM-0024 *Bos grunniens*, SA-MAM-0027 *Bos taurus*, SA-MAM-0028 *Equus asinus*.
For each of these no CC0 / CC BY / CC BY-SA recording of usable length and quality was found on xeno-canto or Commons.

## Taxa without a sound, and why
| Entry | Taxon | Reason |
|---|---|---|
| SA-BRD-0028 | *Lanius schach* | Restricted species on xeno-canto: no download or location without login (see blocked file). No free Commons file found. |
| SA-MAM-0004 | *Capra sibirica* | No recording on xeno-canto or Commons. |
| SA-MAM-0006 | *Equus kiang* | No recording on xeno-canto or Commons. |
| SA-MAM-0007 | *Ovis ammon polii* | No recording on xeno-canto or Commons. |
| SA-MAM-0010 | *Marmota caudata* | Makes loud alarm whistles, but no recording found. Commons has only Alpine marmot (*M. marmota*), a different species: not used. |
| SA-MAM-0011 | *Ochotona roylei* | Calls, but no recording found (xeno-canto, Commons). |
| SA-MAM-0012 | *Lepus* (genus) | Only European hare (*L. europaeus*) distress calls, NC; the hare at Shimshal (reported as Cape hare) may well be another species, and hares are mostly silent. |
| SA-MAM-0013 | *Sicista concolor* | Small rodent; no recording; calls mostly ultrasonic. |
| SA-MAM-0014 | *Mus musculus* | Only xeno-canto files of a captive mouse eating (NC); not a meaningful call. |
| SA-MAM-0015/0016/0017/0018/0020 | voles, hamster, field mouse | No recordings; sounds mostly ultrasonic or faint. |
| SA-MAM-0019 | *Mustela altaica* | No recording found. |
| SA-MAM-0022 | *Cuon alpinus* | Dhole whistles, but no recording on xeno-canto or Commons. |
| SA-MAM-0023 | *Mustela erminea* | One xeno-canto file (NC), but the recordist calls the ID "a bit uncertain": not used. |
| SA-HER-0001–0004 | agamas (*Paralaudakia*, *Laudakia*) | Lizards; no meaningful vocal sound. |
| SA-HER-0005 | *Bufotes baturae* | Toad that likely calls, but no recording of this species exists on xeno-canto or Commons; a different *Bufotes* species would mislead. |
| SA-HER-0006 | *Altiphylax baturensis* | Gecko; no recording found. |

## Caveats
- Many clips come from Europe (often a different subspecies). Song dialects may differ from Karakoram birds.
- Wolf (Commons, 2005): location and wild/captive status not stated. Goat clip is from a wildlife park. Cattle clip (Cuba)
  and donkey clip (France) are domestic animals far from Pakistan; breed unknown.
- Snow leopard (XC1079714, Zadoi County, Yushu, Qinghai): xeno-canto sound type "uncertain", animal seen; only option.
- Yak clip (XC1172998) is from Pangong Tso, Ladakh: domestic yak, mother and calf.

## Records
| ID | Entry | Taxon | Kind | Source | Licence | Recorded at | Trim (s of original) |
|---|---|---|---|---|---|---|---|
| M-audio-0001 | SA-BRD-0001 | *Phoenicurus ochruros* | song | xeno-canto.org/815660 | CC0 1.0 | Arrondissement de Tulle (near Salon-la-Tour), Corr | 0.2–20.2 |
| M-audio-0002 | SA-BRD-0002 | *Phoenicurus leucocephalus* | song | xeno-canto.org/856789 | CC BY-NC-SA 4.0 (NC) | Jinhongyuan, Shanghai, China | 2.5–14.1 |
| M-audio-0003 | SA-BRD-0003 | *Myophonus caeruleus* | song | xeno-canto.org/734001 | CC BY-NC-SA 4.0 (NC) | Sakyong, West Sikkim, Sikkim, India | 13.6–33.6 |
| M-audio-0004 | SA-BRD-0004 | *Monticola solitarius* | song | xeno-canto.org/913473 | CC BY-SA 4.0 | Arrondissement de Corte (near Corte), Haute-Corse, | 55.9–75.9 |
| M-audio-0005 | SA-BRD-0005 | *Oenanthe deserti* | song | xeno-canto.org/112774 | CC BY-NC-SA 3.0 (NC) | Churu, Rajasthan, India | 0.0–8.2 |
| M-audio-0006 | SA-BRD-0006 | *Phoenicurus erythrogastrus* | song | xeno-canto.org/290100 | CC BY-NC-SA 4.0 (NC) | Kochkor District, Naryn Province, Kyrgyzstan | 0.6–20.4 |
| M-audio-0007 | SA-BRD-0007 | *Carpodacus erythrinus* | song | xeno-canto.org/909220 | CC BY-SA 4.0 | Mörbylånga Municipality, Kalmar County, Sweden | 57.5–77.5 |
| M-audio-0008 | SA-BRD-0008 | *Serinus pusillus* | song | xeno-canto.org/826640 | CC BY-NC-SA 4.0 (NC) | 33.68008467223188, 77.72787686267701, India | 0.7–20.7 |
| M-audio-0009 | SA-BRD-0009 | *Carpodacus rubicilla* | song | xeno-canto.org/385511 | CC BY-NC-SA 4.0 (NC) | Ayni, Sughd Province, Tajikistan | 1.9–20.9 |
| M-audio-0010 | SA-BRD-0010 | *Leucosticte nemoricola* | call | xeno-canto.org/256463 | CC BY-NC-SA 4.0 (NC) | Mandal, Chamoli, Uttarakhand, India | 8.6–28.6 |
| M-audio-0011 | SA-BRD-0011 | *Motacilla cinerea* | alarm | xeno-canto.org/991859 | CC BY 4.0 | Arrondissement d'Abbeville (near Abbeville), Somme | 0.0–20.0 |
| M-audio-0012 | SA-BRD-0012 | *Motacilla citreola* | call | xeno-canto.org/931495 | CC BY-SA 4.0 | Ögiy, O'giinuur, Arkhangai, Mongolia | 0.1–15.1 |
| M-audio-0013 | SA-BRD-0013 | *Motacilla alba* | song | xeno-canto.org/1100607 | CC0 1.0 | Arrondissement of Avranches (near Vains), Manche,  | 0.5–20.5 |
| M-audio-0014 | SA-BRD-0014 | *Pyrrhocorax pyrrhocorax* | call | xeno-canto.org/935985 | CC BY-SA 4.0 | Mongolia | 41.9–61.9 |
| M-audio-0015 | SA-BRD-0015 | *Pyrrhocorax graculus* | call | xeno-canto.org/589717 | CC BY-SA 4.0 | Kandersteg, Frutigen, Bern, Switzerland | 0.0–20.0 |
| M-audio-0016 | SA-BRD-0016 | *Corvus corax* | call | xeno-canto.org/922424 | CC BY-SA 4.0 | Seal Island, Nova Scotia, Canada | 7.3–26.9 |
| M-audio-0017 | SA-BRD-0017 | *Oriolus kundoo* | song | xeno-canto.org/872517 | CC BY-SA 4.0 | Payyavoor, Kannur, Kerala, India | 10.5–30.5 |
| M-audio-0018 | SA-BRD-0018 | *Curruca curruca* | song | xeno-canto.org/835296 | CC0 1.0 | Leksand, Leksand Municipality, Dalarna County, Swe | 46.7–66.7 |
| M-audio-0019 | SA-BRD-0019 | *Cinclus pallasii* | song | xeno-canto.org/399080 | CC BY-NC-SA 4.0 (NC) | Chaafi, Nainital, Uttarakhand, India | 2.0–10.9 |
| M-audio-0020 | SA-BRD-0021 | *Phylloscopus trochiloides* | song | xeno-canto.org/905135 | CC BY-SA 4.0 | Mörbylånga Municipality, Kalmar County, Sweden | 22.6–42.6 |
| M-audio-0021 | SA-BRD-0022 | *Eremophila alpestris* | call | xeno-canto.org/707134 | CC0 1.0 | Bricqueville-sur-Mer, Manche, Normandie, France | 0.0–16.7 |
| M-audio-0022 | SA-BRD-0024 | *Passer domesticus* | song | xeno-canto.org/1005437 | CC BY-SA 4.0 | Udaipur (near Murapara part), Tripura, India | 110.0–130.0 |
| M-audio-0023 | SA-BRD-0025 | *Emberiza cia* | song | xeno-canto.org/1143449 | CC BY-SA 4.0 | Monfragüe, Caceres, Extremadura, Spain | 0.8–18.7 |
| M-audio-0024 | SA-BRD-0026 | *Tichodroma muraria* | song | xeno-canto.org/573620 | CC BY-NC-SA 4.0 (NC) | Ripollès (near Queralbs), Girona, Catalunya, Spain | 0.8–13.5 |
| M-audio-0025 | SA-BRD-0027 | *Prunella fulvescens* | song | xeno-canto.org/1154860 | CC BY-SA 4.0 | Khan khongor, Ömnögovi, Mongolia | 0.0–10.4 |
| M-audio-0026 | SA-BRD-0029 | *Pycnonotus leucogenys* | song | xeno-canto.org/1077514 | CC BY-NC-SA 4.0 (NC) | VanGhat Lodge, Marchula, Pauri Garhwal, Uttarakhan | 35.3–53.8 |
| M-audio-0027 | SA-BRD-0030 | *Gypaetus barbatus* | call | xeno-canto.org/937971 | CC BY-SA 4.0 | Lozère, Occitanie, France | 1.0–20.6 |
| M-audio-0028 | SA-BRD-0031 | *Gyps himalayensis* | call | xeno-canto.org/175964 | CC BY-NC-SA 4.0 (NC) | Yushu, Qinghai, China | 7.5–27.5 |
| M-audio-0029 | SA-BRD-0032 | *Accipiter nisus* | call | xeno-canto.org/1041153 | CC0 1.0 | Vains, Manche, Normandie, France | 0.0–19.2 |
| M-audio-0030 | SA-BRD-0033 | *Falco tinnunculus* | call | xeno-canto.org/705934 | CC0 1.0 | Carolles, Manche, Normandie, France | 4.1–24.0 |
| M-audio-0031 | SA-BRD-0034 | *Alectoris chukar* | song | xeno-canto.org/960228 | CC BY-NC-SA 4.0 (NC) | Rumbak, India | 0.0–12.6 |
| M-audio-0032 | SA-BRD-0035 | *Tetraogallus himalayensis* | song | xeno-canto.org/423479 | CC BY-NC-SA 4.0 (NC) | Rushon, Gorno-Badakhshan Autonomous Province, Taji | 10.9–30.9 |
| M-audio-0033 | SA-BRD-0036 | *Columba leuconota* | call | xeno-canto.org/131625 | CC BY-NC-SA 3.0 (NC) | Lhuntse, Bhutan | 0.0–16.7 |
| M-audio-0034 | SA-BRD-0038 | *Aquila chrysaetos* | call | xeno-canto.org/1145141 | CC BY-SA 4.0 | Boltigen, Obersimmental, Bern, Switzerland | 0.7–16.8 |
| M-audio-0035 | SA-BRD-0039 | *Actitis hypoleucos* | song | xeno-canto.org/901773 | CC BY-SA 4.0 | Ventlinge, Mörbylånga Municipality, Kalmar County, | 0.8–17.6 |
| M-audio-0036 | SA-BRD-0040 | *Calidris minuta* | call | xeno-canto.org/185092 | CC BY-NC-SA 4.0 (NC) | Karaulbazar District, Bukhara Province, Uzbekistan | 0.0–19.8 |
| M-audio-0037 | SA-BRD-0041 | *Cuculus canorus* | song | xeno-canto.org/1143461 | CC BY-SA 4.0 | Arrondissement de Mont-de-Marsan (near Onesse-Laha | 6.2–26.2 |
| M-audio-0038 | SA-BRD-0042 | *Upupa epops* | song | xeno-canto.org/1010305 | CC BY-SA 4.0 | Högönö-Taranaiin-Hüree, Rashaant, Bulgan, Mongolia | 0.1–14.4 |
| M-audio-0039 | SA-BRD-0043 | *Gallinula chloropus* | call | xeno-canto.org/919424 | CC0 1.0 | Sougeal, Ille-et-Vilaine, Bretagne, France | 0.0–10.2 |
| M-audio-0040 | SA-BRD-0044 | *Pica pica* | call | xeno-canto.org/1042768 | CC0 1.0 | Vains, Manche, Normandie, France | 0.0–19.8 |
| M-audio-0041 | SA-BRD-0045 | *Luscinia svecica* | song | xeno-canto.org/815827 | CC0 1.0 | Roz-sur-Couesnon, Ille-et-Vilaine, Bretagne, Franc | 148.2–168.2 |
| M-audio-0042 | SA-BRD-0046 | *Leucosticte brandti* | call | xeno-canto.org/826644 | CC BY-NC-SA 4.0 (NC) | 33.32816522920132, 77.99718413838815, India | 8.6–28.6 |
| M-audio-0043 | SA-BRD-0020 | *Phylloscopus sindianus* | song | xeno-canto.org/189418 | CC BY-NC-SA 4.0 (NC) | Spituk, India | 21.8–41.8 |
| M-audio-0044 | SA-BRD-0048 | *Ptyonoprogne rupestris* | song | xeno-canto.org/982921 | CC BY-SA 4.0 | St Ursanne, Gare (near Clos du Doubs), Porrentruy, | 2.9–22.9 |
| M-audio-0045 | SA-BRD-0049 | *Delichon urbicum* | call | xeno-canto.org/926761 | CC0 1.0 | Arrondissement de Châlons-en-Champagne (near Vienn | 58.2–78.2 |
| M-audio-0046 | SA-BRD-0050 | *Saxicola maurus* | call | xeno-canto.org/805196 | CC BY-NC-SA 4.0 (NC) | 大九湖，Shennongjia Dajiuhu Wetland Pk,Hubei, China | 1.4–21.4 |
| M-audio-0047 | SA-BRD-0051 | *Muscicapa striata* | song | xeno-canto.org/906198 | CC BY-SA 4.0 | Mörbylånga Municipality, Kalmar County, Sweden | 81.1–101.1 |
| M-audio-0048 | SA-BRD-0052 | *Iduna caligata* | song | xeno-canto.org/908963 | CC BY-SA 4.0 | OTTENBY, Mörbylånga Municipality, Kalmar län, Swed | 1.4–11.8 |
| M-audio-0049 | SA-BRD-0053 | *Streptopelia orientalis* | call | xeno-canto.org/720531 | CC BY-NC-SA 4.0 (NC) | Cape Nanhui, China | 2.6–22.6 |
| M-audio-0050 | SA-BRD-0054 | *Lerwa lerwa* | call | xeno-canto.org/569023 | CC BY-NC-SA 4.0 (NC) | Sela pass area, Arrunachal Pradesh, India | 0.0–11.1 |
| M-audio-0051 | SA-BRD-0055 | *Pandion haliaetus* | call | xeno-canto.org/671347 | CC BY-SA 4.0 | Owls Head, Nova Scotia, Canada | 135.9–155.9 |
| M-audio-0052 | SA-BRD-0056 | *Gyps fulvus* | call | xeno-canto.org/917400 | CC BY-SA 4.0 | Aveyron, France | 25.8–45.8 |
| M-audio-0053 | SA-BRD-0057 | *Ardea cinerea* | call | xeno-canto.org/432231 | CC BY-SA 4.0 | Área Metropolitana de Sevilla (near Isla Mayor), S | 0.9–12.2 |
| M-audio-0054 | SA-BRD-0058 | *Spatula clypeata* | call | xeno-canto.org/1041165 | CC0 1.0 | Miniac-Morvan, Ille-et-Vilaine, Bretagne, France | 0.0–8.2 |
| M-audio-0055 | SA-BRD-0059 | *Anas crecca* | call | xeno-canto.org/1088486 | CC0 1.0 | Miniac-Morvan, Ille-et-Vilaine, Bretagne, France | 0.0–12.6 |
| M-audio-0056 | SA-BRD-0060 | *Anas acuta* | song | xeno-canto.org/730777 | CC0 1.0 | Sougéal, Ille-et-Vilaine, Bretagne, France | 0.4–11.3 |
| M-audio-0057 | SA-BRD-0061 | *Anas platyrhynchos* | call | xeno-canto.org/730554 | CC0 1.0 | Jullouville, Manche, Normandie, France | 0.0–15.1 |
| M-audio-0058 | SA-BRD-0062 | *Fulica atra* | call | xeno-canto.org/834775 | CC0 1.0 | Lidingö, Danderyd Municipality, Stockholms län, Sw | 10.8–30.8 |
| M-audio-0059 | SA-BRD-0064 | *Apus apus* | song | xeno-canto.org/816518 | CC BY-SA 4.0 | Bienne, Switzerland | 7.9–18.1 |
| M-audio-0060 | SA-BRD-0065 | *Phoenicurus fuliginosus* | song | xeno-canto.org/1070708 | CC BY-NC-SA 4.0 (NC) | Balang Shan, Sichuan, China | 3.5–17.9 |
| M-audio-0061 | SA-BRD-0067 | *Trochalopteron lineatum* | song | xeno-canto.org/975551 | CC BY-NC-SA 4.0 (NC) | Gyirong, Tibet, China | 7.2–27.2 |
| M-audio-0062 | SA-BRD-0068 | *Corvus corone* | call | xeno-canto.org/918823 | CC0 1.0 | Flagé (Céaux), Manche, Normandie, France | 2.6–22.5 |
| M-audio-0063 | SA-BRD-0069 | *Corvus macrorhynchos* | call | xeno-canto.org/1043628 | CC BY-SA 4.0 | Ambedkar College, fatikroy, Unakoti, Tripura, Indi | 1.6–21.6 |
| M-audio-0064 | SA-BRD-0071 | *Linaria flavirostris* | song | xeno-canto.org/1093426 | CC BY-SA 4.0 | Gillervattnet, Boliden, Sweden | 1.3–10.1 |
| M-audio-0065 | SA-BRD-0072 | *Pastor roseus* | song | xeno-canto.org/1010323 | CC BY-NC-SA 4.0 (NC) | Temirlik, Kegen District, Almaty Region, Kazakhsta | 19.1–39.1 |
| M-audio-0066 | SA-BRD-0073 | *Zapornia pusilla* | call | xeno-canto.org/730499 | CC0 1.0 | Carolles, Manche, Normandie, France | 0.9–9.9 |
| M-audio-0067 | SA-BRD-0075 | *Motacilla flava* | song | xeno-canto.org/816833 | CC0 1.0 | Le Val-Saint-Père, Manche, Normandie, France | 15.2–24.2 |
| M-audio-0068 | SA-BRD-0076 | *Monticola saxatilis* | song | xeno-canto.org/917397 | CC BY-SA 4.0 | Arrondissement de Florac (near Gatuzières), Lozère | 12.2–32.2 |
| M-audio-0069 | SA-BRD-0077 | *Tringa nebularia* | call | xeno-canto.org/730780 | CC0 1.0 | Saint-Jean-le-Thomas, Manche, Normandie, France | 1.8–21.8 |
| M-audio-0070 | SA-BRD-0078 | *Calidris temminckii* | call | xeno-canto.org/185098 | CC BY-NC-SA 4.0 (NC) | Karaulbazar District, Bukhara Province, Uzbekistan | 0.9–10.8 |
| M-audio-0071 | SA-BRD-0079 | *Himantopus himantopus* | call | xeno-canto.org/128124 | CC BY-SA 3.0 | Kolkata, Kharibari, North 24 Paraganas 22 37.696 8 | 0.0–19.7 |
| M-audio-0072 | SA-BRD-0080 | *Scolopax rusticola* | song | xeno-canto.org/803891 | CC0 1.0 | Leksand, Leksand Municipality, Dalarna County, Swe | 0.0–13.3 |
| M-audio-0073 | SA-BRD-0082 | *Pseudopodoces humilis* | song | xeno-canto.org/824258 | CC BY-NC-SA 4.0 (NC) | Thukje, India | 13.6–31.9 |
| M-audio-0074 | SA-BRD-0084 | *Tetraogallus tibetanus* | song | xeno-canto.org/807229 | CC BY-NC-SA 4.0 (NC) | Haibei, Qinghai, China | 1.2–16.0 |
| M-audio-0075 | SA-BRD-0023 | *Melanocorypha maxima* | song | xeno-canto.org/824424 | CC BY-NC-SA 4.0 (NC) | Hanle, India | 30.6–49.7 |
| M-audio-0076 | SA-BRD-0037 | *Streptopelia turtur* | song | xeno-canto.org/730616 | CC0 1.0 | Vallée du Lude (Carolles), Manche, Normandie, Fran | 77.8–97.8 |
| M-audio-0077 | SA-BRD-0047 | *Anthus hodgsoni* | call | xeno-canto.org/931736 | CC BY-SA 4.0 | Binder, Khentii, Mongolia | 0.4–18.6 |
| M-audio-0078 | SA-BRD-0063 | *Marmaronetta angustirostris* | call | xeno-canto.org/431989 | CC BY-SA 4.0 | Área Metropolitana de Sevilla (near Isla Mayor), S | 1.6–16.8 |
| M-audio-0079 | SA-BRD-0066 | *Loxia curvirostra* | song | xeno-canto.org/664815 | CC BY-SA 4.0 | Uppsala, Uppsala, Uppsala län, Sweden | 0.0–12.2 |
| M-audio-0080 | SA-BRD-0070 | *Cinclus cinclus* | song | xeno-canto.org/425880 | CC BY 4.0 | Høylandet, Nord-Trøndelag, Norway | 2.3–22.3 |
| M-audio-0081 | SA-BRD-0074 | *Lanius excubitor* | song | xeno-canto.org/1053210 | CC BY-SA 4.0 | Grandfontaine, Porrentruy District, Jura, Switzerl | 1.2–12.5 |
| M-audio-0082 | SA-BRD-0081 | *Petronia petronia* | song | xeno-canto.org/1142550 | CC0 1.0 | Arrondissement de Niort (near Saint-Hilaire-la-Pal | 5.7–25.7 |
| M-audio-0083 | SA-BRD-0083 | *Montifringilla adamsi* | call | xeno-canto.org/826643 | CC BY-NC-SA 4.0 (NC) | 33.32816522920132, 77.99718413838815, India | 25.4–45.4 |
| M-audio-0084 | SA-MAM-0001 | *Panthera uncia* | other | xeno-canto.org/1079714 | CC BY-NC-SA 4.0 (NC) | 青海玉树杂多县, China | 0.7–13.3 |
| M-audio-0085 | SA-MAM-0002 | *Canis lupus* | call | commons.wikimedia.org/wiki/File:Rallying.ogg | Public domain | Not stated (uploader describes them as European wo | 4.0–14.9 |
| M-audio-0086 | SA-MAM-0003 | *Vulpes vulpes* | call | xeno-canto.org/1198045 | CC0 1.0 | Moulin des Prés (near Le Mesnil-Esnard), Seine-Mar | 0.0–19.6 |
| M-audio-0087 | SA-MAM-0005 | *Pseudois nayaur* | call | xeno-canto.org/1053563 | CC BY-NC-SA 4.0 (NC) | Suyukou National Forest Park, Yinchuan, Ningxia, C | 1.9–11.1 |
| M-audio-0088 | SA-MAM-0008 | *Ursus arctos* | call | xeno-canto.org/1168186 | CC BY-NC-SA 4.0 (NC) | Kuusamo - Rinne, Finland | 23.3–43.3 |
| M-audio-0089 | SA-MAM-0009 | *Lynx lynx* | call | xeno-canto.org/960961 | CC BY-NC-SA 4.0 (NC) | Överrödå, Umeå, Västerbottens län, Sweden | 4.1–24.1 |
| M-audio-0090 | SA-BRD-0085 | *Aegypius monachus* | call | xeno-canto.org/917405 | CC BY-SA 4.0 | Aveyron, France | 0–6.9 |
| M-audio-0091 | SA-BRD-0086 | *Prunella collaris* | song | xeno-canto.org/1137661 | CC BY-NC-SA 4.0 (NC) | Pallars Sobirà (near La Bonaigua de Baix), Lleida, | 3.5–23.5 |
| M-audio-0092 | SA-BRD-0087 | *Prunella himalayana* | song | xeno-canto.org/118674 | CC BY-NC-SA 3.0 (NC) | Machhaphuchhare Base Camp, Nepal | 1.6–12.5 |
| M-audio-0093 | SA-BRD-0088 | *Prunella strophiata* | song | xeno-canto.org/19833 | CC BY-NC-SA 3.0 (NC) | Kaghan Valley, Pakistan | 0.0–16.0 |
| M-audio-0094 | SA-BRD-0089 | *Anthus roseatus* | song | xeno-canto.org/728351 | CC BY-NC-SA 4.0 (NC) | Wuyi Shan, Jiangxi, China | 0.0–20.0 |
| M-audio-0095 | SA-BRD-0090 | *Anthus trivialis* | song | xeno-canto.org/818522 | CC0 1.0 | Jullouville, Manche, Normandie, France | 1.0–18.7 |
| M-audio-0096 | SA-BRD-0091 | *Leptopoecile sophiae* | call | xeno-canto.org/978891 | CC BY-NC-SA 4.0 (NC) | Spituk, India | 3.7–18.7 |
| M-audio-0097 | SA-BRD-0092 | *Oenanthe pleschanka* | call | xeno-canto.org/929263 | CC BY-SA 4.0 | Ögiy, O'giinuur, Arkhangai, Mongolia | 3.2–23.2 |
| M-audio-0098 | SA-BRD-0093 | *Oenanthe oenanthe* | song | xeno-canto.org/900706 | CC BY-SA 4.0 | Mörbylånga Municipality, Kalmar County, Sweden | 0.9–20.9 |
| M-audio-0099 | SA-BRD-0094 | *Oenanthe isabellina* | song | xeno-canto.org/807947 | CC BY-NC-SA 4.0 (NC) | Temirlik, Raiymbek District, Almaty Province, Kaza | 24.1–44.1 |
| M-audio-0100 | SA-BRD-0095 | *Emberiza stewarti* | song | xeno-canto.org/1007824 | CC BY-NC-SA 4.0 (NC) | Kokpek, Enbekshikazakh District, Almaty Region, Ka | 74.3–94.3 |
| M-audio-0101 | SA-BRD-0096 | *Tadorna ferruginea* | call | xeno-canto.org/466477 | CC BY-SA 4.0 | Salavaux, Broye-Vully, Vaud, Switzerland | 0.0–17.5 |
| M-audio-0102 | SA-BRD-0097 | *Montifringilla nivalis* | call | xeno-canto.org/765086 | CC BY-NC-SA 4.0 (NC) | Chandmani, Khovd, Mongolia | 0.0–11.5 |
| M-audio-0103 | SA-BRD-0098 | *Columba rupestris* | song | xeno-canto.org/263295 | CC BY-NC-SA 4.0 (NC) | Khorolskiy rayon, Primorskiy kray, Russian Federat | 2.6–22.6 |
| M-audio-0104 | SA-BRD-0099 | *Bucanetes mongolicus* | call | xeno-canto.org/824416 | CC BY-NC-SA 4.0 (NC) | Rhongo, India | 40.3–60.2 |
| M-audio-0105 | SA-BRD-0100 | *Phoenicurus erythronotus* | call | xeno-canto.org/145267 | CC BY-NC-SA 3.0 (NC) | Balshoye Almatinskyi Ozera and further down to Alm | 14.2–34.2 |
| M-audio-0106 | SA-BRD-0101 | *Phylloscopus humei* | call | xeno-canto.org/1075047 | CC0 1.0 | Arrondissement de Saint-Malo (near Cancale), Ille- | 0.0–11.8 |
| M-audio-0107 | SA-BRD-0102 | *Phylloscopus griseolus* | song | xeno-canto.org/42644 | CC BY-NC-SA 3.0 (NC) | Naltar, Pakistan | 1.5–21.5 |
| M-audio-0108 | SA-BRD-0103 | *Ficedula parva* | song | xeno-canto.org/949936 | CC0 1.0 | Chausey, Manche, Normandie, France | 2.8–14.8 |
| M-audio-0109 | SA-BRD-0104 | *Coracias garrulus* | call | xeno-canto.org/634335 | CC BY-SA 4.0 | kikatiti, Meru, Arusha Region, Tanzania | 9.8–29.8 |
| M-audio-0110 | SA-BRD-0105 | *Hieraaetus pennatus* | alarm | xeno-canto.org/899505 | CC BY-SA 4.0 | Arrondissement de Vierzon (near Saint-Georges-sur- | 0.4–12.6 |
| M-audio-0111 | SA-BRD-0106 | *Falco peregrinus* | alarm | xeno-canto.org/1136250 | CC0 1.0 | Arrondissement of Avranches (near Le Mont-Saint-Mi | 0.0–18.0 |
| M-audio-0112 | SA-BRD-0107 | *Alauda arvensis* | call | xeno-canto.org/1091835 | CC BY 4.0 | Arrondissement d'Abbeville (near Quend), Somme, Ha | 3.5–23.5 |
| M-audio-0113 | SA-BRD-0108 | *Hirundo rustica* | song | xeno-canto.org/254488 | CC BY-SA 4.0 | Blue Bell Campground, Custer State Park, South Dak | 118.0–138.0 |
| M-audio-0114 | SA-BRD-0109 | *Fringilla coelebs* | song | xeno-canto.org/1088506 | CC0 1.0 | Vains, Manche, Normandie, France | 0.0–20.0 |
| M-audio-0115 | SA-BRD-0110 | *Parus cinereus* | call | xeno-canto.org/1049520 | CC BY-SA 4.0 | Kumarghat, Unakoti Tripura, PRTI, India | 0.3–9.3 |
| M-audio-0116 | SA-MAM-0021 | *Martes foina* | call | xeno-canto.org/1088422 | CC BY-NC-SA 4.0 (NC) | Arrondissement de Lons-le-Saunier (near Mignovilla | 2.8–17.4 |
| M-audio-0117 | SA-MAM-0024 | *Bos grunniens* | call | xeno-canto.org/1172998 | CC BY-NC-SA 4.0 (NC) | Pangong Tso (near Merak), India | 0.8–20.8 |
| M-audio-0118 | SA-MAM-0025 | *Ovis aries* | call | commons.wikimedia.org/wiki/File:Sheep_bleating.ogg | Public domain | Not stated (a sheep field; PDSounds record "Corner | 0–8.2 |
| M-audio-0119 | SA-MAM-0026 | *Capra hircus* | call | commons.wikimedia.org/wiki/File:Herd_of_goats_bleating.ogg | Public domain | Not stated (a wildlife park; about 30 goats at a f | 0.0–20.0 |
| M-audio-0120 | SA-MAM-0027 | *Bos taurus* | call | xeno-canto.org/987237 | CC BY-NC-SA 4.0 (NC) | Playa Larga, Cienaga de Zapata, Matanzas, Cuba | 1.1–21.1 |
| M-audio-0121 | SA-MAM-0028 | *Equus asinus* | call | xeno-canto.org/992447 | CC BY-NC-SA 4.0 (NC) | Arrondissement de Bernay (near Bouquelon), Eure, N | 0.0–12.4 |
