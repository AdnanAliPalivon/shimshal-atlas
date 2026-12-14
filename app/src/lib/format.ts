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
