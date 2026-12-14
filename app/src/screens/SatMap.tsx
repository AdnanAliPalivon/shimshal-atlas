import { useEffect, useMemo, useRef, useState } from "react";
import L from "leaflet";
import "leaflet/dist/leaflet.css";
import { thumb, useAsync, useIndex } from "@/lib/data";
import { kindLabel } from "@/lib/format";
import { href } from "@/lib/router";
import type { IndexEntry } from "@/lib/types";
import { Failed, Loading, Trust } from "@/ui/parts";

/* Satellite imagery: EOX Sentinel-2 cloudless. Outlines come only from named datasets
   (data/geojson/map-layers.geojson); pins only from catalogue coordinates. Nothing is drawn by hand. */
export const TILE_URL = "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg";
export const TILE_ATTR = 'Sentinel-2 cloudless 2016 by <a href="https://s2maps.eu" target="_blank" rel="noopener">EOX IT Services GmbH</a> (Contains modified Copernicus Sentinel data 2016)';
const MAX_ZOOM = 14;

type Point = { id: string; n: string; c: string; L: 1 | 2 | 3 | 4 | 5; lat: number; lon: number; p: string | null };
type Feature = { type: "Feature"; geometry: { type: string; coordinates: unknown }; properties: { layer: string; entry_id: string | null; name: string; source: string; attribution?: string; licence?: string } };
type MapData = { points: Point[]; layers: { features: Feature[] } };

let mapCache: Promise<MapData> | null = null;
const loadMap = (): Promise<MapData> => (mapCache ??= fetch("./data/map.json").then((r) => { if (!r.ok) throw new Error(`map ${r.status}`); return r.json(); }));

const LAYERS: { key: string; label: string; color: string; points?: string[]; shapes?: string[]; on: boolean }[] = [
  { key: "valley", label: "Valley", color: "#E8C27A", shapes: ["valley"], on: true },
  { key: "glacier", label: "Glaciers", color: "#BFE3F2", shapes: ["glacier"], points: ["glacier"], on: true },
  { key: "peak", label: "Peaks", color: "#FFFFFF", points: ["peak"], on: true },
  { key: "water", label: "Lakes & rivers", color: "#6FC3E8", shapes: ["lake", "river"], points: ["lake", "river"], on: false },
  { key: "pasture", label: "Pastures", color: "#A8D672", points: ["pasture"], on: true },
  { key: "pass", label: "Passes", color: "#F0A35E", points: ["pass"], on: false },
  { key: "settlement", label: "Settlements", color: "#F7E3B5", points: ["settlement"], on: true },
  { key: "fault", label: "Faults", color: "#E86F5A", shapes: ["fault"], on: false },
];

type Pick = { kind: "entry"; e: IndexEntry | null; p?: Point; name: string; layer: string; source?: string } | { kind: "valley"; source?: string };

