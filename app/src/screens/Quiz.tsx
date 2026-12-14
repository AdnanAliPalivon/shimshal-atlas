import { useMemo, useState } from "react";
import { dayPick, loadGroup, useAsync, useIndex, useMedia } from "@/lib/data";
import { firstSentence } from "@/lib/format";
import { back, href } from "@/lib/router";
import { recordQuiz, today, usePersonal } from "@/lib/store";
import type { Entry, IndexEntry, Media } from "@/lib/types";
import { Burst, E, Failed, Icon, Loading, Photo, credit } from "@/ui/parts";

const ROUNDS = 5;

/** Five photo questions a day, built from confirmed birds and mammals that have a picture. */
function buildRounds(entries: IndexEntry[], media: Record<string, Media>, date = new Date()) {
  const pool = entries.filter((e) => (e.g === "birds" || e.g === "mammals") && e.L <= 2 && e.img && media[e.img]);
  const rounds: { answer: IndexEntry; options: IndexEntry[] }[] = [];
  const used = new Set<string>();
  for (let i = 0; rounds.length < ROUNDS && i < 50; i++) {
    const a = dayPick(pool, i * 13 + 1, date);
    if (!a || used.has(a.id)) continue;
    used.add(a.id);
    const same = pool.filter((x) => x.g === a.g && x.id !== a.id);
    const o1 = dayPick(same, i * 17 + 5, date)!;
    const o2 = dayPick(same.filter((x) => x.id !== o1.id), i * 19 + 7, date)!;
    const opts = [a, o1, o2];
    const shift = (i * 7) % 3; // place the right answer in a different spot each time
    rounds.push({ answer: a, options: [...opts.slice(shift), ...opts.slice(0, shift)] });
  }
  return rounds;
}

