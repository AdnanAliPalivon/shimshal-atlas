# Shimshal Atlas: design critique (final polish)

Date: 2026-12-19. Build: `app/` on the dev server (Vite, port 3421). Compared against the approved design: row 10 (`P*` screens, `PDNA`) and row 11 (`R*` screens, `RMotion`) in `design/canvas`.

Method: Playwright in Chromium at 390x844 with deviceScaleFactor 2, mobile and touch on, light and dark colour schemes. 123 screenshots are in `/private/tmp/claude-501/s/848448292102/scratchpad/critique/` (contact sheets are in `../sheets/`). They cover Welcome, Home, Group (birds, mammals, places), Entry (bird, mammal, peak, mineral, glacier), Search (empty, results, no results), Learn, the stories EDU-007, EDU-033 and "gold", the Daily guess, Map, My finds (full and empty), About and the 404 page. There are also dark-mode shots of Home, an Entry and Learn, frame sequences 150 ms apart (opening an entry, stamping "met", flipping the Wakhi card, a wrong then a right quiz answer, switching tabs), a throttled-network load, a run with thumbnails blocked, a Reduce Motion run and a DOM audit of touch targets. Contrast ratios are WCAG 2.x, computed from the CSS hex values. Where text sits on photos, they come from pixel samples of the screenshots.

---

## Overall Impression

The build is well past MVP. The photo-first premium language of row 10 comes through: Fraunces display type, full-bleed heroes with grain and shade, a floating glass tab bar, gold kept for moments, and a real micro-animation layer (stamp with confetti, trust dots filling, gauges, the beacons, card flip, quiz wiggle). Entry pages are the strongest screens. The "At a glance" art cards, the story card and the folded themes follow row 11 closely.

The remaining gaps are polish, and they cluster in four places:

1. **Chrome over scrolled content.** The fixed back, save and Dark buttons float over body text with no scrim, so they collide with headings on every long page.
2. **Reduce Motion is incomplete.** The infinite hero drift, the blur-rise greeting and other movement still run with the setting on, which contradicts `RMotion` ("All motion stops…").
3. **Press and loading feedback only exists on `.tap` elements.** Primary, secondary, pill, icon and quiz-option buttons have no pressed state. Loading is a single line of serif text. Thumbnails pop in without the blur-up that heroes get.
4. **Content picked by code without curation.** Today's Home hero is a scanned 1925 album page. The Distaghil Sar hero is a labelled diagram whose letters touch the title. A catalogue QA note ("Proximity check done for this catalogue…") shows on four peak pages.

None of these is structural. All are fixable in CSS or small component changes.

---

## Usability

