import { Fragment, useState, type CSSProperties, type ReactNode } from "react";
import { loadEntry, nameText, thumb, useAsync, useIndex, useMedia, useSounds, useSources } from "@/lib/data";
import { Hear } from "@/ui/Hear";
import { IUCN, LABEL, clean, kindLabel, mohsRange, num } from "@/lib/format";
import { href } from "@/lib/router";
import { toggle, update, usePersonal } from "@/lib/store";
import type { Claim, Entry, IndexEntry, Media, Sound, Source } from "@/lib/types";
import { t } from "@/strings/en";
import { Glance } from "@/screens/Glance";
import { placeSet } from "@/lib/placeSets";
import { SurgeFacts, SurgeTimeline, ThenCard, Wipe, hasSurge } from "@/screens/Surge";
import { Altitude, AltitudeScale, BackButton, E, Failed, Icon, Loading, Photo, Section, Thumb, Trust, Burst, groupVar } from "@/ui/parts";

const CLAIM_REF = /^SA-[A-Z]{3}-\d{4}\/C\d+$/;
const ENTRY_REF = /^SA-[A-Z]{3}-\d{4}/;

export function EntryPage({ id }: { id: string }) {
  const ent = useAsync(() => loadEntry(id), [id]);
  const idx = useIndex(), med = useMedia(), src = useSources();
  const err = ent.error || idx.error || med.error || src.error;
  if (err) return <Failed error={err} />;
  if (ent.data === null && !ent.error && idx.data) {
    if (!idx.data.entries.some((e) => e.id === id)) return <Failed error={new Error(`No entry ${id}`)} />;
  }
  if (!ent.data || !idx.data || !med.data || !src.data) return <Loading />;
  return <EntryView e={ent.data} index={idx.data.entries} media={med.data} sources={src.data} />;
}

