// Interface text. Kept in one place so other languages (Urdu, Wakhi) can be added later
// by providing another file with the same keys.
export const en = {
  appName: "Shimshal Atlas",
  tabs: { explore: "Explore", map: "Map", learn: "Learn", finds: "My finds" },
  back: "Back",
  level: {
    1: "Confirmed", 2: "Confirmed", 3: "Local knowledge", 4: "Likely nearby", 5: "Unconfirmed",
  } as Record<number, string>,
  levelLong: {
    1: "Documented in scientific literature, an authoritative survey or reliable records from Shimshal.",
    2: "Seen in Shimshal and backed by a photo, specimen or observation with reliable identification.",
    3: "Known from the community's knowledge or testimony, but not independently checked.",
    4: "Recorded in neighbouring areas and likely here, but not yet confirmed in Shimshal.",
    5: "Not enough evidence yet: the identification or the place is uncertain.",
  } as Record<number, string>,
  levelQuestion: {
    1: "How sure are we? Very.", 2: "How sure are we? Very.", 3: "How sure are we? People here know it.",
    4: "How sure are we? Not yet.", 5: "How sure are we? We don't know yet.",
  } as Record<number, string>,
  greeting: (h: number) => (h < 5 ? "Good night" : h < 12 ? "Good morning" : h < 17 ? "Good afternoon" : "Good evening"),
  season: (m: number) => (m <= 1 || m === 11 ? "Winter" : m <= 4 ? "Spring" : m <= 7 ? "Summer" : "Autumn"),
  searchPlaceholder: "Try ‘qarga’, ‘glacier’ or ‘eagle’",
  notRecorded: "Not yet recorded",
  wakhiPending: "Wakhi name to be confirmed by Wakhi speakers",
  privacyTitle: "Why we don't show where",
  privacyText: "Exact places for this animal are never shown, to keep it safe. Everything else, we share.",
  photoNotHere: "Photo not taken in Shimshal",
  photoHere: "Photographed in Shimshal",
  traditional: "Traditional knowledge, recorded as told. It is not medical advice.",
  offlineReady: "Saved for offline use",
};
export const t = en;
