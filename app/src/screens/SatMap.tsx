import { useEffect, useMemo, useRef, useState } from "react";
import L from "leaflet";
import "leaflet/dist/leaflet.css";
import { thumb, useAsync, useIndex } from "@/lib/data";
import { kindLabel } from "@/lib/format";
import { href } from "@/lib/router";
import type { IndexEntry } from "@/lib/types";
import { BackButton, Failed, Loading, Trust } from "@/ui/parts";
import { ZONES } from "@/screens/Map";

/* Three views of the same place:
   - Satellite: EOX Sentinel-2 cloudless 2016 tiles (CC BY 4.0), cached once viewed.
   - Altitude: coloured bands every 500 m, and Relief: shaded mountains; both pre-rendered from
     Mapzen Terrain Tiles by scripts/make_terrain.py and shipped with the app, so they work offline.
   Outlines come only from named datasets (data/geojson/map-layers.geojson); pins only from catalogue
   coordinates. Zones are shown as labels at catalogue places, never as drawn boundaries. */
export const TILE_URL = "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg";
export const TILE_ATTR = 'EOxCloudless <a href="https://cloudless.eox.at" target="_blank" rel="noopener">cloudless.eox.at</a> by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016)';
const MAX_ZOOM = 14;

type Point = { id: string; n: string; c: string; lat: number; lon: number; p: string | null };
type Feature = { type: "Feature"; geometry: { type: string; coordinates: unknown }; properties: { layer: string; entry_id: string | null; name: string; source: string; attribution?: string; licence?: string } };
type MapData = { points: Point[]; layers: { features: Feature[] } };
type Terrain = { bounds: [[number, number], [number, number]]; attribution: string; min_m: number; max_m: number };

let mapCache: Promise<MapData> | null = null;
export const loadMap = (): Promise<MapData> => (mapCache ??= fetch("./data/map.json").then((r) => { if (!r.ok) throw new Error(`map ${r.status}`); return r.json(); }));
let terrainCache: Promise<Terrain> | null = null;
const loadTerrain = (): Promise<Terrain> => (terrainCache ??= fetch("./map/terrain.json").then((r) => { if (!r.ok) throw new Error(`terrain ${r.status}`); return r.json(); }));

type View = "sat" | "alt" | "rel";
const VIEWS: [View, string][] = [["sat", "Satellite"], ["alt", "Altitude"], ["rel", "Relief"]];

const LAYERS: { key: string; label: string; color: string; points?: string[]; shapes?: string[]; on: boolean }[] = [
  { key: "zones", label: "Zones", color: "#B9864F", on: false },
  { key: "valley", label: "Valley outline", color: "#FFD98A", shapes: ["valley"], on: true },
  { key: "glacier", label: "Glaciers", color: "#BFE3F2", shapes: ["glacier"], points: ["glacier"], on: true },
  { key: "peak", label: "Peaks", color: "#FFFFFF", points: ["peak"], on: true },
  { key: "water", label: "Lakes & rivers", color: "#6FC3E8", shapes: ["lake", "river"], points: ["lake", "river"], on: false },
  { key: "pasture", label: "Pastures", color: "#A8D672", points: ["pasture"], on: true },
  { key: "pass", label: "Passes", color: "#F0A35E", points: ["pass"], on: false },
  { key: "settlement", label: "Settlements", color: "#F7E3B5", points: ["settlement"], on: true },
  { key: "route", label: "Routes", color: "#F2D16B", shapes: ["route"], on: false },
  { key: "fault", label: "Faults", color: "#E86F5A", shapes: ["fault"], on: false },
];
// Each zone's label sits on a catalogue place that SCOPE.md's locality guide puts in that zone.
const ZONE_ANCHOR: Record<string, string> = { Z1: "Shimshal", Z2: "Malangutti", Z3: "Shimshal Pass lakes (Shimshal Pamir lakes)", Z4: "Boesam Pass", Z5: "Khurdopin Glacier" };

type Pick =
  | { kind: "entry"; e: IndexEntry | null; p?: Point; name: string; layer: string; source?: string }
  | { kind: "valley"; source?: string }
  | { kind: "zone"; id: string };

