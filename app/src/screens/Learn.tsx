import { useState } from "react";
import { loadEntry, nameText, useAsync, useIndex, useMedia, useSources, useTopics } from "@/lib/data";
import { href } from "@/lib/router";
import { today, usePersonal } from "@/lib/store";
import type { IndexEntry, Level, Media, Source, Topic } from "@/lib/types";
import { clean, mohsRange } from "@/lib/format";
import { t } from "@/strings/en";
import { ThemeArt } from "@/screens/LearnArt";
import { StoryScene, sceneId } from "@/screens/StoryScenes";
import { LessonVideo, VideoCredits } from "@/screens/LessonVideo";
import { BackButton, E, Failed, useReducedMotion, Loading, Photo, Section, Thumb, Trust } from "@/ui/parts";

const THEME_LABEL: Record<string, string> = { biology: "Animals and plants", geology: "Rocks and mountains", glaciers: "Ice", glaciology: "Ice", ecology: "Living things", climate: "Weather and climate", hydrology: "Water", culture: "People and land", biogeography: "Where things live" };

export function Learn() {
  const idx = useIndex(), med = useMedia(), top = useTopics();
  const p = usePersonal();
  const [i, setI] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [shelf, setShelf] = useState("all");
  const rm = useReducedMotion();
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

      <section style={{ paddingTop: 22 }}>
        <h2 className="d" style={{ fontSize: 24, padding: "0 20px" }}>Short stories</h2>
        <div className="hscroll" data-noswipe>
          {SHORT.map((x, k) => {
            const m = media[x.img];
            return (
              <a key={x.title} href={x.href} className="tap placetile" style={{ width: 210, height: 250, animationDelay: `${k * 0.08}s` }}>
                {m && <Photo m={m} alt="" />}
                <span className="placetile-shade" style={{ background: "linear-gradient(180deg,rgba(0,0,0,.05) 30%,rgba(0,0,0,.8))" }} />
                <span className="placetile-txt">
                  <span className="lab" style={{ fontSize: 9, color: "#E3B98C" }}>{x.kicker}</span>
                  <span className="d" style={{ display: "block", fontSize: 24, lineHeight: 1.05, marginTop: 6 }}>{x.title}</span>
                </span>
              </a>
            );
          })}
        </div>
      </section>

      {w && (
        <section className="pad" style={{ paddingTop: 22 }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", padding: "0 4px" }}><h2 className="d" style={{ fontSize: 24 }}>Wakhi words</h2><span className="lab soft">{(i % words.length) + 1} of {words.length}</span></div>
          <button onClick={() => setFlipped(!flipped)} aria-label={flipped ? `${nameText(w.w)} means ${w.n}. Tap to turn back.` : `Wakhi word ${nameText(w.w)}. Tap to see what it means.`}
            style={{ display: "block", width: "100%", marginTop: 12, height: 230, border: 0, padding: 0, background: "transparent", cursor: "pointer", perspective: 1200 }}>
            <span style={{ position: "relative", display: "block", width: "100%", height: "100%", transformStyle: "preserve-3d", transition: rm ? "none" : `transform .9s ${E}`, transform: `rotateY(${flipped ? 180 : 0}deg)` }}>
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
            <button className="iconbtn" style={{ border: "1px solid var(--hair)", background: "transparent" }} aria-label="Previous word" onClick={() => { setI((i + words.length - 1) % words.length); setFlipped(false); }}><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7" /></svg></button>
            <a className="secondary" href={href.entry(w.id)} style={{ display: "inline-flex", alignItems: "center", textDecoration: "none", height: 44 }}>Open entry</a>
            <button className="iconbtn" style={{ border: "1px solid var(--hair)", background: "transparent" }} aria-label="Next word" onClick={() => { setI((i + 1) % words.length); setFlipped(false); }}><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7" /></svg></button>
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

        <h2 className="d" style={{ fontSize: 24, margin: "26px 4px 0" }}>Stories of the valley <span className="small soft" style={{ fontFamily: "inherit" }}>{top.data.length}</span></h2>
        <div className="chips" role="tablist" aria-label="Story topics" style={{ marginTop: 10, overflowX: "auto", flexWrap: "nowrap", paddingBottom: 4 }}>
          {SHELVES.map(([k, l]) => <button key={k} role="tab" aria-selected={shelf === k} className="pill" style={{ height: 34, fontSize: 13, flexShrink: 0 }} onClick={() => setShelf(k)}>{l}</button>)}
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 10, marginTop: 12 }}>
          {top.data.filter(SHELVES.find(([k]) => k === shelf)![2]).map((tp, k) => (
            <a key={tp.id} href={href.topic(tp.id)} className="card tap" style={{ display: "flex", alignItems: "center", gap: 14, padding: 10, textDecoration: "none", animation: `up .7s ${E} ${(Math.min(k, 10) * 0.04).toFixed(2)}s both` }}>
              <span style={{ position: "relative", width: 72, height: 56, borderRadius: 14, overflow: "hidden", flexShrink: 0 }}>{tp.video?.poster ? <img src={tp.video.thumb || tp.video.poster} alt="" loading="lazy" decoding="async" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover" }} /> : (() => { const ph = storyPhoto(tp, idx.data!.entries, media); return ph ? <Thumb m={ph} /> : <ThemeArt theme={tp.theme} />; })()}
                {(tp.video || sceneId(tp.id)) && <span aria-label="animated" style={{ position: "absolute", right: 4, bottom: 4, width: 18, height: 18, borderRadius: 9, background: "rgba(0,0,0,.55)", color: "#fff", display: "grid", placeItems: "center" }}><svg width="8" height="8" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l13 8-13 8z" /></svg></span>}</span>
              <span style={{ flex: 1, minWidth: 0 }}><span className="d" style={{ display: "block", fontSize: 18, lineHeight: 1.15 }}>{titleOf(tp)}</span><span className="tiny soft">{tp.minutes} min · {THEME_LABEL[tp.theme] || tp.theme}</span></span>
              <span className="soft" aria-hidden="true">›</span>
            </a>
          ))}
        </div>
      </section>
    </>
  );
}

const SHORT = [
  { title: "Why glaciers surge", kicker: "4 min · story", img: "M-geography-0053", href: href.entry("SA-GLA-0001") },
  { title: "Gold or fool's gold?", kicker: "2 min · compare", img: "M-minerals-0002", href: href.topic("gold") },
  { title: "Reading the trust mark", kicker: "1 min · basics", img: "M-geography-0041", href: href.topic("trust") },
];
/** Story titles without the technical tail after a colon. */
const short = (s: string) => s.split(":")[0];
const titleOf = (tp: Topic) => tp.title_plain || short(tp.title);
/** A real photo for a story: the first related catalogue page that has one. */
function storyPhoto(tp: Topic, entries: IndexEntry[], media: Record<string, Media>): Media | undefined {
  for (const h of tp.related_entry_hints || []) {
    const k = h.toLowerCase();
    const e = entries.find((x) => x.img && media[x.img] && (x.n.toLowerCase() === k || x.a.some((y) => y.toLowerCase() === k)));
    if (e) return media[e.img!];
  }
  return undefined;
}
const SHELVES: [string, string, (tp: Topic) => boolean][] = [
  ["all", "All", () => true],
  ["animals", "Animals & plants", (tp) => ["biology", "ecology", "biogeography"].includes(tp.theme)],
  ["people", "People", (tp) => tp.theme === "culture"],
  ["ice", "Ice & water", (tp) => ["glaciology", "glaciers", "hydrology"].includes(tp.theme)],
  ["rocks", "Rocks & mountains", (tp) => tp.theme === "geology"],
  ["sky", "Sky & weather", (tp) => tp.theme === "climate"],
];

export function TopicPage({ id }: { id: string }) {
  if (id === "trust") return <TrustPage />;
  if (id === "gold") return <GoldPage />;
  return <Story id={id} />;
}

function Story({ id }: { id: string }) {
  const sidx = useIndex(), smed = useMedia();
  const top = useTopics(), src = useSources();
  if (top.error || src.error) return <Failed error={(top.error || src.error)!} />;
  if (!top.data || !src.data) return <Loading />;
  const tp = top.data.find((x) => x.id === id);
  if (!tp) return <Failed error={new Error("No such story")} />;
  const sources = src.data;
  const next = top.data[(top.data.indexOf(tp) + 1) % top.data.length];
  return (
    <article>
      {tp.video ? (
        <div style={{ padding: "calc(64px + var(--safe-top)) 16px 0" }}>
          <div className="topbar"><BackButton to={href.learn} /></div>
          <LessonVideo key={tp.id} v={tp.video} title={titleOf(tp)} />
        </div>
      ) : sceneId(tp.id) ? (
        <div style={{ padding: "calc(64px + var(--safe-top)) 16px 0" }}>
          <div className="topbar"><BackButton to={href.learn} /></div>
          <StoryScene id={sceneId(tp.id)} />
        </div>
      ) : (
        <div className="hero" style={{ height: 260, background: "var(--bg)" }}>
          {(() => { const ph = sidx.data && smed.data ? storyPhoto(tp, sidx.data.entries, smed.data) : undefined; return <span style={{ position: "absolute", inset: 0 }}>{ph ? <Photo m={ph} alt="" priority /> : <ThemeArt theme={tp.theme} big />}</span>; })()}
          <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(0,0,0,0) 50%,var(--bg))" }} />
          <div className="topbar"><BackButton to={href.learn} onPhoto /></div>
        </div>
      )}
      <header style={{ padding: "0 20px", marginTop: tp.video || sceneId(tp.id) ? 18 : -30, position: "relative" }}>
        <div className="lab" style={{ color: "var(--goldText)" }}>{tp.minutes} min · {THEME_LABEL[tp.theme] || tp.theme}</div>
        <h1 className="d" style={{ fontSize: 36, lineHeight: 1.02, marginTop: 8, animation: `up .9s ${E} both` }}>{titleOf(tp)}</h1>
        {tp.title_plain && <p className="small soft" style={{ marginTop: 6 }}>{short(tp.title)}</p>}
      </header>
      <div className="pad">
        <div className="prose" style={{ marginTop: 14, fontSize: 17, lineHeight: 1.6, animation: `up .9s ${E} .15s both` }}>{tp.levels.child.split(/\n\n+/).map((para, k) => <p key={k}>{para}</p>)}</div>
        {tp.fun.length > 0 && (
          <>
            <h2 className="d" style={{ fontSize: 24, margin: "24px 4px 0" }}>Did you know?</h2>
            <div style={{ display: "flex", flexDirection: "column", gap: 10, marginTop: 12 }}>
              {tp.fun.map((f, k) => (
                <div key={k} className="card" style={{ padding: "16px 18px", animation: `up .7s ${E} ${0.06 * k}s both` }}>
                  <div className="d" style={{ fontSize: 26, lineHeight: 1.05, color: k % 2 ? "var(--juniper)" : "var(--goldText)" }}>{f.big}</div>
                  <p style={{ fontSize: 15, lineHeight: 1.45, marginTop: 6 }}>{f.text}</p>
                </div>
              ))}
            </div>
          </>
        )}
        {tp.shimshal_connection && <Section kicker="In Shimshal"><p style={{ fontSize: 15, lineHeight: 1.55 }}>{tp.shimshal_connection}</p></Section>}
        {tp.id === "EDU-007" && <a className="primary" href={href.entry("SA-GLA-0001")} style={{ display: "flex", alignItems: "center", justifyContent: "center", marginTop: 12 }}>See one surge: Khurdopin<span className="sheen" aria-hidden="true" /></a>}
        <details className="card" style={{ marginTop: 12, padding: "14px 16px" }}>
          <summary style={{ fontWeight: 600, cursor: "pointer" }}>Read the full version</summary>
          <div className="prose" style={{ fontSize: 15, marginTop: 10 }}>{tp.levels.advanced.split(/\n\n+/).map((para, k) => <p key={k}>{para}</p>)}</div>
        </details>
        {tp.misconceptions?.length > 0 && (
          <details className="card" style={{ marginTop: 10, padding: "14px 16px" }}>
            <summary style={{ fontWeight: 600, cursor: "pointer" }}>Not quite ({tp.misconceptions.length})</summary>
            <ul className="points" style={{ marginTop: 8 }}>{tp.misconceptions.map((m, k) => <li key={k}>{m}</li>)}</ul>
          </details>
        )}
        {tp.open_questions?.length > 0 && (
          <details className="card" style={{ marginTop: 10, padding: "14px 16px" }}>
            <summary style={{ fontWeight: 600, cursor: "pointer" }}>Still unknown ({tp.open_questions.length})</summary>
            <ul className="points" style={{ marginTop: 8 }}>{tp.open_questions.map((m, k) => <li key={k}>{m}</li>)}</ul>
          </details>
        )}
        <details style={{ margin: "16px 4px 0" }}>
          <summary className="link" style={{ fontSize: 14 }}>Sources ({tp.sources.length})</summary>
          <ol style={{ paddingLeft: 18, fontSize: 13, lineHeight: 1.5 }}>
            {tp.sources.map((sid) => <li key={sid} style={{ marginTop: 6 }}><SourceLine s={sources[sid]} id={sid} /></li>)}
          </ol>
        </details>
        {tp.video && <VideoCredits v={tp.video} />}
        <a href={href.topic(next.id)} className="card tap" style={{ display: "flex", alignItems: "center", gap: 14, padding: 10, marginTop: 20, textDecoration: "none" }}>
          <span style={{ position: "relative", width: 72, height: 56, borderRadius: 14, overflow: "hidden", flexShrink: 0 }}>{next.video?.poster ? <img src={next.video.thumb || next.video.poster} alt="" loading="lazy" decoding="async" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover" }} /> : <ThemeArt theme={next.theme} />}</span>
          <span style={{ flex: 1 }}><span className="lab soft" style={{ fontSize: 10 }}>Next story</span><span className="d" style={{ display: "block", fontSize: 18 }}>{titleOf(next)}</span></span>
          <span className="soft" aria-hidden="true">›</span>
        </a>
      </div>
    </article>
  );
}
function SourceLine({ s, id }: { s?: Source; id: string }) {
  if (!s) return <>{id}</>;
  return <>{s.authors ? `${s.authors} ` : ""}{s.year ? `(${s.year}) ` : ""}<i>{s.title}</i>{s.url && <> · <a className="link" href={s.url} target="_blank" rel="noopener noreferrer">Open</a></>}</>;
}

/* ---------- Reading the trust mark ---------- */
function TrustPage() {
  const med = useMedia();
  const m = med.data?.["M-geography-0041"];
  const rows: [number, string][] = [[1, "A scientist or survey wrote it down."], [2, "Someone saw it here, with proof."], [3, "People here know it."], [4, "Found next door, maybe here too."], [5, "We are not sure yet."]];
  return (
    <article>
      <div className="hero" style={{ height: 240, background: "var(--bg)" }}>
        {m && <Photo m={m} alt="Shimshal village in autumn" priority />}
        <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(0,0,0,.3),rgba(0,0,0,0) 40%,var(--bg))" }} />
        <div className="topbar"><BackButton to={href.learn} onPhoto /></div>
      </div>
      <div className="pad">
        <div className="lab" style={{ color: "var(--goldText)" }}>1 min · basics</div>
        <h1 className="d" style={{ fontSize: 36, lineHeight: 1.02, marginTop: 8 }}>Reading the trust mark</h1>
        <p style={{ fontSize: 17, lineHeight: 1.55, marginTop: 12 }}>Every entry carries five dots. More dots, more sure. Doubt is allowed here.</p>
        <div className="card" style={{ marginTop: 16, padding: "6px 0" }}>
          {rows.map(([L, line], k) => (
            <div key={L} style={{ display: "flex", alignItems: "center", gap: 14, padding: "12px 16px", borderTop: k ? "1px solid var(--hair)" : 0, animation: `up .6s ${E} ${0.1 * k}s both` }}>
              <span style={{ width: 140, flexShrink: 0 }}><Trust level={L as Level} small /></span>
              <span style={{ fontSize: 14.5, lineHeight: 1.35 }}>{line}</span>
            </div>
          ))}
        </div>
        <details className="card" style={{ marginTop: 12, padding: "14px 16px" }}>
          <summary style={{ fontWeight: 600, cursor: "pointer" }}>Exactly what each level means</summary>
          <ul className="points" style={{ marginTop: 8 }}>{[1, 2, 3, 4, 5].map((L) => <li key={L}><b>{t.level[L]}.</b> {t.levelLong[L]}</li>)}</ul>
        </details>
        <a className="primary" href={href.welcome} style={{ display: "flex", alignItems: "center", justifyContent: "center", marginTop: 16 }}>See the welcome again</a>
      </div>
    </article>
  );
}

/* ---------- Gold or fool's gold? ---------- */
function GoldPage() {
  const gold = useAsync(() => loadEntry("SA-MIN-0001"), []), pyr = useAsync(() => loadEntry("SA-MIN-0002"), []);
  const med = useMedia();
  const err = gold.error || pyr.error || med.error;
  if (err) return <Failed error={err} />;
  if (!gold.data || !pyr.data || !med.data) return <Loading />;
  const pair = [gold.data, pyr.data];
  const pic = (e: typeof gold.data) => (e.media[0] ? med.data![e.media[0]] : undefined);
  const hard = pair.map((e) => mohsRange(e.attributes.mohs));
  const row = (k: string, lab: string) => (
    <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 10, padding: "10px 0", borderTop: "1px solid var(--hair)" }}>
      {pair.map((e) => <div key={e.id}><div className="lab soft" style={{ fontSize: 9.5 }}>{lab}</div><div style={{ fontSize: 15, marginTop: 3 }}>{clean(String(e.attributes[k] ?? "—"))}</div></div>)}
    </div>
  );
  return (
    <article>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))" }}>
        <BackButton to={href.learn} />
        <div className="lab" style={{ color: "var(--goldText)", marginTop: 18 }}>2 min · compare</div>
        <h1 className="d" style={{ fontSize: 36, lineHeight: 1.02, marginTop: 8 }}>Gold or fool's gold?</h1>
        <p style={{ fontSize: 17, lineHeight: 1.55, marginTop: 10 }}>Both turn up in Shimshal's river gravels. Both shine yellow. One scratch tells them apart.</p>
      </header>
      <div className="pad">
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 10, marginTop: 16 }}>
          {pair.map((e, k) => {
            const m = pic(e);
            return (
              <a key={e.id} href={href.entry(e.id)} className="tap placetile" style={{ height: 200, animationDelay: `${k * 0.1}s` }}>
                {m && <Photo m={m} alt="" />}<span className="placetile-shade" />
                <span className="placetile-txt"><span className="d" style={{ fontSize: 22 }}>{k ? "Pyrite" : "Gold"}</span><span style={{ display: "block", fontSize: 12, opacity: 0.8 }}>{e.attributes.formula as string}</span></span>
              </a>
            );
          })}
        </div>
        <Section title="Scratch test">
          <p style={{ fontSize: 15, lineHeight: 1.5 }}>A steel knife scratches gold easily. Pyrite is harder than the knife and can even scratch glass.</p>
          <div style={{ position: "relative", height: 70, marginTop: 14 }}>
            <div style={{ position: "absolute", left: 0, right: 0, top: 34, height: 8, borderRadius: 4, background: "linear-gradient(90deg,var(--hair),var(--rocks))" }} />
            {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((n) => <span key={n} className="tiny soft" style={{ position: "absolute", top: 50, left: `calc(${((n - 1) / 9) * 100}% - 4px)` }}>{n}</span>)}
            {hard.map((r, k) => r && (
              <span key={k} className="tdot" style={{ position: "absolute", top: 0, left: `calc(${(((r[0] + r[1]) / 2 - 1) / 9) * 100}% - 26px)`, width: 52, textAlign: "center", animationDelay: `${0.4 + k * 0.3}s` }}>
                <span className="lab" style={{ fontSize: 9.5, color: k ? "var(--ink)" : "var(--goldText)" }}>{k ? "Pyrite" : "Gold"}</span>
                <span style={{ display: "block", width: 16, height: 16, margin: "3px auto 0", borderRadius: 8, background: k ? "#B9A26A" : "#E2B33C", border: "2px solid var(--card)", boxShadow: "0 2px 8px rgba(0,0,0,.3)" }} />
              </span>
            ))}
          </div>
          <p className="soft" style={{ marginTop: 6, fontSize: 13 }}>Hardness from 1 (softest) to 10 (diamond): gold {String(gold.data.attributes.mohs)}, pyrite {String(pyr.data.attributes.mohs)}.</p>
        </Section>
        <Section title="Side by side">
          {row("colour", "Colour")}
          {row("lustre", "Shine")}
          {row("crystal_system", "Crystal shape")}
        </Section>
        <div className="card" style={{ padding: "16px 18px", marginTop: 12 }}>
          <div className="d" style={{ fontSize: 22, color: "var(--goldText)" }}>A twist</div>
          <p style={{ fontSize: 15, lineHeight: 1.5, marginTop: 6 }}>The pyrite found in Shimshal's gravels carries a little gold inside it.</p>
          <p className="soft" style={{ marginTop: 6, fontSize: 13 }}>{clean(pyr.data.summary)}</p>
        </div>
      </div>
    </article>
  );
}
