// Builds the app's data from the verified catalogue in ../data (the single source of truth).
// Output goes to public/data and is regenerated on every dev, test and build run.
//
// Rules applied here, and checked again in tests/data.test.ts:
// - Nothing is invented: every field shown in the app comes from ../data.
// - Evidence levels, claims and sources are carried through unchanged.
// - Confirmed totals count Level 1-2 only.
// - Sensitive entries (threatened wildlife) lose coordinates, map references and photo locations.
// - Internal research notes are dropped.
import { readFileSync, writeFileSync, mkdirSync, readdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const DATA = join(here, "..", "..", "data");
const OUT = join(here, "..", "public", "data");
const MEDIA_DIR = join(here, "..", "public", "media");
mkdirSync(OUT, { recursive: true });

const read = (p) => JSON.parse(readFileSync(join(DATA, p), "utf8"));
const list = (dir) => readdirSync(join(DATA, dir)).filter((f) => f.endsWith(".json")).map((f) => `${dir}/${f}`);

// ---------- groups shown in the app ----------
export const GROUPS = [
  { key: "birds", label: "Birds" },
  { key: "mammals", label: "Mammals" },
  { key: "plants", label: "Plants" },
  { key: "rocks", label: "Rocks & minerals" },
  { key: "places", label: "Places & ice" },
  { key: "small", label: "Small creatures" },
  { key: "people", label: "People & ways of life" },
];
function groupOf(e) {
  if (e.domain === "culture") return "people";
  if (e.domain === "flora") return "plants";
  if (e.domain === "mineral") return "rocks";
  if (e.domain === "fauna") return e.category === "bird" ? "birds" : e.category === "mammal" ? "mammals" : "small";
  if (e.domain === "geography") {
    return ["batholith", "fault", "formation", "structure", "terrane"].includes(e.category) ? "rocks" : "places";
  }
  throw new Error(`No group for ${e.id} (${e.domain}/${e.category})`);
}

// ---------- zones ----------
function zonesOf(e) {
  const z = new Set();
  const add = (s) => {
    if (!s) return;
    for (const m of String(s).matchAll(/Z([1-7])\s*[-–]\s*Z?([1-7])/g)) for (let i = +m[1]; i <= +m[2]; i++) z.add(`Z${i}`);
    for (const m of String(s).matchAll(/Z([1-7])/g)) z.add(`Z${m[1]}`);
  };
  add(e.attributes?.scope_zone);
  add(e.attributes?.scope_zones_spanned && JSON.stringify(e.attributes.scope_zones_spanned));
  for (const c of e.claims || []) if (c.level <= 3) add(c.notes);
  add(e.attributes?.distribution_shimshal);
  return [...z].sort();
}

// ---------- load ----------
const entryFiles = [...list("fauna"), ...list("flora"), ...list("minerals"), ...list("geography"), ...(existsSync(join(DATA, "culture")) ? list("culture") : [])];
const entries = entryFiles.flatMap((f) => read(f).entries);
const ids = new Set();
for (const e of entries) {
  if (ids.has(e.id)) throw new Error(`Duplicate id ${e.id}`);
  ids.add(e.id);
}

const mediaRaw = list("media").flatMap((f) => read(f).media);
// Dimensions are read from the offline copies themselves (WebP header), so only images we hold are used.
function webpSize(file) {
  const b = readFileSync(file);
  const kind = b.toString("ascii", 12, 16);
  if (kind === "VP8X") return { w: 1 + b.readUIntLE(24, 3), h: 1 + b.readUIntLE(27, 3) };
  if (kind === "VP8 ") return { w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff };
  if (kind === "VP8L") { const n = b.readUInt32LE(21); return { w: (n & 0x3fff) + 1, h: ((n >> 14) & 0x3fff) + 1 }; }
  return null;
}
const manifest = {};
for (const m of list("media").flatMap((f) => read(f).media)) {
  const fullFile = join(MEDIA_DIR, "full", `${m.id}.webp`), thumbFile = join(MEDIA_DIR, "thumb", `${m.id}.webp`);
  if (existsSync(fullFile) && existsSync(thumbFile)) { const d = webpSize(fullFile); if (d) manifest[m.id] = d; }
}
const sensitiveIds = new Set(entries.filter((e) => e.sensitive_location).map((e) => e.id));

const media = {};
for (const m of mediaRaw) {
  if (m.ai_generated) continue; // never show AI images as evidence (none exist, but guard anyway)
  if (!manifest[m.id]) continue; // only images we hold an offline copy of
  media[m.id] = {
    id: m.id,
    kind: m.kind,
    creator: m.creator,
    license: m.license,
    licenseUrl: m.license_url || null,
    sourceUrl: m.source_url,
    attribution: m.attribution,
    inShimshal: !!m.photographed_in_shimshal,
    role: m.role,
    identification: m.subject_identification || null,
    taken: sensitiveIds.has(m.subject) ? null : m.location_taken || null,
    pair: /before\/after pair/i.test(m.notes || ""),
    pairWith: (m.notes || "").match(/^Before image of a before\/after pair with (M-[\w-]+)/)?.[1] || null,
    w: manifest[m.id].w,
    h: manifest[m.id].h,
  };
}

// Pictures can be linked from the entry (its media list) or from the picture (its subject).
// Map sheets are not pictures of the place: they become a link instead of a photo.
const bySubject = {};
const mapsBySubject = {};
for (const m of mediaRaw) {
  if (!m.subject) continue;
  if (m.role === "map" || m.kind === "map") (mapsBySubject[m.subject] ||= []).push({ url: m.source_url, note: m.subject_identification || null, attribution: m.attribution });
  else if (media[m.id]) (bySubject[m.subject] ||= []).push(m.id);
}
for (const e of entries) {
  const own = (e.media || []).filter((id) => media[id] && media[id].role !== "map" && media[id].kind !== "map");
  e.media = [...new Set([...own, ...(bySubject[e.id] || [])])];
}

const sources = {};
for (const f of list("sources")) {
  if (f.endsWith("registry.json")) continue;
  for (const s of read(f).sources) {
    sources[s.id] = {
      id: s.id,
      type: s.type,
      authors: s.authors || null,
      year: s.year || null,
      title: s.title,
      container: s.container || null,
      pages: s.pages || null,
      doi: s.doi || null,
      url: s.url || null,
      access: s.access,
      shimshal: !!s.shimshal_specific,
    };
  }
}

// ---------- sanitise ----------
const SENSITIVE_ATTRS = ["coordinates", "geojson_ref", "location_description"];
// Latitude/longitude written inside sentences, e.g. "(c. 36.49-36.50 N, 75.58-75.62 E)".
export const COORD_TEXT = /\(?\s*(?:c\.\s*)?\d{2}\.\d+(?:\s*[-–]\s*\d{2}\.\d+)?\s*°?\s*N,?\s*\d{2}\.\d+(?:\s*[-–]\s*\d{2}\.\d+)?\s*°?\s*E\s*\)?/g;
const redact = (t) => (typeof t === "string" ? t.replace(COORD_TEXT, " (location withheld)").replace(/\s+\(location withheld\)/g, " (location withheld)") : t);
function clean(e) {
  const attributes = { ...e.attributes };
  if (e.sensitive_location) {
    for (const k of SENSITIVE_ATTRS) delete attributes[k];
    for (const k of Object.keys(attributes)) attributes[k] = redact(attributes[k]);
  }
  const out = {
    id: e.id,
    group: groupOf(e),
    domain: e.domain,
    category: e.category,
    subcategory: e.subcategory || null,
    names: e.names,
    taxonomy: e.taxonomy || null,
    level: e.evidence_level,
    summary: e.sensitive_location ? redact(e.occurrence_summary) : e.occurrence_summary,
    plain: e.summary_plain ? (e.sensitive_location ? redact(e.summary_plain) : e.summary_plain) : null,
    claims: e.claims.map((c) => ({ id: c.id, field: c.field, statement: e.sensitive_location ? redact(c.statement) : c.statement, level: c.level, sources: c.sources })), // research notes stay private
    attributes,
    conservation: e.conservation || null,
    sensitive: !!e.sensitive_location,
    media: (e.media || []).filter((id) => media[id]),
    maps: e.sensitive_location ? [] : mapsBySubject[e.id] || [],
    missing: e.missing || [],
    needsLocal: e.needs_local_confirmation || [],
    zones: zonesOf(e),
  };
  return out;
}
const full = entries.map(clean);

// ---------- index (small; loaded at start) ----------
const num = (v) => (typeof v === "number" ? v : null);
const index = full.map((e) => {
  const el = e.attributes.elevation_m;
  const alt = [...(e.names.english_alt || []), ...(e.names.local_alt || []), ...(e.attributes.alt_names || [])].map((x) => (typeof x === "string" ? x : x?.name)).filter(Boolean);
  return {
    id: e.id,
    g: e.group,
    c: e.category,
    n: e.names.english || e.names.scientific || e.id,
    s: e.names.scientific || null,
    w: e.names.wakhi || null,
    a: alt,
    L: e.level,
    img: e.media[0] || null,
    sens: e.sensitive || undefined,
    z: e.zones,
    lo: el && typeof el === "object" ? num(el.min) : null,
    hi: el && typeof el === "object" ? num(el.max) : null,
  };
});
const level = (n) => n.L;
index.sort((a, b) => level(a) - level(b) || a.n.localeCompare(b.n));

const stats = { total: full.length, confirmed: full.filter((e) => e.level <= 2).length, groups: {} };
for (const g of GROUPS) {
  const inG = full.filter((e) => e.group === g.key);
  stats.groups[g.key] = { label: g.label, total: inG.length, confirmed: inG.filter((e) => e.level <= 2).length };
}

// ---------- write ----------
const byGroup = {};
for (const e of full) (byGroup[e.group] ||= {})[e.id] = e;
mkdirSync(join(OUT, "entries"), { recursive: true });
for (const [g, v] of Object.entries(byGroup)) writeFileSync(join(OUT, "entries", `${g}.json`), JSON.stringify(v));
writeFileSync(join(OUT, "index.json"), JSON.stringify({ stats, groups: GROUPS, entries: index }));
writeFileSync(join(OUT, "media.json"), JSON.stringify(media));
writeFileSync(join(OUT, "sources.json"), JSON.stringify(sources));

// ---------- sounds: only recordings whose processed file exists ----------
{
  const audio = {};
  const AUD = join(here, "..", "public", "audio");
  if (existsSync(join(DATA, "audio", "audio.json"))) {
    for (const a of read("audio/audio.json").audio) {
      if (!existsSync(join(AUD, `${a.id}.m4a`)) || !entries.some((e) => e.id === a.subject)) continue;
      (audio[a.subject] ||= []).push({
        id: a.id, kind: a.kind, creator: a.creator, license: a.license, sourceUrl: a.source_url, attribution: a.attribution,
        where: sensitiveIds.has(a.subject) ? null : a.recording_location || null, inShimshal: !!a.recorded_in_shimshal, seconds: a.duration_s ?? null,
      });
    }
  }
  writeFileSync(join(OUT, "audio.json"), JSON.stringify(audio));
}
{
  // Fun facts: short plain restatements of each topic's facts; each names the source it rests on.
  const fun = read("education/fun-facts.json");
  // Lesson videos: data/education/lesson-videos.json holds captions, timing and credits; a video is attached only
  // when its file exists in public/video/, so a missing render never leaves a broken player.
  const vids = existsSync(join(DATA, "education", "lesson-videos.json")) ? read("education/lesson-videos.json").videos : {};
  const VID = join(here, "..", "public", "video");
  const video = (id) => {
    const v = vids[id];
    if (!v || !existsSync(join(VID, `${id}.mp4`))) return undefined;
    return { src: `./video/${id}.mp4`, poster: existsSync(join(VID, `${id}.webp`)) ? `./video/${id}.webp` : undefined, thumb: existsSync(join(VID, `${id}-s.webp`)) ? `./video/${id}-s.webp` : undefined, seconds: v.seconds, steps: v.steps, credits: v.credits || [], made_with: v.made_with || null };
  };
  const topics = read("education/topics.json").topics.map((tp) => ({ ...tp, fun: fun.topics[tp.id] || [], minutes: fun.meta[tp.id]?.minutes ?? 1, kind: fun.meta[tp.id]?.kind || "story", video: video(tp.id) }));
  writeFileSync(join(OUT, "topics.json"), JSON.stringify(topics));
}
// Map: catalogue points (never for sensitive entries) plus sourced outlines from data/geojson/map-layers.geojson.
const points = full.filter((e) => !e.sensitive_location && e.attributes?.coordinates?.lat != null).map((e) => {
  const c = e.attributes.coordinates;
  return { id: e.id, n: e.names.english || e.names.scientific, c: e.category, L: e.evidence_level, lat: c.lat, lon: c.lon, p: c.precision || null };
});
const layersFile = join(DATA, "geojson", "map-layers.geojson");
const layers = existsSync(layersFile) ? JSON.parse(readFileSync(layersFile, "utf8")) : { type: "FeatureCollection", features: [] };
const sensitiveSet = new Set(full.filter((e) => e.sensitive_location).map((e) => e.id));
layers.features = layers.features.filter((f) => !sensitiveSet.has(f.properties?.entry_id));
writeFileSync(join(OUT, "map.json"), JSON.stringify({ points, layers }));

console.log(`data: ${full.length} entries (${stats.confirmed} confirmed), ${Object.keys(media).length} photos, ${Object.keys(sources).length} sources`);