function EntryView({ e, index, media, sources }: { e: Entry; index: IndexEntry[]; media: Record<string, Media>; sources: Record<string, Source> }) {
  const p = usePersonal();
  const snd = useSounds();
  const sounds = snd.data?.[e.id] || [];
  const [trustOpen, setTrustOpen] = useState(false);
  const photos = e.media.map((m) => media[m]).filter(Boolean);
  const pair = photos.find((m) => m.pair);
  const after = pair?.pairWith ? media[pair.pairWith] : undefined;
  const old = photos.find((m) => /\b(18\d\d|19[0-4]\d)\b/.test(m.taken || "") && m.kind === "photograph");
  const hero = after ? pair : photos.find((m) => !m.pair && m.kind === "photograph" && m !== old) || photos.find((m) => !m.pair && m.kind !== "map" && m !== old) || photos.find((m) => !m.pair && m.kind !== "map") || photos[0];
  const surge = hasSurge(e.id);
  const claims = Object.fromEntries(e.claims.map((c) => [c.id, c]));
  const a = e.attributes;
  const name = e.names.english || e.names.scientific || e.id;
  const sci = e.names.scientific && e.names.scientific !== name ? e.names.scientific : null;
  const wakhi = nameText(e.names.wakhi);
  const urdu = nameText(e.names.urdu);
  const met = !!p.met[e.id];
  const [justMet, setJustMet] = useState(false); // confetti only right after tapping, not on every visit
  const saved = !!p.saved[e.id];
  const metNo = met ? Object.keys(p.met).sort((x, y) => p.met[x].localeCompare(p.met[y])).indexOf(e.id) + 1 : 0;
  const isLiving = e.domain === "fauna" || e.domain === "flora";
  const meetLabel = e.sensitive ? "I've seen signs of one" : e.group === "places" ? "I've been here" : e.group === "rocks" ? "I've seen this" : e.group === "people" ? "I've seen or done this" : "I've met one";
  const el = a.elevation_m as { min?: number; max?: number; value?: number; date?: string } | undefined;
  const lo = typeof el?.min === "number" ? el.min : null, hi = typeof el?.max === "number" ? el.max : null;
  const mohs = mohsRange(a.mohs);
  // Local-knowledge records told as stories; names have their own place, and claims shown in the details are not repeated.
  // A detail made only of local-knowledge claims is told once, as the story card, and left out of the details.
  const isStory = (c?: Claim) => !!c && c.level === 3 && !/name/.test(c.field);
  const storyKeys = new Set(Object.keys(a).filter((k) => k !== "traditional_uses" && Array.isArray(a[k]) && (a[k] as unknown[]).length > 0 && (a[k] as unknown[]).every((v) => typeof v === "string" && isStory(claims[v]))));
  const referenced = new Set(JSON.stringify(Object.fromEntries(Object.entries(a).filter(([k]) => !storyKeys.has(k)))).match(/SA-[A-Z]{3}-\d{4}\/C\d+/g) || []);
  const stories = e.claims.filter((c) => isStory(c) && !referenced.has(c.id));
  const beacons = stories.some((c) => /beacon|bonfire/i.test(c.statement));
  const dark = p.dark ?? (typeof matchMedia !== "undefined" && matchMedia("(prefers-color-scheme: dark)").matches);

  return (
    <article>
      <div className="hero" style={{ height: hero ? heroHeight(hero) : 300 }}>
        {after && pair ? <Wipe a={pair} b={after} /> : hero ? <HeroGallery hero={hero} photos={photos} name={name} />
          : <span className="contour" style={{ position: "absolute", inset: 0 }} />}
        {hero && <span className="shade" style={after ? { pointerEvents: "none" } : undefined} />}
        {hero && <span className="grain" />}
        <div className="topbar">
          <BackButton to={href.group(e.group === "places" ? placeSet(e.category) : e.group)} onPhoto={!!hero} />
          <span style={{ display: "flex", gap: 8 }}>
            <button className={`iconbtn ${hero ? "glass" : "solid"}`} aria-pressed={saved} aria-label={saved ? "Remove from saved" : "Save"} onClick={() => toggle("saved", e.id)} style={{ color: saved ? "var(--goldText)" : "var(--ink)" }}>
              <svg key={String(saved)} className="savepop" width="18" height="18" viewBox="0 0 24 24" fill={saved ? "currentColor" : "none"} stroke="currentColor" strokeWidth="1.6" aria-hidden="true"><path d="M6 3h12v18l-6-4-6 4z" /></svg>
            </button>
            <button className={`${hero ? "glass" : "card"}`} onClick={() => update((s) => ({ ...s, dark: !dark }))} style={{ height: 44, padding: "0 16px", borderRadius: 22, border: hero ? undefined : 0, fontWeight: 600, fontSize: 13, cursor: "pointer" }}>{dark ? "Light" : "Dark"}</button>
          </span>
        </div>
        <div style={{ position: "absolute", left: 24, right: 24, bottom: 26, color: hero ? "#fff" : "var(--ink)", pointerEvents: "none" }}>
          <div className="lab" style={{ display: "flex", alignItems: "center", gap: 8, opacity: 0.92 }}><span style={{ width: 6, height: 6, borderRadius: 3, background: groupVar(e.group) }} />{kindLabel(e.category)}{e.subcategory && e.group !== "places" ? ` · ${e.subcategory}` : ""}</div>
          <h1 className="d" style={{ fontSize: name.length > 22 ? 40 : 54, lineHeight: 0.96, marginTop: 8, animation: `up 1s ${E} .2s both` }}>{name}</h1>
          {sci && <div className="di" style={{ fontSize: 18, marginTop: 8, opacity: 0.9 }}>{sci}</div>}
        </div>
      </div>

      <div className="pad24" style={{ paddingTop: 18 }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", flexWrap: "wrap", gap: 8 }}>
          <button onClick={() => setTrustOpen(!trustOpen)} aria-expanded={trustOpen} style={{ border: 0, background: "transparent", cursor: "pointer", padding: "8px 0" }}>
            <Trust level={e.level} /> <span className="soft tiny" style={{ marginLeft: 4 }}>What does this mean?</span>
          </button>
        </div>
        {trustOpen && (
          <div style={{ marginTop: 6, padding: "14px 16px", borderRadius: 18, background: "var(--mist)", fontSize: 15, lineHeight: 1.5, animation: `up .5s ${E} both` }}>
            <span className="d" style={{ fontSize: 18 }}>{t.levelQuestion[e.level]}</span><br />
            {t.levelLong[e.level]}
            <span style={{ display: "block", marginTop: 8 }}>{e.summary}</span>
          </div>
        )}
        <dl style={{ display: "grid", gridTemplateColumns: "auto 1fr", gap: "4px 14px", margin: "12px 0 0", fontSize: 14 }}>
          <dt className="soft">Wakhi</dt>
          <dd style={{ margin: 0 }}>{wakhi ? <><b>{wakhi}</b>{e.needsLocal.includes("names.wakhi") && <span className="soft"> · to be confirmed by Wakhi speakers</span>}</> : <span className="soft">{t.notRecorded}</span>}</dd>
          {urdu && <><dt className="soft">Urdu</dt><dd style={{ margin: 0 }}>{urdu}</dd></>}
          {(e.names.english_alt?.length ?? 0) > 0 && <><dt className="soft">Also called</dt><dd style={{ margin: 0 }}>{e.names.english_alt!.join(", ")}</dd></>}
        </dl>
        {sounds[0] && <Hear s={sounds[0]} name={name} />}
        <div style={{ marginTop: 18 }}>
          {!met ? (
            <button className="primary invite" style={{ width: "100%" }} onClick={() => { setJustMet(true); toggle("met", e.id); }}>{meetLabel}<span className="sheen" aria-hidden="true" /></button>
          ) : (
            <div style={{ display: "flex", alignItems: "center", gap: 16 }} aria-live="polite">
              <span style={{ position: "relative", flexShrink: 0, width: 76, height: 76 }}>
                <span style={{ position: "absolute", inset: 0, borderRadius: 38, border: "1.5px solid var(--gold)", boxShadow: "inset 0 0 0 4px var(--bg), inset 0 0 0 5px var(--gold)", color: "var(--goldText)", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", textAlign: "center", fontSize: 10, fontWeight: 600, lineHeight: 1.2, letterSpacing: ".16em", textTransform: "uppercase", animation: "stamp .7s cubic-bezier(.2,.9,.3,1.25) both" }}>
                  <span>Met</span><span className="d" style={{ fontSize: 20, letterSpacing: 0, textTransform: "none" }}>No. {metNo}</span>
                </span>
                {justMet && <Burst />}
              </span>
              <span style={{ fontSize: 15, lineHeight: 1.45, animation: `up .6s ${E} .3s both` }}>
                <span className="d" style={{ fontSize: 20 }}>{e.sensitive ? "Lucky you!" : "Added to your finds."}</span><br />
                {e.sensitive ? "Keep the place to yourself: it helps keep this animal safe." : "It stays on this phone only."}{" "}
                <button className="link" style={{ background: "none", border: 0, padding: "12px 10px", margin: "-12px -10px", minHeight: 44, cursor: "pointer", fontSize: 14 }} onClick={() => toggle("met", e.id)}>Undo</button>
              </span>
            </div>
          )}
        </div>
      </div>

      <section className="pad" style={{ paddingTop: 22 }}>
        {pair && !after && <PairCompare m={pair} />}
        {after && <p className="ref" style={{ marginTop: -10, marginBottom: 14 }}>Drag to compare {pair!.taken?.match(/\d{1,2} \w+ \d{4}/)?.[0]} with {after.taken?.match(/\d{1,2} \w+ \d{4}/)?.[0]}.</p>}

        {e.plain && <p className="lede" style={{ fontSize: 18, lineHeight: 1.5, margin: "0 4px 18px" }}>{e.plain}</p>}
        {e.domain === "culture" && typeof a.description === "string" && <p style={{ fontSize: 16, lineHeight: 1.55, margin: "0 4px 6px" }}>{clean(a.description)}</p>}
        {e.domain === "culture" ? null : surge ? <SurgeFacts id={e.id} claims={claims} /> : <Glance e={e} />}
        {surge && <SurgeTimeline id={e.id} claims={claims} />}

        {!isLiving && lo !== null && hi !== null && (
          <Section>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}><h2 className="d" style={{ fontSize: 24 }}>{isLiving ? "How high it lives" : "Height"}</h2><span className="small soft">{num(lo)}–{num(hi)} m</span></div>
            <div style={{ marginTop: 12 }}><Altitude lo={lo} hi={hi} colour={groupVar(e.group)} /></div>
            <AltitudeScale hi={hi} />
            {typeof a.elevation_note === "string" && <p className="tiny soft" style={{ marginTop: 8 }}>{a.elevation_note}</p>}
          </Section>
        )}

        {mohs && <MohsCard r={mohs} raw={String(a.mohs)} />}

        {isLiving && (typeof a.behaviour === "string" || hasCalls(a.calls)) && (
          <div className="grid2" style={{ marginTop: 12, gridTemplateColumns: typeof a.behaviour === "string" && hasCalls(a.calls) ? undefined : "1fr" }}>
            {typeof a.behaviour === "string" && <div className="card" style={{ padding: 18 }}><div className="lab soft">How it behaves</div><div className={a.behaviour.length > 70 ? "" : "d"} style={{ fontSize: a.behaviour.length > 70 ? 15 : 19, lineHeight: 1.35, marginTop: 6 }}>{a.behaviour}</div></div>}
            {hasCalls(a.calls) && <div className="card" style={{ padding: 18 }}><div className="lab soft">Listen for</div><Calls v={a.calls} /></div>}
          </div>
        )}

        {e.sensitive && (
          <div className="card" style={{ padding: 20, marginTop: 12, display: "flex", gap: 14 }}>
            <span style={{ flexShrink: 0, width: 40, height: 40, borderRadius: 20, background: "var(--mist)", display: "flex", alignItems: "center", justifyContent: "center", color: "var(--juniper)" }}><Icon name="lock" /></span>
            <span><span className="d" style={{ display: "block", fontSize: 20 }}>{t.privacyTitle}</span><span className="small soft" style={{ display: "block", marginTop: 4, lineHeight: 1.5 }}>{conservationLine(e)} {t.privacyText}</span></span>
          </div>
        )}

        {stories.length > 0 && (
          <div className="card" style={{ padding: 20, marginTop: 12, background: "#10171A", color: "#EEF0EC", position: "relative", overflow: "hidden" }}>
            <div className="lab" style={{ color: "#E3B98C" }}>From the valley · local knowledge</div>
            {stories.map((c) => (
              <p key={c.id} style={{ fontSize: 15, lineHeight: 1.55, marginTop: 10, color: "#D5DBD7" }}><Rich text={c.statement} /></p>
            ))}
            {beacons && <Beacons />}
            <p className="tiny" style={{ color: "#8E9894", marginTop: 10 }}>Community knowledge, as written down by others. Not independently checked.</p>
          </div>
        )}

        {old && <ThenCard m={old} />}

        <Details e={e} claims={claims} index={index} skip={e.domain === "culture" ? new Set([...storyKeys, "description"]) : storyKeys} />

        {e.conservation && (e.conservation.iucn || e.conservation.national || e.conservation.cites) && (
          <Fold icon={FOLD_ICON.shield} title="Conservation" preview={conservationLine(e)}>
            <dl style={{ display: "grid", gridTemplateColumns: "auto 1fr", gap: "6px 14px", margin: 0, fontSize: 15 }}>
              {e.conservation.iucn && <><dt className="soft">Worldwide (IUCN)</dt><dd style={{ margin: 0 }}>{IUCN[e.conservation.iucn] || e.conservation.iucn}{e.conservation.iucn_assessed ? ` (${e.conservation.iucn_assessed})` : ""}</dd></>}
              {e.conservation.national && <><dt className="soft">Pakistan</dt><dd style={{ margin: 0 }}><Rich text={e.conservation.national} /></dd></>}
              {e.conservation.cites && <><dt className="soft">CITES</dt><dd style={{ margin: 0 }}>Appendix {e.conservation.cites}</dd></>}
            </dl>
          </Fold>
        )}



        <Missing e={e} />

        <Neighbours e={e} index={index} media={media} />

        <Evidence e={e} sources={sources} photos={photos} sounds={sounds} />
      </section>
    </article>
  );
}

const hasCalls = (v: unknown) => typeof v === "string" || !!(v && typeof v === "object" && (v as { xeno_canto_species_page?: string }).xeno_canto_species_page);
function Calls({ v }: { v: unknown }) {
  if (typeof v === "string") return <div className={v.length > 70 ? "" : "d"} style={{ fontSize: v.length > 70 ? 15 : 19, lineHeight: 1.35, marginTop: 6 }}>{v}</div>;
  const o = v as { xeno_canto_species_page: string; note?: string };
  return (
    <>
      <a className="link" href={o.xeno_canto_species_page} target="_blank" rel="noopener noreferrer" style={{ display: "inline-block", marginTop: 8, fontSize: 16 }}>Hear its calls on xeno-canto<span className="sr"> (opens outside the atlas)</span> ↗</a>
      {o.note && <p className="tiny soft" style={{ marginTop: 6 }}>{clean(o.note)}</p>}
    </>
  );
}
function conservationLine(e: Entry) {
  const c = e.conservation;
  const bits = [c?.iucn ? `${IUCN[c.iucn] || c.iucn} worldwide (IUCN)` : null, c?.national ? c.national.replace(/\s*\(.*\)\s*$/, "") : null].filter(Boolean);
  return bits.length ? bits.join("; ") + "." : "";
}

const SKIP_IN_DETAILS = new Set(["behaviour", "calls", "elevation_m", "elevation_note", "life_form", "mohs", "formula", "lustre", "general_sources", "wikipedia_article", "coordinates", "geojson_ref", "scope_zone", "scope_zones_spanned", "alt_names", "feature_type", "rgi_ids", "satellite_scenes"]);

const OPEN = 2; // themes shown open; the rest fold into one-line rows
const IN_GLANCE = new Set(["size", "weight", "flowering"]); // shown in full on the At a glance cards
const preview = (v: unknown, claims: Record<string, Claim>): string => {
  if (typeof v === "string") return clean(CLAIM_REF.test(v) ? claims[v]?.statement || "" : v);
  if (Array.isArray(v)) return v.map((x) => preview(x, claims)).filter(Boolean).join(" · ");
  if (v && typeof v === "object") return "value" in (v as object) ? String((v as { value: unknown }).value) : "";
  return typeof v === "number" ? num(v) : "";
};
export const FOLD_ICON = {
  shield: "M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z",
  photo: "M4 6h16v12H4zM4 15l5-5 4 4 3-3 4 4",
  gap: "M12 8v5M12 16h.01M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z",
};
/** A one-line row that opens in place to show everything at once. */
export function Fold({ icon, title, preview, children, bare, first }: { icon: string; title: string; preview?: string; children: ReactNode; bare?: boolean; first?: boolean }) {
  const [open, setOpen] = useState(false);
  const inner = (
    <>
      <button className="foldrow" onClick={() => setOpen(!open)} aria-expanded={open}>
        <span className="foldicon" aria-hidden="true"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round"><path d={icon} /></svg></span>
        <span style={{ flex: 1, minWidth: 0 }}>
          <span style={{ display: "block", fontWeight: 600, fontSize: 15 }}>{title}</span>
          {!open && preview && <span className="foldprev">{preview.replace(/\s*\([^)]*\d{4}[^)]*\)/g, "")}</span>}
        </span>
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="var(--soft)" strokeWidth="2" aria-hidden="true" style={{ transition: "transform .3s", transform: open ? "rotate(180deg)" : "none", flexShrink: 0 }}><path d="M6 9l6 6 6-6" /></svg>
      </button>
      {open && <div style={{ padding: "0 16px 16px", animation: `up .4s ${E} both` }}>{children}</div>}
    </>
  );
  if (bare) return <div style={{ borderTop: first ? 0 : "1px solid var(--hair)" }}>{inner}</div>;
  return <section className="card" style={{ marginTop: 12, overflow: "hidden" }}>{inner}</section>;
}

