import { useMemo, useState, type CSSProperties } from "react";
import { useIndex, useMedia } from "@/lib/data";
import { kindLabel, num } from "@/lib/format";
import { href } from "@/lib/router";
import { usePersonal } from "@/lib/store";
import type { GroupKey, IndexEntry, Level, Media } from "@/lib/types";
import { BackButton, E, Failed, Loading, Ring, Thumb, Trust, groupVar } from "@/ui/parts";

const FILTERS: { key: string; label: string; test: (L: Level) => boolean }[] = [
  { key: "all", label: "All", test: () => true },
  { key: "conf", label: "Confirmed", test: (L) => L <= 2 },
  { key: "local", label: "Local knowledge", test: (L) => L === 3 },
  { key: "likely", label: "Likely nearby", test: (L) => L === 4 },
  { key: "unconf", label: "Unconfirmed", test: (L) => L === 5 },
];
const PAGE = 24;
const VILLAGE = 3078;

export function Group({ k }: { k: string }) {
  const idx = useIndex(), med = useMedia();
  const p = usePersonal();
  const [filter, setFilter] = useState("all");
  const [h, setH] = useState(VILLAGE);
  const [climbing, setClimbing] = useState(false);
  const [limit, setLimit] = useState(PAGE);
  const all = useMemo(() => idx.data?.entries.filter((e) => e.g === k) || [], [idx.data, k]);
  if (idx.error || med.error) return <Failed error={(idx.error || med.error)!} />;
  if (!idx.data || !med.data) return <Loading />;
  const g = idx.data.stats.groups[k as GroupKey];
  if (!g) return <Failed error={new Error("Unknown group")} />;
  const media = med.data;

  const f = FILTERS.find((x) => x.key === filter)!;
  const list = all.filter((e) => f.test(e.L));
  const ranged = all.filter((e) => e.lo !== null && e.hi !== null);
  const canClimb = ranged.length >= 4 && k !== "places";
  const met = all.filter((e) => p.met[e.id]).length;
  const cover = all.find((e) => e.img && media[e.img] && e.L <= 2);
  const inRange = (e: IndexEntry) => e.lo === null || e.hi === null ? null : h >= e.lo && h <= e.hi;
  const here = ranged.filter((e) => inRange(e));
  const line = !climbing ? `Slide to climb. ${ranged.length} of these have a known height range.`
    : Math.abs(h - VILLAGE) < 150 ? `You are at the village. ${here.length} of ${ranged.length} can live at this height.`
    : here.length === 0 ? "None with a known range live at this height. Keep climbing."
    : here.length === 1 ? `Only the ${here[0].n.toLowerCase()} lives up here.`
    : `${here.length} of ${ranged.length} can live at this height.`;
  const y = (m: number) => 150 - (m / 6000) * 140;

  return (
    <>
      <div className="hero" style={{ height: 250, background: "var(--bg)" }}>
        {cover?.img && <Thumb m={media[cover.img]} style={{ objectPosition: "50% 30%", animation: `settle 2.4s ${E} both` }} />}
        <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(8,12,12,.45),rgba(8,12,12,.15) 50%,var(--bg))" }} />
        <span className="grain" />
        <div className="topbar"><BackButton to={href.home} onPhoto label="Back to Explore" /><Ring value={met} total={g.total} size={44} label={`${met} of ${g.total} met`} /></div>
        <div style={{ position: "absolute", left: 24, right: 24, bottom: 22 }}>
          <div className="lab" style={{ color: "#fff", display: "flex", alignItems: "center", gap: 8, textShadow: "0 1px 8px rgba(0,0,0,.45)" }}><span className="dot" style={{ background: groupVar(k), boxShadow: "0 0 0 2px rgba(255,255,255,.7)" }} />{g.label} · {g.confirmed} confirmed</div>
          <h1 className="d" style={{ fontSize: 40, lineHeight: 1, marginTop: 6 }}>{met ? <>You've met <span className="di">{met}</span> of {g.total}</> : <>{g.total} {g.label.toLowerCase()}</>}</h1>
        </div>
      </div>

      <section className="pad" style={{ paddingTop: 6 }}>
        {canClimb && (
          <div className="card" style={{ padding: "18px 18px 12px", marginBottom: 14 }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
              <h2 className="d" style={{ fontSize: 22 }}>Climb the valley</h2>
              <span className="d" style={{ fontSize: 28, color: groupVar(k) }}>{num(h)} m</span>
            </div>
            <p className="small soft" style={{ marginTop: 4, minHeight: 40, lineHeight: 1.4 }} aria-live="polite">{line}</p>
            <div style={{ position: "relative", height: 150, marginTop: 4 }}>
              <svg width="100%" height="150" viewBox="0 0 322 150" preserveAspectRatio="none" style={{ position: "absolute", inset: 0 }} aria-hidden="true">
                <defs><linearGradient id="mtn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="var(--mist)" /><stop offset="1" stopColor="var(--hair)" /></linearGradient></defs>
                <path d="M0 150 L36 134 L66 118 L94 124 L128 86 L150 96 L176 54 L196 66 L222 20 L240 34 L262 8 L290 40 L322 26 L322 150 Z" fill="url(#mtn)" />
                <path d="M214 32 L222 20 L232 32 Z M254 20 L262 8 L272 22 Z M170 62 L176 54 L184 64 Z" fill="#FFFFFF" />
                <line x1="0" y1={y(VILLAGE)} x2="322" y2={y(VILLAGE)} stroke="var(--ink)" strokeWidth=".8" strokeDasharray="2 4" opacity=".6" />
                <text x="2" y={y(VILLAGE) - 6} fontSize="10" letterSpacing="1.5" fill="var(--soft)">VILLAGE · 3,078 M</text>
              </svg>
              <div style={{ position: "absolute", left: 0, right: 0, top: y(h), height: 1, background: "var(--gold)", transition: `top .2s ${E}` }} />
              <div style={{ position: "absolute", left: `calc(${(h / 6000) * 100}% - 9px)`, top: y(h) - 9, transition: `all .2s ${E}` }} aria-hidden="true">
                <span style={{ display: "block", width: 18, height: 18, borderRadius: 9, background: "var(--gold)", border: "3px solid #fff", boxShadow: "0 4px 12px rgba(0,0,0,.3)", animation: "breathe 2s ease-in-out infinite" }} />
              </div>
            </div>
            <input className="climb" type="range" min={0} max={6000} step={100} value={h} aria-label="Height in metres" aria-valuetext={`${num(h)} metres`}
              onChange={(e) => { setH(Number(e.target.value)); setClimbing(true); }} />
            <div style={{ display: "flex", justifyContent: "space-between", fontSize: 11, color: "var(--soft)", letterSpacing: ".04em" }}><span>0 m</span><span>Ranges are for the whole species</span><span>6,000 m</span></div>
            {climbing && <button className="link" style={{ background: "none", border: 0, padding: "8px 0 0", cursor: "pointer", fontSize: 14 }} onClick={() => { setClimbing(false); setH(VILLAGE); }}>Show everything again</button>}
          </div>
        )}

        <div role="radiogroup" aria-label="Show by evidence" className="chips">
          {FILTERS.filter((x) => x.key === "all" || all.some((e) => x.test(e.L))).map((x) => (
            <button key={x.key} role="radio" aria-checked={filter === x.key} className="pill" style={{ height: 36, fontSize: 13 }} onClick={() => { setFilter(x.key); setLimit(PAGE); }}>
              {x.label} <span style={{ opacity: 0.6, marginLeft: 4 }}>{all.filter((e) => x.test(e.L)).length}</span>
            </button>
          ))}
        </div>
        <p className="tiny soft" style={{ marginTop: 8 }}>Strongest evidence first.</p>

        <div className="grid2 wide3" style={{ marginTop: 10 }}>
          {list.slice(0, limit).map((e, i) => <Card key={e.id} e={e} m={e.img ? media[e.img] : undefined} met={!!p.met[e.id]} dim={climbing && inRange(e) === false} i={i % PAGE} />)}
        </div>
        {list.length > limit && <button className="secondary" style={{ width: "100%", marginTop: 14 }} onClick={() => setLimit(limit + PAGE * 2)}>Show more ({list.length - limit} left)</button>}
        {list.length === 0 && <p className="soft" style={{ marginTop: 16 }}>Nothing at this level of evidence yet.</p>}
      </section>
    </>
  );
}

function Card({ e, m, met, dim, i }: { e: IndexEntry; m?: Media; met: boolean; dim: boolean; i: number }) {
  const st: CSSProperties = { position: "relative", display: "block", height: 168, borderRadius: 22, overflow: "hidden", textDecoration: "none", boxShadow: "var(--sh)", transition: `all .6s ${E}`,
    opacity: dim ? 0.38 : 1, transform: dim ? "scale(.96)" : "none", filter: dim ? "grayscale(1)" : "none", animation: `up .7s ${E} ${(i * 0.03).toFixed(2)}s both` };
  return (
    <a href={href.entry(e.id)} className="tap" style={st}>
      {m ? <Thumb m={m} /> : <span className="contour" style={{ position: "absolute", inset: 0 }} />}
      <span style={{ position: "absolute", inset: 0, background: m ? "linear-gradient(180deg,rgba(8,12,12,0) 35%,rgba(8,12,12,.78))" : "none" }} />
      {met && <span className="lab" style={{ position: "absolute", left: 10, top: 10, padding: "4px 8px", borderRadius: 10, background: "var(--gold)", color: "#131819", fontSize: 9 }}>Met</span>}
      <span style={{ position: "absolute", left: 12, right: 10, bottom: 10, color: m ? "#fff" : "var(--ink)" }}>
        <span className="d" style={{ display: "block", fontSize: 18, lineHeight: 1.08 }}>{e.n}</span>
        <span style={{ display: "block", fontSize: 11, letterSpacing: ".04em", opacity: 0.92, marginTop: 3 }}>
          {e.lo !== null && e.hi !== null ? `${num(e.lo)}–${num(e.hi)} m` : kindLabel(e.c)}
        </span>
        {!m && <span style={{ display: "block", marginTop: 6 }}><Trust level={e.L} small /></span>}
        {m && e.L > 2 && <span className="tiny" style={{ display: "block", marginTop: 2, opacity: 0.9 }}>{e.L === 3 ? "Local knowledge" : e.L === 4 ? "Likely nearby" : "Unconfirmed"}</span>}
      </span>
    </a>
  );
}
