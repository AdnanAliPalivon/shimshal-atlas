export type GroupKey = "birds" | "mammals" | "plants" | "rocks" | "places" | "small" | "people";
export type Level = 1 | 2 | 3 | 4 | 5;

export interface IndexEntry {
  id: string;
  g: GroupKey;
  c: string;
  n: string;
  s: string | null;
  w: string | { value: string } | null;
  a: string[];
  L: Level;
  img: string | null;
  sens?: boolean;
  z: string[];
  lo: number | null;
  hi: number | null;
}

export interface Stats {
  total: number;
  confirmed: number;
  groups: Record<GroupKey, { label: string; total: number; confirmed: number }>;
}

export interface Index {
  stats: Stats;
  groups: { key: GroupKey; label: string }[];
  entries: IndexEntry[];
}

export interface SourceRef { source: string; locator?: string | null }
export interface Claim { id: string; field: string; statement: string; level: Level; sources: SourceRef[] }

export interface Entry {
  id: string;
  group: GroupKey;
  domain: string;
  category: string;
  subcategory: string | null;
  names: {
    scientific: string | null;
    authority?: string | null;
    english: string | null;
    english_alt?: string[];
    wakhi: string | { value: string; claim?: string } | null;
    urdu: string | { value: string; claim?: string } | null;
    local_alt?: unknown[];
  };
  taxonomy: Record<string, unknown> | null;
  level: Level;
  summary: string;
  plain?: string | null;
  claims: Claim[];
  attributes: Record<string, unknown>;
  conservation: { iucn?: string | null; iucn_assessed?: string | null; national?: string | null; cites?: string | null } | null;
  sensitive: boolean;
  media: string[];
  maps?: { url: string; note: string | null; attribution: string }[];
  missing: string[];
  needsLocal: string[];
  zones: string[];
}

export interface Media {
  id: string;
  kind: string;
  creator: string;
  license: string;
  licenseUrl: string | null;
  sourceUrl: string;
  attribution: string;
  inShimshal: boolean;
  role: string;
  identification: string | null;
  taken: string | null;
  pair: boolean;
  /** For the "before" picture of a pair: the id of the "after" picture. */
  pairWith: string | null;
  w: number;
  h: number;
}

export interface Source {
  id: string;
  type: string;
  authors: string | null;
  year: number | string | null;
  title: string;
  container: string | null;
  pages: string | null;
  doi: string | null;
  url: string | null;
  access: string;
  shimshal: boolean;
}

export interface Topic {
  id: string;
  title: string;
  title_plain?: string;
  art?: { type: "still" | "animation"; scene: string; accuracy_notes: string };
  theme: string;
  levels: { child: string; intermediate: string; advanced: string };
  shimshal_connection: string;
  key_facts: { fact: string; source: string; locator?: string }[];
  misconceptions: string[];
  related_entry_hints: string[];
  sources: string[];
  open_questions: string[];
  /** Short fun facts drawn from key_facts and the rest, each naming its source. */
  fun: { big: string; text: string; from: string; source: string; locator: string | null }[];
  minutes: number;
  kind: "story" | "compare" | "basics";
  /** Looping lesson video with captions timed to it, when one has been made. */
  video?: LessonVideo;
}

export interface LessonVideo {
  src: string;
  poster?: string;
  /** 320x200 still for story lists. */
  thumb?: string;
  seconds: number;
  steps: { t: number; text: string }[];
  credits: { what: string; creator: string; license: string; license_url?: string; source_url?: string; attribution: string }[];
  made_with: string | null;
}

export interface Sound {
  id: string; kind: string; creator: string; license: string; sourceUrl: string; attribution: string;
  where: string | null; inShimshal: boolean; seconds: number | null;
}
