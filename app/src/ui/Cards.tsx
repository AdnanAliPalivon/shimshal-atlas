import { useState } from "react";
import { nameText, thumb } from "@/lib/data";
import { href } from "@/lib/router";
import type { Index, IndexEntry } from "@/lib/types";
import { Trust, groupVar } from "@/ui/parts";

const ROWS = 3;

/** One card: picture, then the scientific name, then the common name. */
export function EntryCard({ e, big }: { e: IndexEntry; big?: boolean }) {
  const sci = e.s && e.s !== e.n ? e.s : null;
  return (
    <a href={href.entry(e.id)} className="card tap" style={{ display: "block", overflow: "hidden", color: "inherit", textDecoration: "none" }}>
      <div style={{ position: "relative", aspectRatio: big ? "4 / 3" : "1 / 1", background: `color-mix(in srgb, ${groupVar(e.g)} 16%, var(--card))` }}>
        {e.img ? <img src={thumb(e.img)} alt="" loading="lazy" decoding="async" className="cover" />
          : <span className="contour" style={{ position: "absolute", inset: 0, opacity: 0.7 }} />}
        {!e.img && <span className="d" aria-hidden="true" style={{ position: "absolute", inset: 0, display: "grid", placeItems: "center", fontSize: big ? 40 : 28, color: groupVar(e.g), opacity: 0.6 }}>{(e.n || "?").slice(0, 1)}</span>}
      </div>
      <div style={{ padding: big ? "10px 12px 12px" : "8px 9px 10px" }}>
        {sci && <div className="di" style={{ fontSize: big ? 14 : 12, lineHeight: 1.2, color: "var(--soft)", overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{sci}</div>}
        <div style={{ fontSize: big ? 16 : 13, fontWeight: 600, lineHeight: 1.2, marginTop: sci ? 2 : 0, display: "-webkit-box", WebkitLineClamp: 2, WebkitBoxOrient: "vertical", overflow: "hidden" }}>{e.n}</div>
        {e.L > 2 && <div style={{ marginTop: 5 }}><Trust level={e.L} small /></div>}
      </div>
    </a>
  );
}

/** Up to three cards a row and three rows; the rest fold away behind a fade that opens on tap. */
export function CardGroup({ label, list, color }: { label: string; list: IndexEntry[]; color: string }) {
  const [open, setOpen] = useState(false);
  const cols = Math.min(list.length, 3);
  const limit = cols * ROWS;
  const folded = !open && list.length > limit;
  const shown = folded ? list.slice(0, limit + cols) : list; // one extra row peeks under the fade
  return (
    <section style={{ marginTop: 22, scrollMarginTop: 130 }} id={`grp-${label}`}>
      <h2 style={{ display: "flex", alignItems: "baseline", gap: 8, padding: "0 4px" }}>
        <span className="lab" style={{ color }}>{label}</span>
        <span className="ref">{list.length}</span>
      </h2>
      <div style={{ position: "relative", marginTop: 10 }}>
        <div style={{ display: "grid", gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))`, gap: 10 }}>
          {shown.map((e) => <EntryCard key={e.id} e={e} big={cols < 3} />)}
        </div>
        {folded && (
          <button onClick={() => setOpen(true)} aria-label={`Show all ${list.length} ${label}`}
            style={{ position: "absolute", left: -2, right: -2, bottom: -2, height: "34%", border: 0, cursor: "pointer", display: "flex", alignItems: "flex-end", justifyContent: "center", paddingBottom: 14,
              background: "linear-gradient(180deg, transparent 0%, var(--bg) 62%)", backdropFilter: "blur(3px)", WebkitBackdropFilter: "blur(3px)",
              maskImage: "linear-gradient(180deg, transparent, #000 40%)", WebkitMaskImage: "linear-gradient(180deg, transparent, #000 40%)" }}>
            <span className="pill glass" style={{ display: "inline-flex", alignItems: "center", gap: 6, fontWeight: 600, fontSize: 13 }}>
              Show all {list.length}
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><path d="M6 9l6 6 6-6" /></svg>
            </span>
          </button>
        )}
      </div>
    </section>
  );
}

/** Category chips that jump straight to a group, then each group as cards. */
export function GroupedCards({ index, list }: { index: Index; list: IndexEntry[] }) {
  const groups = index.groups.filter((g) => list.some((e) => e.g === g.key));
  return (
    <>
      {groups.length > 1 && (
        <nav className="chips" aria-label="Jump to" style={{ position: "sticky", top: "calc(64px + var(--safe-top))", zIndex: 5, padding: "6px 0", marginTop: 8 }} data-noswipe>
          {groups.map((g) => (
            <button key={g.key} className="pill glass" onClick={() => document.getElementById(`grp-${g.label}`)?.scrollIntoView({ behavior: "smooth", block: "start" })} style={{ flexShrink: 0, display: "inline-flex", alignItems: "center", gap: 6 }}>
              <span style={{ width: 7, height: 7, borderRadius: 4, background: groupVar(g.key) }} />{g.label}
            </button>
          ))}
        </nav>
      )}
      {groups.map((g) => <CardGroup key={g.key} label={g.label} color={groupVar(g.key)} list={list.filter((e) => e.g === g.key)} />)}
    </>
  );
}

export const wakhiOf = (e: IndexEntry) => nameText(e.w);
