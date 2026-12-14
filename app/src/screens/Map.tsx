import { useState } from "react";
import { loadGroup, useAsync, useIndex } from "@/lib/data";
import { kindLabel } from "@/lib/format";
import { href } from "@/lib/router";
import type { Entry, GroupKey } from "@/lib/types";
import { BackButton, E, Failed, Loading, Trust, groupVar } from "@/ui/parts";

// Zone descriptions follow docs/SCOPE.md. Boundaries there are partly approximate; so is this drawing.
export const ZONES: { id: string; name: string; text: string; x: number; y: number; key: GroupKey }[] = [
  { id: "Z1", name: "Village and fields", text: "Shimshal's hamlets and irrigated fields, about 300 hectares at roughly 3,000–3,300 m. One crop a year.", x: 111, y: 214, key: "places" },
  { id: "Z2", name: "Shimshal Valley", text: "The Shimshal River from the Hunza confluence upstream past the village to the Khurdopin and Virjerab glacier snouts, with its side valleys.", x: 60, y: 196, key: "plants" },
  { id: "Z3", name: "Shimshal Pamir", text: "The high summer pastures around the Shimshal Pass, about 4,100–4,850 m, with the pass lakes and the herders' settlements.", x: 262, y: 92, key: "birds" },
  { id: "Z4", name: "Grazing lands beyond", text: "Pastures Shimshal herders use outside the valley and the Pamir, such as Ghujerav and the Braldu. Their edges need local checking.", x: 318, y: 176, key: "mammals" },
  { id: "Z5", name: "Mountains and glaciers", text: "Ice and rock whose meltwater reaches the valley: Khurdopin, Virjerab, Yazghil, Momhil, Malangutti and the peaks above them.", x: 190, y: 300, key: "rocks" },
];