const e_CULT_WHAT = ["when", "where", "how", "wakhi_terms"];
const THEMES: [string, string[]][] = [
  ["What it is", e_CULT_WHAT],
  ["Why it matters", ["meaning", "change", "related_entries"]],
  ["What it looks like", ["description", "identification", "size", "weight", "sex_differences", "seasonal_plumage", "tracks", "colour", "crystal_system", "physical", "type", "glacier_type"]],
  ["Where it is", ["habitat", "distribution_shimshal", "location_description", "global_range", "regional_distribution", "associated_rocks", "parent_features", "adjacent_features", "associated_peaks", "range", "flow_direction", "drainage", "prominence_m"]],
  ["How it lives", ["diet", "breeding", "seasonality", "migration", "flowering", "ecological_importance", "ecological_significance"]],
  ["How it formed", ["formation_process", "age"]],
  ["Measured", ["measurements"]],
  ["People and this place", ["history", "seasonal_use", "cultural_significance", "traditional_uses", "toxicity_safety"]],
];
const THEME_ICON: Record<string, string> = {
  "What it is": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 8v.01M11 12h1v5h1",
  "Why it matters": "M12 21s-7-4.5-9.5-9A5.5 5.5 0 0 1 12 6a5.5 5.5 0 0 1 9.5 6c-2.5 4.5-9.5 9-9.5 9z",
  "What it looks like": "M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z",
  "Where it is": "M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21zM12 7a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z",
  "How it lives": "M5 19c0-8 5-13 14-14-1 9-6 14-14 14zM5 19l7-7",
  "How it formed": "M3 17l9 4 9-4M3 12l9 4 9-4M3 7l9-4 9 4-9 4-9-4z",
  "Measured": "M3 17L17 3l4 4L7 21l-4-4zM7 13l2 2M10 10l2 2M13 7l2 2",
  "People and this place": "M8 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM16 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM2 20c0-3 3-5 6-5s6 2 6 5M14 15.5c.6-.3 1.3-.5 2-.5 3 0 6 2 6 5",
  More: "M5 12h.01M12 12h.01M19 12h.01",
};
function ThemeTitle({ title }: { title: string }) {
  return (
    <span style={{ display: "flex", alignItems: "center", gap: 12 }}>
      <span aria-hidden="true" style={{ width: 38, height: 38, borderRadius: 19, flexShrink: 0, display: "grid", placeItems: "center", background: "color-mix(in srgb, var(--juniper) 12%, transparent)", color: "var(--juniper)" }}>
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round"><path d={THEME_ICON[title] || THEME_ICON.More} /></svg>
      </span>
      {title}
    </span>
  );
}
function Details({ e, claims, index, skip }: { e: Entry; claims: Record<string, Claim>; index: IndexEntry[]; skip: Set<string> }) {
  const a = e.attributes;
  const living = e.domain === "fauna" || e.domain === "flora";
  const present = (k: string) => k in a && !SKIP_IN_DETAILS.has(k) && !skip.has(k) && !(living && IN_GLANCE.has(k)) && !empty(a[k]);
  const known = new Set(THEMES.flatMap(([, ks]) => ks));
  const themes: [string, string[]][] = [...THEMES.map(([t2, ks]) => [t2, ks.filter(present)] as [string, string[]]), ["More", Object.keys(a).filter((k) => !known.has(k) && present(k))]];
  const shown = themes.filter(([, ks]) => ks.length);
  const body = (ks: string[]) => ks.map((k, i) => (
    <div key={k} style={{ marginTop: i ? 18 : 6 }}>
      <h3 className="lab" style={{ color: k === "traditional_uses" ? "var(--goldText)" : "var(--soft)" }}>{LABEL[k] || k.replace(/_/g, " ")}</h3>
      <div style={{ marginTop: 6, fontSize: 15, lineHeight: 1.5 }}><Value k={k} v={a[k]} claims={claims} index={index} /></div>
      {k === "traditional_uses" && <p className="ref" style={{ marginTop: 6 }}>{t.traditional}</p>}
    </div>
  ));
  return (
    <>
      {shown.slice(0, OPEN).map(([title, ks]) => <Section key={title} title={<ThemeTitle title={title} />}>{body(ks)}</Section>)}
      {shown.length > OPEN && (
        <div className="card" style={{ marginTop: 12, overflow: "hidden" }}>
          {shown.slice(OPEN).map(([title, ks], i) => (
            <Fold key={title} bare first={i === 0} icon={THEME_ICON[title] || THEME_ICON.More} title={title} preview={preview(a[ks[0]], claims)}>{body(ks)}</Fold>
          ))}
        </div>
      )}
    </>
  );
}

