// Checks that the app's data is a faithful, safe rendering of the catalogue in ../data.
import { describe, expect, it } from "vitest";
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { search, dayPick } from "../src/lib/data";
import { clean, mohsRange } from "../src/lib/format";
import { parse } from "../src/lib/router";
import { placeSet } from "../src/lib/placeSets";
import type { Entry, Index, Media, Source } from "../src/lib/types";

const root = join(__dirname, "..");
const pub = (p: string) => JSON.parse(readFileSync(join(root, "public", "data", p), "utf8"));
const cat = (p: string) => JSON.parse(readFileSync(join(root, "..", "data", p), "utf8"));
const catDir = (d: string) => readdirSync(join(root, "..", "data", d)).filter((f) => f.endsWith(".json")).map((f) => `${d}/${f}`);

const index: Index = pub("index.json");
const media: Record<string, Media> = pub("media.json");
const sources: Record<string, Source> = pub("sources.json");
const entries: Entry[] = readdirSync(join(root, "public", "data", "entries")).flatMap((f) => Object.values(pub(`entries/${f}`)) as Entry[]);
const original = [...catDir("fauna"), ...catDir("flora"), ...catDir("minerals"), ...catDir("geography"), ...catDir("culture")].flatMap((f) => cat(f).entries);

describe("catalogue fidelity", () => {
  it("includes every catalogue entry exactly once", () => {
    expect(entries.length).toBe(original.length);
    expect(new Set(entries.map((e) => e.id)).size).toBe(original.length);
    expect(index.entries.length).toBe(original.length);
  });
  it("keeps evidence levels, summaries and claims unchanged", () => {
    const byId = Object.fromEntries(entries.map((e) => [e.id, e]));
    for (const o of original) {
      const e = byId[o.id];
      expect(e.level).toBe(o.evidence_level);
      if (!o.sensitive_location) expect(e.summary).toBe(o.occurrence_summary);
      expect(e.claims.map((c) => [c.id, c.level])).toEqual(o.claims.map((c: { id: string; level: number }) => [c.id, c.level]));
      if (!o.sensitive_location) expect(e.claims.map((c) => c.statement)).toEqual(o.claims.map((c: { statement: string }) => c.statement));
      expect(e.names.scientific).toBe(o.names.scientific);
      expect(e.names.wakhi).toEqual(o.names.wakhi);
    }
  });
  it("counts only levels 1-2 as confirmed", () => {
    expect(index.stats.confirmed).toBe(original.filter((o) => o.evidence_level <= 2).length);
    for (const g of Object.values(index.stats.groups)) expect(g.confirmed).toBeLessThanOrEqual(g.total);
  });
  it("lists entries strongest evidence first", () => {
    const L = index.entries.map((e) => e.L);
    expect(L).toEqual([...L].sort((a, b) => a - b));
  });
  it("resolves every source a claim cites", () => {
    const missing = entries.flatMap((e) => e.claims.flatMap((c) => c.sources.map((s) => s.source))).filter((s) => !sources[s]);
    expect(missing).toEqual([]);
  });
  it("only links pictures the app holds, never AI images", () => {
    for (const e of entries) for (const m of e.media) expect(media[m]).toBeDefined();
    const ai = catDir("media").flatMap((f) => cat(f).media).filter((m: { ai_generated: boolean }) => m.ai_generated).map((m: { id: string }) => m.id);
    for (const id of ai) expect(media[id]).toBeUndefined();
    for (const m of Object.values(media)) { expect(m.license).toBeTruthy(); expect(m.attribution).toBeTruthy(); }
  });
});

describe("protection of sensitive wildlife", () => {
  const sensitive = entries.filter((e) => e.sensitive);
  it("marks the same entries as the catalogue", () => {
    expect(sensitive.map((e) => e.id).sort()).toEqual(original.filter((o) => o.sensitive_location).map((o) => o.id).sort());
    expect(sensitive.length).toBeGreaterThan(0);
  });
  it("never ships coordinates, map references or photo locations for them", () => {
    for (const e of sensitive) {
      expect(e.attributes.coordinates).toBeUndefined();
      expect(e.attributes.geojson_ref).toBeUndefined();
      expect(e.attributes.location_description).toBeUndefined();
      for (const m of e.media) expect(media[m].taken).toBeNull();
      const text = JSON.stringify([e.summary, e.claims.map((c) => c.statement), e.attributes]);
      expect(text).not.toMatch(/\d{2}\.\d{2,}\s*(?:[-–]\s*\d{2}\.\d+\s*)?°?\s*N/);
    }
  });
  it("drops internal research notes", () => {
    for (const e of entries) {
      expect((e as unknown as Record<string, unknown>).notes).toBeUndefined();
      for (const c of e.claims) expect((c as unknown as Record<string, unknown>).notes).toBeUndefined();
    }
  });
});

