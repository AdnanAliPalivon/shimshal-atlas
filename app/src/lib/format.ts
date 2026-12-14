const KIND: Record<string, string> = {
  bird: "Bird", mammal: "Mammal", reptile: "Reptile", amphibian: "Frog or toad", butterfly: "Butterfly", invertebrate: "Snail or insect",
  forb: "Wildflower", grass: "Grass", sedge: "Sedge", shrub: "Shrub", tree: "Tree", moss: "Moss", crop: "Crop",
  mineral: "Mineral", rock: "Rock", ore: "Ore",
  glacier: "Glacier", peak: "Peak", pass: "Pass", pasture: "Pasture", lake: "Lake", river: "River", route: "Route", settlement: "Settlement",
  valley: "Valley", ecozone: "Landscape", batholith: "Geology", fault: "Fault", formation: "Rock formation", structure: "Geology", terrane: "Geology",
};
export const kindLabel = (c: string) => KIND[c] || c.charAt(0).toUpperCase() + c.slice(1);

export const num = (n: number) => n.toLocaleString("en");

/** "6-6.5" / "2.5-3" / "6.5" -> [low, high] on the Mohs scale, or null. */
export function mohsRange(v: unknown): [number, number] | null {
  if (typeof v === "number") return [v, v];
  if (typeof v !== "string") return null;
  const m = v.match(/(\d+(?:\.\d+)?)(?:\s*[-–]\s*(\d+(?:\.\d+)?))?/);
  if (!m) return null;
  const a = +m[1], b = m[2] ? +m[2] : a;
  return a >= 1 && b <= 10 ? [a, b] : null;
}

export const firstSentence = (s: string) => {
  const m = s.match(/^(.+?[.!?])(\s|$)/);
  return m ? m[1] : s;
};

export const IUCN: Record<string, string> = {
  LC: "Least Concern", NT: "Near Threatened", VU: "Vulnerable", EN: "Endangered", CR: "Critically Endangered", DD: "Data Deficient", NE: "Not Evaluated", EX: "Extinct", EW: "Extinct in the Wild",
};

/** Turns attribute keys into readable labels. */
export const LABEL: Record<string, string> = {
  when: "When", where: "Where", how: "How", meaning: "What it means", change: "How it has changed", related_entries: "Linked pages", wakhi_terms: "Wakhi words",
  description: "What it is", identification: "How to recognise it", habitat: "Where it lives", distribution_shimshal: "Where in Shimshal",
  elevation_m: "Height range", size: "Size", weight: "Weight", sex_differences: "Male and female", diet: "What it eats", behaviour: "Behaviour",
  seasonality: "When it is here", migration: "Migration", breeding: "Breeding", calls: "Listen for", tracks: "Tracks and signs",
  seasonal_plumage: "Seasonal plumage", ecological_importance: "Why it matters", ecological_significance: "Why it matters", global_range: "Worldwide range",
  life_form: "Life form", flowering: "Flowering", traditional_uses: "Traditional uses", toxicity_safety: "Safety",
  formula: "Chemical formula", crystal_system: "Crystal system", mohs: "Hardness (Mohs)", colour: "Colour", lustre: "Lustre", physical: "Physical character",
  formation_process: "How it formed", associated_rocks: "Found with", regional_distribution: "Elsewhere in the region", type: "Type", age: "Age",
  feature_type: "Kind of place", location_description: "Where it is", measurements: "Measurements", history: "History", cultural_significance: "Meaning for Shimshal",
  drainage: "Where the water goes", seasonal_use: "How it is used through the year", prominence_m: "Prominence", range: "Mountain range",
  flow_direction: "Flows", glacier_type: "Glacier type", associated_peaks: "Peaks above it", parent_features: "Part of", adjacent_features: "Next to",
};

/** Reader text without citations: drops "(Khan et al. 2012, Table 2)", "in Khan et al. 2012 Table 2",
 *  source ids and notes like "(abstract seen)". The full wording stays in Sources & credits. */
const CIT_PAREN = /\s*[([][^()[\]]*?(?:et al\.|\bTable\b|\bFig\.|\bfig\.|\bpp?\.\s?\d|S-[A-Z]{3}-\d{4}|\b(?!(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept?|Oct|Nov|Dec|Spring|Summer|Autumn|Winter|Early|Late|Mid|Since|Until|By|In)\b)[A-Z][A-Za-z'-]+,? (?:1[6-9]|20)\d{2}[a-z]?\b|\bchecked\b|\baccessed\b|\babstract\b|\bas cited\b|\bcited from\b|\bper\b|webmineral|mindat|IOC|GBIF|iNat|eBird|record \d)[^()[\]]*[)\]]/g;
const CIT_PHRASE = /,?\s*(?:\b(?:in|per|after|from|according to|see|cf\.)\s+)?(?:(?!(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept?|Oct|Nov|Dec|Spring|Summer|Autumn|Winter|Early|Late|Mid|Since|Until|By|In)\b)[A-Z][A-Za-z'-]+(?:\s(?:&|and)\s[A-Z][A-Za-z'-]+)?(?:\set al\.)?),?\s(?:1[6-9]|20)\d{2}[a-z]?(?:,?\s(?:Table|Fig\.?|p\.|pp\.)\s?[\w.–-]+)*/g;
const SRC_ID = /\s*\(?\b(?:per\s)?S-[A-Z]{3}-\d{4}(?:[,;]\s?S-[A-Z]{3}-\d{4})*\)?/g;
export function clean(text: string): string {
  let t = text;
  for (let i = 0; i < 2; i++) t = t.replace(CIT_PAREN, "");
  t = t.replace(CIT_PHRASE, "").replace(SRC_ID, "").replace(/\s*\(\s*(?:zones?\s*)?Z\d(?:\s*[-–,/]\s*Z?\d)*\s*\)/gi, "");
  return t.replace(/\(\s*\)/g, "").replace(/\s+([.,;:])/g, "$1").replace(/([.,;:])\1+/g, "$1").replace(/\s{2,}/g, " ").replace(/^[\s,;:]+/, "").replace(/\s(?:by|in|from|after|per|see|of)([.;])/g, "$1").trim();
}