/** Splits catalogue text into its own sentences (wording unchanged) so it reads as short points. */
export function sentences(text: string): string[] {
  const out: string[] = [];
  let buf = "";
  const parts = text.split(/(?<=[.;!?])\s+(?=[A-Z(“"'])/);
  for (const part of parts) {
    buf = buf ? `${buf} ${part}` : part;
    const open = (buf.match(/\(/g) || []).length - (buf.match(/\)/g) || []).length;
    // keep abbreviations (c., e.g., sp.) and open brackets together with what follows
    if (open > 0 || /\b(c|ca|e\.g|i\.e|sp|spp|var|subsp|cf|al|approx|No|St|Mt|vs)\.$/i.test(buf)) continue;
    out.push(buf.trim()); buf = "";
  }
  if (buf.trim()) out.push(buf.trim());
  return out;
}
/** Bullet points; the first few show, the rest open on tap. */
function Points({ text }: { text: string }) {
  const [open, setOpen] = useState(false);
  const pts = sentences(clean(text)).filter((x) => x.trim().length > 1);
  if (pts.length === 1) return <p style={{ margin: 0 }}><Rich text={pts[0]} /></p>;
  const shown = open ? pts : pts.slice(0, 2);
  return (
    <>
      <ul className="points">{shown.map((x, i) => <li key={i}><Rich text={x} /></li>)}</ul>
      {pts.length > 2 && <button className="link" style={{ marginTop: 0, fontSize: 13, background: "none", border: 0, padding: "0 2px", minHeight: 44, cursor: "pointer" }} onClick={() => setOpen(!open)} aria-expanded={open}>{open ? "Less" : `${pts.length - 2} more`}</button>}
    </>
  );
}
/** Citations written inside text, e.g. "(Schaller 1976)", are set small and light. */
const CITE = /(\([^()]*?\b(?:1[6-9]|20)\d{2}[a-z]?\b[^()]*\)|\[[^\]]*\])/g;
export function Rich({ text, raw }: { text: string; raw?: boolean }) {
  if (!raw) return <>{clean(text)}</>;
  const bits = text.split(CITE);
  return <>{bits.map((b, i) => (i % 2 ? <span key={i} className="ref">{b}</span> : <Fragment key={i}>{b}</Fragment>))}</>;
}
/** The entry's photographs as a swipeable hero: the best picture first, the rest a swipe away. */
function HeroGallery({ hero, photos, name }: { hero: Media; photos: Media[]; name: string }) {
  const list = [hero, ...photos.filter((m) => m !== hero && !m.pair && m.kind === "photograph")].slice(0, 6);
  const [at, setAt] = useState(0);
  const alt = (m: Media) => `${name}${m.inShimshal ? ", photographed in Shimshal" : ""}`;
  if (list.length < 2) return <Photo m={hero} alt={alt(hero)} priority position="50% 42%" style={{ animation: `settle 3s ${E} both` }} />;
  return (
    <>
      <div className="herogal" data-noswipe aria-roledescription="carousel" aria-label={`Pictures of ${name}`}
        onScroll={(ev) => { const el = ev.currentTarget; const k = Math.round(el.scrollLeft / el.clientWidth); if (k !== at) setAt(k); }}>
        {list.map((m, k) => (
          <div key={m.id} className="herogal-slide" aria-roledescription="slide" aria-label={`${k + 1} of ${list.length}`}>
            <Photo m={m} alt={alt(m)} priority={k === 0} position="50% 42%" style={k === 0 ? { animation: `settle 3s ${E} both` } : undefined} />
          </div>
        ))}
      </div>
      <div className="herogal-dots" aria-hidden="true">{list.map((m, k) => <i key={m.id} className={k === at ? "on" : ""} />)}</div>
    </>
  );
}

const heroHeight = (m: Media) => {
  const r = m.h / m.w; // photo's own proportions
  return `clamp(340px, calc(min(100vw, 560px) * ${Math.min(Math.max(r, 0.6), 1.3).toFixed(3)}), 560px)`;
};
const empty = (v: unknown) => v === null || v === undefined || v === "" || (Array.isArray(v) && v.length === 0);

function Value({ k, v, claims, index }: { k: string; v: unknown; claims: Record<string, Claim>; index: IndexEntry[] }): ReactNode {
  if (typeof v === "string") {
    if (CLAIM_REF.test(v)) return <ClaimLine c={claims[v]} />;
    if (ENTRY_REF.test(v)) return <EntryLink text={v} index={index} />;
    return <Points text={v} />;
  }
  if (typeof v === "number") return num(v);
  if (Array.isArray(v)) {
    if (k === "measurements") {
      return (
        <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 14 }}>
          <tbody>{(v as { quantity: string; value: number; unit: string; date_measured: string }[]).map((m, i) => (
            <tr key={i} style={{ borderTop: i ? "1px solid var(--hair)" : 0 }}>
              <td style={{ padding: "6px 8px 6px 0" }}>{m.quantity}</td>
              <td style={{ padding: "6px 8px", whiteSpace: "nowrap", fontWeight: 600 }}>{num(m.value)} {m.unit.replace("km2", "km²")}</td>
              <td className="ref" style={{ padding: "6px 0" }}>measured {m.date_measured}</td>
            </tr>))}
          </tbody>
        </table>
      );
    }
    const items = v.map((x, i) => <li key={i}>{typeof x === "string" && !ENTRY_REF.test(x) ? <Rich text={x} /> : <Value k={k} v={x} claims={claims} index={index} />}</li>);
    return <ul className="points">{items}</ul>;
  }
  if (v && typeof v === "object") {
    const o = v as Record<string, unknown>;
    if ("value" in o) return <>{typeof o.value === "number" ? num(o.value) : String(o.value)}{k.endsWith("_m") ? " m" : ""}{o.date ? <span className="soft tiny"> · {String(o.date)}</span> : null}</>;
    if ("breeding" in o) return <>Breeds: {String(o.breeding)}{o.nonbreeding ? `. Winters: ${String(o.nonbreeding)}` : ""}.</>;
    return Object.entries(o).filter(([kk]) => !["claim", "source", "sources", "locator"].includes(kk)).map(([kk, vv]) => `${kk}: ${String(vv)}`).join("; ");
  }
  return null;
}
function ClaimLine({ c }: { c?: Claim }) {
  if (!c) return null;
  return <><Rich text={c.statement} /> <Trust level={c.level} small /></>;
}
function EntryLink({ text, index }: { text: string; index: IndexEntry[] }) {
  const id = text.match(ENTRY_REF)![0];
  const e = index.find((x) => x.id === id);
  return e ? <a className="link" href={href.entry(id)}>{e.n}</a> : <>{text}</>;
}

function SourceInline({ refs, sources, dark }: { refs: Claim["sources"]; sources: Record<string, Source>; dark?: boolean }) {
  return (
    <span className="ref" style={dark ? { color: "#8E9894" } : undefined}>
      ({refs.map((r, i) => {
        const s = sources[r.source];
        return <Fragment key={i}>{i ? "; " : ""}{s ? short(s) : r.source}{r.locator ? `, ${r.locator}` : ""}</Fragment>;
      })})
    </span>
  );
}
const short = (s: Source) => {
  const a = s.authors ? s.authors.split(/[;,]/)[0].trim() : s.container || "Source";
  return `${a}${s.authors && s.authors.split(";").length > 1 ? " et al." : ""} ${s.year ?? ""}`.trim();
};

function Evidence({ e, sources, photos, sounds }: { e: Entry; sources: Record<string, Source>; photos: Media[]; sounds: Sound[] }) {
  const [open, setOpen] = useState(false);
  const general = (e.attributes.general_sources as string[] | undefined) || [];
  const used = [...new Set([...e.claims.flatMap((c) => c.sources.map((s) => s.source)), ...general])];
  const claims = [...e.claims].sort((x, y) => x.level - y.level);
  return (
    <section className="quietcard" style={{ marginTop: 28, overflow: "hidden" }}>
      <button className="foldrow" onClick={() => setOpen(!open)} aria-expanded={open} style={{ padding: "12px 16px" }}>
        <span aria-hidden="true" style={{ width: 30, height: 30, borderRadius: 15, display: "grid", placeItems: "center", color: "var(--soft)" }}>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round"><path d="M4 4h12l4 4v12H4zM8 10h8M8 14h8M8 18h5" /></svg>
        </span>
        <span style={{ flex: 1 }}>
          <span style={{ fontSize: 13.5, fontWeight: 600, display: "block", color: "var(--soft)" }}>Sources &amp; credits</span>
          <span className="ref">{claims.length} {claims.length === 1 ? "record" : "records"} · {used.length} {used.length === 1 ? "source" : "sources"}{photos.length ? ` · ${photos.length} ${photos.length === 1 ? "picture" : "pictures"}` : ""}</span>
        </span>
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden="true" style={{ transition: "transform .3s", transform: open ? "rotate(180deg)" : "none", opacity: 0.6 }}><path d="M6 9l6 6 6-6" /></svg>
      </button>
      {open && (
        <div style={{ padding: "0 20px 18px", animation: `up .4s ${E} both` }}>
          <p className="ref">Each statement carries its own evidence mark. A confirmed plant can still have an unconfirmed name or use.</p>
          <ol style={{ listStyle: "none", padding: 0, margin: "8px 0 0" }}>
            {claims.map((c) => (
              <li key={c.id} style={{ padding: "12px 0", borderTop: "1px solid var(--hair)" }}>
                <Trust level={c.level} small />
                <p style={{ fontSize: 14, lineHeight: 1.5, marginTop: 4 }}><Rich text={c.statement} raw /></p>
                <p style={{ marginTop: 3 }}><SourceInline refs={c.sources} sources={sources} /></p>
              </li>
            ))}
          </ol>
          <h3 className="lab soft" style={{ marginTop: 14 }}>Sources</h3>
          <ol className="ref" style={{ paddingLeft: 18, margin: "6px 0 0", lineHeight: 1.5 }}>
            {used.map((id) => {
              const s = sources[id];
              if (!s) return <li key={id}>{id}</li>;
              return (
                <li key={id} style={{ marginTop: 6 }}>
                  {s.authors ? `${s.authors} ` : ""}{s.year ? `(${s.year}) ` : ""}<i>{s.title}</i>{s.container ? `. ${s.container}` : ""}{s.pages ? `, ${s.pages}` : ""}.
                  {s.url && <> <a className="link" href={s.url} target="_blank" rel="noopener noreferrer">Open<span className="sr"> (opens outside the atlas)</span></a></>}
                  {s.access !== "full_text" && <> · {s.access.replace(/_/g, " ")}</>}
                  {general.includes(id) && <> · general information, not Shimshal evidence</>}
                </li>
              );
            })}
          </ol>
          {photos.length > 0 && <CreditList photos={photos} />}
          {(e.maps?.length ?? 0) > 0 && (
            <div style={{ marginTop: 14 }}>
              <h3 className="lab soft">On old maps</h3>
              <ul style={{ listStyle: "none", padding: 0, margin: "6px 0 0", fontSize: 13, lineHeight: 1.5 }}>
                {e.maps!.map((m, i) => <li key={i}>{m.note ? clean(m.note) : "Named on a map"} · <a className="link" href={m.url} target="_blank" rel="noopener noreferrer">Open the full map</a></li>)}
              </ul>
            </div>
          )}
          {sounds.length > 0 && (
            <div style={{ marginTop: 14 }}>
              <h3 className="lab soft">Sounds</h3>
              <ul style={{ listStyle: "none", padding: 0, margin: "6px 0 0", fontSize: 13, lineHeight: 1.5 }}>
                {sounds.map((x) => <li key={x.id}><a className="link" href={x.sourceUrl} target="_blank" rel="noopener noreferrer">{x.attribution}</a>{x.where ? <span className="soft"> · {x.where}</span> : null}</li>)}
              </ul>
            </div>
          )}
        </div>
      )}
    </section>
  );
}

function CreditList({ photos }: { photos: Media[] }) {
  return (
    <div style={{ marginTop: 14 }}>
      <h3 className="lab soft">Pictures</h3>
      {photos.length > 1 && (
        <div className="chips" style={{ gap: 10, marginBottom: 12 }}>
          {photos.map((m) => <a key={m.id} href={`./media/full/${m.id}.webp`} target="_blank" rel="noopener" style={{ position: "relative", flexShrink: 0, width: 96, height: 72, borderRadius: 14, overflow: "hidden" }} aria-label="Open picture"><img src={thumb(m.id)} alt="" className="cover" loading="lazy" /></a>)}
        </div>
      )}
      <ul style={{ listStyle: "none", padding: 0, margin: 0, fontSize: 13, lineHeight: 1.5 }}>
        {photos.map((m) => (
          <li key={m.id} style={{ marginTop: 6 }}>
            <span style={{ fontWeight: 600 }}>{m.inShimshal ? t.photoHere : t.photoNotHere}.</span>{" "}
            <a className="link" href={m.sourceUrl} target="_blank" rel="noopener noreferrer">{m.attribution}</a>
            {m.taken && <span className="soft"> · {m.taken}</span>}
          </li>
        ))}
      </ul>
      <p className="tiny soft" style={{ marginTop: 8 }}>Pictures show what it looks like. They are not evidence that it lives in Shimshal unless marked.</p>
    </div>
  );
}

const MISSING_LABEL: Record<string, string> = { "names.wakhi": "Wakhi name", "names.urdu": "Urdu name", "names.english": "English name", media: "a picture", "conservation.iucn": "IUCN status" };
function Missing({ e }: { e: Entry }) {
  const items = e.missing.map((k) => MISSING_LABEL[k] || LABEL[k.replace("attributes.", "")]?.toLowerCase() || null).filter(Boolean) as string[];
  if (!items.length) return null;
  return (
    <div style={{ marginTop: 12, padding: "16px 18px", borderRadius: 20, border: "1px dashed var(--hair)" }}>
      <div className="lab soft">Not yet recorded</div>
      <p className="small" style={{ marginTop: 6, lineHeight: 1.5 }}>{[...new Set(items)].join(", ")}. We leave gaps empty rather than guess.</p>
    </div>
  );
}

function Neighbours({ e, index, media }: { e: Entry; index: IndexEntry[]; media: Record<string, Media> }) {
  const near = index.filter((x) => x.g === e.group && x.id !== e.id && x.img && media[x.img] && x.L <= 3 && (e.zones.length === 0 || x.z.some((z) => e.zones.includes(z)))).slice(0, 6);
  if (!near.length) return null;
  return (
    <div style={{ marginTop: 26 }}>
      <h2 className="d" style={{ fontSize: 24, padding: "0 4px" }}>Neighbours</h2>
      <div className="chips" style={{ gap: 10, marginTop: 12 }}>
        {near.map((x) => (
          <a key={x.id} href={href.entry(x.id)} className="tap" style={{ position: "relative", flexShrink: 0, width: 140, height: 170, borderRadius: 20, overflow: "hidden", textDecoration: "none", boxShadow: "var(--sh)" }}>
            <Thumb m={media[x.img!]} />
            <span style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,transparent 40%,rgba(8,12,12,.78))" }} />
            <span className="d" style={{ position: "absolute", left: 10, right: 8, bottom: 10, color: "#fff", fontSize: 17, lineHeight: 1.1 }}>{x.n}</span>
          </a>
        ))}
      </div>
    </div>
  );
}

