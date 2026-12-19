# Lesson video contract (all producers follow this)

Every Learn story (51, ids EDU-001..EDU-051) gets one seamless looping video shown at the top of its story page in a
16:10 rounded card (phone width ~360-430 pt, desktop up to ~720 px wide).

## Files
- Video: `app/public/video/<EDU-ID>.mp4`: H.264 High profile, yuv420p, **1600x1000**, 30 fps, no audio track,
  `-movflags +faststart`, CRF ~20-23, **12-16 s**, **seamless loop** (last frame flows into the first: use a
  cyclic camera path / cyclic animation, or a crossfade of the tail into the head). Target size <= 4 MB (hard cap 6 MB).
- Poster: `app/public/video/<EDU-ID>.webp`: a representative frame, 1600x1000, WebP quality 80.
- Timing + credits: `research/lesson-video/meta/<EDU-ID>.json`:
```json
{"id":"EDU-007","seconds":14.0,
 "steps":[{"t":0.0,"text":"For years, the glacier creeps slowly."},{"t":4.0,"text":"..."}],
 "credits":[{"what":"Footage of ...","creator":"...","license":"...","license_url":"...","source_url":"...","attribution":"..."}],
 "made_with":"Blender render of real Shimshal terrain (SRTM elevation, Sentinel-2 cloudless 2016 imagery) | footage | photo motion",
 "notes":"facts checked against topics.json key_facts"}
```
  `steps` are 3-4 short captions (one sentence each, child reading level, plain English, no jargon without a gloss)
  shown under the video in sync with `t` (seconds into the loop). They must be true to the story text and its
  key_facts in research/lesson-video/lessons.json (and app/public/data/topics.json). The app shows them as text, so do
  NOT burn captions into the video. Small, tasteful in-video labels (e.g. "INDIA", "ASIA", "KHURDOPIN GLACIER") are fine.
- Every outside asset (footage, photos, imagery, elevation) is credited in `credits` with its licence.

## Look
Premium, calm, cinematic: slow confident camera moves, soft natural light, filmic grade, no cheesy transitions, no
text slabs, no stock-music-video energy. Colour should sit with the app's palette (warm paper #F4F1EA, ink #131819,
gold #C9A15B, glacier blues, warm earth browns). Accuracy beats drama: never show something the story says is false
(e.g. the Karakoram Fault is right-lateral; India moves north into Asia; Khurdopin surged 1979, 1999, 2017).