| Finding | Severity | Recommendation |
|---|---|---|
| The fixed top bar (back, save, Dark) floats over scrolled body text with no background. Headings and the "Undo" link sit under the glass buttons: `04-entry-bird-s1/s2`, `05-entry-mammal-s1/s2`, `06-entry-peak-s3`, `07b-entry-glacier-s1`. Source: `styles.css:70` `.topbar` with `pointer-events:none` and no scrim. Same on Group (`03-group-birds-s1`). | 🔴 | Add a scroll-aware scrim. Once `scrollY > heroHeight - 80`, add a class that gives the bar a `var(--glass)` background with blur and a hairline, or a top gradient `linear-gradient(var(--bg) 60%, transparent)` fading in over 200 ms. |
| "Undo" right after stamping "met" is 34x20 px (DOM audit, `Entry.tsx:121`). It is the only recovery from an accidental stamp. | 🔴 | Give it `minHeight: 44, padding: "0 8px"` or turn it into a small `.secondary` pill. |
| Today's Home hero is a scanned archive album page (four 1925 B/W prints with handwritten captions) behind "Good afternoon" (`02-home`, `20-dark-home`). `Home.tsx:21` accepts any landscape `inShimshal` photograph, scans included. The Places hero has the same problem (`15-places`). | 🔴 | Keep a curated `HERO_IDS` list, or filter out `taken` dates before 1950 and items whose `kind`/`attribution` marks a scan. Row 11 `RHome` calls for "photo-led hero… the owner's own picture". |
| Distaghil Sar's hero is an annotated satellite diagram (blue triangles and the labels "2", "-W", "B") that runs into the title (`06-entry-peak`). | 🟡 | In `Entry.tsx:38`, rank `kind === "photograph"` before diagrams. Where a diagram is the only image, use it in the body, not as the hero. |
| An internal QA note shows to readers on four peak pages: "Proximity check done for this catalogue (2026-12-14): distance from the summit coordinate to RGI 7.0 outlines…" (`06-entry-peak-s1`; source `data/geography/peaks.json`, 4 occurrences). | 🟡 | Move it to a non-rendered field (for example `_qa_note`) or strip it in `scripts/build-data.mjs`. |
| Pages show only "Opening the atlas…" while data loads. On a throttled 200 kbps link the entry page was still only text after 2.8 s (`40-slow-entry-a/b`). The label is the same on every route (`parts.tsx:148-150`). | 🟡 | Use route-shaped skeletons: hero block plus two text bars plus two card shapes, with a slow `--mist` shimmer, and a fade to content. At minimum, pass a route label ("Opening the snow leopard"). |
| Home's "How much time do you have?" chips (1 minute / 5 minutes / Just looking) are in both `PHome` and the approved `RHome`, but the build hard-codes `mood = "one"` (`Home.tsx:14`). The `five` and `wander` picks are built and never shown. | 🟡 | Restore the three pill chips above the pick card (`aria-pressed`, `.pill`). The data is already in `picks` (`Home.tsx:31-35`). |
| Group pages open with the hero plus the 330 px "Climb the valley" card. The first photo card starts at about 700 px, so the first screen shows no species (`03-group-birds`, `03-group-mammals`). | 🟡 | Collapse the climber to a one-line "Climb the valley ›" row that expands, or move it below the first two rows of cards. |
| The Glance "Size" card repeats itself: "55–74 cm" then "55-74 cm long." (`04-entry-bird-s1`, `Glance.tsx:63`). "Shimshal village is at 3,078 m" wraps a lone "m" (`Glance.tsx:69`). | 🟢 | Hide `sub` when it only repeats `big` plus a unit word. Shorten the sub to "Village: 3,078 m". |
| Hardness shows twice on minerals: the Glance "Hardness 6.5" card and the full "How hard is it?" card directly below (`07-entry-mineral-s1`, `Glance.tsx:48` + `Entry.tsx:146`). | 🟢 | Drop the Glance hardness card when `MohsCard` renders, or the reverse. |
| On the glacier, "Drag to compare 20 Aug 2015 with 21 May 2017." sits below the trust row and the met button, far from the slider hero it explains (`07b-entry-glacier`, `Entry.tsx:130`). | 🟢 | Put the hint inside the hero as a glass caption near the knob, or directly under the hero. |
| Places rows lead with flat teal placeholder tiles (Peaks: Ghim Ghim, Putput; Pastures: Ganj-i-dur; Lakes: Boesam Pass lake) because these entries have no photo and no coordinates (`15-places-s1`). The page footnote says places without a photo "show their view from space". | 🟢 | Sort each row so entries with a photo or satellite view come first (`Places.tsx`, where `rows` is built). |
| Search with an empty query is a mostly blank page: four chips and one label (`08-search-empty`). Results have no thumbnails in a photo-first app (`Search.tsx:41-52`). This matches `PSearch`, so it is an enhancement. | 🟢 | Add "Recently opened" (from `p.days` and visits) or "Popular" rows with 40 px round thumbnails. Add a 44 px thumbnail to result rows. |
| Quiz: after a correct pick, the three options are replaced by the answer panel, so the right answer is never shown as the highlighted option. The burst fires mid-photo (`35-quiz-right-f0`). Feedback otherwise fits on one screen, as row 11 asked. | 🟢 | Before the panel swaps in, tint the correct pill juniper with a check for about 400 ms. Optionally call `navigator.vibrate?.(10)`, as the map already does (`SatMap.tsx:199`). |
| No buffering state between tapping "Hear its song" and audio starting (`Hear.tsx:17`). Online first play can take a second with no feedback. | 🟢 | Set `loading` until `play()` resolves and spin the gold ring (`.hear-ring` dash animation). |

---

## Visual Hierarchy

