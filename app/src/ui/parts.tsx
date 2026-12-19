import { Component, useEffect, useState, type CSSProperties, type ReactNode } from "react";
import { t } from "@/strings/en";
import { back, href, useRoute } from "@/lib/router";
import { full, thumb } from "@/lib/data";
import type { GroupKey, Level, Media } from "@/lib/types";

export const E = "cubic-bezier(.2,.8,.2,1)";
/** True while the reader has asked the system to reduce motion; follows the setting live. */
export function useReducedMotion() {
  const q = typeof matchMedia !== "undefined" ? matchMedia("(prefers-reduced-motion: reduce)") : null;
  const [rm, setRm] = useState(!!q?.matches);
  useEffect(() => { if (!q) return; const on = () => setRm(q.matches); q.addEventListener("change", on); return () => q.removeEventListener("change", on); }, []);
  return rm;
}
export const upAt = (i: number, base = 0): CSSProperties => ({ animation: `up .9s ${E} ${(base + 0.07 * i).toFixed(2)}s both` });
export const groupVar = (g: GroupKey | string) => `var(--${g})`;

const ICONS = {
  back: "M15 5l-7 7 7 7",
  search: "M11 4a7 7 0 100 14 7 7 0 000-14z M20 20l-3.5-3.5",
  explore: "M3 11l9-7 9 7v9h-6v-6H9v6H3z",
  map: "M9 4l6 2 6-2v16l-6 2-6-2-6 2V6z M9 4v16 M15 6v16",
  learn: "M12 3l10 5-10 5L2 8z M6 10v6c3 3 9 3 12 0v-6",
  finds: "M12 21s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 11c0 5.5-7 10-7 10z",
  next: "M9 5l7 7-7 7",
  close: "M6 6l12 12M18 6L6 18",
  lock: "M5 11h14v9H5z M8 11V8a4 4 0 018 0v3",
  info: "M12 3a9 9 0 100 18 9 9 0 000-18z M12 8v5 M12 16h.01",
  moon: "M20 14.5A8 8 0 019.5 4 8 8 0 1020 14.5z",
  sun: "M12 7a5 5 0 100 10 5 5 0 000-10z M12 1v2 M12 21v2 M4.2 4.2l1.4 1.4 M18.4 18.4l1.4 1.4 M1 12h2 M21 12h2 M4.2 19.8l1.4-1.4 M18.4 5.6l1.4-1.4",
  bookmark: "M6 3h12v18l-6-4-6 4z",
  ext: "M14 4h6v6 M20 4l-9 9 M18 14v6H4V6h6",
};
export function Icon({ name, size = 18, stroke = 1.6 }: { name: keyof typeof ICONS; size?: number; stroke?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={stroke} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d={ICONS[name]} />
    </svg>
  );
}

/** Five dots and a plain word. Dots fill from the left as evidence gets stronger. */
export function Trust({ level, small }: { level: Level; small?: boolean }) {
  const col = level <= 2 ? "var(--juniper)" : level === 3 ? "var(--goldText)" : "var(--soft)";
  return (
    <span style={{ display: "inline-flex", alignItems: "center", gap: 7, fontSize: small ? 11 : 12, fontWeight: 600, letterSpacing: ".02em", color: col, whiteSpace: "nowrap" }}>
      <span style={{ display: "inline-flex", gap: 3 }} aria-hidden="true">
        {[1, 2, 3, 4, 5].map((i) => (
          <span key={i} className={i <= 6 - level ? "tdot fill" : "tdot"} style={{ width: 5, height: 5, borderRadius: 3, background: i <= 6 - level ? col : "var(--hair)", animationDelay: `${0.3 + i * 0.14}s` }} />
        ))}
      </span>
      {t.level[level]}
      <span className="sr"> (evidence level {level} of 5)</span>
    </span>
  );
}

