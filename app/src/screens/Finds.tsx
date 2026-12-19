import { MapCredits } from "@/screens/SatMap";
import { useRef, useState } from "react";
import { savePicturesOffline, saveSoundsOffline, useIndex, useMedia, useSounds, useSources } from "@/lib/data";
import { href } from "@/lib/router";
import { clearAll, exportBackup, importBackup, update, usePersonal } from "@/lib/store";
import { BackButton, Failed, Loading, Section, Trust, groupVar, upAt } from "@/ui/parts";

export function Finds() {
  const idx = useIndex(), med = useMedia();
  const p = usePersonal();
  const file = useRef<HTMLInputElement>(null);
  const [msg, setMsg] = useState("");
  const [pics, setPics] = useState<string | null>(null);
  const [snds, setSnds] = useState<string | null>(null);
  const snd = useSounds();
  const soundCount = snd.data ? Object.values(snd.data).flat().length : 0;
  if (idx.error || med.error) return <Failed error={(idx.error || med.error)!} />;
  if (!idx.data || !med.data) return <Loading />;
  const byId = Object.fromEntries(idx.data.entries.map((e) => [e.id, e]));
  const met = Object.entries(p.met).sort((a, b) => b[1].localeCompare(a[1])).map(([id]) => byId[id]).filter(Boolean);
  const saved = Object.entries(p.saved).sort((a, b) => b[1].localeCompare(a[1])).map(([id]) => byId[id]).filter(Boolean);
  const quizDays = Object.values(p.quiz).reduce((s, q) => s + q.right, 0);
  const media = med.data;

  const download = () => {
    const blob = new Blob([exportBackup()], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `shimshal-atlas-finds-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  const restore = async (f: File) => {
    const text = await f.text();
    let n = 0;
    try { n = Object.keys(JSON.parse(text).met || {}).length; } catch { /* checked by importBackup */ }
    if (met.length && !confirm(`Replace your ${met.length} stamps on this phone with the ${n} in this backup?`)) return;
    setMsg(importBackup(text) ? "Your finds are back." : "That file isn't an atlas backup.");
  };

  return (
    <>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))", paddingLeft: 20, paddingRight: 20 }}>
        <div className="lab soft">My finds</div>
        <h1 className="d" style={{ fontSize: 40, lineHeight: 1, marginTop: 6 }}>{met.length ? "Your valley, so far." : "Your valley starts here."}</h1>
      </header>
      <section className="pad" style={{ paddingTop: 20 }}>
        <div className="card" style={{ padding: 20, display: "grid", gridTemplateColumns: "repeat(3,1fr)", textAlign: "center" }}>
          {([[met.length, "Met"], [saved.length, "Saved"], [quizDays, "Guessed right"]] as const).map(([n, l], i) => (
            <div key={l} style={{ borderLeft: i ? "1px solid var(--hair)" : 0 }}><div className="d" style={{ fontSize: 36 }}>{n}</div><div className="lab soft" style={{ marginTop: 4, fontSize: 10 }}>{l}</div></div>
          ))}
        </div>

        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", margin: "26px 4px 0" }}><h2 className="d" style={{ fontSize: 24 }}>Stamps</h2>{met.length > 0 && <span className="small soft">Latest first</span>}</div>
        {met.length === 0 ? (
          <p className="soft" style={{ margin: "10px 4px 0", lineHeight: 1.5 }}>When you see a bird, animal, plant or place from the atlas, open its page and tap “I've met one”. It earns a stamp here.</p>
        ) : null}
        {met.length === 0 ? (
          <a className="secondary" href={href.home} style={{ display: "inline-flex", alignItems: "center", textDecoration: "none", margin: "14px 4px 0" }}>Find something to meet</a>
        ) : (
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(76px, 1fr))", gap: "14px 8px", marginTop: 14 }}>
            {met.map((e, i) => (
              <a key={e.id} href={href.entry(e.id)} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 8, textDecoration: "none", ...upAt(Math.min(i, 12), 0.1) }}>
                <span style={{ position: "relative", width: 74, height: 74, borderRadius: 37, padding: 3, background: "conic-gradient(from 200deg,var(--gold),#F2D9B5,var(--gold),#8C5A23,var(--gold))", boxShadow: "0 6px 16px -6px rgba(0,0,0,.35)" }}>
                  {e.img && media[e.img] ? <img src={`./media/thumb/${e.img}.webp`} alt="" style={{ width: "100%", height: "100%", borderRadius: "50%", objectFit: "cover", border: "2px solid var(--bg)" }} /> : <span className="contour" style={{ display: "block", width: "100%", height: "100%", borderRadius: "50%", border: "2px solid var(--bg)" }} />}
                  <span style={{ position: "absolute", right: -2, bottom: 2, width: 14, height: 14, borderRadius: 7, background: groupVar(e.g), border: "2px solid var(--bg)" }} />
                </span>
                <span style={{ fontSize: 11, textAlign: "center", lineHeight: 1.2 }}>{e.n}</span>
              </a>
            ))}
          </div>
        )}

        <h2 className="d" style={{ fontSize: 24, margin: "28px 4px 0" }}>Saved</h2>
        {saved.length === 0 ? <p className="soft" style={{ margin: "10px 4px 0" }}>Tap the bookmark on any page to keep it here.</p> : (
          <div className="card" style={{ marginTop: 12, overflow: "hidden" }}>
            {saved.map((e) => (
              <a key={e.id} href={href.entry(e.id)} className="row">
                <span className="dot" style={{ background: groupVar(e.g) }} />
                <span className="d" style={{ flex: 1, fontSize: 17 }}>{e.n}</span>
                <Trust level={e.L} small />
              </a>
            ))}
          </div>
        )}

        <Section kicker="Your data" title="It stays on this phone.">
          <p className="small soft" style={{ lineHeight: 1.5 }}>There is no account and nothing is sent anywhere. Save a backup file to move your finds to another device.</p>
          <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 14 }}>
            <button className="secondary" onClick={download}>Save a backup</button>
            <button className="secondary" onClick={() => file.current?.click()}>Restore</button>
            <input ref={file} type="file" accept="application/json,.json" hidden onChange={(e) => e.target.files?.[0] && restore(e.target.files[0])} />
          </div>
          {msg && <p className="small" style={{ marginTop: 10 }} role="status">{msg}</p>}
          <hr className="hair" style={{ margin: "18px 0" }} />
          <p className="small soft" style={{ lineHeight: 1.5 }}>Pages you open stay available offline. Going somewhere without signal? Save every picture now (about {Math.round(Object.keys(media).length * 0.12)} MB).</p>
          <button className="secondary" style={{ marginTop: 10 }} disabled={pics !== null && pics !== "done"} onClick={async () => {
            setPics("0%");
            const ok = await savePicturesOffline((d, n) => setPics(`${Math.round((d / n) * 100)}%`));
            setPics(ok ? "done" : null);
          }}>{pics === null ? "Save all pictures for offline" : pics === "done" ? "All pictures saved" : `Saving… ${pics}`}</button>
          {soundCount > 0 && (
            <>
              <p className="small soft" style={{ lineHeight: 1.5, marginTop: 16 }}>Bird songs and animal calls play when you are online. Save all {soundCount} sounds to hear them anywhere (about {Math.max(1, Math.round(soundCount * 0.15))} MB).</p>
              <button className="secondary" style={{ marginTop: 10 }} disabled={snds !== null && snds !== "done"} onClick={async () => {
                setSnds("0%");
                const ok = await saveSoundsOffline((d, n) => setSnds(`${Math.round((d / n) * 100)}%`));
                setSnds(ok ? "done" : null);
              }}>{snds === null ? "Save all sounds for offline" : snds === "done" ? "All sounds saved" : `Saving… ${snds}`}</button>
            </>
          )}
          <hr className="hair" style={{ margin: "18px 0" }} />
          <div role="radiogroup" aria-label="Appearance" className="chips">
            {([[null, "Match phone"], [false, "Light"], [true, "Dark"]] as const).map(([v, l]) => (
              <button key={l} role="radio" aria-checked={p.dark === v} className="pill" style={{ height: 36, fontSize: 13 }} onClick={() => update((s) => ({ ...s, dark: v }))}>{l}</button>
            ))}
          </div>
          <button className="link" style={{ background: "none", border: 0, padding: "0 2px", minHeight: 44, marginTop: 6, cursor: "pointer", color: "var(--rocks)", fontSize: 14 }}
            onClick={() => { if (confirm("Remove all your stamps, saved pages and quiz history from this phone? This cannot be undone.")) clearAll(); }}>Clear my finds</button>
        </Section>

        <div style={{ marginTop: 12, padding: "16px 18px", borderRadius: 20, border: "1px dashed var(--hair)" }}>
          <div className="lab soft">Coming later</div>
          <p className="small" style={{ marginTop: 6, lineHeight: 1.5 }}>Sharing your sightings, photos and Wakhi names with the atlas, checked by reviewers before anything is added.</p>
        </div>
        <a href={href.about} className="link" style={{ display: "inline-flex", alignItems: "center", minHeight: 44, margin: "10px 4px 0" }}>About the atlas and its sources ›</a>
      </section>
    </>
  );
}

export function About() {
  const idx = useIndex(), med = useMedia(), src = useSources();
  if (idx.error || med.error || src.error) return <Failed error={(idx.error || med.error || src.error)!} />;
  if (!idx.data || !med.data || !src.data) return <Loading />;
  const s = idx.data.stats;
  const photos = Object.values(med.data);
  return (
    <article>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))", paddingLeft: 20, paddingRight: 20 }}>
        <BackButton to={href.finds} />
        <h1 className="d" style={{ fontSize: 38, lineHeight: 1.02, marginTop: 18 }}>About the atlas</h1>
      </header>
      <div className="pad">
        <Section>
          <p className="prose">Shimshal Atlas records the natural world of Shimshal, Gilgit-Baltistan: its birds, animals, plants, stones, ice and places. Every entry is graded by how strong its evidence is, and every statement points to its source.</p>
        </Section>
        <Section kicker="What's inside">
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 14 }}>
            <thead><tr className="soft" style={{ textAlign: "left" }}><th style={{ fontWeight: 600, padding: "4px 0" }}>Group</th><th style={{ fontWeight: 600, textAlign: "right" }}>Listed</th><th style={{ fontWeight: 600, textAlign: "right" }}>Confirmed</th></tr></thead>
            <tbody>
              {idx.data.groups.map((g) => <tr key={g.key} style={{ borderTop: "1px solid var(--hair)" }}><td style={{ padding: "8px 0" }}><span className="dot" style={{ display: "inline-block", marginRight: 8, background: groupVar(g.key) }} />{g.label}</td><td style={{ textAlign: "right" }}>{s.groups[g.key].total}</td><td style={{ textAlign: "right" }}>{s.groups[g.key].confirmed}</td></tr>)}
              <tr style={{ borderTop: "1px solid var(--hair)", fontWeight: 700 }}><td style={{ padding: "8px 0" }}>All</td><td style={{ textAlign: "right" }}>{s.total}</td><td style={{ textAlign: "right" }}>{s.confirmed}</td></tr>
            </tbody>
          </table>
          <p className="tiny soft" style={{ marginTop: 10 }}>Confirmed means evidence level 1 or 2. Likely and unconfirmed entries are listed but never counted as confirmed.</p>
        </Section>
        <Section kicker="Evidence levels">
          {[1, 2, 3, 4, 5].map((L) => <div key={L} style={{ marginTop: L > 1 ? 10 : 0 }}><Trust level={L as 1} /><p className="small soft" style={{ marginTop: 2 }}>Level {L}. {["", "Documented in literature or an authoritative survey specific to Shimshal.", "Seen locally, with a photo, specimen or reliable identification.", "Reported by the community, not independently checked.", "Recorded nearby and plausible here, not confirmed.", "Too little evidence, or uncertain identity or place."][L]}</p></div>)}
        </Section>
        <Section kicker="Pictures and sources">
          <p className="small" style={{ lineHeight: 1.55 }}>{photos.length} pictures, each used under its own open licence or in the public domain, credited under Sources & credits on its page and listed below. {photos.filter((m) => m.inShimshal).length} were taken in Shimshal; the rest show what a species looks like elsewhere. {Object.keys(src.data).length} source records support the catalogue. No picture is AI-generated.</p>
          <p className="small soft" style={{ lineHeight: 1.55, marginTop: 8 }}>Fonts: Fraunces and Figtree (SIL Open Font License).</p>
          <h3 className="lab soft" style={{ marginTop: 14 }}>Map</h3>
          <MapCredits />
          <details style={{ marginTop: 14 }}>
            <summary className="link" style={{ fontSize: 14 }}>Every picture's credit ({photos.length})</summary>
            <ol className="ref" style={{ paddingLeft: 18, lineHeight: 1.5 }}>
              {photos.map((m) => <li key={m.id} style={{ marginTop: 4 }}><a className="link" href={m.sourceUrl} target="_blank" rel="noopener noreferrer">{m.attribution}</a></li>)}
            </ol>
          </details>
        </Section>
        <Section kicker="Privacy">
          <p className="small" style={{ lineHeight: 1.55 }}>No accounts, no tracking, no ads. Your stamps and saved pages are kept only in this browser. Exact locations of threatened wildlife are never shown.</p>
        </Section>
      </div>
    </article>
  );
}
