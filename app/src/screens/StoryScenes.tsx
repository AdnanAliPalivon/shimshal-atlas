import { useEffect, useState, type CSSProperties, type ReactNode } from "react";

/* Step-by-step animated scenes for the earth-science stories. Each scene is a few steps that loop;
   captions say what is happening. Drawings are simplified but keep the facts of each story:
   - collide: India (south, left) moves north into Asia; the Neo-Tethys ocean floor sinks beneath Asia;
     the Kohistan island arc is caught between them (the ocean was gone by c. 50-40 million years ago); the crust thickens and rises.
   - fault: the Karakoram Fault is right-lateral: looking across it, the far side has moved to the right
     (up to c. 120 km along its central part).
   - uplift: mountains are pushed up while ice, rivers and landslides wear them down; most river mud moves
     in July-August.
   - glacier: snow builds up high (accumulation), ice flows downhill, and melts low down (ablation).
   - surge: a surge-type glacier is quiet for years, then ice from high up races down and the snout advances
     (Khurdopin: 1979, 1999, 2017).
   - glof: an advancing glacier blocks a side river, a lake fills behind the ice, then drains suddenly.
   - river: meltwater rivers carry ground-up rock and slowly cut their valleys deeper. */

type Scene = { steps: string[]; draw: (s: number) => ReactNode };
const T = (ms = 2200): CSSProperties => ({ transition: `transform ${ms}ms cubic-bezier(.45,0,.2,1), opacity ${ms * 0.6}ms ease, d ${ms}ms ease` });
const fade = (on: boolean, ms = 900): CSSProperties => ({ opacity: on ? 1 : 0, transition: `opacity ${ms}ms ease` });
const LAB = { fontSize: 9, fontWeight: 700, letterSpacing: ".08em", fill: "#fff", fontFamily: "Figtree, system-ui, sans-serif" } as const;
const sky = (a: string, b: string) => (
  <>
    <defs><linearGradient id={`sky${a.slice(1)}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></linearGradient></defs>
    <rect width="320" height="200" fill={`url(#sky${a.slice(1)})`} />
  </>
);

const SCENES: Record<string, Scene> = {
  collide: {
    steps: [
      "Long ago, an ocean lay between India and Asia, with a chain of volcano islands in it.",
      "India drifted north. The ocean floor slid down under Asia, and the islands got squeezed.",
      "By 40 to 50 million years ago the ocean was gone and India pressed into Asia. The land crumpled and thickened.",
      "The squeezed land rose into the Karakoram. India is still pushing today.",
    ],
    draw: (s) => (
      <>
        {sky("#9CC5D3", "#C9DDE2")}
        {/* sea */}
        <rect x="0" y="118" width="320" height="82" fill="#2F6E86" style={fade(s < 2)} />
        {/* ocean floor sinking under Asia */}
        <path style={{ ...T(), transform: `translateX(${[0, 26, 50, 56][s]}px)` }} d="M60 128 L190 128 L250 180 L236 186 L182 138 L60 138 Z" fill="#3A4A52" />
        {/* Asia block (north, right) */}
        <path d="M200 118 L320 118 L320 200 L188 200 Z" fill="#8A6B4E" opacity=".88" />
        <path style={{ ...T(), transformBox: "fill-box", transformOrigin: "bottom", transform: `scaleY(${s >= 3 ? 1 : s === 2 ? 0.4 : 0.02})` }} d="M196 120 L222 70 L238 92 L256 58 L276 96 L300 78 L320 118 L196 118 Z" fill="#A9886A" />
        <path style={{ ...fade(s >= 3), transition: "opacity 1.6s ease 1s" }} d="M249 70 L256 58 L263 70 Z M218 78 L222 70 L226 78 Z" fill="#F4F1EA" />
        {/* island arc */}
        <g style={{ ...T(), transform: `translateX(${[0, 30, 56, 58][s]}px) scaleY(${s >= 2 ? 0.7 : 1})`, transformBox: "fill-box", transformOrigin: "bottom" }}>
          <path d="M120 128 L134 100 L148 128 Z" fill="#6E4E3C" />
          <path d="M131 104 q3 -8 6 0" stroke="#E07A3C" strokeWidth="2" fill="none" style={fade(s < 2)} />
        </g>
        {/* India block (south, left), moving north */}
        <g style={{ ...T(), transform: `translateX(${[0, 40, 78, 84][s]}px)` }}>
          <path d="M-90 118 L108 118 L108 200 L-90 200 Z" fill="#B58A5A" />
          <text x="20" y="160" style={LAB}>INDIA →</text>
        </g>
        <text x="262" y="160" style={LAB}>ASIA</text>
        <text x="96" y="114" style={{ ...LAB, fill: "#1E2A2E", ...fade(s < 2) }}>ISLAND ARC</text>
        <text x="150" y="156" style={{ ...LAB, fill: "#DCEBEF", ...fade(s < 2) }}>OCEAN FLOOR</text>
        <text x="206" y="50" style={{ ...LAB, fill: "#1E2A2E", ...fade(s >= 3) }}>KARAKORAM</text>
      </>
    ),
  },
  fault: {
    steps: [
      "A huge crack runs through the rock: the Karakoram Fault. A road crosses it.",
      "India's push makes the two sides slide past each other.",
      "Stand on one side and look across: the other side has moved to your right.",
      "Over millions of years, up to about 120 km. Each earthquake moves it a little.",
    ],
    draw: (s) => {
      const d = [0, 8, 20, 30][s];
      return (
        <>
          <rect width="320" height="200" fill="#D9C7A5" />
          {/* far side (north, top) slides right; near side (south, bottom) slides left */}
          <g style={{ ...T(2600), transform: `translateX(${d}px)` }}>
            <path d="M-40 -10 L360 -10 L360 88 L-40 112 Z" fill="#C7B089" />
            <path d="M150 -10 L150 101" stroke="#5B4A3A" strokeWidth="8" />
            <path d="M150 -10 L150 101" stroke="#E9DCC0" strokeWidth="1.5" strokeDasharray="6 6" />
            <path d="M210 40 h28 m-6 -6 l6 6 -6 6" stroke="#3A2E24" strokeWidth="2.5" fill="none" style={fade(s >= 1)} />
          </g>
          <g style={{ ...T(2600), transform: `translateX(${-d}px)` }}>
            <path d="M-40 112 L360 88 L360 210 L-40 210 Z" fill="#D6C39E" />
            <path d="M150 100 L150 210" stroke="#5B4A3A" strokeWidth="8" />
            <path d="M150 100 L150 210" stroke="#E9DCC0" strokeWidth="1.5" strokeDasharray="6 6" />
            <path d="M110 160 h-28 m6 -6 l-6 6 6 6" stroke="#3A2E24" strokeWidth="2.5" fill="none" style={fade(s >= 1)} />
          </g>
          <path d="M-40 112 L360 88" stroke="#3A2E24" strokeWidth="2.5" />
          <text x="196" y="84" style={{ ...LAB, fill: "#3A2E24" }} transform="rotate(-3.4 196 84)">KARAKORAM FAULT</text>
          <g style={fade(s === 2)}><circle cx="70" cy="186" r="5" fill="#B35C3E" /><text x="80" y="190" style={{ ...LAB, fill: "#3A2E24" }}>YOU</text></g>
        </>
      );
    },
  },
  uplift: {
    steps: [
      "Deep below, India's push lifts the mountains a little every year.",
      "At the same time, ice, frost and landslides break the rock apart.",
      "Rivers carry the broken rock away. Most of it goes in July and August, when the water turns grey.",
      "Rocks that formed far underground end up at the top. Up and down, all at once.",
    ],
    draw: (s) => (
      <>
        {sky("#BFD6DD", "#E6E0D2")}
        <path style={{ ...T(2600), transformBox: "fill-box", transformOrigin: "bottom", transform: `scaleY(${[0.75, 1, 1, 0.95][s]})` }} d="M0 170 L70 92 L110 120 L160 44 L210 110 L250 80 L320 170 Z" fill="#7E6A58" />
        <path style={{ ...T(2600), transformBox: "fill-box", transformOrigin: "bottom", transform: `scaleY(${[0.75, 1, 1, 0.95][s]})` }} d="M146 66 L160 44 L174 66 Z" fill="#F4F1EA" />
        <path d="M150 170 L170 170 L168 150 L152 150 Z" fill="#B35C3E" style={fade(s === 3)} />
        <text x="178" y="160" style={{ ...LAB, fill: "#3A2E24", ...fade(s === 3) }}>DEEP ROCK, NOW ON TOP</text>
        {[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} className={s >= 1 ? "sc-fall" : ""} cx={120 + i * 14} cy={70 + (i % 3) * 14} r="3" fill="#5B4A3A" style={{ animationDelay: `${i * 0.25}s`, opacity: s >= 1 ? 1 : 0 }} />)}
        <path d="M0 176 Q80 168 160 178 T320 172 L320 200 L0 200 Z" fill={s >= 2 ? "#8E9A9A" : "#6FA6B8"} style={{ transition: "fill 1.4s ease" }} />
        <g className={s >= 2 ? "sc-flow" : ""} style={fade(s >= 2)}>{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={20 + i * 60} cy={186} r="2.2" fill="#E9E4DA" />)}</g>
        <path d="M30 150 v-26 m-6 8 l6 -8 6 8" stroke="#3A2E24" strokeWidth="2.5" fill="none" style={fade(s === 0)} />
      </>
    ),
  },
  glacier: {
    steps: [
      "High up, snow falls and does not melt, even in summer.",
      "Year after year the snow is pressed into thick, heavy ice.",
      "The ice is so heavy that it flows downhill, very slowly.",
      "Low down it is warmer, so the ice melts into a river.",
    ],
    draw: (s) => (
      <>
        {sky("#9CC5D3", "#E3EEF1")}
        <path d="M0 40 L60 28 L320 170 L320 200 L0 200 Z" fill="#7C6A5A" />
        <path style={{ ...T(2400), transform: `scaleY(${s === 0 ? 0.5 : 1})`, transformBox: "fill-box", transformOrigin: "top" }} d="M0 36 L60 24 L260 132 L250 140 L0 60 Z" fill="#EAF3F6" />
                <text x="12" y="30" style={{ ...LAB, fill: "#1E2A2E", ...fade(s >= 1) }}>SNOW BUILDS UP</text>
        <text x="186" y="104" style={{ ...LAB, fill: "#1E2A2E", ...fade(s >= 3) }}>ICE MELTS</text>
        <g style={fade(s <= 1)}>{[0, 1, 2, 3, 4, 5, 6].map((i) => <circle key={i} className="sc-snow" cx={10 + i * 16} cy={0} r="2" fill="#fff" style={{ animationDelay: `${i * 0.35}s` }} />)}</g>
        <g className="sc-ice" style={fade(s >= 2)}>{[0, 1, 2].map((i) => <path key={i} d="M0 0 l14 7 m-5 -6 l5 6 -7 2" stroke="#4E7F92" strokeWidth="2" fill="none" style={{ animationDelay: `${i * 1}s` }} />)}</g>
        <path d="M252 140 Q280 160 320 176" stroke="#6FA6B8" strokeWidth="6" fill="none" style={fade(s >= 3)} />
      </>
    ),
  },
  surge: {
    steps: [
      "For about twenty years the glacier creeps slowly. Ice piles up high in its valley.",
      "Then it surges. The stored ice races downhill, many times faster than usual.",
      "Its front pushes far down the valley, sometimes across the river.",
      "Then it calms down again. Khurdopin surged in 1979, 1999 and 2017.",
    ],
    draw: (s) => (
      <>
        {sky("#A9C9D4", "#E3EEF1")}
        <path d="M0 50 L50 40 L320 160 L320 200 L0 200 Z" fill="#7C6A5A" />
        {/* one glacier: thick store of ice high up, front that races down the valley in a surge */}
        {(() => {
          const g = (x: number) => 40 + (x - 50) * (120 / 270);
          const T = [36, 24, 18, 19][s], sx = [130, 196, 262, 258][s];
          const d = `path("M0 ${50 - T} L50 ${40 - T} L${sx - 18} ${g(sx - 18) - 13} L${sx} ${g(sx)} L50 40 L0 50 Z")`;
          return <path style={{ d, transition: "d 2.2s cubic-bezier(.45,0,.2,1)" } as CSSProperties} d={d.slice(6, -2)} fill="#FFFFFF" stroke="#7FA8B8" strokeWidth="1.5" />;
        })()}
        <path d="M0 0 h18 m-6 -5 l6 5 -6 5" stroke="#B35C3E" strokeWidth="2.5" fill="none" transform="translate(150 70) rotate(24)" style={fade(s === 1 || s === 2)} />
        <path d="M200 150 Q250 140 320 150" stroke="#6FA6B8" strokeWidth="6" fill="none" />
        <text x="16" y="110" style={{ ...LAB, fill: "#1E2A2E" }}>{["QUIET YEARS", "SURGE!", "SURGE!", "QUIET AGAIN"][s]}</text>
      </>
    ),
  },
  glof: {
    steps: [
      "A surging glacier pushes across a side river.",
      "The ice blocks the water. A lake fills up behind it.",
      "Water finds a way through the ice. The lake can empty in days.",
      "A flood rushes down the valley. People here once lit fires on the slopes to warn each other.",
    ],
    draw: (s) => (
      <>
        {sky("#B9D2DA", "#E8E2D4")}
        <path d="M0 120 L320 120 L320 200 L0 200 Z" fill="#8A7562" />
        <path d="M0 150 L120 150" stroke="#6FA6B8" strokeWidth="10" />
        <rect x="0" y="136" width="128" height="28" rx="4" fill="#4F8CA3" style={{ transformBox: "fill-box", transformOrigin: "right", transform: `scaleX(${[0, 1, 0.6, 0.1][s]})`, transition: "transform 2s ease" }} />
        <path d="M128 60 L168 60 L160 176 L124 176 Z" fill="#E6EFF2" style={{ ...T(1800), transform: `translateY(${s === 0 ? -50 : 0}px)` }} />
        <path d="M160 150 L320 150" stroke="#6FA6B8" strokeWidth={s >= 2 ? 16 : 4} style={{ transition: "stroke-width 1.2s ease" }} />
        <g className={s >= 2 ? "sc-flow" : ""} style={fade(s >= 2)}>{[0, 1, 2].map((i) => <path key={i} d={`M${180 + i * 40} 150 h16`} stroke="#E9F3F6" strokeWidth="3" />)}</g>
        <g style={fade(s === 3)}>{[[220, 104], [262, 96], [300, 88]].map(([x, y], i) => <g key={i} className="sc-fire" style={{ animationDelay: `${i * 0.3}s` }}><circle cx={x} cy={y} r="7" fill="#E39A4F" opacity=".4" /><circle cx={x} cy={y} r="3" fill="#FFC47A" /></g>)}</g>
        <text x="20" y="130" style={{ ...LAB, fill: "#1E2A2E", ...fade(s >= 1) }}>LAKE</text>
        <text x="130" y="54" style={{ ...LAB, fill: "#1E2A2E" }}>GLACIER</text>
      </>
    ),
  },
  river: {
    steps: [
      "Melting snow and ice make streams high in the mountains.",
      "Streams join into a fast, cold river.",
      "The river carries sand and stones that scrape its bed.",
      "Over thousands of years it cuts a deep valley.",
    ],
    draw: (s) => (
      <>
        {sky("#BFD6DD", "#ECE6D8")}
        <path style={{ ...T(2800), d: `path("M0 60 L130 ${[90, 96, 108, 140][s]} L160 ${[96, 104, 118, 154][s]} L190 ${[90, 96, 108, 140][s]} L320 60 L320 200 L0 200 Z")` } as CSSProperties} d="M0 60 L130 90 L160 96 L190 90 L320 60 L320 200 L0 200 Z" fill="#8A7562" />
        <ellipse cx="160" cy={[96, 104, 118, 154][s]} rx={[4, 8, 10, 10][s]} ry="3" fill={s >= 2 ? "#8E9A9A" : "#6FA6B8"} style={{ transition: "all 2.8s ease" }} />
        <path d="M40 20 L60 14 L80 22" stroke="#fff" strokeWidth="3" fill="none" />
        <g style={fade(s <= 1)}>{[0, 1, 2].map((i) => <circle key={i} className="sc-drip" cx={60 + i * 4} cy={26} r="2" fill="#6FA6B8" style={{ animationDelay: `${i * 0.4}s` }} />)}</g>
        <text x="200" y="190" style={{ ...LAB, fill: "#F4EFE6", ...fade(s === 3) }}>THOUSANDS OF YEARS</text>
      </>
    ),
  },
  pamir: {
    steps: [
      "In spring, a team goes ahead to mend paths and stone huts.",
      "From mid-May, yaks, sheep and goats leave the village fields.",
      "They stop at lower pastures first, then climb as the snow melts.",
      "All summer they graze high on the Pamir. In autumn they walk home.",
    ],
    draw: (s) => {
      // village low on the left (about 3,000 m), Pamir plateau high on the right (Shuwert about 4,600 m)
      const herd = [[40, 168], [40, 168], [150, 120], [262, 58]][s];
      return (
        <>
          {sky("#A9CDDA", "#E6EEE8")}
          <path d="M0 176 L80 172 Q140 150 170 116 Q200 84 240 66 L320 60 L320 200 L0 200 Z" fill="#8A7562" />
          <path d="M230 66 L320 60 L320 72 L226 76 Z" fill={s >= 3 ? "#9DBB72" : "#E8EEF0"} style={{ transition: "fill 1.6s ease" }} />
          <path d="M130 140 Q150 130 170 120 L176 128 Q156 140 134 148 Z" fill={s >= 2 ? "#A9C27A" : "#E8EEF0"} style={{ transition: "fill 1.6s ease" }} />
          <rect x="8" y="166" width="60" height="10" rx="2" fill="#B9C98A" />
          {[[16, 160], [30, 158], [48, 161]].map(([x, y], i) => <path key={i} d={`M${x} ${y} h10 v6 h-10 z`} fill="#D9CBB2" stroke="#6E5A48" strokeWidth=".8" />)}
          {[[262, 52], [278, 50], [294, 51]].map(([x, y], i) => <path key={i} d={`M${x} ${y} h9 v6 h-9 z`} fill="#C9B9A0" stroke="#6E5A48" strokeWidth=".8" style={fade(s >= 1)} />)}
          <g style={{ ...T(2600), transform: `translate(${herd[0]}px, ${herd[1]}px)` }}>
            {[0, 1, 2, 3, 4].map((i) => <ellipse key={i} cx={i * 7} cy={i % 2 ? -2 : 0} rx="3.2" ry="2.2" fill={i < 2 ? "#3A2E24" : "#F2EDE2"} stroke="#3A2E24" strokeWidth=".6" />)}
          </g>
          <circle cx="250" cy="70" r="3" fill="#B35C3E" style={fade(s === 0)} className="sc-fire" />
          <text x="8" y="194" style={{ ...LAB, fill: "#F4EFE6" }}>VILLAGE</text>
          <text x="244" y="92" style={{ ...LAB, fill: "#F4EFE6" }}>PAMIR</text>
          <text x="236" y="22" style={{ ...LAB, fill: "#1E2A2E" }}>{["SPRING", "MID-MAY", "EARLY SUMMER", "SUMMER"][s]}</text>
        </>
      );
    },
  },
  melt: {
    steps: [
      "A glacier sits high on the mountain. A stream flows out of its front.",
      "People dug a narrow channel to lead the stream across the slope.",
      "In July and August the stream is fullest, and the fields turn green.",
      "In winter the water stops. The fields rest until spring.",
    ],
    draw: (s) => (
      <>
        {sky("#BCD5DE", "#ECE6D8")}
        <path d="M0 40 L120 20 L320 120 L320 200 L0 200 Z" fill="#8A7562" />
        <path d="M0 36 L100 18 L150 40 L130 52 L0 62 Z" fill="#F2F6F8" stroke="#7FA8B8" strokeWidth="1" />
        <path d="M140 50 Q170 80 200 96 Q240 120 300 180" stroke="#6FA6B8" strokeWidth={[2, 3, 5, 0.5][s]} fill="none" style={{ transition: "stroke-width 1.6s ease" }} />
        <path d="M172 78 Q120 104 60 120" stroke="#6FA6B8" strokeWidth={[0, 2, 3, 0][s]} fill="none" strokeDasharray={s >= 1 ? "0" : "4 4"} style={{ transition: "stroke-width 1.6s ease" }} />
        <path d="M172 78 Q120 104 60 120" stroke="#5B4A3A" strokeWidth="1" fill="none" strokeDasharray="3 3" style={fade(s >= 1)} />
        {[0, 1, 2].map((i) => (
          <path key={i} d={`M${14 + i * 8} ${124 + i * 14} h${90 - i * 10} v10 h-${90 - i * 10} z`} fill={s === 2 ? "#8DB25A" : s === 3 ? "#A88F6A" : "#B7A27E"} style={{ transition: "fill 1.6s ease" }} />
        ))}
        <g style={fade(s === 3)}>{[0, 1, 2, 3, 4].map((i) => <circle key={i} className="sc-snow" cx={30 + i * 50} cy={0} r="2" fill="#fff" style={{ animationDelay: `${i * 0.4}s` }} />)}</g>
        <text x="20" y="80" style={{ ...LAB, fill: "#1E2A2E" }}>GLACIER</text>
        <text x="20" y="190" style={{ ...LAB, fill: "#F4EFE6" }}>FIELDS</text>
        <text x="236" y="24" style={{ ...LAB, fill: "#1E2A2E" }}>{["SPRING", "SPRING", "JULY–AUGUST", "WINTER"][s]}</text>
      </>
    ),
  },
};

