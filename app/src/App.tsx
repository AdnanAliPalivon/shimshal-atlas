import { useEffect, useLayoutEffect, useState } from "react";
import { useRoute } from "@/lib/router";
import { recordVisit, usePersonal } from "@/lib/store";
import { TabBar } from "@/ui/parts";
import { Home } from "@/screens/Home";
import { Welcome } from "@/screens/Welcome";
import { Search } from "@/screens/Search";
import { Group } from "@/screens/Group";
import { EntryPage } from "@/screens/Entry";
import { Quiz } from "@/screens/Quiz";
import { MapScreen, ZoneList } from "@/screens/Map";
import { Learn, TopicPage } from "@/screens/Learn";
import { Finds, About } from "@/screens/Finds";

let awayDays: number | null = null;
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

  // each new page starts at the top
  const key = JSON.stringify(r);
  useLayoutEffect(() => { window.scrollTo(0, 0); }, [key]);

  if (!p.welcomed && r.name !== "welcome" && r.name !== "entry") return <div className="app"><Welcome /></div>;

  let screen;
  switch (r.name) {
    case "home": screen = <Home away={away} />; break;
    case "welcome": screen = <Welcome />; break;
    case "search": screen = <Search q={r.q} />; break;
    case "group": screen = <Group k={r.key} />; break;
    case "entry": screen = <EntryPage id={r.id} />; break;
    case "quiz": screen = <Quiz />; break;
    case "map": screen = <MapScreen zone={r.zone} />; break;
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
  return (
    <div className="app">
      <main key={key} className="screen">{screen}</main>
      {!noTabs && <TabBar />}
    </div>
  );
}