const MOHS = ["Talc", "Gypsum", "Calcite", "Fluorite", "Apatite", "Orthoclase", "Quartz", "Topaz", "Corundum", "Diamond"];
function MohsCard({ r, raw }: { r: [number, number]; raw: string }) {
  const mid = (r[0] + r[1]) / 2;
  const below = MOHS[Math.max(0, Math.floor(mid) - 1)], above = MOHS[Math.min(9, Math.ceil(mid) - 1)];
  return (
    <Section>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}><h2 className="d" style={{ fontSize: 24 }}>How hard is it?</h2><span className="d" style={{ fontSize: 28, color: "var(--rocks)" }}>{raw}</span></div>
      <div style={{ position: "relative", marginTop: 22, height: 56 }} role="img" aria-label={`Mohs hardness ${raw} on a scale of 1 to 10`}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 14, height: 6, borderRadius: 3, background: "linear-gradient(90deg,var(--mist),var(--rocks))" }} />
        {MOHS.map((_, i) => <span key={i} style={{ position: "absolute", left: `${(i / 9) * 100}%`, top: 28, transform: "translateX(-50%)", fontSize: 10, color: "var(--soft)" }}>{i + 1}</span>)}
        <div style={{ position: "absolute", top: 6, left: `calc(${((mid - 1) / 9) * 100}% - 11px)`, animation: `fade .6s ease .3s both` }}>
          <span style={{ display: "block", width: 22, height: 22, borderRadius: 11, background: "var(--card)", border: "2px solid var(--rocks)", boxShadow: "0 4px 12px rgba(0,0,0,.2)" }} />
        </div>
      </div>
      <p className="soft" style={{ marginTop: 6, fontSize: 15 }}>{below === above ? `About as hard as ${below.toLowerCase()} (${Math.round(mid)}).` : `Between ${below.toLowerCase()} (${Math.floor(mid)}) and ${above.toLowerCase()} (${Math.ceil(mid)}) on the Mohs scale.`}</p>
    </Section>
  );
}