- **Home (`02-home`).** The greeting is the first focal point: Fraunces at about 50 px, words rising under the sun arc. The search pill and Daily guess card follow, then the Explore grid. Order and scale are right. Two things weaken it. Today's archival collage behind the greeting adds four competing focal points (prints, handwriting, numbers), which breaks the "one quiet photo" idea of `RHome`. And the Daily-guess arrow pulses forever (`Home.tsx:68`), so it keeps pulling the eye after the first glance. The grid's ninth tile ("People & ways of life") is left alone in a two-column grid, leaving a hole at the bottom right (`02-home-bottom`).
- **Entry (`04`–`07`).** Hero, name, scientific italic, trust row, names, Hear, "I've met one", plain-language lede, At a glance, themes, local-knowledge story, folds, Neighbours, Sources. The reading flow is clear and the dark "From the valley" card is a strong anchor. The full-width black "I've met one" button (56 px, sheen and pulse) sits above the lede, so the call to action outranks the first paragraph of content. That was approved in `PSpecies`, but with the infinite pulse it reads as nagging. The trust explainer "What does this mean?" is 11 px soft text, the weakest element in the row.
- **Group (`03`).** The headline "You've met 1 of 110" with the italic number is a lovely moment. The hero kicker ("BIRDS · 52 CONFIRMED") is in the group colour over a mid-grey photo region at about 3:1, so it nearly disappears (see Accessibility).
- **Learn (`09`).** Strong title, then the week strip, short-story carousel, Wakhi card, quiz card and story list. The week strip and "A little each day." work well. The 51-item story list uses one satellite thumbnail for four or more ice stories and one horse-rider poster for several others (`09-learn-s2`), so scanning by image fails and every row looks alike.
- **My finds (`13`).** The 3-up stats, then stamps with conic gold rings. The stamps are the hero of the page and look premium. The "Your data" card is long and utility-heavy (backup, offline pictures, offline sounds, appearance, clear), which buries "Coming later" and the About link at the bottom.
- **Quiz (`11`).** Photo takes most of the screen; the question and three 50 px pills sit in the bottom 290 px. Excellent focus. The 3 px progress bar is nearly invisible on light photos.

---

## Consistency