export function MapScreen({ zone }: { zone?: string }) {
  const [z, setZ] = useState(zone && ZONES.some((x) => x.id === zone) ? zone : "Z1");
  const [mode, setMode] = useState<"zones" | "real">("zones");
  const idx = useIndex();
  if (idx.error) return <Failed error={idx.error} />;
  if (!idx.data) return <Loading />;
  const cur = ZONES.find((x) => x.id === z)!;
  const count = idx.data.entries.filter((e) => e.z.includes(z)).length;
  const op = (id: string) => (id === z ? 0.55 : 0.16);

  return (
    <>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))", paddingLeft: 20, paddingRight: 20 }}>
        <div><div className="lab soft">Map</div><h1 className="d" style={{ fontSize: 36, lineHeight: 1, marginTop: 6 }}>{mode === "zones" ? "The five zones" : "Named places"}</h1></div>
        <div role="radiogroup" aria-label="Map view" className="chips" style={{ marginTop: 12 }}>
          <button role="radio" aria-checked={mode === "zones"} className="pill" style={{ height: 34, fontSize: 13 }} onClick={() => setMode("zones")}>Five zones</button>
          <button role="radio" aria-checked={mode === "real"} className="pill" style={{ height: 34, fontSize: 13 }} onClick={() => setMode("real")}>Named places</button>
        </div>
      </header>

      {mode === "zones" ? (
        <>
          <div className="contour" style={{ position: "relative", margin: "16px 16px 0", aspectRatio: "358 / 380", borderRadius: 28, overflow: "hidden", boxShadow: "inset 0 0 0 1px var(--hair)" }}>
            <svg width="100%" height="100%" viewBox="0 0 358 380" style={{ position: "absolute", inset: 0 }} aria-hidden="true">
              <path d="M150 300 C170 260 210 250 240 290 C270 330 210 370 170 350 Z M250 250 C280 230 330 240 340 290 C330 330 280 320 260 300 Z" fill="var(--rocks)" opacity={op("Z5")} style={{ transition: "opacity .5s" }} />
              <path d="M230 60 C270 30 330 50 340 100 C340 140 290 150 250 130 C220 110 210 80 230 60 Z" fill="var(--birds)" opacity={op("Z3")} style={{ transition: "opacity .5s" }} />
              <path d="M300 150 C330 140 356 160 356 200 C350 240 320 230 300 210 Z M200 20 C230 0 260 10 250 40 C230 50 210 45 200 20 Z" fill="var(--mammals)" opacity={op("Z4")} style={{ transition: "opacity .5s" }} />
              <path d="M0 200 C40 180 80 210 120 205 C170 198 200 170 240 160 C270 150 300 170 320 160 L322 190 C290 200 270 185 240 192 C200 200 170 230 120 236 C80 240 40 222 0 232 Z" fill="var(--plants)" opacity={op("Z2")} style={{ transition: "opacity .5s" }} />
              <path d="M0 216 C40 200 80 226 120 220 C170 212 200 182 240 175 C270 168 300 178 322 172" fill="none" stroke="#5E9BB8" strokeWidth="2.5" strokeLinecap="round" />
              <circle cx="111" cy="214" r="16" fill="var(--places)" opacity={op("Z1")} style={{ transition: "opacity .5s" }} />
              <circle cx="111" cy="214" r="4" fill="#FFFFFF" />
              <text x="111" y="248" textAnchor="middle" fontSize="10" letterSpacing="1.4" fill="var(--ink)">SHIMSHAL</text>
              <text x="8" y="194" fontSize="9" letterSpacing="1.2" fill="var(--soft)">TO HUNZA</text>
            </svg>
            {ZONES.map((x) => (
              <button key={x.id} onClick={() => setZ(x.id)} aria-label={`Zone ${x.id.slice(1)}, ${x.name}`} aria-pressed={x.id === z}
                style={{ position: "absolute", left: `calc(${(x.x / 358) * 100}% - 22px)`, top: `calc(${(x.y / 380) * 100}% - 22px)`, width: 44, height: 44, borderRadius: 22, cursor: "pointer", fontWeight: 700, fontSize: 12, transition: `all .4s ${E}`,
                  ...(x.id === z ? { background: "var(--ink)", color: "var(--bg)", border: 0, transform: "scale(1.08)", boxShadow: "0 8px 20px rgba(0,0,0,.25)" } : { background: "var(--card)", color: "var(--ink)", border: "1px solid var(--hair)" }) }}>
                {x.id}
              </button>
            ))}
            <span className="tiny soft" style={{ position: "absolute", right: 14, bottom: 10, textAlign: "right" }}>Schematic, not to scale</span>
          </div>
          <div key={z} className="card" style={{ margin: "14px 16px 0", padding: "18px 20px", animation: `up .5s ${E} both` }}>
            <div className="lab" style={{ color: groupVar(cur.key) }}>Zone {cur.id.slice(1)}</div>
            <h2 className="d" style={{ fontSize: 26, marginTop: 6 }}>{cur.name}</h2>
            <p className="small soft" style={{ marginTop: 6, lineHeight: 1.5 }}>{cur.text}</p>
            <a href={href.zone(z)} className="link" style={{ display: "inline-block", marginTop: 12, fontSize: 15 }}>See the {count} entries recorded here ›</a>
          </div>
          <p className="tiny soft pad" style={{ marginTop: 12, paddingLeft: 20, paddingRight: 20 }}>Neighbouring Khunjerab National Park and the wider Karakoram give context only. Records from there never count as Shimshal evidence.</p>
        </>
      ) : <RealPlaces />}
    </>
  );
}