function PairCompare({ m }: { m: Media }) {
  const [mix, setMix] = useState(100);
  const dates = (m.taken || "").match(/\d{1,2} \w{3,9} \d{4}/g) || [];
  const [a, b] = [dates[0] || "Before", dates[1] || "After"];
  const side = m.w > m.h * 1.5; // the two scenes sit side by side in one picture
  if (!side) return null;
  const half = (left: boolean) => ({ position: "absolute" as const, inset: 0, width: "200%", height: "100%", objectFit: "cover" as const, left: left ? 0 : "-100%" });
  return (
    <div className="card" style={{ overflow: "hidden", marginTop: 0, marginBottom: 12 }}>
      <div style={{ position: "relative", aspectRatio: `${m.w / 2} / ${m.h}`, overflow: "hidden", background: "#0C100F" }}>
        <img src={`./media/full/${m.id}.webp`} alt={`Satellite view, ${a}`} style={half(true)} />
        <img src={`./media/full/${m.id}.webp`} alt={`Satellite view, ${b}`} style={{ ...half(false), opacity: mix / 100 }} />
        <span className="glass lab" style={{ position: "absolute", right: 12, top: 12, padding: "8px 12px", borderRadius: 14 }}>{mix > 50 ? b : a}</span>
      </div>
      <div style={{ display: "flex", alignItems: "center", gap: 10, padding: "4px 16px" }}>
        <span className="lab">{a.slice(-4)}</span>
        <input className="climb" type="range" min={0} max={100} value={mix} onChange={(ev) => setMix(Number(ev.target.value))} aria-label={`Fade from ${a} to ${b}`} style={{ flex: 1 }} />
        <span className="lab">{b.slice(-4)}</span>
      </div>
      <p className="tiny soft" style={{ padding: "0 16px 14px" }}>{m.attribution}</p>
    </div>
  );
}