export function SatMap() {
  const data = useAsync(loadMap, []);
  const terr = useAsync(loadTerrain, []);
  const idx = useIndex();
  const [view, setView] = useState<View>("sat");
  const [drawer, setDrawer] = useState(false);
  const [on, setOn] = useState<Record<string, boolean>>(() => Object.fromEntries(LAYERS.map((l) => [l.key, l.on])));
  const [pick, setPick] = useState<Pick | null>(null);
  const box = useRef<HTMLDivElement>(null);
  const map = useRef<L.Map | null>(null);
  const groups = useRef<Record<string, L.LayerGroup>>({});
  const bases = useRef<Record<View, L.Layer> | null>(null);

  const byId = useMemo(() => Object.fromEntries((idx.data?.entries || []).map((e) => [e.id, e])), [idx.data]);
  const available = useMemo(() => {
    if (!data.data) return new Set<string>();
    const have = new Set([...data.data.points.map((p) => p.c), ...data.data.layers.features.map((f) => f.properties.layer)]);
    return new Set(LAYERS.filter((l) => l.key === "zones" || [...(l.points || []), ...(l.shapes || [])].some((k) => have.has(k))).map((l) => l.key));
  }, [data.data]);

  useEffect(() => {
    if (!data.data || !idx.data || !terr.data || !box.current || map.current) return;
    const m = L.map(box.current, { zoomSnap: 0.25, zoomControl: false, attributionControl: false, maxZoom: MAX_ZOOM, minZoom: 8 });
    map.current = m;
    const tb = L.latLngBounds(terr.data.bounds);
    bases.current = {
      sat: L.tileLayer(TILE_URL, { maxZoom: MAX_ZOOM, maxNativeZoom: MAX_ZOOM, attribution: TILE_ATTR, crossOrigin: true }),
      alt: L.imageOverlay("./map/altitude.webp", tb, { attribution: terr.data.attribution, alt: "" }),
      rel: L.imageOverlay("./map/relief.webp", tb, { attribution: terr.data.attribution, alt: "" }),
    };
    bases.current.sat.addTo(m);

    const pts = data.data.points;
    for (const l of LAYERS) {
      const g = L.layerGroup();
      if (l.key === "zones") {
        for (const z of ZONES) {
          const a = pts.find((p) => p.n === ZONE_ANCHOR[z.id]);
          if (!a) continue;
          const icon = L.divIcon({ className: "", iconSize: [140, 30], iconAnchor: [70, 15], html: `<span class="zonelab">${z.name}</span>` });
          L.marker([a.lat, a.lon], { icon, title: z.name, keyboard: true, zIndexOffset: -100 })
            .on("click", () => setPick({ kind: "zone", id: z.id })).addTo(g);
        }
      }
      for (const f of data.data.layers.features.filter((x) => l.shapes?.includes(x.properties.layer))) {
        const valley = f.properties.layer === "valley";
        const line = /LineString/.test(f.geometry.type);
        if (valley) L.geoJSON(f as unknown as GeoJSON.Feature, { interactive: false, style: { color: "#000", weight: 6, opacity: 0.3, fill: false } }).addTo(g);
        const shape = L.geoJSON(f as unknown as GeoJSON.Feature, {
          style: { color: l.color, weight: valley ? 3 : line ? 2.2 : 1.4, opacity: 0.95, fillColor: l.color, fillOpacity: valley ? 0.04 : 0.28, dashArray: valley ? "8 6" : undefined },
        });
        shape.on("click", (ev) => {
          L.DomEvent.stopPropagation(ev);
          if (valley) setPick({ kind: "valley", source: f.properties.source });
          else setPick({ kind: "entry", e: f.properties.entry_id ? byId[f.properties.entry_id] || null : null, name: f.properties.name, layer: l.label, source: f.properties.source });
        });
        shape.addTo(g);
      }
      for (const [i, p] of pts.filter((x) => l.points?.includes(x.c)).entries()) {
        const rough = p.p && p.p !== "exact";
        const icon = L.divIcon({ className: "", iconSize: [32, 32], iconAnchor: [16, 16], html: `<span class="pin pin-${p.c}${rough ? " rough" : ""}" style="--c:${l.color};--d:${(i * 0.035).toFixed(2)}s"><i></i></span>` });
        L.marker([p.lat, p.lon], { icon, title: p.n, keyboard: true, riseOnHover: true })
          .on("click", (ev) => {
            box.current?.querySelectorAll(".picked").forEach((el) => el.classList.remove("picked"));
            (ev.target as L.Marker).getElement()?.querySelector(".pin")?.classList.add("picked");
            setPick({ kind: "entry", e: byId[p.id] || null, p, name: p.n, layer: l.label });
          })
          .addTo(g);
      }
      groups.current[l.key] = g;
    }
    const valley = data.data.layers.features.find((f) => f.properties.layer === "valley");
    const bounds = valley ? L.geoJSON(valley as unknown as GeoJSON.Feature).getBounds() : L.latLngBounds(pts.map((p) => [p.lat, p.lon] as [number, number]));
    const fit = () => { m.invalidateSize(); m.fitBounds(bounds, { padding: [10, 10] }); };
    fit();
    const raf = requestAnimationFrame(fit);
    m.setMaxBounds(tb.pad(0.15));
    m.on("click", () => { setPick(null); setDrawer(false); });
    return () => { cancelAnimationFrame(raf); m.remove(); map.current = null; groups.current = {}; bases.current = null; };
  }, [data.data, idx.data, terr.data, byId]);

  // base view
  useEffect(() => {
    const m = map.current, b = bases.current;
    if (!m || !b) return;
    for (const [k, layer] of Object.entries(b) as [View, L.Layer][]) {
      if (k === view && !m.hasLayer(layer)) layer.addTo(m);
      if (k !== view && m.hasLayer(layer)) m.removeLayer(layer);
    }
    (b[view] as L.Layer & { bringToBack?: () => void }).bringToBack?.();
    box.current?.classList.toggle("lightbase", view !== "sat");
  }, [view, data.data, idx.data, terr.data]);

  // layers
  useEffect(() => {
    const m = map.current;
    if (!m) return;
    for (const l of LAYERS) {
      const g = groups.current[l.key];
      if (!g) continue;
      if (on[l.key] && !m.hasLayer(g)) g.addTo(m);
      if (!on[l.key] && m.hasLayer(g)) m.removeLayer(g);
    }
  }, [on, data.data, idx.data, terr.data]);

  // Finger scrub: pins near the finger (or mouse) grow and their names show in a small label.
  // On a phone, press and hold to stop the map moving, then slide to read the pins; lift on one to open it.
  const [tip, setTip] = useState<{ x: number; y: number; items: { n: string; c: string }[] } | null>(null);
  const [scrubbing, setScrubbing] = useState(false);
  const [credits, setCredits] = useState(false);
  const ready = !!(data.data && idx.data && terr.data);
  useEffect(() => {
    const el = box.current;
    if (!ready || !el) return;
    let pt: { x: number; y: number } | null = null, raf = 0, hold = 0, scrub = false, start: { x: number; y: number } | null = null, hide = 0;
    const R = 56, NAME = 26;
    const pins = () => [...el.querySelectorAll<HTMLElement>(".leaflet-marker-icon")].filter((m) => m.querySelector(".pin"));
    const near = () => {
      if (!pt) return [];
      const r = el.getBoundingClientRect();
      return pins().map((m) => {
        const b = m.getBoundingClientRect();
        return { m, d: Math.hypot(b.left + b.width / 2 - r.left - pt!.x, b.top + b.height / 2 - r.top - pt!.y) };
      });
    };
    const paint = () => {
      raf = 0;
      const all = near();
      for (const { m, d } of all) {
        const s = d < R ? 1 + 0.9 * (1 - d / R) ** 1.5 : 1;
        (m.querySelector(".pin") as HTMLElement).style.setProperty("--s", s.toFixed(2));
        m.style.zIndex = d < R ? String(10000 - Math.round(d)) : "";
      }
      const close = all.filter((x) => x.d < NAME).sort((a, b) => a.d - b.d).slice(0, 4);
      setTip(pt && close.length ? { x: pt.x, y: pt.y, items: close.map(({ m }) => ({ n: m.title, c: (m.querySelector(".pin") as HTMLElement).style.getPropertyValue("--c") })) } : null);
    };
    const queue = () => { if (!raf) raf = requestAnimationFrame(paint); };
    const at = (ev: PointerEvent) => { const r = el.getBoundingClientRect(); return { x: ev.clientX - r.left, y: ev.clientY - r.top }; };
    const reset = () => { pt = null; for (const m of pins()) { (m.querySelector(".pin") as HTMLElement).style.removeProperty("--s"); m.style.zIndex = ""; } setTip(null); };
    const endScrub = () => { if (scrub) { scrub = false; setScrubbing(false); map.current?.dragging.enable(); } };
    const down = (ev: PointerEvent) => {
      clearTimeout(hide);
      pt = at(ev); start = pt; queue();
      if (ev.pointerType !== "mouse") {
        clearTimeout(hold);
        hold = window.setTimeout(() => { scrub = true; setScrubbing(true); map.current?.dragging.disable(); navigator.vibrate?.(8); queue(); }, 260);
      }
    };
    const move = (ev: PointerEvent) => {
      pt = at(ev);
      if (start && !scrub && Math.hypot(pt.x - start.x, pt.y - start.y) > 8) clearTimeout(hold); // moved first: an ordinary pan
      if (scrub) ev.stopPropagation();
      queue();
    };
    const up = (ev: PointerEvent) => {
      clearTimeout(hold); start = null;
      if (scrub) {
        const best = near().filter((x) => x.d < NAME).sort((a, b) => a.d - b.d)[0];
        endScrub();
        if (best) best.m.dispatchEvent(new MouseEvent("click", { bubbles: true }));
        ev.stopPropagation();
      }
      if (ev.pointerType !== "mouse") hide = window.setTimeout(reset, 900);
    };
    const leave = (ev: PointerEvent) => { if (ev.pointerType === "mouse") reset(); };
    const noMenu = (ev: Event) => ev.preventDefault();
    const onMove = () => queue(); // pins slide under a still finger while the map glides
    el.addEventListener("pointerdown", down, true);
    el.addEventListener("pointermove", move, true);
    el.addEventListener("pointerup", up, true);
    el.addEventListener("pointercancel", up, true);
    el.addEventListener("pointerleave", leave);
    el.addEventListener("contextmenu", noMenu);
    map.current?.on("move zoom", onMove);
    return () => {
      cancelAnimationFrame(raf); clearTimeout(hold); clearTimeout(hide); endScrub();
      el.removeEventListener("pointerdown", down, true); el.removeEventListener("pointermove", move, true);
      el.removeEventListener("pointerup", up, true); el.removeEventListener("pointercancel", up, true);
      el.removeEventListener("pointerleave", leave); el.removeEventListener("contextmenu", noMenu);
      map.current?.off("move zoom", onMove);
    };
  }, [ready]);

  useEffect(() => { if (!pick) box.current?.querySelectorAll(".picked").forEach((el) => el.classList.remove("picked")); }, [pick]);

  const err = data.error || idx.error || terr.error;
  if (err) return <Failed error={err} />;
  if (!data.data || !idx.data || !terr.data) return <Loading label="Opening the map" />;
  const inShimshal = idx.data.entries.filter((e) => e.z.some((z) => /^Z[1-5]$/.test(z))).length;

  return (
    <div className="mapscreen">
      <header className="mapscreen-head">
        <BackButton to={href.home} />
        <h1 className="d" style={{ flex: 1, fontSize: 28, lineHeight: 1 }}>Map</h1>
        <button className={`layersbtn tap${drawer ? " open" : ""}`} aria-expanded={drawer} aria-controls="layers" onClick={() => setDrawer(!drawer)}>
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5z M3 13l9 5 9-5" /></svg>
          Layers
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true" style={{ transition: "transform .3s", transform: drawer ? "rotate(180deg)" : "none" }}><path d="M6 9l6 6 6-6" /></svg>
        </button>
      </header>

      <div className="mapcard" data-noswipe>
        <div ref={box} className={`mapcard-canvas${scrubbing ? " scrubbing" : ""}`} role="application" aria-label="Map of Shimshal" />
        {tip && (
          <div className="scrubtip" aria-hidden="true" style={(() => {
            const W = box.current?.clientWidth ?? 300;
            const side = tip.x > W * 0.62 ? "calc(-100% + 18px)" : tip.x < W * 0.38 ? "-18px" : "-50%";
            const below = tip.y < 130; // near the top: show the names under the finger instead
            return { left: tip.x, top: tip.y, transform: `translate(${side}, ${below ? "34px" : "calc(-100% - 34px)"})` };
          })()}>
            {tip.items.map((x) => <span key={x.n}><i style={{ background: x.c }} />{x.n}</span>)}
          </div>
        )}
        {!pick && !tip && <div className="glass scrubhint" aria-hidden="true">Hold and slide to read the pins</div>}
        <button className="glass mapinfo" aria-label="Map credits" aria-expanded={credits} onClick={() => setCredits(!credits)}>i</button>
        {credits && (
          <div className="glass layerdrawer" style={{ top: "auto", bottom: 46, padding: "10px 14px 12px" }} role="dialog" aria-label="Map credits">
            <div className="lab soft">Map credits</div>
            <MapCredits />
          </div>
        )}
        <div className="seg glass" role="radiogroup" aria-label="Map view">
          {VIEWS.map(([k, label]) => <button key={k} role="radio" aria-checked={view === k} onClick={() => setView(k)}>{label}</button>)}
        </div>
        {view === "alt" && (
          <div className="glass altkey">
            <span className="altramp" aria-hidden="true" />
            <span>{terr.data.min_m.toLocaleString()} → {terr.data.max_m.toLocaleString()} m · a ring every 500 m</span>
          </div>
        )}
        {drawer && (
          <div id="layers" className="glass layerdrawer" role="group" aria-label="Show on the map">
            <div className="lab soft" style={{ padding: "8px 10px 4px" }}>Show on the map</div>
            {LAYERS.filter((l) => available.has(l.key)).map((l) => (
              <button key={l.key} className="layerrow" role="switch" aria-checked={on[l.key]} onClick={() => setOn((o) => ({ ...o, [l.key]: !o[l.key] }))}>
                <span className="sw" style={{ background: l.color }} />
                <span style={{ flex: 1, textAlign: "left" }}>{l.label}</span>
                <span className={`tog${on[l.key] ? " on" : ""}`}><span /></span>
              </button>
            ))}
          </div>
        )}
      </div>

      <div className="mapcard-below">
        {pick ? <PlaceCard key={JSON.stringify(pick.kind === "entry" ? pick.name : pick)} pick={pick} count={inShimshal} index={idx.data.entries} onClose={() => setPick(null)} />
          : <p className="ref" style={{ margin: "2px 6px 0" }}>Tap a pin. A dashed ring means the place is known only roughly.</p>}
      </div>
    </div>
  );
}

