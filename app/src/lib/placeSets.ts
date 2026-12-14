/** Places & ice, split into three shelves on Explore. Every place kind belongs to exactly one. */
export const PLACE_SETS = [
  { key: "ice", label: "Glaciers & water", cats: ["glacier", "lake", "river", "spring"], cover: "SA-LAK-0001" },
  { key: "land", label: "Pastures & settlements", cats: ["pasture", "settlement", "route", "valley", "ecozone"], cover: "SA-SET" },
  { key: "peaks", label: "Peaks & passes", cats: ["peak", "pass"], cover: "SA-PEA" },
] as const;
export const placeSet = (cat: string) => PLACE_SETS.find((s) => (s.cats as readonly string[]).includes(cat))?.key || "places";
