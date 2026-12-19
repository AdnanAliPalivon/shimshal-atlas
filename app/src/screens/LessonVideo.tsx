import { useEffect, useRef, useState } from "react";
import type { LessonVideo as LV } from "@/lib/types";

/* A story's looping video with captions timed to it. The captions are real text under the video (never burned
   in), so they can be read aloud, zoomed and translated. Plays muted and inline; pauses when scrolled away or when
   the tab is hidden. With Reduce Motion on, it waits on its poster until the reader presses play. */
const reduce = () => typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches;

export function LessonVideo({ v, title }: { v: LV; title: string }) {
  const ref = useRef<HTMLVideoElement>(null);
  const box = useRef<HTMLDivElement>(null);
  const [playing, setPlaying] = useState(false);
  const [wanted, setWanted] = useState(() => !reduce()); // the reader's choice: play or pause
  const [step, setStep] = useState(0);
  const [ready, setReady] = useState(false);
  const [failed, setFailed] = useState(false);
  const [progress, setProgress] = useState(0);

  // follow the video's clock for the captions and the thin progress line (only while it plays)
  useEffect(() => {
    const el = ref.current;
    if (!el || !playing) return;
    let raf = 0;
    const tick = () => {
      const t = el.currentTime;
      let k = 0;
      v.steps.forEach((s, i) => { if (t >= s.t) k = i; });
      setStep((p) => (p === k ? p : k));
      setProgress(el.duration ? t / el.duration : 0);
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [v.steps, playing]);

  // play only while on screen, the page is visible and the reader has not paused it
  useEffect(() => {
    const el = ref.current, b = box.current;
    if (!el || !b) return;
    let visible = true;
    const sync = () => {
      if (wanted && visible && !document.hidden) el.play().catch((e: DOMException) => { if (e.name === "NotAllowedError") setWanted(false); });
      else el.pause();
    };
    const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting; sync(); }, { threshold: 0.25 });
    io.observe(b);
    document.addEventListener("visibilitychange", sync);
    sync();
    return () => { io.disconnect(); document.removeEventListener("visibilitychange", sync); };
  }, [wanted]);

  const seek = (i: number) => {
    setStep(i);
    const el = ref.current;
    if (el && !failed) el.currentTime = v.steps[i].t + 0.05;
  };

  return (
    <figure style={{ margin: 0 }}>
      <div ref={box} className="lv" style={{ position: "relative", borderRadius: 22, overflow: "hidden", aspectRatio: "16 / 10", background: "#131819", boxShadow: "var(--sh)" }}>
        {v.poster && <img src={v.poster} alt="" aria-hidden="true" decoding="async" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover" }} />}
        {!failed && (
          <video ref={ref} src={v.src} poster={v.poster} muted loop playsInline preload="metadata" disablePictureInPicture
            aria-label={`Animation for "${title}": ${v.steps.map((s) => s.text).join(" ")}`}
            onPlaying={() => { setPlaying(true); setReady(true); }} onPause={() => setPlaying(false)} onLoadedData={() => setReady(true)} onError={() => setFailed(true)}
            style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", opacity: ready ? 1 : 0, transition: "opacity .8s ease" }} />
        )}
        <span aria-hidden="true" style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(0,0,0,.38))", pointerEvents: "none" }} />
        <span className="grain" aria-hidden="true" />
        <span aria-hidden="true" className="lv-bar" style={{ position: "absolute", left: 14, right: 58, bottom: 21, height: 2, borderRadius: 1, background: "rgba(255,255,255,.22)", overflow: "hidden" }}>
          <span style={{ display: "block", height: "100%", width: "100%", background: "rgba(255,255,255,.85)", transformOrigin: "left", transform: `scaleX(${progress})` }} />
        </span>
        {failed && (
          <span style={{ position: "absolute", left: 14, right: 14, bottom: 14, color: "#fff", fontSize: 13.5, lineHeight: 1.35, textShadow: "0 1px 6px rgba(0,0,0,.6)" }}>
            The animation needs a connection. The steps below still work.
          </span>
        )}
        {!failed && (
          <button className="lv-btn tap" onClick={() => setWanted((w) => !w)} aria-label={wanted ? "Pause animation" : "Play animation"} aria-pressed={!wanted}
            style={{ position: "absolute", right: 8, bottom: 6, width: 44, height: 44, borderRadius: 22, border: "1px solid rgba(255,255,255,.28)", background: "rgba(10,14,14,.42)", backdropFilter: "blur(10px)", WebkitBackdropFilter: "blur(10px)", color: "#fff", display: "grid", placeItems: "center", cursor: "pointer" }}>
            {wanted
              ? <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="4" width="4" height="16" rx="1.2" /><rect x="14" y="4" width="4" height="16" rx="1.2" /></svg>
              : <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15a1 1 0 0 0 1.5.86l12-7.5a1 1 0 0 0 0-1.72l-12-7.5A1 1 0 0 0 7 4.5z" /></svg>}
          </button>
        )}
      </div>
      <figcaption style={{ display: "flex", gap: 12, alignItems: "flex-start", marginTop: 12 }}>
        <span style={{ display: "flex", margin: "-11px 0 0 -6px" }}>
          {v.steps.map((_, i) => (
            <button key={i} aria-label={`Go to part ${i + 1}: ${v.steps[i].text}`} aria-current={i === step ? "step" : undefined} onClick={() => seek(i)} className="lv-dot"
              style={{ height: 44, minWidth: 24, padding: "0 3px", border: 0, background: "transparent", cursor: "pointer", display: "grid", placeItems: "center" }}>
              <span style={{ display: "block", width: i === step ? 18 : 8, height: 8, borderRadius: 4, background: i === step ? "var(--gold)" : "var(--hair)", transition: "width .35s cubic-bezier(.2,.8,.2,1), background-color .35s" }} />
            </button>
          ))}
        </span>
        {/* every caption sits in the same grid cell, so the tallest one sets the height and the text below never jumps */}
        <span style={{ flex: 1, display: "grid", fontSize: 15, lineHeight: 1.45 }}>
          {v.steps.map((s, i) => (
            <span key={i} aria-hidden={i !== step} style={{ gridArea: "1 / 1", opacity: i === step ? 1 : 0, transition: "opacity .6s ease" }}>{s.text}</span>
          ))}
        </span>
      </figcaption>
    </figure>
  );
}

/** One line under the story's sources: who made the video and what it is built from. */
export function VideoCredits({ v }: { v: LV }) {
  if (!v.credits.length && !v.made_with) return null;
  return (
    <details style={{ margin: "10px 4px 0" }}>
      <summary className="link" style={{ fontSize: 14 }}>Video credits ({v.credits.length})</summary>
      {v.made_with && <p className="tiny soft" style={{ marginTop: 6 }}>{v.made_with}</p>}
      <ul style={{ paddingLeft: 18, fontSize: 13, lineHeight: 1.5, marginTop: 4 }}>
        {v.credits.map((c, k) => (
          <li key={k} style={{ marginTop: 6 }}>
            {c.what}: {c.attribution}
            {c.source_url && <> · <a className="link" href={c.source_url} target="_blank" rel="noopener noreferrer">Source</a></>}
            {c.license_url && <> · <a className="link" href={c.license_url} target="_blank" rel="noopener noreferrer">Licence</a></>}
          </li>
        ))}
      </ul>
    </details>
  );
}
