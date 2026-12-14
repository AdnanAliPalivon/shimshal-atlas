import { useState, type ReactNode } from "react";
import { clean, mohsRange, num } from "@/lib/format";
import type { Entry } from "@/lib/types";
import { Altitude, CountUp, groupVar } from "@/ui/parts";

/* "At a glance": picture cards built only from numbers and words already in the catalogue entry.
   Each card quotes the exact phrase it was drawn from. */
const RANGE = /(\d+(?:\.\d+)?)\s*(?:[-–]|to)\s*(\d+(?:\.\d+)?)\s*(mm|cm|m|kg|g)\b/;
const SINGLE = /(?:about|c\.|up to|to)?\s*(\d+(?:\.\d+)?)\s*(mm|cm|m|kg|g)\b/;
const toCm = (v: number, u: string) => (u === "mm" ? v / 10 : u === "m" ? v * 100 : v);
const toKg = (v: number, u: string) => (u === "g" ? v / 1000 : v);

/** The part of a sentence (between ; or .) that holds a match, so the card can show its own wording. */
function clause(text: string, re: RegExp) {
  return text.split(/;|\.\s/).map((s) => s.trim()).find((s) => re.test(s)) || "";
}
function measure(text: string, units: string[]) {
  const c = clause(text, RANGE) || clause(text, SINGLE);
  const r = c.match(RANGE), s = c.match(SINGLE);
  if (r && units.includes(r[3])) return { lo: +r[1], hi: +r[2], u: r[3], big: `${r[1]}–${r[2]} ${r[3]}`, phrase: c };
  if (s && units.includes(s[2])) return { lo: +s[1], hi: +s[1], u: s[2], big: `${s[1]} ${s[2]}`, phrase: c };
  return null;
}

type Card = { lab: string; big: string; sub?: string; art: ReactNode; full?: string };
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const FULL = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"];

function monthsIn(text: string): Set<number> {
  const t = text.toLowerCase(), out = new Set<number>();
  const idx = (w: string) => FULL.findIndex((m) => m.startsWith(w.slice(0, 3)));
  const re = /\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b(?:\s*(?:[-–]|to)\s*\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b)?/g;
  for (const m of t.matchAll(re)) {
    const a = idx(m[1]), b = m[2] ? idx(m[2]) : a;
    for (let i = a; ; i = (i + 1) % 12) { out.add(i); if (i === b) break; }
  }
  return out;
}

