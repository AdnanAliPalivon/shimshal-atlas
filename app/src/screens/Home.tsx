import { useState } from "react";
import { dayPick, useIndex, useMedia, useTopics } from "@/lib/data";
import { href } from "@/lib/router";
import { today, update, usePersonal } from "@/lib/store";
import type { GroupKey, IndexEntry, Media } from "@/lib/types";
import { PLACE_SETS } from "@/lib/placeSets";
import { t } from "@/strings/en";
import { E, Failed, Icon, Loading, Photo, Ring, Thumb, credit, groupVar, upAt } from "@/ui/parts";

type Mood = "one" | "five" | "wander";

export function Home({ away }: { away: number | null }) {
  const idx = useIndex(), med = useMedia(), top = useTopics();
  const p = usePersonal();
  const [mood, setMood] = useState<Mood>("one");
  if (idx.error || med.error) return <Failed error={(idx.error || med.error)!} />;
  if (!idx.data || !med.data) return <Loading />;
  const { stats, groups, entries } = idx.data;
  const media = med.data;

  const now = new Date();
  const localPhotos = Object.values(media).filter((m) => m.inShimshal && m.kind === "photograph" && m.w >= m.h);
  const hero = dayPick(localPhotos, 1);
  const withPhoto = entries.filter((e) => e.img && media[e.img] && e.L <= 2);
  const animals = withPhoto.filter((e) => e.g === "birds" || e.g === "mammals");
  const animal = dayPick(animals, 2);
  const guess = dayPick(animals, 9); // an animal, as the card promises
  const topic = top.data ? dayPick(top.data, 3) : undefined;
  const placePhoto = dayPick(entries.filter((e) => e.g === "places" && e.img && media[e.img]), 4);
  const metCount = Object.keys(p.met).length;

  const picks: Record<Mood, { label: string; kicker: string; title: string; img?: Media; href: string }> = {
    one: { label: "1 minute", kicker: "Daily guess", title: "Can you name the animal in the photo?", img: guess?.img ? media[guess.img] : undefined, href: href.quiz },
    five: { label: "5 minutes", kicker: "Meet one today", title: animal ? `The ${animal.n.toLowerCase()}` : "Meet one today", img: animal?.img ? media[animal.img] : undefined, href: animal ? href.entry(animal.id) : href.home },
    wander: { label: "Just looking", kicker: "A story", title: topic?.title || "Stories of the valley", img: placePhoto?.img ? media[placePhoto.img] : undefined, href: topic ? href.topic(topic.id) : href.learn },
  };
  const pick = picks[mood];
  const showWelcomeBack = away !== null && away >= 3 && p.greetingDismissed !== today();

  return (
    <>
      <div className="hero" style={{ height: "min(600px, 140vw)", background: "var(--bg)" }}>
        {hero && <Photo m={hero} alt="A view of Shimshal" priority style={{ animation: "drift 18s ease-in-out infinite alternate" }} />}
        <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(8,12,12,.42) 0%,rgba(8,12,12,0) 36%,rgba(8,12,12,0) 60%,var(--bg) 100%)" }} />
        <span className="grain" />
        <Greeting hour={now.getHours()} />
        {hero && <span style={{ position: "absolute", right: 16, top: "calc(28px + var(--safe-top))", fontSize: 10, color: "#fff", opacity: 0.75 }}>{credit(hero)}</span>}
      </div>

      <div className="pad" style={{ position: "relative", marginTop: -84 }}>
        <a href={href.search()} className="glass tap" style={{ display: "flex", alignItems: "center", gap: 12, height: 56, borderRadius: 28, padding: "0 20px", textDecoration: "none", color: "var(--soft)", fontSize: 16, boxShadow: "var(--sh)", ...upAt(0, 0.5) }}>
          <Icon name="search" size={19} />Search {stats.total} entries
        </a>

        {showWelcomeBack && (
          <div className="card" style={{ marginTop: 12, padding: "16px 48px 16px 18px", position: "relative", ...upAt(1, 0.55) }}>
            <div className="lab" style={{ color: "var(--goldText)" }}>Welcome back</div>
            <p style={{ fontSize: 15, lineHeight: 1.45, marginTop: 4 }}>It has been {away} days. Nothing to catch up on: the valley is here whenever you are.</p>
            <button onClick={() => update((s) => ({ ...s, greetingDismissed: today() }))} aria-label="Dismiss" style={{ position: "absolute", right: 6, top: 6, width: 42, height: 42, border: 0, background: "transparent", color: "var(--soft)", cursor: "pointer" }}><Icon name="close" /></button>
          </div>
        )}

        <div style={{ marginTop: 22 }}>
          <div className="lab soft" id="time-q">How much time do you have?</div>
          <div role="radiogroup" aria-labelledby="time-q" className="chips" style={{ marginTop: 10 }}>
            {(Object.keys(picks) as Mood[]).map((k) => (
              <button key={k} role="radio" aria-checked={mood === k} className="pill" onClick={() => setMood(k)}>{picks[k].label}</button>
            ))}
          </div>
          <a key={mood} href={pick.href} className="card tap" style={{ marginTop: 12, display: "flex", alignItems: "center", gap: 14, padding: 12, textDecoration: "none", animation: `up .6s ${E} both` }}>
            <span style={{ position: "relative", width: 72, height: 72, borderRadius: 18, overflow: "hidden", flexShrink: 0, background: "var(--mist)" }}>{pick.img && <Thumb m={pick.img} />}</span>
            <span style={{ flex: 1, minWidth: 0 }}>
              <span className="lab" style={{ display: "block", color: "var(--goldText)" }}>{pick.kicker}</span>
              <span className="d" style={{ display: "block", fontSize: 20, lineHeight: 1.12, marginTop: 4 }}>{pick.title}</span>
            </span>
            <span style={{ width: 44, height: 44, borderRadius: 22, background: "var(--ink)", color: "var(--bg)", display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, animation: "pulse 2.4s ease-out infinite" }} aria-hidden="true"><Icon name="next" size={16} stroke={2} /></span>
          </a>
        </div>

        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginTop: 30 }}>
          <h2 className="d" style={{ fontSize: 30 }}>Explore</h2>
          <span className="small soft">{metCount ? `${metCount} met so far` : "Mark what you meet"}</span>
        </div>
        <div className="grid2" style={{ marginTop: 14 }}>
          {groups.flatMap((g): Shelf[] => g.key !== "places" ? [{ key: g.key as string, g: g.key, label: g.label, list: entries.filter((e) => e.g === g.key), cover: COVERS[g.key] }]
            : PLACE_SETS.map((ps) => ({ key: ps.key as string, g: g.key, label: ps.label, list: entries.filter((e) => e.g === "places" && (ps.cats as readonly string[]).includes(e.c)), cover: ps.cover as string })))
            .map((x, i) => (
              <Tile key={x.key} to={x.key} k={x.g} label={x.label} total={x.list.length} met={x.list.filter((e) => p.met[e.id]).length}
                cover={coverFor(x.list, x.cover, media)} big={i < 2} i={i} />
            ))}
        </div>
      </div>
    </>
  );
}