export function Ring({ value, total, size = 40, label }: { value: number; total: number; size?: number; label: string }) {
  const r = size / 2 - 3, c = 2 * Math.PI * r, pct = total ? Math.min(1, value / total) : 0;
  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} role="img" aria-label={label}>
      <circle cx={size / 2} cy={size / 2} r={r} fill="rgba(255,255,255,.18)" stroke="rgba(255,255,255,.35)" strokeWidth="2" />
      <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="#FFFFFF" strokeWidth="2.4" strokeLinecap="round" strokeDasharray={c} strokeDashoffset={c * (1 - pct)}
        transform={`rotate(-90 ${size / 2} ${size / 2})`} style={{ ["--c" as string]: c, animation: `ring 1.6s ${E} .5s both` } as CSSProperties} />
      <text x={size / 2} y={size / 2 + 4} textAnchor="middle" fontSize="11" fontWeight="700" fill="#FFFFFF">{value}</text>
    </svg>
  );
}

const VILLAGE_M = 3078; // lowest point of the 2010 survey transect at Shimshal village (S-FAU-0500)
export const altMax = (hi: number) => (hi > 6000 ? 8000 : 6000);
export function Altitude({ lo, hi, colour, width = 300 }: { lo: number; hi: number; colour: string; width?: number }) {
  const max = altMax(hi), w = width, x0 = (w * Math.max(0, lo)) / max, x1 = (w * Math.min(max, hi)) / max, vx = (w * VILLAGE_M) / max;
  const P = `M0 40 L${w * 0.16} 35 L${w * 0.3} 30 L${w * 0.44} 24 L${w * 0.56} 16 L${w * 0.66} 20 L${w * 0.78} 8 L${w * 0.88} 13 L${w} 3 L${w} 40 Z`;
  const id = `alt${lo}-${hi}`;
  return (
    <svg width="100%" height="44" viewBox={`0 0 ${w} 44`} preserveAspectRatio="none" role="img" aria-label={`From ${lo.toLocaleString("en")} to ${hi.toLocaleString("en")} metres`}>
      <defs>
        <clipPath id={`m${id}`}><path d={P} /></clipPath>
        <linearGradient id={`g${id}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={colour} /><stop offset="1" stopColor={colour} stopOpacity=".55" /></linearGradient>
      </defs>
      <path d={P} fill="var(--mist)" />
      <rect x={x0} y="0" width={Math.max(2, x1 - x0)} height="44" fill={`url(#g${id})`} clipPath={`url(#m${id})`} style={{ animation: `fill 1.4s ${E} .3s both` }} />
      <line x1={vx} y1="0" x2={vx} y2="40" stroke="var(--ink)" strokeWidth=".8" strokeDasharray="2 3" />
    </svg>
  );
}
export function AltitudeScale({ hi }: { hi: number }) {
  const max = altMax(hi);
  return (
    <div style={{ position: "relative", height: 16, fontSize: 11, letterSpacing: ".04em", color: "var(--soft)", marginTop: 4 }}>
      <span style={{ position: "absolute", left: 0 }}>0 m</span>
      <span style={{ position: "absolute", left: `${(VILLAGE_M / max) * 100}%`, paddingLeft: 4, borderLeft: "1px dashed var(--ink)", lineHeight: 1.2 }}>village</span>
      <span style={{ position: "absolute", right: 0 }}>{max.toLocaleString("en")} m</span>
    </div>
  );
}

/** Back control. On photo heroes it sits in the fixed top bar; elsewhere it floats on its own
 * and leaves a same-size gap in the layout, so it never scrolls out of reach. */
export function BackButton({ to, onPhoto, label = t.back }: { to: string; onPhoto?: boolean; label?: string }) {
  const btn = (cls: string) => (
    <button type="button" aria-label={label} onClick={() => back(to)} className={`iconbtn glass ${cls}`}>
      <Icon name="back" />
    </button>
  );
  if (onPhoto) return btn("");
  return <><span aria-hidden="true" style={{ width: 44, height: 44, flexShrink: 0, display: "inline-block" }} />{btn("floatback")}</>;
}

export function TabBar() {
  const r = useRoute();
  const on = (n: string) => (n === "explore" ? ["home", "search", "group", "entry"].includes(r.name) : n === "map" ? ["map", "zone"].includes(r.name) : n === "learn" ? ["learn", "topic", "quiz"].includes(r.name) : ["finds", "about"].includes(r.name));
  const items: [string, string, keyof typeof ICONS, string][] = [
    ["explore", href.home, "explore", t.tabs.explore], ["map", href.map(), "map", t.tabs.map], ["learn", href.learn, "learn", t.tabs.learn], ["finds", href.finds, "finds", t.tabs.finds],
  ];
  return (
    <nav aria-label="Main" className="tabbar glass">
      {items.map(([k, h, ic, label]) => (
        <a key={k} href={h} aria-current={on(k) ? "page" : undefined}><Icon name={ic} size={22} stroke={on(k) ? 1.9 : 1.5} />{label}</a>
      ))}
    </nav>
  );
}

/** A catalogue photo with its credit. Thumbnail first, full size on top once loaded. */
export function Photo({ m, alt, style, className, priority, position }: { m: Media; alt: string; style?: CSSProperties; className?: string; priority?: boolean; position?: string }) {
  const [loaded, setLoaded] = useState(false);
  const s: CSSProperties = { objectPosition: position || "50% 50%", ...style };
  return (
    <>
      <img src={thumb(m.id)} alt="" aria-hidden="true" loading={priority ? "eager" : "lazy"} decoding="async" className={className || "cover"} style={{ ...s, filter: "blur(6px)", transform: "scale(1.04)" }} />
      <img src={full(m.id)} alt={alt} className={className || "cover"} loading={priority ? "eager" : "lazy"} decoding="async" onLoad={() => setLoaded(true)}
        style={{ ...s, opacity: loaded ? 1 : 0, transition: "opacity .6s ease" }} />
    </>
  );
}
export function Thumb({ m, alt = "", style }: { m: Media; alt?: string; style?: CSSProperties }) {
  const [on, setOn] = useState(false);
  return <img src={thumb(m.id)} alt={alt} loading="lazy" decoding="async" className={`cover thumbfade${on ? " in" : ""}`} style={style}
    ref={(el) => { if (el?.complete && el.naturalWidth && !on) setOn(true); }} onLoad={() => setOn(true)} onError={() => setOn(true)} />;
}
export function credit(m: Media) {
  return `${m.creator} · ${m.license}${m.inShimshal ? "" : " · not from Shimshal"}`;
}

export function Section({ title, children, kicker, style }: { title?: ReactNode; kicker?: ReactNode; children: ReactNode; style?: CSSProperties }) {
  return (
    <section className="card" style={{ padding: 20, marginTop: 12, ...style }}>
      {kicker && <div className="lab soft">{kicker}</div>}
      {title && <h2 className="d" style={{ fontSize: 24, lineHeight: 1.15, marginTop: kicker ? 6 : 0 }}>{title}</h2>}
      <div style={{ marginTop: title ? 8 : 0 }}>{children}</div>
    </section>
  );
}

export function Loading({ label = "Opening the atlas" }: { label?: string }) {
  // a page-shaped placeholder: photo, title, a few lines, so the layout doesn't jump when content arrives
  return (
    <div role="status" aria-label={`${label}…`}>
      <div className="skel" style={{ height: 300, borderRadius: 0 }} />
      <div className="pad24" style={{ marginTop: -36, position: "relative" }}>
        <div className="skel" style={{ height: 12, width: 110, borderRadius: 6 }} />
        <div className="skel" style={{ height: 34, width: "72%", marginTop: 14, borderRadius: 10 }} />
        <div className="skel" style={{ height: 120, marginTop: 22, borderRadius: 24 }} />
        <div className="skel" style={{ height: 14, width: "92%", marginTop: 18, borderRadius: 7 }} />
        <div className="skel" style={{ height: 14, width: "80%", marginTop: 10, borderRadius: 7 }} />
      </div>
    </div>
  );
}
/** Plain words for what went wrong; the technical message goes to the console only. */
function why(error: Error) {
  if (/not found|no such|^no entry|unknown group|404/i.test(error.message)) return { title: "We couldn't find that page.", text: "It may have moved. Try Search, or start again from Explore." };
  if (typeof navigator !== "undefined" && !navigator.onLine || /fetch|network|load failed/i.test(error.message)) return { title: "You seem to be offline.", text: "Pages you have opened before still work. This one needs a connection the first time." };
  return { title: "This page didn't load.", text: "Something went wrong on our side. Trying again usually helps." };
}
export function Failed({ error }: { error: Error }) {
  useEffect(() => { console.error(error); }, [error]);
  const w = why(error);
  return (
    <div className="pad24" style={{ paddingTop: 120 }} role="alert">
      <div className="d" style={{ fontSize: 26 }}>{w.title}</div>
      <p className="soft" style={{ marginTop: 8 }}>{w.text}</p>
      <div style={{ display: "flex", gap: 10, marginTop: 18, flexWrap: "wrap" }}>
        <button className="primary" style={{ height: 48 }} onClick={() => location.reload()}>Try again</button>
        <a className="secondary" href={href.search()} style={{ display: "inline-flex", alignItems: "center", textDecoration: "none" }}>Search</a>
      </div>
      <a className="link" href={href.home} style={{ display: "inline-flex", alignItems: "center", minHeight: 44, marginTop: 6 }}>Go to Explore</a>
    </div>
  );
}

/** Keeps one broken screen from blanking the whole app: the tab bar stays, and moving to another page resets it. */
export class ScreenBoundary extends Component<{ children: ReactNode }, { error: Error | null }> {
  state = { error: null as Error | null };
  static getDerivedStateFromError(error: Error) { return { error }; }
  render() { return this.state.error ? <Failed error={this.state.error} /> : this.props.children; }
}

export function Burst() {
  const P: [string, number, number][] = [["#D8A877", -140, -90], ["#8CC8B0", 120, -100], ["#D8A877", 150, 40], ["#FFFFFF", -150, 60], ["#E3B98C", 0, -130], ["#8CC8B0", -70, 110], ["#D8A877", 80, 110], ["#FFFFFF", 40, -60]];
  return (
    <span aria-hidden="true" style={{ position: "absolute", left: "50%", top: "50%", pointerEvents: "none" }}>
      {P.map(([c, dx, dy], i) => (
        <span key={i} style={{ position: "absolute", width: 8, height: 8, borderRadius: 4, background: c, ["--dx" as string]: `${dx}px`, ["--dy" as string]: `${dy}px`, animation: `burst 1.1s ${E} both` } as CSSProperties} />
      ))}
    </span>
  );
}

/** Shows text whose first number counts up from zero when it first appears. */
export function CountUp({ text, ms = 1100 }: { text: string; ms?: number }) {
  const m = text.match(/\d[\d,]*(?:\.\d+)?/);
  const target = m ? parseFloat(m[0].replace(/,/g, "")) : NaN;
  const decimals = m && m[0].includes(".") ? m[0].split(".")[1].length : 0;
  const [v, setV] = useState(() => (Number.isFinite(target) && !matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : target));
  useEffect(() => {
    if (!Number.isFinite(target) || v === target) return;
    let raf = 0; const t0 = performance.now();
    const step = (t: number) => {
      const f = Math.min(1, (t - t0) / ms), eased = 1 - (1 - f) ** 3;
      setV(target * eased);
      if (f < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [target]);
  if (!m) return <>{text}</>;
  const shown = v.toLocaleString("en", { minimumFractionDigits: decimals, maximumFractionDigits: decimals });
  return <>{text.slice(0, m.index)}{m[0].includes(",") || target >= 1000 ? shown : shown.replace(/,/g, "")}{text.slice(m.index! + m[0].length)}</>;
}