export function Glance({ e }: { e: Entry }) {
  const a = e.attributes;
  const col = groupVar(e.group);
  const cards: Card[] = [];
  const str = (k: string) => (typeof a[k] === "string" ? (a[k] as string) : "");

  if (e.group === "rocks") {
    const r = mohsRange(a.mohs);
    if (r) cards.push({ lab: "Hardness", big: r[0] === r[1] ? String(r[0]) : `${r[0]}–${r[1]}`, sub: "on the Mohs scale of 1 to 10", art: <MohsMini r={r} /> });
    if (a.formula) cards.push({ lab: "Made of", big: String(a.formula), sub: "chemical formula", art: <Crystal /> });
    if (a.lustre) cards.push({ lab: "Shine", big: clean(String(a.lustre)).split(/[;,(]/)[0], art: <Shine /> });
  } else if (e.group === "places") {
    const el = a.elevation_m as { value?: number; min?: number; max?: number } | undefined;
    if (el?.value) cards.push({ lab: "Height", big: `${num(el.value)} m`, sub: "above sea level", art: <Peak h={el.value} /> });
    const ms = (a.measurements as { quantity: string; value: number; unit: string; date_measured?: string }[] | undefined) || [];
    for (const m of ms.slice(0, el?.value ? 3 : 4)) {
      const u = m.unit.replace("km2", "km²");
      cards.push({ lab: m.quantity.replace(/\s*\(.*\)/, ""), big: `${num(m.value)} ${u}`, sub: m.date_measured ? `measured ${m.date_measured}` : undefined, art: /km²/.test(u) ? <Area /> : <Ruler /> });
    }
  } else {
    const size = measure(str("size"), ["mm", "cm", "m"]);
    if (size) {
      const shoulder = /shoulder|height/i.test(size.phrase);
      cards.push({ full: str("size"), lab: shoulder ? "Height" : "Size", big: size.big, sub: size.phrase.replace(size.big, "").replace(/\s+/g, " ").trim().replace(/^[,;]\s*/, "") || undefined,
        art: shoulder ? <VsPerson cm={toCm(size.hi, size.u)} col={col} /> : <LengthBar cm={toCm(size.hi, size.u)} col={col} wingspan={wing(str("size"))} /> });
    }
    const w = measure(str("weight"), ["kg", "g"]);
    if (w) cards.push({ full: str("weight"), lab: "Weight", big: w.big, sub: w.phrase.replace(w.big, "").replace(/\s+/g, " ").trim() || undefined, art: <Gauge kg={toKg(w.hi, w.u)} /> });
    const el = a.elevation_m as { min?: number; max?: number } | undefined;
    if (typeof el?.min === "number" && typeof el?.max === "number") cards.push({ lab: "Lives at", big: `${num(el.min)}–${num(el.max)} m`, sub: "Shimshal village is at 3,078 m", art: <div style={{ width: "100%" }}><Altitude lo={el.min} hi={el.max} colour={col} /></div> });
    const fl = monthsIn(str("flowering"));
    if (fl.size) cards.push({ full: str("flowering"), lab: "Flowers", big: str("flowering").replace(/\s*\(.*\)\s*$/, "").split(/[;.]/)[0], art: <Months on={fl} col={col} /> });
    if (cards.length < 4 && typeof a.life_form === "string") cards.push({ lab: "Life form", big: a.life_form.split(/[;(]/)[0], art: <Leaf col={col} /> });
    if (cards.length < 4 && e.taxonomy?.family) cards.push({ lab: "Family", big: String(e.taxonomy.family), art: <Tree col={col} /> });
  }
  if (!cards.length) return null;
  return (
    <section style={{ marginTop: 22 }}>
      <h2 className="d" style={{ fontSize: 24, padding: "0 4px" }}>At a glance</h2>
      <div style={{ display: "grid", gridTemplateColumns: cards.length === 1 ? "1fr" : "1fr 1fr", gap: 10, marginTop: 12 }}>
        {cards.slice(0, 4).map((c, i) => <GlanceCard key={c.lab + i} c={c} i={i} />)}
      </div>
    </section>
  );
}

function GlanceCard({ c, i }: { c: Card; i: number }) {
  const [open, setOpen] = useState(false);
  const body = (
    <>
      <div className="lab soft" style={{ fontSize: 10 }}>{c.lab}</div>
      <div style={{ height: 64, display: "flex", alignItems: "flex-end", marginTop: 8 }}>{c.art}</div>
      <div className="d" style={{ fontSize: c.big.length > 16 ? 17 : 22, lineHeight: 1.05, marginTop: 8, overflowWrap: "anywhere" }}><CountUp text={c.big} /></div>
      {open && c.full ? <div style={{ marginTop: 6, fontSize: 13, lineHeight: 1.4 }}>{clean(c.full)}</div>
        : c.sub && clean(c.sub) && <div className="soft" style={{ marginTop: 4, fontSize: 11.5 }}>{clean(c.sub).length > 70 ? clean(c.sub).slice(0, 68) + "…" : clean(c.sub)}</div>}
    </>
  );
  const st = { padding: 14, animation: `up .8s cubic-bezier(.2,.8,.2,1) ${0.08 * i}s both`, minWidth: 0, textAlign: "left" as const, width: "100%", border: 0, color: "inherit", font: "inherit" };
  return c.full ? <button className="card tap" style={{ ...st, cursor: "pointer" }} aria-expanded={open} onClick={() => setOpen(!open)}>{body}</button> : <div className="card" style={st}>{body}</div>;
}

function wing(text: string) {
  const c = clause(text, /wingspan/i);
  const m = c.match(RANGE) || c.match(SINGLE);
  if (!m) return null;
  return RANGE.test(c) ? toCm(+m[2], m[3]) : toCm(+m[1], m[2]);
}

/* ---------- small pieces of art; all scales are drawn from the numbers above ---------- */
function VsPerson({ cm, col }: { cm: number; col: string }) {
  const H = 62, person = 170, max = Math.max(person, cm);
  const ph = (person / max) * H, ah = (cm / max) * H;
  return (
    <svg width="80" height="64" viewBox="0 0 80 64" aria-hidden="true">
      <g transform={`translate(6 ${64 - ph}) scale(${ph / 62})`} fill="var(--soft)" opacity=".55"><circle cx="9" cy="5" r="5" /><path d="M3 12h12l-1 22h-3l-1 28H8L7 34H4z" /></g>
      <rect x="40" y={64 - ah} width="24" height={ah} rx="6" fill={col} className="growup" />
      <text x="70" y="62" fontSize="8" fill="var(--soft)">↕</text>
    </svg>
  );
}
function LengthBar({ cm, col, wingspan }: { cm: number; col: string; wingspan: number | null }) {
  const max = Math.max(cm, wingspan || 0, 30), W = 120;
  return (
    <svg width="100%" height="60" viewBox="0 0 130 60" preserveAspectRatio="xMinYMax meet" aria-hidden="true">
      <path d={`M0 52 H${W}`} stroke="var(--hair)" strokeWidth="2" />
      {Array.from({ length: 7 }, (_, i) => <path key={i} d={`M${(i * W) / 6} 48 V56`} stroke="var(--hair)" strokeWidth="1.5" />)}
      <rect x="0" y="30" width={(cm / max) * W} height="10" rx="5" fill={col} className="grow" />
      {wingspan && <rect x="0" y="12" width={(wingspan / max) * W} height="10" rx="5" fill={col} opacity=".4" className="grow" />}
      {wingspan && <text x="2" y="9" fontSize="8" fill="var(--soft)">wings</text>}
    </svg>
  );
}
function Gauge({ kg }: { kg: number }) {
  // logarithmic dial from 10 g to 1,000 kg
  const f = Math.min(1, Math.max(0, (Math.log10(kg) + 2) / 5));
  const ang = -90 + f * 180;
  return (
    <svg width="80" height="56" viewBox="0 0 80 56" aria-hidden="true">
      <path d="M8 50a32 32 0 0 1 64 0" fill="none" stroke="var(--hair)" strokeWidth="7" strokeLinecap="round" />
      <path d="M8 50a32 32 0 0 1 64 0" fill="none" stroke="var(--gold)" strokeWidth="7" strokeLinecap="round" pathLength="100" strokeDasharray={`${f * 100} 100`} className="dash" />
      <g style={{ transformOrigin: "40px 50px", transform: `rotate(${ang}deg)` }} className="needle"><path d="M40 50V22" stroke="var(--ink)" strokeWidth="2" strokeLinecap="round" /></g>
      <circle cx="40" cy="50" r="4" fill="var(--ink)" />
    </svg>
  );
}
function Months({ on, col }: { on: Set<number>; col: string }) {
  return (
    <div style={{ display: "grid", gridTemplateColumns: "repeat(12, 1fr)", gap: 2, width: "100%", alignItems: "end" }} aria-hidden="true">
      {MONTHS.map((m, i) => (
        <div key={m} style={{ textAlign: "center" }}>
          <div className="growup" style={{ height: on.has(i) ? 36 : 8, borderRadius: 3, background: on.has(i) ? col : "var(--hair)", animationDelay: `${i * 0.04}s` }} />
          <div style={{ fontSize: 7, color: "var(--soft)", marginTop: 3 }}>{m[0]}</div>
        </div>
      ))}
    </div>
  );
}
function MohsMini({ r }: { r: [number, number] }) {
  return (
    <svg width="100%" height="40" viewBox="0 0 130 40" preserveAspectRatio="xMinYMax meet" aria-hidden="true">
      <rect x="0" y="16" width="130" height="6" rx="3" fill="var(--hair)" />
      <rect x={((r[0] - 1) / 9) * 130} y="16" width={Math.max(6, ((r[1] - r[0]) / 9) * 130)} height="6" rx="3" fill="var(--rocks)" className="grow" />
      {[1, 4, 7, 10].map((n) => <text key={n} x={((n - 1) / 9) * 126 + 1} y="36" fontSize="8" fill="var(--soft)">{n}</text>)}
    </svg>
  );
}
const Crystal = () => <svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="var(--rocks)" strokeWidth="1.2" aria-hidden="true"><path d="M12 2l7 5v10l-7 5-7-5V7z M12 2v20 M5 7l14 10 M19 7L5 17" /></svg>;
const Shine = () => <svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" strokeWidth="1.2" aria-hidden="true" className="breathe"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6" /><circle cx="12" cy="12" r="2.5" /></svg>;
const Peak = ({ h }: { h: number }) => <svg width="80" height="60" viewBox="0 0 80 60" aria-hidden="true"><path d={`M0 60 L${40 - 10} ${60 - Math.min(56, (h / 8000) * 56) + 10} L40 ${60 - Math.min(56, (h / 8000) * 56)} L56 ${60 - (h / 8000) * 30} L80 60Z`} fill="var(--places)" opacity=".85" className="growup" /><path d="M0 60 H80" stroke="var(--hair)" /><text x="2" y="10" fontSize="8" fill="var(--soft)">8,000 m</text><path d="M0 4 H80" stroke="var(--hair)" strokeDasharray="2 3" /></svg>;
const Area = () => <svg width="60" height="56" viewBox="0 0 24 24" fill="none" stroke="var(--places)" strokeWidth="1.2" aria-hidden="true"><path d="M4 8l5-4 7 2 4 6-3 7-8 1-5-5z" fill="color-mix(in srgb, var(--places) 18%, transparent)" /></svg>;
const Ruler = () => <svg width="70" height="30" viewBox="0 0 70 30" aria-hidden="true"><rect x="1" y="8" width="68" height="14" rx="3" fill="none" stroke="var(--places)" />{Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${8 + i * 7} 8v${i % 2 ? 4 : 7}`} stroke="var(--places)" />)}</svg>;
const Leaf = ({ col }: { col: string }) => <svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="1.3" aria-hidden="true"><path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14zM5 19l7-7" /></svg>;
const Tree = ({ col }: { col: string }) => <svg width="56" height="52" viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="1.3" aria-hidden="true"><path d="M12 21V11M12 11L6 5M12 11l6-6M12 15l-4-3M12 15l4-3" /><circle cx="6" cy="5" r="1.5" /><circle cx="18" cy="5" r="1.5" /><circle cx="8" cy="12" r="1.2" /><circle cx="16" cy="12" r="1.2" /></svg>;