const COVERS: Partial<Record<GroupKey, string>> = { birds: "SA-BRD-0035", mammals: "SA-MAM-0002", plants: "SA-FLO", rocks: "SA-MIN-0002", places: "SA-LAK-0001" };
type Shelf = { key: string; g: GroupKey; label: string; list: IndexEntry[]; cover?: string };
function coverFor(list: IndexEntry[], prefer: string | undefined, media: Record<string, Media>): Media | undefined {
  const inG = list.filter((e) => e.img && media[e.img] && media[e.img].kind !== "satellite_image" && media[e.img].kind !== "map");
  const e = inG.find((x) => prefer && x.id.startsWith(prefer) && x.L <= 2) || inG[0];
  return e?.img ? media[e.img] : undefined;
}

function Tile({ to, k, label, total, met, cover, big, i }: { to: string; k: GroupKey; label: string; total: number; met: number; cover?: Media; big: boolean; i: number }) {
  return (
    <a href={href.group(to)} className="tap" style={{ position: "relative", display: "block", height: big ? 196 : 150, borderRadius: 24, overflow: "hidden", textDecoration: "none", boxShadow: "var(--sh)", ...upAt(i, 0.35) }}>
      {cover ? <Thumb m={cover} /> : <span className="contour" style={{ position: "absolute", inset: 0 }} />}
      <span style={{ position: "absolute", inset: 0, background: cover ? "linear-gradient(180deg,rgba(8,12,12,.05) 30%,rgba(8,12,12,.72))" : "none" }} />
      <span className="grain" />
      {cover && <span style={{ position: "absolute", right: 10, top: 10 }}><Ring value={met} total={total} size={34} label={`${met} of ${total} met`} /></span>}
      <span style={{ position: "absolute", left: 14, right: 12, bottom: 12, color: cover ? "#fff" : "var(--ink)" }}>
        <span className="lab" style={{ display: "flex", alignItems: "center", gap: 6, opacity: 0.9 }}>
          <span style={{ width: 6, height: 6, borderRadius: 3, background: groupVar(k), boxShadow: "0 0 0 2px rgba(255,255,255,.8)" }} />{total}
        </span>
        <span className="d" style={{ display: "block", fontSize: big ? 26 : 21, lineHeight: 1.02, marginTop: 4 }}>{label}</span>
      </span>
    </a>
  );
}

/** Big greeting that rises word by word under a sun (or moon) moving along its arc. */
function Greeting({ hour }: { hour: number }) {
  const words = t.greeting(hour).split(" ");
  const night = hour < 5 || hour >= 19;
  const end = night ? 0 : Math.max(-70, Math.min(70, ((hour - 12) / 7) * 70)); // where the sun sits now
  return (
    <div style={{ position: "absolute", left: 22, right: 22, top: "calc(18px + var(--safe-top))", color: "#fff" }}>
      <svg width="60" height="34" viewBox="0 0 60 34" style={{ overflow: "visible", display: "block" }} aria-hidden="true">
        <path d="M3 31 A27 27 0 0 1 57 31" fill="none" stroke="rgba(255,255,255,.4)" strokeWidth="1" strokeDasharray="2 4" />
        <g className="sunarc" style={{ transformOrigin: "30px 31px", ["--end" as string]: `${end}deg` }}>
          <circle cx="30" cy="4" r="10" fill={night ? "#DDE6F0" : "#F2D9B5"} opacity=".25" className="breathe" style={{ transformOrigin: "30px 4px" }} />
          <circle cx="30" cy="4" r="5" fill={night ? "#E9EEF4" : "#F2D9B5"} />
          {night && <circle cx="32.5" cy="2.5" r="4.2" fill="rgba(20,28,32,.9)" />}
        </g>
      </svg>
      <h1 className="d" style={{ fontSize: "clamp(38px, 11.5vw, 50px)", lineHeight: 1, marginTop: 12, textShadow: "0 2px 24px rgba(0,0,0,.35)" }}>
        {words.map((w, i) => <span key={i} className="rise" style={{ animationDelay: `${0.3 + i * 0.18}s` }}>{w}&nbsp;</span>)}
      </h1>
      <span className="greetline" />
    </div>
  );
}
