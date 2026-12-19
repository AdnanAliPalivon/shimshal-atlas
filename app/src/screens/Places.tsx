import { useState, type CSSProperties } from "react";
import { useAsync, useIndex, useMedia } from "@/lib/data";
import { href } from "@/lib/router";
import { usePersonal } from "@/lib/store";
import type { IndexEntry } from "@/lib/types";
import { loadMap, TILE_URL } from "@/screens/SatMap";
import { PLACE_SETS } from "@/lib/placeSets";
import { BackButton, E, Failed, Loading, Photo, Trust } from "@/ui/parts";

// Places & ice, grouped by kind. Places without a photo show their own satellite view.
const KINDS: { label: string; cats: string[] }[] = [
  { label: "Glaciers", cats: ["glacier"] },
  { label: "Peaks", cats: ["peak"] },
  { label: "Pastures", cats: ["pasture"] },
  { label: "Lakes & rivers", cats: ["lake", "river"] },
  { label: "Settlements", cats: ["settlement"] },
  { label: "Passes & routes", cats: ["pass", "route"] },
  { label: "Valleys & land", cats: ["valley", "ecozone"] },
];

export function Places({ set }: { set?: string }) {
  const idx = useIndex(), med = useMedia();
  const map = useAsync(loadMap, []);
  const p = usePersonal();
  const [kind, setKind] = useState<string | null>(null);
  const err = idx.error || med.error || map.error;
  if (err) return <Failed error={err} />;
  if (!idx.data || !med.data || !map.data) return <Loading />;
  const media = med.data;
  const ps = PLACE_SETS.find((x) => x.key === set);
  const all = idx.data.entries.filter((e) => e.g === "places" && (!ps || (ps.cats as readonly string[]).includes(e.c)));
  const where = Object.fromEntries(map.data.points.map((x) => [x.id, x]));
  const withPic = all.filter((e) => e.img && media[e.img] && media[e.img].kind === "photograph");
  const cover = withPic.find((e) => (ps ? e.id.startsWith(ps.cover) : e.c === "lake")) || withPic[0] || all.find((e) => e.img && media[e.img]);
  const rows = KINDS.map((k) => ({ ...k, list: all.filter((e) => k.cats.includes(e.c)) })).filter((k) => k.list.length);
  const shown = kind ? rows.filter((r) => r.label === kind) : rows;
  const met = all.filter((e) => p.met[e.id]).length;

  const card = (e: IndexEntry, i: number, wide = false) => {
    const m = e.img ? media[e.img] : undefined;
    const pt = where[e.id];
    return (
      <a key={e.id} href={href.entry(e.id)} className="tap placetile" style={{ width: wide ? "auto" : 150, animationDelay: `${0.05 * i}s` }}>
        {m ? <Photo m={m} alt="" /> : pt ? <SatThumb lat={pt.lat} lon={pt.lon} /> : <NoPhoto c={e.c} />}
        <span className="placetile-shade" />
        {!m && pt && <span className="glass placetile-tag">Satellite</span>}
        {p.met[e.id] && <span className="placetile-met" aria-label="Been here">✓</span>}
        <span className="placetile-txt">
          <span className="lab" style={{ fontSize: 9, opacity: 0.85 }}>{e.c === "ecozone" ? "Land" : e.c}</span>
          <span className="d" style={{ display: "block", fontSize: 19, lineHeight: 1.05, marginTop: 3 }}>{e.n.replace(/ \(.*\)$/, "")}</span>
          {e.L > 2 && <span style={{ display: "block", marginTop: 4, filter: "brightness(1.6)" }}><Trust level={e.L} small /></span>}
        </span>
      </a>
    );
  };

  return (
    <>
      <div className="hero" style={{ height: 300, background: "var(--bg)" }}>
        {cover?.img && <Photo m={media[cover.img]} alt="" priority style={{ animation: `settle 3s ${E} both` }} />}
        <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(0,0,0,.3),rgba(0,0,0,0) 40%,var(--bg))" }} />
        <span className="grain" />
        <div className="topbar"><BackButton to={href.home} onPhoto /></div>
        <div style={{ position: "absolute", left: 20, bottom: 18 }}>
          <div className="lab" style={{ color: "#fff", display: "flex", alignItems: "center", gap: 8, textShadow: "0 1px 8px rgba(0,0,0,.45)" }}><span className="dot" style={{ background: "var(--places)", boxShadow: "0 0 0 2px rgba(255,255,255,.7)" }} />{all.length} entries{met ? ` · ${met} visited` : ""}</div>
          <h1 className="d" style={{ fontSize: 44, lineHeight: 1, marginTop: 4 }}>{ps ? ps.label : "Places & ice"}</h1>
        </div>
      </div>
      <nav className="chips" aria-label="Kinds of place" style={{ padding: "4px 16px 0" }} data-noswipe>
        {[null, ...rows.map((r) => r.label)].map((k) => (
          <button key={k ?? "all"} className="pill" aria-pressed={kind === k} onClick={() => setKind(k)} style={{ flexShrink: 0, height: 36, fontSize: 13 }}>{k ?? "All"}</button>
        ))}
      </nav>
      {shown.map((r, ri) => (
        <section key={r.label} style={{ marginTop: 22, animation: `up .8s ${E} ${0.06 * ri}s both` }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", padding: "0 20px" }}>
            <h2 className="d" style={{ fontSize: 22 }}>{r.label}</h2>
            {!kind && <button className="link" style={{ fontSize: 13, background: "none", border: 0, cursor: "pointer", minHeight: 44, padding: "0 4px" }} onClick={() => { setKind(r.label); scrollTo({ top: 250, behavior: "smooth" }); }}>All {r.list.length} ›</button>}
          </div>
          {kind
            ? <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 10, padding: "12px 16px 0" }}>{r.list.map((e, i) => card(e, i, true))}</div>
            : <div className="hscroll" data-noswipe>{r.list.map((e, i) => card(e, i))}</div>}
        </section>
      ))}
      <p className="ref" style={{ margin: "18px 20px 40px" }}>Places without a photo show their view from space. Places of threatened animals are never shown.</p>
    </>
  );
}

