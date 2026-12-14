import { useEffect, useMemo, useRef, useState } from "react";
import { nameText, search, useIndex } from "@/lib/data";
import { href } from "@/lib/router";
import { t } from "@/strings/en";
import { kindLabel } from "@/lib/format";
import { BackButton, Failed, Icon, Loading, Trust, groupVar } from "@/ui/parts";

const CHIPS = ["qarga", "glacier", "eagle", "pyrite"];

export function Search({ q: initial }: { q: string }) {
  const idx = useIndex();
  const [q, setQ] = useState(initial);
  const input = useRef<HTMLInputElement>(null);
  useEffect(() => { input.current?.focus(); }, []);
  useEffect(() => { history.replaceState(history.state, "", href.search(q)); }, [q]);
  const hits = useMemo(() => (idx.data ? search(idx.data.entries, q) : []), [idx.data, q]);
  if (idx.error) return <Failed error={idx.error} />;
  if (!idx.data) return <Loading />;
  const shown = hits.slice(0, 80);
  const term = q.trim();

  return (
    <>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}><BackButton to={href.home} /><h1 className="d" style={{ fontSize: 30 }}>Search</h1></div>
        <div style={{ position: "relative", marginTop: 16 }}>
          <span style={{ position: "absolute", left: 16, top: 17, color: "var(--soft)" }}><Icon name="search" /></span>
          <input ref={input} className="search" type="search" value={q} onChange={(e) => setQ(e.target.value)} placeholder={t.searchPlaceholder} aria-label="Search the atlas" autoComplete="off" spellCheck={false} />
        </div>
        <div className="chips" style={{ marginTop: 12 }}>
          {CHIPS.map((c) => <button key={c} className="pill" aria-pressed={q === c} style={{ height: 34, fontWeight: 500 }} onClick={() => setQ(c)}>{c}</button>)}
        </div>
      </header>
      <div className="pad" style={{ paddingTop: 18 }}>
        <div className="lab soft" aria-live="polite">{term ? `${hits.length} ${hits.length === 1 ? "match" : "matches"}` : "Search names in English, Latin or Wakhi"}</div>
        {term && hits.length > 0 && (
          <div className="card" style={{ marginTop: 10, overflow: "hidden" }}>
            {shown.map((h) => {
              const w = nameText(h.w);
              return (
                <a key={h.id} href={href.entry(h.id)} className="row" style={{ animation: "fade .4s ease-out both" }}>
                  <span className="dot" style={{ background: groupVar(h.g) }} />
                  <span style={{ flex: 1, minWidth: 0 }}>
                    <span className="d" style={{ display: "block", fontSize: 18, lineHeight: 1.2 }}>{h.n}</span>
                    <span className="small soft">{[h.s && h.s !== h.n ? h.s : null, w ? `Wakhi: ${w}` : null].filter(Boolean).join(" · ") || " "}</span>
                  </span>
                  <span style={{ display: "flex", flexDirection: "column", alignItems: "flex-end", gap: 4 }}>
                    <span className="lab soft" style={{ fontSize: 10 }}>{kindLabel(h.c)}</span>
                    <Trust level={h.L} small />
                  </span>
                </a>
              );
            })}
          </div>
        )}
        {hits.length > shown.length && <p className="small soft" style={{ marginTop: 10 }}>Showing the first {shown.length}. Type more to narrow it down.</p>}
        {term && hits.length === 0 && (
          <div className="card" style={{ marginTop: 10, padding: "22px 18px" }}>
            <div className="d" style={{ fontSize: 20 }}>Nothing yet for “{term}”.</div>
            <p className="small soft" style={{ marginTop: 6, lineHeight: 1.45 }}>It may not be recorded in Shimshal yet, or it may be spelled differently. Try the English, Latin or Wakhi name.</p>
          </div>
        )}
      </div>
    </>
  );
}