| Element | Issue | Recommendation |
|---|---|---|
| Spacing | Horizontal padding mixes 16 (`.pad`), 20 (Learn and Finds headers set inline), 24 (`.pad24`, Entry body) and 22 (Home greeting). Section gaps are 12, 14, 18, 22, 26, 28 and 30 (Home "Explore" `marginTop:30`, Finds 26/28, Entry Neighbours 26, Evidence 28). | Define `--gutter: 20px` and a section rhythm (`--s-section: 24px`, `--s-card: 12px`). Replace the inline 22/26/28/30. |
| Radii | Cards 24 (`.card`), group cards 22, place tiles 22, neighbours 20, quiet card 18, glass search 28, Wakhi card 28, Learn quiz card 26, map card 28, thumbs 14/16/18, mist box 18. That is eight different large radii. | Use three tokens: `--r-lg: 24px` (cards, tiles, carousels), `--r-xl: 28px` (full-width hero cards, map), `--r-sm: 16px` (thumbs, inner boxes). |
| Type scale | Display sizes 54, 50, 46, 44, 42, 40, 38, 36, 34, 32, 30, 28, 26, 24, 22, 21, 20, 19, 18, 17. UI text 16, 15, 14, 13.5, 13, 12.5, 12, 11.5, 11, 10, 9, 8, 7 (Glance month letters are 7 px, `Glance.tsx:151`; place-tile tags 9 px, `styles.css:205`). | Choose a scale such as display 54/40/30/24/20 and text 17/15/13/11 with no text under 11 px. Make 10 px uppercase `.lab` the floor, at weight 600 or more. |
| Colours | The quiz, story card and Welcome use hard-coded dark tokens (`#0C100F`, `#10171A`, `#EEF0EC`, `#C9D0CC`, `#E3B98C`, `#E2AE70`, `#8CC8B0`, `#8E9894`) inline (`Quiz.tsx:52-141`, `Entry.tsx:163-169`). The Home tile Ring uses fixed white. | Add `--night-*` tokens (an always-dark surface set) in `styles.css` and reference them, so later tuning happens in one place. |
| Button styles | `.primary` is 56 px (52 in the quiz), `.secondary` 48 (44 in Learn), `.placecard-go` 38, `.layersbtn` 42, `.pill` 40 by default but overridden to 34 or 36 almost everywhere (`Search.tsx:31`, `Learn.tsx:113`, `Group.tsx:91`, `Finds.tsx:106`, `Places.tsx:71`). Wakhi prev and next use the text glyphs "‹ ›" (`Learn.tsx:92,94`) where every other control uses `Icon`. The Entry "Dark" toggle is a text pill while its neighbours are round icon buttons. | Make three sizes canonical: 56 primary, 44 secondary, 40 pill (min-height 44 hit area through padding or `::after`). Replace the glyphs with `<Icon name="back"/>` and `<Icon name="next"/>`. |
| Press feedback | Only `.tap` (`styles.css:61-62`) and `.layerrow` have `:active`. `.primary`, `.secondary`, `.pill`, `.iconbtn`, tab-bar links, quiz options (`Quiz.tsx:114`), Fold rows and the Evidence toggle give no pressed feedback, and `-webkit-tap-highlight-color: transparent` removes the system one too (`styles.css:27`). | Add `.primary:active, .secondary:active, .pill:active, .iconbtn:active, .tabbar a:active, .foldrow:active { transform: scale(.96); transition-duration:.1s }`, plus an opacity version in the reduce block. |
| Animation timing | Most motion uses `--e` (`cubic-bezier(.2,.8,.2,1)`), which is good. Outliers: `.screen` fade is `ease-out` (`styles.css:39`), the Mohs marker and Fold use `ease`, Fold chevrons are `.3s` with the default curve (`Entry.tsx:242,424`), `.pill` uses `transition: all .4s` (`styles.css:77`), and the stamp has its own overshoot curve. Entrances run .35, .4, .45, .5, .6, .7, .8, .9, 1, 1.1 and 1.4 s. | Tokenise `--t-fast: .18s` (press), `--t-ui: .35s` (toggles, chevrons), `--t-enter: .8s` (rise-ins), `--t-show: 1.4s` (gauges). Make every easing `var(--e)`, except a named `--e-spring` for stamp and pop. |
| Image loading | `Photo` does blur-up with a .6 s fade (`parts.tsx:120-130`). `Thumb` (Home tiles, Group cards, Neighbours, Wakhi back face, Learn list) and Finds stamps (`Finds.tsx:56`, no lazy loading) simply pop in. With thumbs blocked, Group and Home show flat grey gradient tiles with no shimmer (`41-group-images-pending`, `41-home-images-pending`). | Give `Thumb` the same `loaded` state with an `opacity .4s` fade over a `--mist` background, plus a slow sheen while it is pending. Add `loading="lazy"` to the stamps. |
| Expand and collapse | `Fold` (`Entry.tsx:244`), Evidence (`:426`), `Points` "n more" (`:335`), `CardGroup` "Show all" (`Cards.tsx:45`) and the trust explainer (`:93`) animate in with `up`, then collapse instantly and jump the layout. | Use `grid-template-rows: 0fr → 1fr` with a `.35s var(--e)` transition on a wrapper, so both directions animate. |
| Screen transitions | Every route change is the same .35 s opacity fade (`App.tsx:89`, `styles.css:39`). The tab slide only happens on swipe, not on tap (`App.tsx:58`). Opening an entry and going back look identical. | Wrap the `hashchange` render in `document.startViewTransition` (Safari 18 and Chrome support it), with `view-transition-name` on the tapped card image and the entry hero, so the hero grows out of the card. Fall back to the current fade. Set the slide direction on tab taps by comparing tab indices. |
| Counting and gauges | `RMotion` says "Counts and gauges fill from zero when they come into view". `CountUp` (`parts.tsx:173`), `.grow`, `.dash`, `.needle` and `.growup` all start on mount, so At a glance (about 700 px down) has finished animating before anyone sees it. | Add an `IntersectionObserver` hook (`useInView`) and only add the animation classes, or start `CountUp`, once the card is 30% visible. |
| Attention loops | `RMotion`: the met button's "gold ring pulses twice on arrival". The build pulses forever (`styles.css:210`, `.primary.invite … infinite`), as do the Home arrow (`Home.tsx:68`), sheen (`styles.css:131`), climber dot `breathe` (`Group.tsx:79`) and Shine icon (`Glance.tsx:167`). | `animation: pulse 2.6s ease-out 1.2s 2` for the invite and the arrow. Let the sheen run three times, then stop. |

---

## Accessibility

**Colour contrast (WCAG AA needs 4.5:1 for body text, 3:1 for large text and UI glyphs).**

