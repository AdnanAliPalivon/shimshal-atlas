import { useState } from "react";
import { dayPick, useIndex, useMedia, useTopics } from "@/lib/data";
import { href } from "@/lib/router";
import { today, update, usePersonal } from "@/lib/store";
import type { GroupKey, IndexEntry, Media } from "@/lib/types";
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
  const animal = dayPick(withPhoto.filter((e) => e.g === "birds" || e.g === "mammals"), 2);
  const topic = top.data ? dayPick(top.data, 3) : undefined;
  const placePhoto = dayPick(entries.filter((e) => e.g === "places" && e.img && media[e.img]), 4);
  const metCount = Object.keys(p.met).length;

  const picks: Record<Mood, { label: string; kicker: string; title: string; img?: Media; href: string }> = {
    one: { label: "1 minute", kicker: "Daily guess", title: "Can you name the animal in the photo?", img: animal?.img ? media[dayPick(withPhoto, 9)!.img!] : undefined, href: href.quiz },
    five: { label: "5 minutes", kicker: "Meet one today", title: animal ? `The ${animal.n.toLowerCase()}` : "Meet one today", img: animal?.img ? media[animal.img] : undefined, href: animal ? href.entry(animal.id) : href.home },
    wander: { label: "Just looking", kicker: "A story", title: topic?.title || "Stories of the valley", img: placePhoto?.img ? media[placePhoto.img] : undefined, href: topic ? href.topic(topic.id) : href.learn },
  };
  const pick = picks[mood];
  const showWelcomeBack = away !== null && away >= 3 && p.greetingDismissed !== today();

  return (
    <>
      <div className="hero" style={{ height: 430, background: "var(--bg)" }}>
        {hero && <Photo m={hero} alt="A view of Shimshal" priority style={{ animation: "drift 18s ease-in-out infinite alternate" }} />}
        <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,rgba(8,12,12,.62) 0%,rgba(8,12,12,.25) 45%,rgba(244,241,234,0) 70%,var(--bg) 100%)" }} />
        <span className="grain" />
        <div style={{ position: "absolute", left: 24, right: 24, top: "calc(62px + var(--safe-top))", color: "#fff", textShadow: "0 1px 14px rgba(0,0,0,.35)" }}>
          <div className="lab" style={{ opacity: 0.9, animation: "fade 1.2s ease-out .2s both" }}>{t.season(now.getMonth())} · {now.toLocaleDateString("en", { weekday: "long" })}</div>
          <h1 className="d" style={{ fontSize: 44, lineHeight: 0.98, marginTop: 10, animation: `up 1s ${E} .3s both` }}>{t.greeting(now.getHours())},<br /><span className="di">Shimshal.</span></h1>
          <p style={{ fontSize: 16, lineHeight: 1.45, marginTop: 14, maxWidth: 300, opacity: 0.95, animation: `up 1s ${E} .45s both` }}>
            {stats.confirmed} living things, stones and places confirmed so far. {stats.total - stats.confirmed} more are still being checked.
          </p>
        </div>
        {hero && <span style={{ position: "absolute", right: 16, top: "calc(30px + var(--safe-top))", fontSize: 10, color: "#fff", opacity: 0.75 }}>{credit(hero)}</span>}
      </div>

      <div className="pad" style={{ position: "relative", marginTop: -92 }}>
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
          {groups.map((g, i) => (
            <Tile key={g.key} k={g.key} label={g.label} total={stats.groups[g.key].total} met={entries.filter((e) => e.g === g.key && p.met[e.id]).length}
              cover={coverFor(entries, g.key, media)} big={i < 2} i={i} />
          ))}
        </div>
      </div>
    </>
  );
}

const COVERS: Partial<Record<GroupKey, string>> = { birds: "SA-BRD-0035", mammals: "SA-MAM-0002", plants: "SA-FLO", rocks: "SA-MIN-0002", places: "SA-LAK-0001" };
function coverFor(entries: IndexEntry[], g: GroupKey, media: Record<string, Media>): Media | undefined {
  const inG = entries.filter((e) => e.g === g && e.img && media[e.img]);
  const preferred = inG.find((e) => COVERS[g] && e.id.startsWith(COVERS[g]!) && e.L <= 2);
  const e = preferred || inG[0];
  return e?.img ? media[e.img] : undefined;
}

function Tile({ k, label, total, met, cover, big, i }: { k: GroupKey; label: string; total: number; met: number; cover?: Media; big: boolean; i: number }) {
  return (
    <a href={href.group(k)} className="tap" style={{ position: "relative", display: "block", height: big ? 196 : 150, borderRadius: 24, overflow: "hidden", textDecoration: "none", boxShadow: "var(--sh)", ...upAt(i, 0.35) }}>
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
