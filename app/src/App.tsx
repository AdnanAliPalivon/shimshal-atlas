import { useEffect, useLayoutEffect, useRef, useState, type TouchEvent } from "react";
import { href } from "@/lib/router";
import { useRoute } from "@/lib/router";
import { recordVisit, usePersonal } from "@/lib/store";
import { ScreenBoundary, TabBar } from "@/ui/parts";
import { Home } from "@/screens/Home";
import { Welcome } from "@/screens/Welcome";
import { Search } from "@/screens/Search";
import { Group } from "@/screens/Group";
import { Places } from "@/screens/Places";
import { PLACE_SETS } from "@/lib/placeSets";
import type { GroupKey } from "@/lib/types";
import { EntryPage } from "@/screens/Entry";
import { Quiz } from "@/screens/Quiz";
import { MapScreen, ZoneList } from "@/screens/Map";
import { Learn, TopicPage } from "@/screens/Learn";
import { Finds, About } from "@/screens/Finds";

let awayDays: number | null = null;
const TABS = ["home", "map", "learn", "finds"] as const;
const TAB_HREF = [href.home, href.map(), href.learn, href.finds];
let slide: "slideL" | "slideR" | null = null;
let visited = false;

export function App() {
  const r = useRoute();
  const p = usePersonal();
  const [away] = useState(() => {
    if (!visited) { visited = true; awayDays = recordVisit(); }
    return awayDays;
  });

  // dark mode: the user's choice, or the device's
  useEffect(() => {
    const mq = matchMedia("(prefers-color-scheme: dark)");
    const apply = () => document.documentElement.classList.toggle("dark", p.dark ?? mq.matches);
    apply();
    mq.addEventListener("change", apply);
    return () => mq.removeEventListener("change", apply);
  }, [p.dark]);

  // swipe left/right between the four main tabs
  const start = useRef<{ x: number; y: number; ok: boolean } | null>(null);
  const onTouchStart = (e: TouchEvent) => {
    const el = e.target as HTMLElement;
    const ok = !el.closest("[data-noswipe], .chips, input, textarea, button[aria-label='Flip card']");
    start.current = { x: e.touches[0].clientX, y: e.touches[0].clientY, ok };
  };
  const onTouchEnd = (e: TouchEvent) => {
    const s0 = start.current; start.current = null;
    const i = TABS.indexOf(r.name as (typeof TABS)[number]);
    if (!s0 || !s0.ok || i < 0) return;
    const dx = e.changedTouches[0].clientX - s0.x, dy = e.changedTouches[0].clientY - s0.y;
    if (Math.abs(dx) < 70 || Math.abs(dx) < Math.abs(dy) * 2) return;
    const j = i + (dx < 0 ? 1 : -1);
    if (j < 0 || j >= TABS.length) return;
    slide = dx < 0 ? "slideL" : "slideR";
    location.hash = TAB_HREF[j];
  };

  // each new page starts at the top
  const key = JSON.stringify(r);
  const mainRef = useRef<HTMLElement>(null);
  useLayoutEffect(() => { window.scrollTo(0, 0); }, [key]);
  // move focus to the new page so screen readers and keyboards start there (not on the first page load)
  const firstPage = useRef(true);
  useEffect(() => { if (firstPage.current) { firstPage.current = false; return; } mainRef.current?.focus({ preventScroll: true }); }, [key]);
  useEffect(() => {
    // floating buttons get a soft backdrop once the page has scrolled past its photo
    const on = () => document.documentElement.classList.toggle("scrolled", window.scrollY > 180);
    on(); window.addEventListener("scroll", on, { passive: true });
    return () => window.removeEventListener("scroll", on);
  }, [key]);
  useEffect(() => { slide = null; }, [key]);

  if (!p.welcomed && r.name !== "welcome" && r.name !== "entry") return <div className="app"><Welcome /></div>;

  let screen;
  switch (r.name) {
    case "home": screen = <Home away={away} />; break;
    case "welcome": screen = <Welcome />; break;
    case "search": screen = <Search q={r.q} />; break;
    case "group": screen = r.key === "places" || PLACE_SETS.some((x) => x.key === r.key) ? <Places set={r.key} /> : <Group k={r.key as GroupKey} />; break;
    case "entry": screen = <EntryPage id={r.id} />; break;
    case "quiz": screen = <Quiz />; break;
    case "map": screen = <MapScreen />; break;
    case "zone": screen = <ZoneList zone={r.zone} />; break;
    case "learn": screen = <Learn />; break;
    case "topic": screen = <TopicPage id={r.id} />; break;
    case "finds": screen = <Finds />; break;
    case "about": screen = <About />; break;
    default: screen = (
      <div className="pad24" style={{ paddingTop: 120 }}>
        <h1 className="d" style={{ fontSize: 32 }}>Nothing here.</h1>
        <a className="link" href="#/" style={{ display: "inline-block", marginTop: 12 }}>Go to Explore</a>
      </div>
    );
  }
  const noTabs = r.name === "welcome" || r.name === "quiz";
  const tabIndex = TABS.indexOf(r.name as (typeof TABS)[number]);
  return (
    <div className="app">
      <main key={key} ref={mainRef} tabIndex={-1} className={noTabs ? "screen full" : "screen"} onTouchStart={onTouchStart} onTouchEnd={onTouchEnd}
        style={{ outline: "none", ...(slide && tabIndex >= 0 ? { animation: `${slide} .45s cubic-bezier(.2,.8,.2,1) both` } : {}) }}><ScreenBoundary key={key}>{screen}</ScreenBoundary></main>
      {!noTabs && <TabBar />}
    </div>
  );
}