| Pair | Where | Ratio | Result |
|---|---|---|---|
| `--soft` #5B6260 on `--bg` #F4F1EA | secondary text | 5.54 | pass |
| `--soft` on `--card` #FFF | card meta | 6.25 | pass |
| `.ref` (`--soft` at `opacity:.8`) on `--bg` | citations, "4 records · 7 sources", altitude notes (`styles.css:137`) | **3.63** | fail at 11.5 px |
| `.ref` on `--card` | | **3.94** | fail |
| `--goldText` #8C5A23 on card / bg | kickers | 5.83 / 5.17 | pass |
| `--juniper` #1F4A3D on bg | links | 8.84 | pass |
| `--birds` #2B6488 on bg | (best case) | 5.67 | pass |
| Group hero kicker (`--birds`, `--mammals`) over the photo/gradient | `03-group-birds`, `03-group-mammals` (pixel sample) | **≈2.9–3.2** | fail at 11 px |
| White Ring number on snowy tiles (Peaks, Pastures) | `02-home-bottom` (pixel sample) | **≈1.2–2.4** | fail |
| White entry kicker over a light part of the hero | `04-entry-bird` (bright-quartile sample) | **≈2.1** | fail in places |
| Dark mode: white play glyph on `--juniper` #8CC8B0 | `.hear-btn` (`styles.css:282`), `21-dark-entry` | **1.91** | fail (UI 3:1) |
| Dark `--soft` #A3ACA8 on #0C100F / card | | 8.23 / 7.50 | pass |
| Dark `.ref` | | 5.61 | pass |
| Quiz wrong option (`rgba(238,240,236,.4)`) | disabled state | 3.48 | acceptable (disabled), but it is also struck through |
| Inactive tab label `--soft` on glass over a dark photo | tab bar over the Home hero or tiles | ≈3.0 | borderline at 11 px |
| White on `--gold` #B9864F | `.placetile-met` check | 3.19 | passes for the glyph only |
| Gold #B9864F trust dots and stamp ring on bg | non-text | 2.83 | below 3:1 for meaningful graphics. The word next to the dots carries the meaning, so this is acceptable. |

Fixes:
- In `.ref`, drop `opacity:.8` and use `color: var(--soft)`. That gives 5.5:1 and still reads quieter through its 11.5 px size.
- Put the Group and Places hero kicker in white at `opacity:.9` with a small dot in the group colour (as Entry does), or add `text-shadow: 0 1px 8px rgba(0,0,0,.4)`.
- Give the Ring an inner fill of `rgba(8,12,12,.35)` (`parts.tsx:55`) instead of `rgba(255,255,255,.18)`, so the white digit always has a dark backing.
- In dark mode, set `.hear-btn { color: #0C100F }` or `color: var(--bg)`, which gives 10:1.

**Touch targets (DOM audit, CSS px).** Below 44 px: "Undo" 34x20 (`Entry.tsx:121`); Places "All 16 ›" 55x22 (`Places.tsx:78`); "Clear my finds" 92x21 (`Finds.tsx:109`); "About the atlas…" 234x24 (`Finds.tsx:117`); map info "i" 28x28 (`styles.css:275`); Search, Learn and Group filter chips 34–36 px high (`Search.tsx:31`, `Learn.tsx:113`, `Group.tsx:91`, `Places.tsx:71`, `Finds.tsx:106`); map segment buttons 34 px (`styles.css:153`); the trust toggle 222x40 (`Entry.tsx:89`); quiz "Give me a hint" 91x40. Everything else (iconbtn 44, primary 56, tab bar 64, cards) passes. Chips can keep their visual height if a transparent `::after { inset: -4px 0 }` extends the hit area.

**Text readability.**
- Body copy is 16–18 px at line-height 1.5–1.6 (`.prose`, lede), which is good.
- Glance month initials are 7 px (`Glance.tsx:151`) and place-tile tags are 9 px uppercase (`styles.css:205`), both too small.
- The Fraunces display type at `letter-spacing:-0.025em` gets tight at 18 px and below (Search result names, Saved rows). Use `-0.01em` under 22 px.
- Long scientific mineral names ("Pyrite (detrital, auriferous)") break awkwardly in the 40 px hero.
- The formula shows as "FeS2" without a subscript (`Glance.tsx:49`, gold page). Render digits as `<sub>` or Unicode subscripts (FeS₂).

