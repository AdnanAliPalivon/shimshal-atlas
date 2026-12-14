import { useRef, useState } from "react";
import type { Claim, Media } from "@/lib/types";
import { E } from "@/ui/parts";

/** Before/after satellite pictures in the hero, with a handle you drag sideways. */
export function Wipe({ a, b }: { a: Media; b: Media }) {
  const [x, setX] = useState(50);
  const box = useRef<HTMLDivElement>(null);
  const year = (m: Media) => (m.taken || "").match(/\b(19|20)\d{2}\b/)?.[0] || "";
  const move = (cx: number) => { const r = box.current!.getBoundingClientRect(); setX(Math.max(0, Math.min(100, ((cx - r.left) / r.width) * 100))); };
  return (
    <div ref={box} data-noswipe style={{ position: "absolute", inset: 0, touchAction: "pan-y", cursor: "ew-resize" }}
      onPointerDown={(ev) => { (ev.target as Element).setPointerCapture?.(ev.pointerId); move(ev.clientX); }}
      onPointerMove={(ev) => { if (ev.buttons || ev.pointerType === "touch") move(ev.clientX); }}>
      <img src={`./media/full/${b.id}.webp`} alt={`Satellite view, ${year(b)}`} className="cover" style={{ position: "absolute", inset: 0 }} />
      <img src={`./media/full/${a.id}.webp`} alt={`Satellite view, ${year(a)}`} className="cover" style={{ position: "absolute", inset: 0, clipPath: `inset(0 ${100 - x}% 0 0)` }} />
      <span className="glass lab wipe-tag" style={{ left: 14 }}>{year(a)}</span>
      <span className="glass lab wipe-tag" style={{ right: 14 }}>{year(b)}</span>
      <span style={{ position: "absolute", top: 0, bottom: 0, left: `${x}%`, width: 2, marginLeft: -1, background: "#fff", boxShadow: "0 0 12px rgba(0,0,0,.4)", pointerEvents: "none" }} />
      <input type="range" min={0} max={100} value={Math.round(x)} onChange={(ev) => setX(+ev.target.value)} aria-label={`Slide between ${year(a)} and ${year(b)}`} className="sr" />
      <span className="wipe-knob" style={{ left: `${x}%` }} aria-hidden="true">
        <svg width="22" height="14" viewBox="0 0 22 14" fill="none" stroke="#1A2428" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M7 2L2 7l5 5M15 2l5 5-5 5" /></svg>
      </span>
    </div>
  );
}

/* Glacier surge pages. Each fact and stop on the timeline names the catalogue claim it rests on;
   tapping it shows that claim's full statement. Only used where those claims exist. */
type Stop = { when: string; what: string; claim: string };
const SURGES: Record<string, { facts: [string, string, string][]; stops: Stop[] }> = {
  "SA-GLA-0001": {
    facts: [["Area", "~190 km²", "SA-GLA-0001/C2"], ["Flows", "North", "SA-GLA-0001/C19"], ["Surges", "~20 yrs", "SA-GLA-0001/C8"]],
    stops: [
      { when: "1800s", what: "First surges on record.", claim: "SA-GLA-0001/C8" },
      { when: "1979", what: "Ice raced over 5 km in a year.", claim: "SA-GLA-0001/C6" },
      { when: "1999", what: "Surged again and blocked the river.", claim: "SA-GLA-0001/C13" },
      { when: "2017", what: "Up to 5.2 km a year; a lake of 2 million m³ filled behind it.", claim: "SA-GLA-0001/C11" },
    ],
  },
};
export const hasSurge = (id: string) => id in SURGES;

