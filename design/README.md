# Step 2 — Design mockups

Design canvas (private to the owner): https://claude.ai/artifact/9vSb9Ff6XbJJA3cuvbBc3j

`canvas/` holds the source of every artboard (`*.dc.html`) and the board layout (`canvas.json`).
Photos are referenced as uploaded canvas assets (`/_blob/...`); their creators, licences and
Commons pages are listed in `photo-credits.json`. No photo is AI-generated, and reference photos
taken outside Shimshal are labelled as such on screen.

Row 1: three visual directions for the home screen (A Field Journal, B Glacial Night, C Altitude Atlas).
Row 2: direction A key screens: collections, species, evidence, mineral, atlas, glacier, lesson,
identification challenge, search, field journal.
Row 3: dark appearance and tablet layout.
Row 5: exploration of a warm, playful direction (today, trail, field book, card flip, ask an elder).
Row 4: patterns taken from the Tier 1 references (see docs/design/INSPIRATION.md): bird finder, offline pack, peak finder; the species, mineral and glacier pages were revised too.

All text, counts, dates, evidence levels and Wakhi names come from the Step 1 catalogue in `data/`.
Status: awaiting design approval. No production code until approved.

## Row 6 · Three art-led mockups

Made after feedback that rows 1–5 looked generic. Each uses real art and motion:

1. **Cabinet of plates** (`M1Cabinet`, `M1Plate`): John Gould's and Edward Lear's hand-coloured plates (public domain) in gilt frames and wooden drawers, with an animated ink "Documented" stamp. Inspired by Art of Fauna and Birds of the World.
2. **Living valley** (`M2Valley`, `M2Surge`): a hand-built layered illustration that changes from dawn to night, with a fact for each time of day. The Khurdopin surge is told in four chapters over the NASA ASTER images (2015, 2017), beside a schematic. Inspired by PeakVisor, Snow Fall and swisstopo.
3. **Sketchbook** (`M3Sketch`, `M3Compare`): a journal page with watercolour washes, tape and pencil notes that draw themselves, and a hand-drawn "which chough?" check. Inspired by Day One, Merlin and Collins.

The journal entry and "#24 in my field book" are sample user content.

## Row 7 · Mixed direction (chosen)

The three row-6 directions combined: the living valley is the home scene (`XHome`), species are shown as plates with pencil field marks, a "don't mix it up" scrap and the witness list (`XSpecies`), and the sketchbook is the reader's own layer ("I saw one" pins a page). Row-6 screens (surge story, journal, compare) link in unchanged.