**Reduce Motion (verified with `reducedMotion: "reduce"`).** The reduce block (`styles.css:314-326`) redefines only up, pop, stamp, burst, bob, ping, pindrop, dotfill and sheen. Still running with the setting on:
- The Home hero `drift` (18 s, infinite scale and translate). Its transform changed between samples 3 s apart.
- `rise`, with its 6 px blur and translate.
- `sunarc`, `settle`, `slideL`/`slideR`, `breathe`, `wiggle`, `nudge`.
- All Learn art loops (`a-fly`, `a-wave`, `a-walk`, and the rest) and the beacon `flicker`.
- The Welcome 6 s scale (an inline transition, `Welcome.tsx:26`) and the quiz photo zoom (`Quiz.tsx:89`).

This contradicts `RMotion` ("All motion stops for people who turn on Reduce motion") and the recent commit message. Add `drift, settle, rise, sunarc, slideL, slideR, breathe, wiggle, nudge, flicker, growup, grow, needle, dash` overrides (fades or `none`) and `.art * { animation: none !important }`. Gate the inline transforms in `Welcome.tsx:26` and `Quiz.tsx:89` on `matchMedia`.

**Semantics (minor).**
- Learn's story shelves use `role="tab"` without a `tabpanel` (`Learn.tsx:112-113`). `aria-pressed` pills would be more honest.
- The Wakhi card is a `<button>` that contains block layout. It works, but VoiceOver reads the whole back face.

---

## What Works Well

- **Entry structure** follows row 11: plain lede, At a glance art cards (size bar, log weight gauge, altitude silhouette, family tree), two open themes and the rest folded with previews, the dark local-knowledge card with its "not independently checked" note, and Neighbours as tall photo cards. The Khurdopin wipe hero, surge timeline and beacons, all restored per row 11, are good moments.
- **Stamp interaction** (`31-stamp-met`). The stamp lands large and rotated at about 0 ms, settles with overshoot, gold confetti bursts, and the "Added to your finds." line rises 300 ms later. Confetti only fires right after the tap (`justMet`), not on revisits. That is careful.
- **The quiz fits on one screen** (`11-quiz`, `35-quiz-*`), as row 11 required. The wrong pick wiggles, is struck through and dashed, and a helpful "That would be the alpine chough: …" line explains why. The right pick zooms the photo slightly, bursts and advances the progress bar.
- **The Wakhi card flip** (`32-flip`) is a smooth .9 s 3D rotate with correct backface hiding, in both themes.
- **Photo loading on heroes.** The blurred thumbnail sits under the full image with a .6 s fade (`30-open-entry-f0` shows the blur-up working), plus `settle` on entry heroes.
- **Trust language.** Five dots plus a plain word, the dots filling one by one, "We leave gaps empty rather than guess", and the dashed "Not yet recorded" box. All of it is honest and calm.
- **Dark mode is genuinely designed, not inverted.** It has separate group colours and a gold sheen that switches to multiply. The light/dark entry toggle swaps cleanly (`21-dark-entry`, `22-dark-learn`).
- **Empty states have a voice.** "Your valley starts here." with real instructions (`13-finds-empty`), "Nothing yet for 'zzqx'." (`08-search-none`), and "Every guess teaches something."
- **The floating glass tab bar** with the icon bob on the current tab, and swipe between tabs with a directional slide.
- **The Climb-the-valley slider** dims and greys the out-of-range cards with a .6 s eased transition. A memorable, on-theme interaction.

---

## Priority Recommendations

1. **Scroll-aware top bar so the controls stop colliding with content.**
   Add to `app/src/styles.css` after line 72:
   `.topbar::before{content:"";position:fixed;left:0;right:0;top:0;height:calc(76px + var(--safe-top));background:linear-gradient(var(--bg) 55%,transparent);opacity:0;transition:opacity .25s var(--e);pointer-events:none;z-index:-1} .scrolled .topbar::before{opacity:1}`.
   In `app/src/App.tsx` (near line 63), add a passive scroll listener that toggles `document.documentElement.classList.toggle("scrolled", scrollY > 240)`. When scrolled, switch the glass buttons to `.solid`, or rely on the scrim. This fixes `04-entry-*-s1/s2`, `05-entry-mammal-s*` and `03-group-birds-s1`.