export function SurgeFacts({ id, claims }: { id: string; claims: Record<string, Claim> }) {
  const s = SURGES[id];
  const [open, setOpen] = useState<string | null>(null);
  if (!s) return null;
  return (
    <>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 8 }}>
        {s.facts.filter(([, , c]) => claims[c]).map(([k, v, c], i) => (
          <button key={k} className="card tap" onClick={() => setOpen(open === c ? null : c)} aria-expanded={open === c}
            style={{ padding: "12px 12px 14px", border: 0, textAlign: "left", font: "inherit", color: "inherit", cursor: "pointer", animation: `up .8s ${E} ${0.08 * i}s both` }}>
            <div className="lab soft" style={{ fontSize: 10 }}>{k}</div>
            <div className="d countup" style={{ fontSize: 24, lineHeight: 1, marginTop: 6 }}>{v}</div>
          </button>
        ))}
      </div>
      {open && claims[open] && <p className="ref" style={{ marginTop: 8, lineHeight: 1.5, animation: `up .4s ${E} both` }}>{claims[open].statement}</p>}
    </>
  );
}

export function SurgeTimeline({ id, claims }: { id: string; claims: Record<string, Claim> }) {
  const s = SURGES[id];
  const [open, setOpen] = useState<number | null>(null);
  if (!s) return null;
  const stops = s.stops.filter((x) => claims[x.claim]);
  return (
    <section className="card" style={{ padding: 20, marginTop: 12 }}>
      <h2 className="d" style={{ fontSize: 24 }}>Surge after surge</h2>
      <p className="soft" style={{ fontSize: 14, marginTop: 4 }}>Quiet for years, then it races forward. Tap a year.</p>
      <div style={{ position: "relative", marginTop: 18, height: 54 }}>
        <span className="grow" style={{ position: "absolute", left: 8, right: 8, top: 10, height: 2, background: "var(--hair)" }} />
        {stops.map((x, i) => {
          const left = `calc(8px + ${(i / (stops.length - 1)) * 100}% - ${(i / (stops.length - 1)) * 16}px)`;
          return (
            <button key={x.when} onClick={() => setOpen(open === i ? null : i)} aria-expanded={open === i}
              style={{ position: "absolute", left, top: 0, transform: "translateX(-50%)", background: "none", border: 0, padding: 0, cursor: "pointer", color: "inherit", font: "inherit", textAlign: "center" }}>
              <span className="tdot" style={{ display: "block", margin: "0 auto", width: 22, height: 22, borderRadius: 11, background: open === i || (open === null && i === stops.length - 1) ? "var(--places)" : "var(--card)", border: "2px solid var(--places)", animationDelay: `${0.3 + i * 0.15}s` }} />
              <span className="d" style={{ display: "block", fontSize: 16, marginTop: 6 }}>{x.when}</span>
            </button>
          );
        })}
      </div>
      {(() => {
        const x = stops[open ?? stops.length - 1];
        return (
          <div key={x.when} style={{ marginTop: 10, animation: `up .4s ${E} both` }}>
            <p style={{ fontSize: 16, lineHeight: 1.45 }}><b>{x.when}.</b> {x.what}</p>
            <p className="ref" style={{ marginTop: 6 }}>{claims[x.claim].statement}</p>
          </div>
        );
      })()}
    </section>
  );
}

/** An old photograph of the place, from an expedition long ago. */
export function ThenCard({ m }: { m: Media }) {
  const year = (m.taken || "").match(/\b(18|19)\d{2}\b/)?.[0];
  return (
    <a className="card tap" href={`./media/full/${m.id}.webp`} target="_blank" rel="noopener" style={{ display: "block", marginTop: 12, overflow: "hidden", textDecoration: "none", color: "inherit" }}>
      <div style={{ position: "relative", height: 190 }}>
        <img src={`./media/full/${m.id}.webp`} alt="" className="cover" loading="lazy" style={{ filter: "sepia(.35)" }} />
        <span className="glass lab" style={{ position: "absolute", left: 12, top: 12, padding: "6px 10px", borderRadius: 12 }}>{year}</span>
      </div>
      <div style={{ padding: "12px 16px 16px" }}>
        <div className="d" style={{ fontSize: 20 }}>A hundred years ago</div>
        <p className="soft" style={{ fontSize: 14, marginTop: 4, lineHeight: 1.45 }}>{m.taken}.</p>
        <p className="ref" style={{ marginTop: 6 }}>{m.attribution}</p>
      </div>
    </a>
  );
}
