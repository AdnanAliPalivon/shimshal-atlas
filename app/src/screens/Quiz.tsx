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
  const playedToday = p.quiz[today()];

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

  return (
    <div style={{ position: "relative", minHeight: "100dvh", background: "#0C100F", color: "#EEF0EC", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 0, top: 0, right: 0, height: 470, overflow: "hidden" }}>
        <div key={m.id} style={{ position: "absolute", inset: 0, transition: `transform 1.4s ${E}`, transform: done ? "scale(1.08)" : "scale(1)" }}>
          <Photo m={m} alt="The animal to guess" priority />
        </div>
      </div>
      <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(8,12,12,.55) 0%,rgba(8,12,12,.05) 30%,rgba(8,12,12,.3) 40vh,rgba(12,16,15,.97) 470px)" }} />
      <span className="grain" />
      <header style={{ position: "absolute", left: 20, right: 20, top: "calc(14px + var(--safe-top))", display: "flex", alignItems: "center", gap: 14, zIndex: 2 }}>
        <button onClick={() => back(href.learn)} aria-label="Close" className="iconbtn glass"><Icon name="close" size={16} stroke={1.8} /></button>
        <div style={{ flex: 1, height: 3, borderRadius: 2, background: "rgba(255,255,255,.25)", overflow: "hidden" }} role="progressbar" aria-valuemin={0} aria-valuemax={ROUNDS} aria-valuenow={round + (done ? 1 : 0)}>
          <span style={{ display: "block", height: "100%", background: "#D8A877", transition: `width .8s ${E}`, width: `${((round + (done ? 1 : 0)) / ROUNDS) * 100}%` }} />
        </div>
        <span className="lab" style={{ color: "#E3B98C" }}>{playedToday && round === 0 ? "Again today" : `${round + 1} of ${ROUNDS}`}</span>
      </header>
      <span style={{ position: "absolute", right: 16, top: "calc(66px + var(--safe-top))", fontSize: 10, opacity: 0.7, zIndex: 2 }}>{credit(m)}</span>
      {hint && !done && (
        <div className="glass" style={{ position: "absolute", left: 20, right: 20, top: "calc(100px + var(--safe-top))", padding: "10px 14px", borderRadius: 16, fontSize: 14, animation: `pop .45s ${E} both`, zIndex: 2 }}>
          <span className="lab" style={{ color: "var(--goldText)" }}>Hint</span><br />It is a {r.answer.g === "birds" ? "bird" : "mammal"}{fam ? ` of the family ${fam}` : ""}.{r.answer.lo !== null && r.answer.hi !== null ? ` It lives between ${r.answer.lo.toLocaleString("en")} and ${r.answer.hi.toLocaleString("en")} m.` : ""}
        </div>
      )}
      {done && <span style={{ position: "absolute", left: 0, right: 0, top: 260, height: 1 }}><Burst /></span>}
      <div style={{ position: "relative", padding: "430px 24px calc(40px + var(--safe-bottom))" }}>
        <div className="lab" style={{ color: "#E2AE70" }}>{r.answer.g === "birds" ? "Birds" : "Mammals"} · photo {round + 1} of {ROUNDS}</div>
        <h1 className="d" style={{ fontSize: 40, lineHeight: 1, marginTop: 8 }}>Who is this?</h1>
        <div style={{ display: "flex", flexDirection: "column", gap: 10, marginTop: 18 }}>
          {r.options.map((o) => {
            const isW = wrong.includes(o.id), isR = done && o.id === r.answer.id;
            return (
              <button key={o.id} onClick={() => pick(o)} aria-disabled={done || isW}
                style={{ height: 56, borderRadius: 28, fontWeight: 600, fontSize: 16, cursor: "pointer", textAlign: "left", padding: "0 22px", transition: `all .5s ${E}`,
                  ...(isR ? { background: "#EEF0EC", color: "#0C100F", border: "1px solid #EEF0EC" }
                    : isW ? { background: "transparent", color: "rgba(238,240,236,.4)", border: "1px dashed rgba(238,240,236,.25)", textDecoration: "line-through", animation: "wiggle .35s ease-in-out" }
                    : done ? { background: "transparent", color: "rgba(238,240,236,.4)", border: "1px solid rgba(238,240,236,.15)" }
                    : { background: "rgba(255,255,255,.06)", color: "#EEF0EC", border: "1px solid rgba(238,240,236,.22)" }) }}>
                {o.n}
              </button>
            );
          })}
        </div>
        {!done && !hint && <button onClick={() => setHint(true)} style={{ marginTop: 10, height: 44, padding: 0, border: 0, background: "transparent", color: "#E3B98C", fontWeight: 600, fontSize: 14, cursor: "pointer" }}>Give me a hint</button>}
        {last && (
          <div key={last} style={{ marginTop: 12, animation: `up .6s ${E} both` }} aria-live="polite">
            <div className="d" style={{ fontSize: 24, color: done ? "#8CC8B0" : "#E3B98C" }}>{done ? (wrong.length ? "You got there." : "First try.") : "Not this one. Try again."}</div>
            <p style={{ fontSize: 15, lineHeight: 1.5, marginTop: 6, color: "#C9D0CC" }}>
              {done ? `The ${r.answer.n.toLowerCase()}. ${idText(answer)}` : lastEntry ? `That would be the ${lastEntry.names.english?.toLowerCase()}: ${idText(lastEntry).replace(/^./, (c) => c.toLowerCase())}` : ""}
            </p>
            {done && (
              <div style={{ display: "flex", gap: 10, marginTop: 16, flexWrap: "wrap" }}>
                <button className="primary" style={{ background: "#EEF0EC", color: "#0C100F" }} onClick={next}>{round + 1 < ROUNDS ? "Next photo" : "See how you did"}</button>
                <a href={href.entry(r.answer.id)} className="secondary" style={{ color: "#EEF0EC", borderColor: "rgba(238,240,236,.3)", display: "inline-flex", alignItems: "center", textDecoration: "none", height: 56 }}>Read about it</a>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
