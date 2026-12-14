// Hash routing: works on any static host without server rewrites, and offline.
import { useSyncExternalStore } from "react";

export type Route =
  | { name: "home" } | { name: "welcome" } | { name: "search"; q: string } | { name: "group"; key: string }
  | { name: "entry"; id: string } | { name: "quiz" } | { name: "map"; zone?: string } | { name: "learn" }
  | { name: "topic"; id: string } | { name: "finds" } | { name: "about" } | { name: "zone"; zone: string } | { name: "missing" };

export function parse(hash: string): Route {
  const [path, qs] = hash.replace(/^#\/?/, "").split("?");
  const p = path.split("/").filter(Boolean).map(decodeURIComponent);
  const q = new URLSearchParams(qs || "");
  switch (p[0]) {
    case undefined: return { name: "home" };
    case "welcome": return { name: "welcome" };
    case "search": return { name: "search", q: q.get("q") || "" };
    case "g": return p[1] ? { name: "group", key: p[1] } : { name: "missing" };
    case "e": return p[1] ? { name: "entry", id: p[1] } : { name: "missing" };
    case "quiz": return { name: "quiz" };
    case "map": return { name: "map", zone: p[1] };
    case "zone": return p[1] ? { name: "zone", zone: p[1] } : { name: "missing" };
    case "learn": return p[1] ? { name: "topic", id: p[1] } : { name: "learn" };
    case "finds": return { name: "finds" };
    case "about": return { name: "about" };
    default: return { name: "missing" };
  }
}

const sub = (cb: () => void) => { window.addEventListener("hashchange", cb); return () => window.removeEventListener("hashchange", cb); };
export function useRoute(): Route {
  const h = useSyncExternalStore(sub, () => location.hash, () => "");
  return parse(h);
}
export const href = {
  home: "#/", welcome: "#/welcome", search: (q = "") => (q ? `#/search?q=${encodeURIComponent(q)}` : "#/search"),
  group: (k: string) => `#/g/${k}`, entry: (id: string) => `#/e/${encodeURIComponent(id)}`, quiz: "#/quiz",
  map: (z?: string) => (z ? `#/map/${z}` : "#/map"), zone: (z: string) => `#/zone/${z}`, learn: "#/learn", topic: (id: string) => `#/learn/${id}`,
  finds: "#/finds", about: "#/about",
};
let moved = false;
if (typeof window !== "undefined") window.addEventListener("hashchange", () => { moved = true; });
/** Go back within the app if we navigated here; otherwise go to a sensible parent. */
export function back(fallback: string) {
  if (moved) history.back();
  else location.hash = fallback;
}
