import { useState } from "react";
import { nameText, useIndex, useMedia, useSources, useTopics } from "@/lib/data";
import { href } from "@/lib/router";
import { today, usePersonal } from "@/lib/store";
import { BackButton, E, Failed, Loading, Section, Thumb } from "@/ui/parts";

const THEME_LABEL: Record<string, string> = { geology: "Rocks and mountains", glaciers: "Ice", glaciology: "Ice", ecology: "Living things", climate: "Weather and climate", hydrology: "Water", culture: "People and land", biogeography: "Where things live" };

export function Learn() {
  const idx = useIndex(), med = useMedia(), top = useTopics();
  const p = usePersonal();
  const [i, setI] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const err = idx.error || med.error || top.error;
  if (err) return <Failed error={err} />;
  if (!idx.data || !med.data || !top.data) return <Loading />;
  const media = med.data;
  const words = idx.data.entries.filter((e) => nameText(e.w)).sort((a, b) => a.n.localeCompare(b.n));
  const w = words[i % Math.max(1, words.length)];
  const quizImg = idx.data.entries.find((e) => e.g === "mammals" && e.img && media[e.img] && e.L <= 2);

  // this week, Monday first
  const now = new Date();
  const monday = new Date(now); monday.setDate(now.getDate() - ((now.getDay() + 6) % 7));
  const week = [...Array(7)].map((_, k) => { const d = new Date(monday); d.setDate(monday.getDate() + k); return today(d); });
  const used = week.filter((d) => p.days.includes(d)).length;

  return (
    <>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))", paddingLeft: 20, paddingRight: 20 }}>
        <div className="lab soft">Learn</div>
        <h1 className="d" style={{ fontSize: 40, lineHeight: 1, marginTop: 6 }}>A little each day.</h1>
        <div style={{ display: "flex", gap: 8, marginTop: 14 }} role="img" aria-label={`Opened on ${used} days this week`}>
          {week.map((d, k) => (
            <span key={d} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6, flex: 1 }}>
              <span style={{ width: "100%", height: 4, borderRadius: 2, background: p.days.includes(d) ? "var(--gold)" : "var(--hair)" }} />
              <span className="tiny soft">{"MTWTFSS"[k]}</span>
            </span>
          ))}
        </div>
        <p className="small soft" style={{ marginTop: 8 }}>{used <= 1 ? "Today counts. Rest days are part of it too." : `${used} days this week. Rest days are part of it.`}</p>
      </header>

      {w && (
        <section className="pad" style={{ paddingTop: 22 }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", padding: "0 4px" }}><h2 className="d" style={{ fontSize: 24 }}>Wakhi words</h2><span className="lab soft">{(i % words.length) + 1} of {words.length}</span></div>
          <button onClick={() => setFlipped(!flipped)} aria-label={flipped ? `${nameText(w.w)} means ${w.n}. Tap to turn back.` : `Wakhi word ${nameText(w.w)}. Tap to see what it means.`}
            style={{ display: "block", width: "100%", marginTop: 12, height: 230, border: 0, padding: 0, background: "transparent", cursor: "pointer", perspective: 1200 }}>
            <span style={{ position: "relative", display: "block", width: "100%", height: "100%", transformStyle: "preserve-3d", transition: `transform .9s ${E}`, transform: `rotateY(${flipped ? 180 : 0}deg)` }}>
              <span style={{ position: "absolute", inset: 0, borderRadius: 28, background: "#131819", color: "#F4F1EA", backfaceVisibility: "hidden", WebkitBackfaceVisibility: "hidden", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", boxShadow: "var(--sh)", overflow: "hidden" }}>
                <span className="grain" /><span className="lab" style={{ color: "#E3B98C" }}>Wakhi · as recorded</span>
                <span className="d" style={{ fontSize: 60, marginTop: 10 }}>{nameText(w.w)}</span>
                <span style={{ fontSize: 13, opacity: 0.7, marginTop: 10 }}>Tap to turn</span>
              </span>
              <span style={{ position: "absolute", inset: 0, borderRadius: 28, background: "var(--card)", backfaceVisibility: "hidden", WebkitBackfaceVisibility: "hidden", transform: "rotateY(180deg)", display: "flex", alignItems: "center", gap: 16, padding: 18, boxShadow: "var(--sh)", textAlign: "left", color: "var(--ink)" }}>
                <span style={{ position: "relative", flexShrink: 0, width: 110, height: 150, borderRadius: 18, overflow: "hidden", background: "var(--mist)" }}>{w.img && media[w.img] && <Thumb m={media[w.img]} />}</span>
                <span>
                  <span className="d" style={{ display: "block", fontSize: 28, lineHeight: 1.05 }}>{w.n}</span>
                  {w.s && <span className="di small soft" style={{ display: "block", marginTop: 6 }}>{w.s}</span>}
                  <span style={{ display: "block", fontSize: 12, color: "var(--goldText)", marginTop: 10, fontWeight: 600 }}>To be confirmed by Wakhi speakers</span>
                </span>
              </span>
            </span>
          </button>
          <div style={{ display: "flex", justifyContent: "center", gap: 10, marginTop: 12 }}>
            <button className="iconbtn" style={{ border: "1px solid var(--hair)", background: "transparent" }} aria-label="Previous word" onClick={() => { setI((i + words.length - 1) % words.length); setFlipped(false); }}>‹</button>
            <a className="secondary" href={href.entry(w.id)} style={{ display: "inline-flex", alignItems: "center", textDecoration: "none", height: 44 }}>Open entry</a>
            <button className="iconbtn" style={{ border: "1px solid var(--hair)", background: "transparent" }} aria-label="Next word" onClick={() => { setI((i + 1) % words.length); setFlipped(false); }}>›</button>
          </div>
          <p className="tiny soft" style={{ marginTop: 10, textAlign: "center" }}>Only names found in written records are shown. Many more are still to be collected.</p>
        </section>
      )}

      <section className="pad" style={{ paddingTop: 22 }}>
        <a href={href.quiz} className="tap" style={{ position: "relative", display: "block", height: 150, borderRadius: 26, overflow: "hidden", textDecoration: "none", boxShadow: "var(--sh)" }}>
          {quizImg?.img && <Thumb m={media[quizImg.img]} />}
          <span style={{ position: "absolute", inset: 0, background: "linear-gradient(90deg,rgba(8,12,12,.82),rgba(8,12,12,.1))" }} /><span className="grain" />
          <span style={{ position: "absolute", left: 20, top: 22, color: "#fff" }}>
            <span className="lab" style={{ color: "#E3B98C" }}>Daily guess · 1 minute</span>
            <span className="d" style={{ display: "block", fontSize: 28, lineHeight: 1.05, marginTop: 8 }}>Who is this?</span>
            <span className="small" style={{ display: "block", marginTop: 6, opacity: 0.85 }}>{p.quiz[today()] ? "Played today. Go again?" : "Five photos, new every day."}</span>
          </span>
        </a>

        <h2 className="d" style={{ fontSize: 24, margin: "26px 4px 0" }}>Stories of the valley</h2>
        <div style={{ display: "flex", flexDirection: "column", gap: 10, marginTop: 12 }}>
          {top.data.map((tp, k) => (
            <a key={tp.id} href={href.topic(tp.id)} className="card tap" style={{ display: "flex", alignItems: "center", gap: 14, padding: "14px 16px", textDecoration: "none", animation: `up .7s ${E} ${(Math.min(k, 10) * 0.04).toFixed(2)}s both` }}>
              <span className="d" style={{ width: 36, fontSize: 22, color: "var(--goldText)", flexShrink: 0 }}>{String(k + 1).padStart(2, "0")}</span>
              <span style={{ flex: 1 }}><span className="d" style={{ display: "block", fontSize: 19, lineHeight: 1.2 }}>{tp.title}</span><span className="tiny soft">{THEME_LABEL[tp.theme] || tp.theme}</span></span>
              <span className="soft" aria-hidden="true">›</span>
            </a>
          ))}
        </div>
      </section>
    </>
  );
}

const LEVELS = [["child", "Simple"], ["intermediate", "More"], ["advanced", "Full detail"]] as const;
export function TopicPage({ id }: { id: string }) {
  const top = useTopics(), src = useSources();
  const [lvl, setLvl] = useState<(typeof LEVELS)[number][0]>("child");
  if (top.error || src.error) return <Failed error={(top.error || src.error)!} />;
  if (!top.data || !src.data) return <Loading />;
  const tp = top.data.find((x) => x.id === id);
  if (!tp) return <Failed error={new Error("No such story")} />;
  const sources = src.data;
  return (
    <article>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))", paddingLeft: 20, paddingRight: 20 }}>
        <BackButton to={href.learn} />
        <div className="lab" style={{ color: "var(--goldText)", marginTop: 18 }}>{THEME_LABEL[tp.theme] || tp.theme}</div>
        <h1 className="d" style={{ fontSize: 38, lineHeight: 1.02, marginTop: 8 }}>{tp.title}</h1>
        <div role="radiogroup" aria-label="How much detail" className="chips" style={{ marginTop: 16 }}>
          {LEVELS.map(([k, l]) => <button key={k} role="radio" aria-checked={lvl === k} className="pill" onClick={() => setLvl(k)}>{l}</button>)}
        </div>
      </header>
      <div className="pad">
        <Section style={{ marginTop: 16 }}>
          <div key={lvl} className="prose" style={{ animation: `fade .5s ease both` }}>{tp.levels[lvl].split(/\n\n+/).map((para, k) => <p key={k}>{para}</p>)}</div>
        </Section>
        {tp.shimshal_connection && <Section kicker="In Shimshal" ><p className="prose">{tp.shimshal_connection}</p></Section>}
        {tp.key_facts?.length > 0 && (
          <Section kicker="Key facts">
            <ul style={{ margin: 0, paddingLeft: 18 }}>
              {tp.key_facts.map((f, k) => <li key={k} style={{ marginTop: k ? 8 : 0, lineHeight: 1.5 }}>{f.fact} <span className="tiny soft">({sources[f.source] ? cite(sources[f.source]) : f.source}{f.locator ? `, ${f.locator}` : ""})</span></li>)}
            </ul>
          </Section>
        )}
        {tp.misconceptions?.length > 0 && (
          <Section kicker="Not quite">
            <ul style={{ margin: 0, paddingLeft: 18 }}>{tp.misconceptions.map((m, k) => <li key={k} style={{ marginTop: k ? 8 : 0, lineHeight: 1.5 }}>{m}</li>)}</ul>
          </Section>
        )}
        {tp.open_questions?.length > 0 && (
          <Section kicker="Still unknown">
            <ul style={{ margin: 0, paddingLeft: 18 }}>{tp.open_questions.map((m, k) => <li key={k} style={{ marginTop: k ? 8 : 0, lineHeight: 1.5 }}>{m}</li>)}</ul>
          </Section>
        )}
        <details style={{ margin: "16px 4px 0" }}>
          <summary className="link" style={{ fontSize: 14 }}>Sources ({tp.sources.length})</summary>
          <ol style={{ paddingLeft: 18, fontSize: 13, lineHeight: 1.5 }}>
            {tp.sources.map((sid) => { const s = sources[sid]; return <li key={sid} style={{ marginTop: 6 }}>{s ? <>{s.authors ? `${s.authors} ` : ""}{s.year ? `(${s.year}) ` : ""}<i>{s.title}</i>{s.url && <> · <a className="link" href={s.url} target="_blank" rel="noopener noreferrer">Open</a></>}</> : sid}</li>; })}
          </ol>
        </details>
      </div>
    </article>
  );
}
const cite = (s: { authors: string | null; year: number | string | null; title: string }) => (s.authors ? `${s.authors.split(/[;,]/)[0]}${s.authors.includes(";") ? " et al." : ""} ${s.year ?? ""}`.trim() : s.title);