2. **Finish Reduce Motion.**
   In `app/src/styles.css:314-326`, add:
   `@keyframes drift{from,to{transform:none}} @keyframes rise{from{opacity:0}to{opacity:1}} @keyframes settle{from,to{transform:none}} @keyframes slideL{from{opacity:0}to{opacity:1}} @keyframes slideR{from{opacity:0}to{opacity:1}} .sunarc,.breathe,.wipe-knob,.art *,g.lit .bc{animation:none!important} .greetline{animation:fade .6s both}`.
   In `Welcome.tsx:26` and `Quiz.tsx:89`, drop the `transform` transition when `matchMedia("(prefers-reduced-motion: reduce)").matches`.

3. **Press feedback and image fade-in everywhere, not just on `.tap`.**
   In `app/src/styles.css`, after line 80, add `.primary,.secondary,.pill,.iconbtn,.tabbar a,.foldrow,.layersbtn,.placecard-go{transition:transform .18s var(--e),background .3s,color .3s}` and `.primary:active,.secondary:active,.pill:active,.iconbtn:active,.tabbar a:active,.foldrow:active,.layersbtn:active,.placecard-go:active{transform:scale(.96)}`, plus `opacity:.75` versions in the reduce block. Also change `.pill`'s `transition: all .4s` (line 77) to the list above.
   In `app/src/ui/parts.tsx:131-133`, give `Thumb` a `loaded` state: `style={{opacity: loaded?1:0, transition:"opacity .45s ease", ...style}} onLoad={()=>setLoaded(true)}`, with the parent background `var(--mist)`.
   Quiz options (`Quiz.tsx:114`) also need `:active` (add `className="pill"`-like press styling).

4. **Curate the heroes and strip the leaked QA note.**
   In `app/src/screens/Home.tsx:21`, exclude archival scans: `&& !/\b(18\d\d|19[0-4]\d)\b/.test(m.taken||"")`. Better, keep a hand-picked `HERO_IDS` list until the owner's own photo arrives, as `RHome` intends.
   In `app/src/screens/Entry.tsx:38`, prefer `m.kind === "photograph"` for `hero` before any other kind.
   Show the photographer credit on heroes with the existing unused `.hero .credit` class (`styles.css:68`): `<span className="credit">{credit(hero)}</span>`, as in `PHome` and `PSpecies`.
   In `data/geography/peaks.json` (4 occurrences), move "Proximity check done for this catalogue…" out of user-facing `location_description`.

5. **Contrast and target-size fixes.**
   - `styles.css:137`: in `.ref`, remove `opacity: .8`, which takes it from 3.63 to 5.54.
   - `styles.css:282`: add `:root.dark .hear-btn{color:#0C100F}`, which takes the dark-mode play glyph from 1.91 to about 10.
   - `parts.tsx:55`: set the Ring's inner circle fill to `rgba(8,12,12,.35)`, so the white digits on snowy tiles go from about 1.2–2.4 to above 4.5.
   - `Group.tsx:56` and `Places.tsx:65`: set the hero kicker to white at `.9` with a group-colour dot, which goes from about 3 to above 7.
   - `Entry.tsx:121`: give "Undo" `minHeight: 44, padding: "0 10px", marginLeft: -10`.
   - `Places.tsx:78`, `Finds.tsx:109,117`: `minHeight: 44` and `display: inline-flex; align-items: center`.
   - `.pill`: keep the visual 34–36 px but add `position:relative` and `.pill::after{content:"";position:absolute;inset:-5px 0}`.

**Next after the top 5:**
- Animate count-ups and gauges when they come into view (`IntersectionObserver` in `Glance.tsx` and `parts.tsx:173`), as `RMotion` specifies.
- Make the invite and arrow pulse run twice, not forever (`styles.css:210`, `Home.tsx:68`).
- Make expand and collapse two-way (`Entry.tsx:244`, `Cards.tsx:45`) with a `grid-template-rows` transition.
- Use route-shaped loading skeletons instead of "Opening the atlas…" (`parts.tsx:148`).
- Restore the `RHome` mood chips (`Home.tsx:14`).
- Add View Transitions for card → entry hero.
- Remove the duplicate Glance hardness card and the repeated size line.
- Subscript chemical formulas.
- Use Icon chevrons for Wakhi prev and next (`Learn.tsx:92,94`).
- Give the Learn story list varied thumbnails.