function PlaceCard({ pick, count, index, onClose }: { pick: Pick; count: number; index: IndexEntry[]; onClose: () => void }) {
  if (pick.kind === "zone") {
    const z = ZONES.find((x) => x.id === pick.id)!;
    const n = index.filter((e) => e.z.includes(z.id)).length;
    return (
      <a className="card tap placecard" href={href.zone(z.id)} aria-label={`${z.name}: see ${n} entries`}>
        <span className="placecard-img zoneimg" aria-hidden="true" />
        <span className="placecard-txt"><span className="lab soft">Zone · approximate</span><span className="d placecard-name">{z.name}</span><span className="ref">{n} entries recorded here</span></span>
        <span className="placecard-go">See all</span>
      </a>
    );
  }
  if (pick.kind === "valley") {
    return (
      <a className="card tap placecard" href={href.zone("all")} aria-label={`Shimshal: see ${count} entries`}>
        <span className="placecard-img zoneimg" aria-hidden="true" />
        <span className="placecard-txt"><span className="lab soft">The valley</span><span className="d placecard-name">Shimshal</span><span className="ref">The whole valley</span></span>
        <span className="placecard-go">See {count}</span>
      </a>
    );
  }
  const e = pick.e;
  const name = (e?.n || pick.name).replace(/ \(.*\)$/, "");
  const body = (
    <>
      {e?.img ? <img className="placecard-img" src={thumb(e.img)} alt="" /> : <span className="placecard-img zoneimg" aria-hidden="true" />}
      <span className="placecard-txt">
        <span className="lab soft">{e ? kindLabel(e.c) : pick.layer}</span>
        <span className="d placecard-name">{name}</span>
        {e ? <Trust level={e.L} small /> : null}
      </span>
    </>
  );
  return e
    ? <a className="card tap placecard" href={href.entry(e.id)} aria-label={`Open ${name}`}>{body}<span className="placecard-go">Open</span></a>
    : <div className="card placecard" role="dialog" aria-label={name}>{body}<button className="placecard-go" onClick={onClose}>Close</button></div>;
}

/** Full credit lines for every dataset drawn on the map (shown on About). */
export function MapCredits() {
  const d = useAsync(loadMap, []);
  const tr = useAsync(loadTerrain, []);
  if (!d.data) return null;
  const lines = [TILE_ATTR.replace(/<[^>]+>/g, ""), ...(tr.data ? [tr.data.attribution] : []), ...new Set(d.data.layers.features.map((f) => f.properties.attribution).filter(Boolean) as string[])];
  return <ul className="ref" style={{ paddingLeft: 18, margin: "6px 0 0" }}>{lines.map((l) => <li key={l} style={{ marginTop: 4 }}>{l}</li>)}</ul>;
}
