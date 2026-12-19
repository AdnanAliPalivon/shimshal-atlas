# Photo research brief (shared by all photo agents)

Goal: every catalogue entry ends up with **at least two good, high-resolution photos** (target: long side >= 1600 px
at source, sharp, well exposed, subject clearly visible and correctly identified). Entries whose current photos are
small (< 1000 px short side), blurry, maps-only, or poor looking need better ones too.

Worklists: `research/photo-candidates/worklist-<group>.json`. Each entry lists `current_media` with pixel size (w, h of
the downloaded copy, which is capped at 1280 px, so 1280 means "at least 1280"), an edge-variance sharpness score
(`sharp`, higher = crisper; < 60 is usually soft or hazy) and what the picture shows.

## Output
Write ONLY `research/photo-candidates/<group>.json` (your group), a JSON list of candidate records:
```json
{
  "subject": "SA-PEA-0003",
  "file_url": "direct URL of the LARGEST openly licensed file (original or >= 1600 px)",
  "source_url": "human page for the image (Commons File: page, Flickr photo page, iNaturalist photo page, ...)",
  "creator": "as credited at the source",
  "license": "e.g. CC BY-SA 4.0 | CC BY 2.0 | CC0 1.0 | Public domain | CC BY-NC 2.0",
  "license_url": "https://creativecommons.org/licenses/...",
  "attribution": "Creator, LICENSE, via <Site>",
  "width": 4000, "height": 3000,
  "subject_identification": "why this picture shows THIS entry (title/description/caption/geotag at the source)",
  "photographed_in_shimshal": true,
  "location_taken": "where, as stated at the source",
  "kind": "photograph",
  "quality": "1-5 your visual/technical judgement, 5 = striking hero shot",
  "replaces": ["M-geography-0012"],
  "notes": "anything a reviewer should know"
}
```
`replaces` lists current media ids that this candidate should push out because they are poor (optional).

## Hard rules
- Licence must be verified at the source page or API for that exact file: CC0, Public domain, CC BY, CC BY-SA,
  CC BY-NC, CC BY-NC-SA (any version). NEVER "all rights reserved", ND licences, "editorial use", unknown, or
  stock sites whose licence forbids redistribution in an app. Pexels/Unsplash/Pixabay licences are acceptable
  (record license as "Pexels License" / "Unsplash License" / "Pixabay Content License" with its URL).
- No AI-generated, illustrated-to-look-real, or heavily composited images. No watermarked images.
- Identification must be sound: the source's title/description/geotag/category must say what it is. Do not guess
  which peak or glacier is in a photo. If a photo shows the general valley rather than the entry, do not use it
  for that entry.
- Entries with `sensitive: true`: you may add photos, but set `location_taken` to a general region (e.g.
  "Karakoram, Pakistan") and never give coordinates.
- People: no close-up portraits of identifiable private individuals as the main subject; crowds, work, landscapes,
  buildings, crafts, food and festivals are fine. Respectful and factual.
- Do NOT edit anything under data/ or app/. Do not download image files (just record URLs and sizes); the build
  downloads them.
- Be polite to servers: sequential requests, small sleeps, a descriptive User-Agent without personal details
  ("ShimshalAtlasResearch/1.0").

## Useful keyless sources
- Wikimedia Commons API: `https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srsearch=...&format=json`
  and `prop=imageinfo&iiprop=url|size|extmetadata` for licence/creator/size. Categories: `list=categorymembers`.
  Try names, spellings (Shimshal/Shimshaal, Khunjerab/Khunjrab, Pamir/Pamir-i-Tang...), and nearby categories.
- Wikidata (P18, P373 Commons category) via `https://www.wikidata.org/w/api.php`.
- Openverse (aggregates Flickr CC and many museums): `https://api.openverse.org/v1/images/?q=...&page_size=50`
  (fields: url, foreign_landing_url, creator, license, license_version, width, height). Always confirm the licence on
  the foreign_landing_url page when the image will be used.
- Flickr photo pages (CC-licensed ones) — the original/large size URL is on the page's sizes view.
- iNaturalist / GBIF for organisms.
- Geograph-style, travel blogs, agency sites: only if a clear open licence is stated.

Aim for 2-4 strong candidates per entry, best first. Breadth matters: cover every entry you possibly can, and say
in `research/photo-candidates/<group>-gaps.md` which entries have no usable openly licensed photo anywhere you looked
(and where you looked).
