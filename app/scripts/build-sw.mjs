// Writes dist/sw.js. App shell and data are precached; pictures are cached the first time they are seen
// (or all at once from My finds); so are map tiles the visitor has viewed, so the atlas opens offline and visited pages keep their pictures.
import { readdirSync, statSync, writeFileSync } from "node:fs";
import { join, relative } from "node:path";
import { createHash } from "node:crypto";

const dist = "dist";
const files = [];
const walk = (d) => readdirSync(d).forEach((f) => { const p = join(d, f); statSync(p).isDirectory() ? walk(p) : files.push(relative(dist, p)); });
walk(dist);
const all = files.filter((f) => f !== "sw.js" && !f.endsWith(".map")).sort();
const shell = all.filter((f) => !f.startsWith("media/") && !f.startsWith("map/") && !f.startsWith("audio/") && !f.startsWith("video/")); // pictures and map images are cached when first seen
const hash = createHash("sha256").update(all.join("|") + all.map((f) => statSync(join(dist, f)).size).join(",")).digest("hex").slice(0, 12);
const sw = `const SHELL = "atlas-shell-${hash}";
const MEDIA = "atlas-media-v1";
const TILES = "atlas-tiles-v1"; // satellite map tiles the visitor has looked at, for offline use
const FILES = ${JSON.stringify(["./", ...shell.map((f) => "./" + f)])};
self.addEventListener("install", (e) => { e.waitUntil(caches.open(SHELL).then((c) => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener("activate", (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== SHELL && k !== MEDIA && k !== TILES).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET") return;
  if (url.hostname === "tiles.maps.eox.at") {
    e.respondWith(caches.open(TILES).then((c) => c.match(e.request).then((r) => r || fetch(e.request).then((res) => {
      if (res.ok) c.put(e.request, res.clone());
      return res;
    }))));
    return;
  }
  if (url.origin !== location.origin) return;
  if (url.pathname.includes("/video/") && url.pathname.endsWith(".mp4")) return; // streamed with range requests; the browser's HTTP cache handles it
  if (url.pathname.includes("/media/") || url.pathname.includes("/map/") || url.pathname.includes("/audio/") || url.pathname.includes("/video/")) {
    e.respondWith(caches.match(e.request, { ignoreSearch: true }).then((r) => r || fetch(e.request).then((res) => {
      if (res.ok) { const copy = res.clone(); caches.open(MEDIA).then((c) => c.put(e.request, copy)); }
      return res;
    })));
    return;
  }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then((r) => r || fetch(e.request).catch(() => caches.match("./"))));
});
`;
writeFileSync(join(dist, "sw.js"), sw);
console.log(`sw.js: ${shell.length} precached, ${all.length - shell.length} photos cached on view, ${hash}`);