/** Which scene belongs to which story. Others show still art. */
export const SCENE_FOR: Record<string, string> = {
  "EDU-001": "collide", "EDU-002": "uplift", "EDU-003": "collide", "EDU-004": "fault", "EDU-005": "uplift",
  "EDU-006": "glacier", "EDU-007": "surge", "EDU-009": "glof", "EDU-010": "river", "EDU-019": "glacier",
  "EDU-021": "pamir", "EDU-023": "pamir", "EDU-032": "melt", "EDU-043": "glof",
};

export function StoryScene({ id }: { id: string }) {
  const sc = SCENES[id];
  const still = typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const [s, setS] = useState(still ? sc.steps.length - 1 : 0);
  const [auto, setAuto] = useState(!still);
  useEffect(() => {
    if (!auto) return;
    const t = setInterval(() => setS((x) => (x + 1) % sc.steps.length), 3600);
    return () => clearInterval(t);
  }, [auto, sc.steps.length]);
  return (
    <figure style={{ margin: 0 }}>
      <svg viewBox="0 0 320 200" width="100%" style={{ display: "block", borderRadius: 22, overflow: "hidden", aspectRatio: "16 / 10" }} role="img" aria-label={sc.steps.join(" ")}>
        {sc.draw(s)}
      </svg>
      <figcaption style={{ display: "flex", gap: 12, alignItems: "flex-start", marginTop: 10 }}>
        <span style={{ display: "flex", gap: 6, paddingTop: 6 }}>
          {sc.steps.map((_, i) => (
            <button key={i} aria-label={`Step ${i + 1}`} aria-pressed={i === s} onClick={() => { setAuto(false); setS(i); }}
              style={{ width: i === s ? 18 : 8, height: 8, borderRadius: 4, border: 0, padding: 0, cursor: "pointer", background: i === s ? "var(--gold)" : "var(--hair)", transition: "width .3s, background .3s" }} />
          ))}
        </span>
        <span key={s} style={{ flex: 1, fontSize: 15, lineHeight: 1.45, animation: "fade .6s ease both", minHeight: 66 }}>{sc.steps[s]}</span>
      </figcaption>
    </figure>
  );
}
export const hasScene = (topicId: string) => !!SCENE_FOR[topicId];
export const sceneId = (topicId: string) => SCENE_FOR[topicId];