describe("helpers", () => {
  it("finds entries by Wakhi, English and Latin names", () => {
    expect(search(index.entries, "qarga").map((e) => e.n)).toEqual(expect.arrayContaining(["Alpine Chough", "Red-billed Chough"]));
    expect(search(index.entries, "snow leopard")[0].id).toBe("SA-MAM-0001");
    expect(search(index.entries, "panthera uncia")[0].id).toBe("SA-MAM-0001");
    expect(search(index.entries, "khurdopin")[0].n).toMatch(/Khurdopin/);
    expect(search(index.entries, "")).toEqual([]);
  });
  it("picks the same thing all day and something else tomorrow", () => {
    const l = [1, 2, 3, 4, 5, 6, 7];
    expect(dayPick(l, 0, new Date(2026, 11, 14, 8))).toBe(dayPick(l, 0, new Date(2026, 11, 14, 22)));
    expect(dayPick(l, 0, new Date(2026, 11, 14))).not.toBe(dayPick(l, 0, new Date(2026, 11, 15)));
  });
  it("reads Mohs hardness", () => {
    expect(mohsRange("2.5-3")).toEqual([2.5, 3]);
    expect(mohsRange("6.5")).toEqual([6.5, 6.5]);
    expect(mohsRange("n/a")).toBeNull();
  });
  it("routes", () => {
    expect(parse("#/e/SA-MAM-0001")).toEqual({ name: "entry", id: "SA-MAM-0001" });
    expect(parse("#/search?q=qarga")).toEqual({ name: "search", q: "qarga" });
    expect(parse("")).toEqual({ name: "home" });
    expect(parse("#/nope")).toEqual({ name: "missing" });
  });
});

import { sentences } from "../src/screens/Entry";
describe("text into points", () => {
  it("splits sentences without losing or changing words", () => {
    const t = "Males carry large horns (c. 100 cm). Coat colour is variable. Found e.g. near Shimshal.";
    const pts = sentences(t);
    expect(pts).toEqual(["Males carry large horns (c. 100 cm).", "Coat colour is variable.", "Found e.g. near Shimshal."]);
    expect(pts.join(" ")).toBe(t);
  });
});

describe("map", () => {
  const map = JSON.parse(readFileSync(join(__dirname, "../public/data/map.json"), "utf8"));
  it("every outline names its dataset, id and licence", () => {
    expect(map.layers.features.length).toBeGreaterThan(0);
    for (const f of map.layers.features) {
      expect(f.properties.source).toBeTruthy();
      expect(f.properties.source_id).toBeTruthy();
      expect(f.properties.licence).toBeTruthy();
    }
  });
  it("no pin or outline for a protected species", () => {
    const sens = new Set(readdirSync(join(__dirname, "../public/data/entries")).flatMap((f) =>
      Object.values(JSON.parse(readFileSync(join(__dirname, "../public/data/entries", f), "utf8")) as { id: string; sensitive: boolean }[]).filter((e) => e.sensitive).map((e) => e.id)));
    expect(sens.size).toBeGreaterThan(0);
    for (const p of map.points) expect(sens.has(p.id)).toBe(false);
    for (const f of map.layers.features) expect(sens.has(f.properties.entry_id)).toBe(false);
  });
});

describe("explore shelves", () => {
  it("puts every place on exactly one of the three place shelves", () => {
    const index: Index = JSON.parse(readFileSync(join(__dirname, "../public/data/index.json"), "utf8"));
    const loose = index.entries.filter((e) => e.g === "places" && placeSet(e.c) === "places").map((e) => `${e.id} (${e.c})`);
    expect(loose).toEqual([]);
  });
});

describe("reader text without citations", () => {
  it("drops citations but keeps dates and facts", () => {
    expect(clean("'Summer Breeder' in Khan et al. 2012 Table 2 (status column after Grimmett et al. 2008)")).toBe("'Summer Breeder'");
    expect(clean("No recordings from the Shimshal query box (S-FAU-0018, checked 2026-12-14).")).toBe("No recordings from the Shimshal query box.");
    expect(clean("Riverbank and village (Z1)")).toBe("Riverbank and village");
    expect(clean("Upper pastures (Z3–Z4).")).toBe("Upper pastures.");
    expect(clean("Velocities peaked in July 1979 at >5 km/a.")).toBe("Velocities peaked in July 1979 at >5 km/a.");
    expect(clean("A surge peaked in summer 1979 (Hewitt 1998).")).toBe("A surge peaked in summer 1979.");
    expect(clean("First climbed in 1986 by a Japanese team.")).toBe("First climbed in 1986 by a Japanese team.");
    expect(clean("Recorded in May 2017 by Smith & Jones 2019.")).toBe("Recorded in May 2017.");
  });
});
