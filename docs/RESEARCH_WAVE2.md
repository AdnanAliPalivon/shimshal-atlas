# Research wave 2 — shared brief (all agents)

Project root: `/Users/macbook/Claude Code/Shimshal atlas`. Read first, and follow exactly:
`docs/RESEARCH_PROTOCOL.md`, `docs/SCHEMA.md`, `docs/EVIDENCE_FRAMEWORK.md`, `docs/SCOPE.md`.

Goal: a **complete, deeply sourced** catalogue of Shimshal's natural environment and of its people as a
community, for an educational app read by ages 8 to 80 (mostly 8–25). Go as deep as the open web allows:
journals, theses, reports (IUCN, WWF-Pakistan, AKRSP, Snow Leopard Foundation, KNP), books (Google Books
previews, Internet Archive, HathiTrust full view), expedition accounts (Himalayan Journal, Alpine Journal,
Geographical Journal archives), museum and herbarium records (GBIF, Tropicos, Kew), Mindat, Wikimedia,
news archives (Dawn, The Express Tribune, Pamir Times), NGO pages, open datasets. Follow citation trails.
There is no count target: accuracy over quantity, but do not stop early either.

## Hard rules (in addition to the protocol)
- Never fabricate anything: names, Wakhi words, numbers, page numbers, URLs, DOIs, quotes.
- People: describe the community and its practices. Never name or describe living private individuals.
  Historical figures only as they appear in published history.
- Sensitive wildlife locations stay protected (`sensitive_location: true`, no precise coordinates).
- No commercial-deposit or monetary-value speculation without credible evidence.
- No AI-generated images. Images and sounds only under open licences, with exact attribution:
  prefer CC0 / public domain / CC BY / CC BY-SA. CC BY-NC(-SA) is allowed **only** when nothing free
  exists; then add `"license_noncommercial": true` to the record. Never ND for images that we crop.
- Privacy: never send the user's name, email or any personal detail anywhere. HTTP User-Agent:
  `ShimshalAtlasBuild/0.1`. No accounts, no API keys, no paid services. Polite request rates.
- Do not bypass bot checks, paywalls or logins. Instead record each blocked page in
  `research/blocked/<your-agent-name>.md` as a table: URL · what it likely holds · why blocked
  (login / paywall / bot check / JS app). The owner will open those by hand.
- Write only your assigned files. No git. Raw downloads go in the scratchpad
  `/private/tmp/claude-501/s/292579117059/scratchpad/<your-agent-name>/`, never in the repo.
- Write JSON with Python (`json.dump(..., indent=2, ensure_ascii=False)`), keep existing IDs stable,
  run `python3 scripts/validate.py` and fix every error in your files before finishing.

## ID ranges (to avoid collisions between agents working at the same time)
| Agent | New entry IDs | New source IDs | New media IDs |
|---|---|---|---|
| culture | `SA-CUL-0001`… | `S-CUL-0001`… | `M-culture-0001`… (`data/media/culture-media.json`) |
| birds | `SA-BRD-0085`… | `S-FAU-2000`–`2999` | none |
| fauna-other | next free `SA-MAM/HER/INV/FSH` | `S-FAU-3000`–`3999` | none |
| flora | next free `SA-PLA/BRY/LIC/FUN` | `S-FLO-0200`… | none |
| geo | next free geography/mineral prefixes | `S-GEO-0600`…, `S-MIN-0100`… | none |
| stories | none | `S-EDU-0100`… | none |
| images-living | none | none | `M-fauna-0200`…, `M-flora-0200`… |
| images-land | none | none | `M-geography-0100`…, `M-minerals-0100`… |
| sounds | none | none | `M-audio-0001`… (`data/audio/audio.json`) |

## Plain language (applies to any text written for readers, e.g. summaries, stories, fun facts)
- Write so an 8-year-old can follow and an 80-year-old is not talked down to. Short sentences
  (mostly under 15 words), everyday words, one idea per sentence. Explain any needed term in passing.
- Warm and respectful. Emotional intelligence: curiosity and care, never fear or shame. Speak of the
  community with dignity; of animals and land with wonder, not drama.
- Never trade accuracy for simplicity. If a simple version would be wrong, keep the nuance in plain words
  ("scientists think…", "people here say…"). Keep uncertainty visible.
- No citations inside reader text. Sources live in the record (claims, `sources`, `general_sources`).