/** A satellite picture centred on a point, made of three-by-three map tiles. */
export function SatThumb({ lat, lon, z = 13, style }: { lat: number; lon: number; z?: number; style?: CSSProperties }) {
  const n = 2 ** z;
  const x = ((lon + 180) / 360) * n, y = ((1 - Math.asinh(Math.tan((lat * Math.PI) / 180)) / Math.PI) / 2) * n;
  const tx = Math.floor(x), ty = Math.floor(y);
  const ox = (x - tx) * 256, oy = (y - ty) * 256; // point inside its tile
  const tiles = [];
  for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
    tiles.push(<img key={`${dx}${dy}`} alt="" loading="lazy" decoding="async" crossOrigin="anonymous"
      src={TILE_URL.replace("{z}", String(z)).replace("{x}", String(tx + dx)).replace("{y}", String(ty + dy))}
      style={{ position: "absolute", width: 256, height: 256, left: (dx + 1) * 256, top: (dy + 1) * 256 }} />);
  }
  return (
    <span style={{ position: "absolute", inset: 0, overflow: "hidden", background: "#2a3234", ...style }} aria-hidden="true">
      <span style={{ position: "absolute", left: "50%", top: "50%", width: 768, height: 768, transform: `translate(${-256 - ox}px, ${-256 - oy}px)` }}>{tiles}</span>
      <span style={{ position: "absolute", left: "50%", top: "50%", width: 10, height: 10, margin: -5, borderRadius: 5, background: "#FFD98A", boxShadow: "0 0 0 2px rgba(0,0,0,.4)" }} />
    </span>
  );
}

const GLYPH: Record<string, string> = {
  pasture: "M2 20c3-4 5-4 8 0M8 20c3-5 6-5 9 0M14 20c2-3 5-3 8 0M6 12c0-3 2-5 4-6M12 13c0-4 2-6 5-7",
  pass: "M2 19l7-11 3 4 3-4 7 11M9 8l3 4 3-4",
  settlement: "M4 20v-8l6-5 6 5v8M10 20v-5h4v5M16 12l4 3v5",
  route: "M4 20c4-2 2-6 6-8s6 2 10-6M4 20h.01M20 6h.01",
  valley: "M2 7l6 12h8l6-12M8 19c2-3 6-3 8 0",
  ecozone: "M12 3v18M5 10l7-7 7 7M7 15l5-5 5 5",
  river: "M3 6c3 0 3 3 6 3s3-3 6-3 3 3 6 3M3 14c3 0 3 3 6 3s3-3 6-3 3 3 6 3",
  lake: "M3 14c3 0 3 3 6 3s3-3 6-3 3 3 6 3M6 10a6 3 0 0 1 12 0",
  peak: "M2 20l7-13 4 6 3-4 6 11z",
  glacier: "M2 20l7-13 4 6 3-4 6 11zM9 7l2 4-2-1-2 1z",
};
/** Calm stand-in when a place has neither a photo nor a position. */
function NoPhoto({ c }: { c: string }) {
  return (
    <span className="contour" style={{ position: "absolute", inset: 0, backgroundColor: "color-mix(in srgb, var(--places) 55%, #0B1D20)", display: "grid", placeItems: "center" }} aria-hidden="true">
      <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="1.1" strokeLinecap="round" strokeLinejoin="round" style={{ opacity: 0.35, marginBottom: 40 }}><path d={GLYPH[c] || GLYPH.peak} /></svg>
    </span>
  );
}