export function SatMap() {
  const data = useAsync(loadMap, []);
  const idx = useIndex();
  const [on, setOn] = useState<Record<string, boolean>>(() => Object.fromEntries(LAYERS.map((l) => [l.key, l.on])));
  const [pick, setPick] = useState<Pick | null>(null);
  const box = useRef<HTMLDivElement>(null);
  const map = useRef<L.Map | null>(null);
  const groups = useRef<Record<string, L.LayerGroup>>({});

  const byId = useMemo(() => Object.fromEntries((idx.data?.entries || []).map((e) => [e.id, e])), [idx.data]);
  const available = useMemo(() => {
    if (!data.data) return new Set<string>();
    const have = new Set([...data.data.points.map((p) => p.c), ...data.data.layers.features.map((f) => f.properties.layer)]);
    return new Set(LAYERS.filter((l) => [...(l.points || []), ...(l.shapes || [])].some((k) => have.has(k))).map((l) => l.key));
  }, [data.data]);

  // build the map once the data is in
  useEffect(() => {
    if (!data.data || !idx.data || !box.current || map.current) return;
    const m = L.map(box.current, { zoomSnap: 0.25, zoomControl: false, attributionControl: true, maxZoom: MAX_ZOOM, minZoom: 8, worldCopyJump: false });
    map.current = m;
    L.tileLayer(TILE_URL, { maxZoom: MAX_ZOOM, maxNativeZoom: MAX_ZOOM, attribution: TILE_ATTR, crossOrigin: true }).addTo(m);
    const credits = new Set(data.data.layers.features.map((f) => f.properties.attribution).filter(Boolean) as string[]);
    credits.forEach((c) => m.attributionControl.addAttribution(c));
    L.control.zoom({ position: "bottomright" }).addTo(m);

    for (const l of LAYERS) {
      const g = L.layerGroup();
      for (const f of data.data.layers.features.filter((x) => l.shapes?.includes(x.properties.layer))) {
        const valley = f.properties.layer === "valley";
        const line = /LineString/.test(f.geometry.type);
        const shape = L.geoJSON(f as unknown as GeoJSON.Feature, {
          style: { color: l.color, weight: valley ? 2.5 : line ? 2.2 : 1.4, opacity: 0.95, fillColor: l.color, fillOpacity: valley ? 0.06 : 0.28, dashArray: valley ? "6 5" : undefined },
        });
        shape.on("click", (ev) => {
          L.DomEvent.stopPropagation(ev);
          if (valley) setPick({ kind: "valley", source: f.properties.source });
          else setPick({ kind: "entry", e: f.properties.entry_id ? byId[f.properties.entry_id] || null : null, name: f.properties.name, layer: l.label, source: f.properties.source });
        });
        shape.addTo(g);
      }
      for (const p of data.data.points.filter((x) => l.points?.includes(x.c))) {
        const rough = p.p && p.p !== "exact";
        const icon = L.divIcon({
          className: "",
          iconSize: [30, 30], iconAnchor: [15, 15],
          html: `<span class="pin pin-${p.c}${rough ? " rough" : ""}" style="--c:${l.color}"><i></i></span>`,
        });
        L.marker([p.lat, p.lon], { icon, title: p.n, keyboard: true, riseOnHover: true })
          .on("click", () => setPick({ kind: "entry", e: byId[p.id] || null, p, name: p.n, layer: l.label }))
          .addTo(g);
      }
      groups.current[l.key] = g;
    }
    const valley = data.data.layers.features.find((f) => f.properties.layer === "valley");
    const startPts = data.data.points.filter((p) => LAYERS.some((l) => l.on && l.points?.includes(p.c)));
    const bounds = valley ? L.geoJSON(valley as unknown as GeoJSON.Feature).getBounds() : L.latLngBounds(startPts.map((p) => [p.lat, p.lon] as [number, number]));
    m.invalidateSize();
    m.fitBounds(bounds, { padding: [24, 24] });
    requestAnimationFrame(() => { m.invalidateSize(); m.fitBounds(bounds, { padding: [24, 24] }); });
    m.setMaxBounds(L.latLngBounds([35.7, 74.4], [37.3, 76.5]));
    m.on("click", () => setPick(null));
    return () => { m.remove(); map.current = null; groups.current = {}; };
  }, [data.data, idx.data, byId]);

  // show or hide layers
  useEffect(() => {
    const m = map.current;
    if (!m) return;
    for (const l of LAYERS) {
      const g = groups.current[l.key];
      if (!g) continue;
      if (on[l.key] && !m.hasLayer(g)) g.addTo(m);
      if (!on[l.key] && m.hasLayer(g)) m.removeLayer(g);
    }
  }, [on, data.data, idx.data]);

  const err = data.error || idx.error;
  if (err) return <Failed error={err} />;
  if (!data.data || !idx.data) return <Loading label="Opening the map" />;

  return (
    <div className="satmap" data-noswipe>
      <div ref={box} className="satmap-canvas" role="application" aria-label="Satellite map of Shimshal" />
      <div className="satmap-top">
        <h1 className="d glass" style={{ fontSize: 20, padding: "8px 16px", borderRadius: 22, display: "inline-block" }}>Map</h1>
        <div className="chips" role="group" aria-label="Show on the map" style={{ marginTop: 10 }}>
          {LAYERS.filter((l) => available.has(l.key)).map((l) => (
            <button key={l.key} className="pill glass" aria-pressed={on[l.key]} onClick={() => setOn((o) => ({ ...o, [l.key]: !o[l.key] }))}
              style={{ flexShrink: 0, height: 34, fontSize: 13, display: "inline-flex", alignItems: "center", gap: 7, opacity: on[l.key] ? 1 : 0.62 }}>
              <span style={{ width: 9, height: 9, borderRadius: 5, background: on[l.key] ? l.color : "transparent", boxShadow: `0 0 0 1.5px ${l.color}` }} />{l.label}
            </button>
          ))}
        </div>
      </div>
      {pick && <Sheet pick={pick} onClose={() => setPick(null)} count={idx.data.entries.filter((e) => e.z.some((z) => /^Z[1-5]$/.test(z))).length} />}
    </div>
  );
}

function Sheet({ pick, onClose, count }: { pick: Pick; onClose: () => void; count: number }) {
  if (pick.kind === "valley") {
    return (
      <div className="satmap-sheet glass" role="dialog" aria-label="Shimshal">
        <button className="satmap-x" aria-label="Close" onClick={onClose}>×</button>
        <div className="lab soft">The valley</div>
        <div className="d" style={{ fontSize: 24, marginTop: 4 }}>Shimshal</div>
        <p className="small soft" style={{ marginTop: 4 }}>Everything whose records place it in Shimshal, by group.</p>
        <a className="primary" href={href.zone("all")} style={{ display: "flex", justifyContent: "center", marginTop: 12 }}>See all {count}</a>
        {pick.source && <p className="ref" style={{ marginTop: 8 }}>Outline: {pick.source}</p>}
      </div>
    );
  }
  const e = pick.e;
  const rough = pick.p?.p && pick.p.p !== "exact";
  return (
    <div className="satmap-sheet glass" role="dialog" aria-label={pick.name}>
      <button className="satmap-x" aria-label="Close" onClick={onClose}>×</button>
      <div style={{ display: "flex", gap: 14, alignItems: "center" }}>
        {e?.img && <img src={thumb(e.img)} alt="" style={{ width: 76, height: 76, borderRadius: 16, objectFit: "cover", flexShrink: 0 }} />}
        <div style={{ minWidth: 0 }}>
          <div className="lab soft">{e ? kindLabel(e.c) : pick.layer}</div>
          <div className="d" style={{ fontSize: 22, lineHeight: 1.1, marginTop: 3 }}>{e?.n || pick.name}</div>
          {e && <div style={{ marginTop: 6 }}><Trust level={e.L} small /></div>}
        </div>
      </div>
      {rough && <p className="ref" style={{ marginTop: 8 }}>Position is {pick.p!.p}: the sources give it only roughly.</p>}
      {pick.source && <p className="ref" style={{ marginTop: 6 }}>Outline: {pick.source}</p>}
      {e && <a className="primary" href={href.entry(e.id)} style={{ display: "flex", justifyContent: "center", marginTop: 12 }}>Open</a>}
    </div>
  );
}
