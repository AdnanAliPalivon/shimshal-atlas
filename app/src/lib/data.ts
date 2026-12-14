// Loads the catalogue built by scripts/build-data.mjs. Everything is static JSON served with the app,
// precached by the service worker, so the atlas works offline after the first visit.
import { useEffect, useState } from "react";
import type { Sound, Entry, GroupKey, Index, IndexEntry, Media, Source, Topic } from "./types";

const base = "./data/";
const cache = new Map<string, Promise<unknown>>();
function load<T>(path: string): Promise<T> {
  if (!cache.has(path)) {
    cache.set(path, fetch(base + path).then((r) => {
      if (!r.ok) throw new Error(`${path}: ${r.status}`);
      return r.json();
    }).catch((e) => { cache.delete(path); throw e; }));
  }
  return cache.get(path) as Promise<T>;
}

export const loadIndex = () => load<Index>("index.json");
export const loadMedia = () => load<Record<string, Media>>("media.json");
export const loadSources = () => load<Record<string, Source>>("sources.json");
export const loadTopics = () => load<Topic[]>("topics.json");
export const loadGroup = (g: GroupKey) => load<Record<string, Entry>>(`entries/${g}.json`);

export async function loadEntry(id: string): Promise<Entry | null> {
  const idx = await loadIndex();
  const row = idx.entries.find((e) => e.id === id);
  if (!row) return null;
  return (await loadGroup(row.g))[id] ?? null;
}

type State<T> = { data: T | null; error: Error | null };
export function useAsync<T>(fn: () => Promise<T>, deps: unknown[]): State<T> {
  const [s, set] = useState<State<T>>({ data: null, error: null });
  useEffect(() => {
    let live = true;
    set((p) => ({ data: p.data, error: null }));
    fn().then((data) => live && set({ data, error: null }), (error) => live && set({ data: null, error }));
    return () => { live = false; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  return s;
}

export const useIndex = () => useAsync(loadIndex, []);
export const useMedia = () => useAsync(loadMedia, []);
export const useSources = () => useAsync(loadSources, []);
export const loadSounds = () => load<Record<string, Sound[]>>("data/audio.json");
export const useSounds = () => useAsync(loadSounds, []);
export const soundUrl = (id: string) => `./audio/${id}.m4a`;

/** Saves every recording for listening without signal. */
export async function saveSoundsOffline(onProgress: (done: number, total: number) => void): Promise<boolean> {
  if (!("caches" in window)) return false;
  const all = await loadSounds();
  const urls = Object.values(all).flat().map((x) => soundUrl(x.id));
  if (!urls.length) return false;
  const cache = await caches.open("atlas-media-v1");
  let done = 0;
  for (let i = 0; i < urls.length; i += 4) {
    const batch = urls.slice(i, i + 4);
    await Promise.all(batch.map(async (u) => { if (!(await cache.match(u))) await cache.add(u).catch(() => {}); }));
    done += batch.length;
    onProgress(done, urls.length);
  }
  return true;
}
export const useTopics = () => useAsync(loadTopics, []);

export const thumb = (id: string) => `./media/thumb/${id}.webp`;
export const full = (id: string) => `./media/full/${id}.webp`;

export function nameText(v: Entry["names"]["wakhi"] | IndexEntry["w"]): string | null {
  if (!v) return null;
  return typeof v === "string" ? v : v.value ?? null;
}

/** Plain search over names, scientific names, Wakhi names and alternatives. */
export function search(entries: IndexEntry[], q: string): IndexEntry[] {
  const t = norm(q);
  if (!t) return [];
  const scored: [number, IndexEntry][] = [];
  for (const e of entries) {
    const hay = [e.n, e.s, nameText(e.w), ...e.a].filter(Boolean).map((x) => norm(x as string));
    let best = -1;
    hay.forEach((h, i) => {
      if (h === t) best = Math.max(best, 100 - i);
      else if (h.startsWith(t)) best = Math.max(best, 80 - i);
      else if (h.split(" ").some((w) => w.startsWith(t))) best = Math.max(best, 60 - i);
      else if (h.includes(t)) best = Math.max(best, 40 - i);
    });
    if (best >= 0) scored.push([best - e.L, e]);
  }
  return scored.sort((a, b) => b[0] - a[0] || a[1].L - b[1].L || a[1].n.localeCompare(b[1].n)).map((x) => x[1]);
}
export const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[‘’'`]/g, "").trim();

/** A stable pick for "today", so the same day shows the same thing on every visit. */
export function dayPick<T>(list: T[], salt = 0, date = new Date()): T | undefined {
  if (!list.length) return undefined;
  const d = Math.floor(Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()) / 864e5);
  return list[(d * 7919 + salt * 104729) % list.length];
}

/** Downloads every picture into the same cache the service worker reads, for use without signal. */
export async function savePicturesOffline(onProgress: (done: number, total: number) => void): Promise<boolean> {
  if (!("caches" in window)) return false;
  const media = await loadMedia();
  const urls = Object.keys(media).flatMap((id) => [thumb(id), full(id)]);
  const cache = await caches.open("atlas-media-v1");
  let done = 0;
  for (let i = 0; i < urls.length; i += 6) {
    const batch = urls.slice(i, i + 6);
    await Promise.all(batch.map(async (u) => { if (!(await cache.match(u))) await cache.add(u).catch(() => {}); }));
    done += batch.length;
    onProgress(done, urls.length);
  }
  return true;
}