function RealPlaces() {
  const places = useAsync(() => loadGroup("places"), []);
  const [sel, setSel] = useState<string | null>(null);
  if (places.error) return <Failed error={places.error} />;
  if (!places.data) return <Loading />;
  const pts = Object.values(places.data).filter((e) => !e.sensitive && hasCoord(e)) as (Entry & { attributes: { coordinates: { lat: number; lon: number } } })[];
  const lats = pts.map((p) => p.attributes.coordinates.lat), lons = pts.map((p) => p.attributes.coordinates.lon);
  const [la0, la1, lo0, lo1] = [Math.min(...lats) - 0.03, Math.max(...lats) + 0.03, Math.min(...lons) - 0.04, Math.max(...lons) + 0.04];
  const W = 358, k = Math.cos(((la0 + la1) / 2) * Math.PI / 180);
  const H = Math.round((W * (la1 - la0)) / ((lo1 - lo0) * k));
  const xy = (lat: number, lon: number) => [((lon - lo0) / (lo1 - lo0)) * W, ((la1 - lat) / (la1 - la0)) * H];
  const s = pts.find((p) => p.id === sel);
  return (
    <>
      <div className="contour" style={{ position: "relative", margin: "16px 16px 0", aspectRatio: `${W} / ${H}`, borderRadius: 28, overflow: "hidden", boxShadow: "inset 0 0 0 1px var(--hair)" }}>
        <svg width="100%" height="100%" viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }} role="group" aria-label="Named places at their approximate positions">
          {pts.map((p) => {
            const [x, y] = xy(p.attributes.coordinates.lat, p.attributes.coordinates.lon);
            const on = p.id === sel;
            return (
              <g key={p.id} onClick={() => setSel(p.id)} style={{ cursor: "pointer" }} role="button" tabIndex={0} aria-label={p.names.english || p.id} onKeyDown={(ev) => ev.key === "Enter" && setSel(p.id)}>
                <circle cx={x} cy={y} r="14" fill="transparent" />
                <circle cx={x} cy={y} r={on ? 7 : 4.5} fill={CAT_COL[p.category] || "var(--places)"} stroke="var(--card)" strokeWidth="1.5" style={{ transition: "r .3s" }} />
              </g>
            );
          })}
        </svg>
        <span className="tiny soft" style={{ position: "absolute", left: 14, top: 10 }}>N ↑</span>
        <span className="tiny soft" style={{ position: "absolute", right: 14, bottom: 10, textAlign: "right" }}>Approximate positions</span>
      </div>
      <div className="chips pad" style={{ marginTop: 10, gap: 12, paddingLeft: 20 }}>
        {Object.entries(CAT_COL).filter(([c]) => pts.some((p) => p.category === c)).map(([c, col]) => <span key={c} className="tiny" style={{ display: "inline-flex", alignItems: "center", gap: 5, whiteSpace: "nowrap" }}><span className="dot" style={{ background: col }} />{kindLabel(c)}</span>)}
      </div>
      <div className="card" style={{ margin: "12px 16px 0", padding: "18px 20px", minHeight: 110 }} aria-live="polite">
        {s ? (
          <>
            <div className="lab soft">{kindLabel(s.category)}</div>
            <h2 className="d" style={{ fontSize: 26, marginTop: 6 }}>{s.names.english}</h2>
            <div style={{ marginTop: 6 }}><Trust level={s.level} small /></div>
            <a href={href.entry(s.id)} className="link" style={{ display: "inline-block", marginTop: 10 }}>Open ›</a>
          </>
        ) : <p className="soft">Tap a dot. {pts.length} named peaks, glaciers, passes, lakes, pastures and settlements are shown where the sources place them.</p>}
      </div>
    </>
  );
}
const CAT_COL: Record<string, string> = { peak: "var(--rocks)", glacier: "#5E9BB8", pass: "var(--mammals)", lake: "var(--birds)", pasture: "var(--plants)", settlement: "var(--places)", river: "#2E7FA6", valley: "var(--small)", route: "var(--soft)" };
function hasCoord(e: Entry) {
  const c = e.attributes.coordinates as { lat?: number; lon?: number } | undefined;
  return typeof c?.lat === "number" && typeof c?.lon === "number";
}

export function ZoneList({ zone }: { zone: string }) {
  const idx = useIndex();
  if (idx.error) return <Failed error={idx.error} />;
  if (!idx.data) return <Loading />;
  const z = ZONES.find((x) => x.id === zone);
  const list = idx.data.entries.filter((e) => e.z.includes(zone));
  const groups = idx.data.groups.filter((g) => list.some((e) => e.g === g.key));
  return (
    <>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}><BackButton to={href.map(zone)} /><span className="lab soft">Zone {zone.slice(1)}</span></div>
        <h1 className="d" style={{ fontSize: 34, lineHeight: 1.05, marginTop: 12 }}>{z?.name || zone}</h1>
        <p className="small soft" style={{ marginTop: 6 }}>{list.length} entries whose records place them here. Strongest evidence first.</p>
      </header>
      <div className="pad" style={{ marginTop: 8 }}>
        {groups.map((g) => (
          <div key={g.key} style={{ marginTop: 18 }}>
            <div className="lab" style={{ color: groupVar(g.key), padding: "0 4px" }}>{g.label}</div>
            <div className="card" style={{ marginTop: 8, overflow: "hidden" }}>
              {list.filter((e) => e.g === g.key).map((e) => (
                <a key={e.id} href={href.entry(e.id)} className="row">
                  <span className="dot" style={{ background: groupVar(e.g) }} />
                  <span style={{ flex: 1, minWidth: 0 }}><span className="d" style={{ display: "block", fontSize: 17 }}>{e.n}</span>{e.s && e.s !== e.n && <span className="di small soft">{e.s}</span>}</span>
                  <Trust level={e.L} small />
                </a>
              ))}
            </div>
          </div>
        ))}
      </div>
    </>
  );
}