export function Quiz() {
  const idx = useIndex(), med = useMedia();
  const birds = useAsync(() => loadGroup("birds"), []), mammals = useAsync(() => loadGroup("mammals"), []);
  const p = usePersonal();
  const [playedBefore] = useState(() => !!p.quiz[today()]);
  const [round, setRound] = useState(0);
  const [wrong, setWrong] = useState<string[]>([]);
  const [done, setDone] = useState(false);
  const [hint, setHint] = useState(false);
  const [last, setLast] = useState<string | null>(null);
  const [score, setScore] = useState(0);
  const rounds = useMemo(() => (idx.data && med.data ? buildRounds(idx.data.entries, med.data) : []), [idx.data, med.data]);
  const err = idx.error || med.error || birds.error || mammals.error;
  if (err) return <Failed error={err} />;
  if (!idx.data || !med.data || !birds.data || !mammals.data) return <Loading label="Picking today's animals" />;
  if (!rounds.length) return <Failed error={new Error("No quiz photos available yet")} />;

  const full: Record<string, Entry> = { ...birds.data, ...mammals.data };
  const finished = round >= rounds.length;

  if (finished) {
    return (
      <div style={{ minHeight: "100dvh", background: "#0C100F", color: "#EEF0EC", padding: "calc(80px + var(--safe-top)) 24px 40px", position: "relative" }}>
        <span className="grain" />
        <div className="lab" style={{ color: "#E3B98C" }}>Today's guess · done</div>
        <h1 className="d" style={{ fontSize: 46, lineHeight: 1, marginTop: 12, animation: `up .9s ${E} both` }}>{score === ROUNDS ? "All five, first try." : score >= 3 ? "Nicely done." : "Every guess teaches something."}</h1>
        <p style={{ fontSize: 17, lineHeight: 1.5, marginTop: 14, color: "#C9D0CC" }}>You named {score} of {ROUNDS} on the first try. New animals tomorrow.</p>
        <div style={{ display: "flex", gap: 10, marginTop: 28, flexWrap: "wrap" }}>
          {rounds.map((r) => <a key={r.answer.id} href={href.entry(r.answer.id)} className="pill" style={{ color: "#EEF0EC", borderColor: "rgba(238,240,236,.25)", display: "inline-flex", alignItems: "center", textDecoration: "none" }}>{r.answer.n}</a>)}
        </div>
        <a href={href.learn} className="primary" style={{ display: "inline-flex", alignItems: "center", marginTop: 32, background: "#EEF0EC", color: "#0C100F", textDecoration: "none" }}>Back to Learn</a>
      </div>
    );
  }

  const r = rounds[round];
  const answer = full[r.answer.id];
  const m = med.data[r.answer.img!];
  const pick = (o: IndexEntry) => {
    if (done || wrong.includes(o.id)) return;
    setLast(o.id);
    if (o.id === r.answer.id) {
      setDone(true);
      const first = wrong.length === 0;
      if (first) setScore(score + 1);
      recordQuiz(first);
    } else setWrong([...wrong, o.id]);
  };
  const next = () => { setRound(round + 1); setWrong([]); setDone(false); setHint(false); setLast(null); };
  const lastEntry = last && last !== r.answer.id ? full[last] : null;
  const fam = answer?.taxonomy?.family ? String(answer.taxonomy.family) : null;
  const idText = (e?: Entry | null) => (e && typeof e.attributes.identification === "string" ? firstSentence(e.attributes.identification) : e && typeof e.attributes.description === "string" ? firstSentence(e.attributes.description) : "");

  const said = done ? idText(answer) : lastEntry ? `That would be the ${lastEntry.names.english?.toLowerCase()}: ${idText(lastEntry).replace(/^./, (c) => c.toLowerCase())}` : "";

  // One phone screen, no scrolling: the photo takes what the answer panel leaves.
  return (
    <div className="quiz" style={{ height: "100dvh", display: "flex", flexDirection: "column", background: "#0C100F", color: "#EEF0EC", overflow: "hidden" }}>
      <div style={{ position: "relative", flex: "1 1 auto", minHeight: 0, overflow: "hidden" }}>
        <div key={m.id} style={{ position: "absolute", inset: 0, transition: `transform 1.4s ${E}`, transform: done ? "scale(1.06)" : "scale(1)", animation: `fade .6s ease both` }}>
          <Photo m={m} alt="The animal to guess" priority />
        </div>
        <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(8,12,12,.55) 0%,rgba(8,12,12,0) 26%,rgba(8,12,12,0) 78%,#0C100F 100%)" }} />
        <header style={{ position: "absolute", left: 16, right: 16, top: "calc(12px + var(--safe-top))", display: "flex", alignItems: "center", gap: 12 }}>
          <button onClick={() => back(href.learn)} aria-label="Close" className="iconbtn glass"><Icon name="close" size={16} stroke={1.8} /></button>
          <div style={{ flex: 1, height: 3, borderRadius: 2, background: "rgba(255,255,255,.25)", overflow: "hidden" }} role="progressbar" aria-valuemin={0} aria-valuemax={ROUNDS} aria-valuenow={round + (done ? 1 : 0)}>
            <span style={{ display: "block", height: "100%", background: "#D8A877", transition: `width .8s ${E}`, width: `${((round + (done ? 1 : 0)) / ROUNDS) * 100}%` }} />
          </div>
          <span className="lab" style={{ color: "#E3B98C" }}>{playedBefore && round === 0 ? "Again today" : `${round + 1} of ${ROUNDS}`}</span>
        </header>
        <span style={{ position: "absolute", right: 14, bottom: 8, fontSize: 9.5, opacity: 0.65 }}>{credit(m)}</span>
        {done && <span style={{ position: "absolute", left: 0, right: 0, bottom: 40, height: 1 }}><Burst /></span>}
      </div>

      <div style={{ flex: "0 0 auto", minHeight: 290, padding: "4px 20px calc(16px + var(--safe-bottom))", display: "flex", flexDirection: "column" }}>
        {!done ? (
          <>
            <div style={{ display: "flex", alignItems: "baseline", justifyContent: "space-between", gap: 10 }}>
              <h1 className="d" style={{ fontSize: 30, lineHeight: 1 }}>Who is this?</h1>
              <span className="lab" style={{ color: "#E2AE70", fontSize: 10 }}>{r.answer.g === "birds" ? "Bird" : "Mammal"}</span>
            </div>
            <div style={{ display: "flex", flexDirection: "column", gap: 8, marginTop: 12 }}>
              {r.options.map((o) => {
                const isW = wrong.includes(o.id);
                return (
                  <button key={o.id} onClick={() => pick(o)} aria-disabled={isW}
                    style={{ height: 50, borderRadius: 25, fontWeight: 600, fontSize: 16, cursor: "pointer", textAlign: "left", padding: "0 20px", transition: `all .5s ${E}`,
                      ...(isW ? { background: "transparent", color: "rgba(238,240,236,.4)", border: "1px dashed rgba(238,240,236,.25)", textDecoration: "line-through", animation: "wiggle .35s ease-in-out" }
                        : { background: "rgba(255,255,255,.06)", color: "#EEF0EC", border: "1px solid rgba(238,240,236,.22)" }) }}>
                    {o.n}
                  </button>
                );
              })}
            </div>
            <div style={{ minHeight: 54, marginTop: 8 }} aria-live="polite">
              {last ? (
                <p key={last} className="clamp2" style={{ fontSize: 14, lineHeight: 1.4, color: "#C9D0CC", animation: `up .5s ${E} both` }}><b style={{ color: "#E3B98C" }}>Not this one.</b> {said}</p>
              ) : hint ? (
                <p className="clamp2" style={{ fontSize: 14, lineHeight: 1.4, color: "#C9D0CC", animation: `up .5s ${E} both` }}><b style={{ color: "#E3B98C" }}>Hint.</b> A {r.answer.g === "birds" ? "bird" : "mammal"}{fam ? ` of the family ${fam}` : ""}.{r.answer.lo !== null && r.answer.hi !== null ? ` Lives at ${r.answer.lo.toLocaleString("en")}–${r.answer.hi.toLocaleString("en")} m.` : ""}</p>
              ) : (
                <button onClick={() => setHint(true)} style={{ height: 40, padding: 0, border: 0, background: "transparent", color: "#E3B98C", fontWeight: 600, fontSize: 14, cursor: "pointer" }}>Give me a hint</button>
              )}
            </div>
          </>
        ) : (
          <div key="done" style={{ display: "flex", flexDirection: "column", flex: 1, animation: `up .6s ${E} both` }} aria-live="polite">
            <div className="lab" style={{ color: "#8CC8B0" }}>{wrong.length ? "You got there" : "First try"}</div>
            <h1 className="d" style={{ fontSize: 32, lineHeight: 1.02, marginTop: 6 }}>{r.answer.n}</h1>
            {answer?.names.scientific && <div className="di" style={{ fontSize: 15, opacity: 0.75, marginTop: 2 }}>{answer.names.scientific}</div>}
            <p className="clamp3" style={{ fontSize: 15, lineHeight: 1.45, marginTop: 10, color: "#C9D0CC" }}>{said}</p>
            <div style={{ display: "flex", gap: 10, marginTop: "auto", paddingTop: 14 }}>
              <button className="primary" style={{ flex: 1, background: "#EEF0EC", color: "#0C100F", height: 52 }} onClick={next}>{round + 1 < ROUNDS ? "Next photo" : "See how you did"}</button>
              <a href={href.entry(r.answer.id)} className="secondary" style={{ flex: 1, color: "#EEF0EC", borderColor: "rgba(238,240,236,.3)", display: "inline-flex", alignItems: "center", justifyContent: "center", textDecoration: "none", height: 52 }}>Read about it</a>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
