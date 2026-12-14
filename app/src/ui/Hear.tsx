import { useEffect, useRef, useState } from "react";
import { soundUrl } from "@/lib/data";
import type { Sound } from "@/lib/types";

/** A round play button with bars that dance while the recording plays. */
export function Hear({ s, name }: { s: Sound; name: string }) {
  const el = useRef<HTMLAudioElement | null>(null);
  const [on, setOn] = useState(false);
  const [left, setLeft] = useState(1);
  useEffect(() => () => { el.current?.pause(); }, []);
  const toggle = () => {
    if (!el.current) {
      el.current = new Audio(soundUrl(s.id));
      el.current.addEventListener("ended", () => { setOn(false); setLeft(1); });
      el.current.addEventListener("timeupdate", () => { const a = el.current!; if (a.duration) setLeft(1 - a.currentTime / a.duration); });
    }
    if (on) { el.current.pause(); setOn(false); } else { el.current.play().then(() => setOn(true), () => setOn(false)); }
  };
  const label = s.kind === "song" ? "Hear its song" : s.kind === "call" ? "Hear its call" : "Hear it";
  return (
    <button className={`hear tap${on ? " on" : ""}`} onClick={toggle} aria-pressed={on} aria-label={`${on ? "Stop" : "Play"}: ${name}, ${label.toLowerCase()}`}>
      <span className="hear-btn" aria-hidden="true">
        {on ? <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14" rx="1" /><rect x="14" y="5" width="4" height="14" rx="1" /></svg>
          : <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5l11 7-11 7z" /></svg>}
        <svg className="hear-ring" viewBox="0 0 44 44"><circle cx="22" cy="22" r="20" pathLength="100" strokeDasharray={`${(1 - left) * 100} 100`} /></svg>
      </span>
      <span style={{ flex: 1, textAlign: "left" }}>
        <span style={{ display: "block", fontWeight: 600, fontSize: 15 }}>{label}</span>
        <span className="soft" style={{ fontSize: 12 }}>{s.inShimshal ? "Recorded in Shimshal" : s.where ? `Recorded in ${s.where.split(",").slice(-1)[0].trim()}` : "A recording"}{s.seconds ? ` · ${Math.round(s.seconds)} s` : ""}</span>
      </span>
      <span className="bars" aria-hidden="true">{[0, 1, 2, 3, 4].map((i) => <i key={i} style={{ animationDelay: `${i * 0.12}s` }} />)}</span>
    </button>
  );
}
