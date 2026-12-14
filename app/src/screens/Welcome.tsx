import { useState } from "react";
import { useIndex, useMedia } from "@/lib/data";
import { href } from "@/lib/router";
import { update } from "@/lib/store";
import type { Media } from "@/lib/types";
import { E, Photo, credit } from "@/ui/parts";

export function Welcome() {
  const idx = useIndex(), med = useMedia();
  const [i, setI] = useState(0);
  const media = med.data || {};
  const entries = idx.data?.entries || [];
  const photoOf = (id: string): Media | undefined => { const e = entries.find((x) => x.id === id); return e?.img ? media[e.img] : undefined; };
  const local = Object.values(media).find((m) => m.inShimshal && m.kind === "photograph" && m.w > m.h);
  const slides = [
    { img: photoOf("SA-LAK-0001") || local, kicker: "Welcome", title: "A valley, recorded with care.", text: "Birds, animals, plants, stones and places of Shimshal, gathered from surveys, records and the people who live here." },
    { img: local, kicker: "Honest by design", title: "Every entry says how sure we are.", text: "Five dots and a plain word: confirmed, local knowledge, likely nearby or still unconfirmed. Doubt is allowed here." },
    { img: photoOf("SA-MAM-0001"), kicker: "Some things stay secret", title: "We protect the shy ones.", text: "For threatened animals we never show exact places. You will always see why." },
  ];
  const cur = slides[i], last = i === slides.length - 1;
  const finish = () => { update((p) => ({ ...p, welcomed: true })); location.hash = href.home; };

  return (
    <div style={{ position: "relative", height: "100dvh", minHeight: 600, overflow: "hidden", background: "#0C100F" }}>
      {slides.map((s, k) => s.img && (
        <div key={k} style={{ position: "absolute", inset: 0, transition: `opacity 1.2s ${E}, transform 6s ease-out`, opacity: k === i ? 1 : 0, transform: `scale(${k === i ? 1 : 1.1})` }} aria-hidden={k !== i}>
          <Photo m={s.img} alt="" priority={k === 0} />
        </div>
      ))}
      <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(8,12,12,.35),rgba(8,12,12,0) 30%,rgba(8,12,12,.2) 50%,rgba(8,12,12,.92) 80%)" }} />
      <span className="grain" />
      <div style={{ position: "absolute", left: 24, right: 24, top: "calc(24px + var(--safe-top))", display: "flex", justifyContent: "space-between", alignItems: "center", color: "#fff" }}>
        <span className="lab">Shimshal Atlas</span>
        <button onClick={finish} style={{ border: 0, background: "transparent", color: "#fff", fontWeight: 600, fontSize: 14, cursor: "pointer", height: 44, padding: "0 4px" }}>Skip</button>
      </div>
      {cur.img && <span style={{ position: "absolute", left: 24, top: "calc(66px + var(--safe-top))", fontSize: 10, color: "#fff", opacity: 0.65 }}>{credit(cur.img)}</span>}
      <div style={{ position: "absolute", left: 24, right: 24, bottom: "calc(40px + var(--safe-bottom))", color: "#fff" }} aria-live="polite">
        <div className="lab" style={{ color: "#E3B98C" }}>{cur.kicker}</div>
        <h1 key={i} className="d" style={{ fontSize: 42, lineHeight: 1, marginTop: 10, animation: `up .9s ${E} both` }}>{cur.title}</h1>
        <p style={{ fontSize: 16, lineHeight: 1.5, marginTop: 14, color: "#D5DBD7", maxWidth: 340 }}>{cur.text}</p>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginTop: 28 }}>
          <div style={{ display: "flex", gap: 6 }} aria-label={`Step ${i + 1} of ${slides.length}`}>
            {slides.map((_, k) => <span key={k} style={{ display: "block", height: 4, borderRadius: 2, transition: `all .6s ${E}`, width: k === i ? 28 : 8, background: k === i ? "#F4F1EA" : "rgba(244,241,234,.35)" }} />)}
          </div>
          <button onClick={() => (last ? finish() : setI(i + 1))} style={{ height: 56, padding: "0 28px", borderRadius: 28, border: 0, background: "#F4F1EA", color: "#131819", fontWeight: 600, fontSize: 16, cursor: "pointer" }}>{last ? "Begin" : "Next"}</button>
        </div>
      </div>
    </div>
  );
}