const BEAC: [number, number][] = [[20, 130], [52, 118], [80, 124], [108, 104], [138, 110], [166, 92], [196, 98], [224, 80], [252, 86], [282, 66], [306, 72]];
function Beacons() {
  const [lit, setLit] = useState(false);
  return (
    <>
      <svg width="100%" height="150" viewBox="0 0 322 150" style={{ display: "block", marginTop: 14 }} aria-hidden="true">
        <path d="M0 150 L20 130 L52 118 L80 124 L108 104 L138 110 L166 92 L196 98 L224 80 L252 86 L282 66 L306 72 L322 60 L322 150 Z" fill="#1A2428" />
        <g className={lit ? "lit" : "unlit"}>
          {BEAC.map(([x, y], i) => (
            <g key={i} className="bc" style={{ transitionDelay: `${lit ? i * 0.22 : 0}s`, ["--d" as string]: `${i * 0.22 + 0.5}s` } as CSSProperties}>
              <circle cx={x} cy={y} r="10" fill="#E39A4F" opacity=".25" /><circle cx={x} cy={y} r="3.5" fill="#FFC47A" />
            </g>
          ))}
        </g>
      </svg>
      <button onClick={() => setLit(!lit)} style={{ marginTop: 12, height: 48, padding: "0 20px", borderRadius: 24, border: "1px solid rgba(238,240,236,.3)", background: "transparent", color: "#EEF0EC", fontWeight: 600, fontSize: 15, cursor: "pointer" }}>{lit ? "Put them out" : "Light the beacons"}</button>
    </>
  );
}
