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
   - river: meltwater rivers carry ground-up rock and slowly cut their valleys deeper.
   - crystals, flyway, foodweb, argali, marmot, vulture, fossils, seasons: drawn from each story's art notes
     in data/education/topics.json (e.g. rubies near Karimabad not Shimshal; geese through valleys; arrows from eaten
     to eater; argali counts 168 in 1992 and 41 in 2012; marmots active about 4.5 months; June = northern tilt to the Sun). */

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
  crystals: {
    steps: [
      "Hot melted rock, called magma, cools slowly deep underground. Crystals grow inside it. Granite forms this way.",
      "Buried deep, old limestone is heated and squeezed. It slowly turns into white marble, and new crystals grow in it.",
      "Hot water seeps through cracks in the rock. Minerals come out of the water and grow on the crack walls.",
      "Hunza's red rubies grew in white marble like this, near Karimabad. No gemstones are recorded in Shimshal.",
    ],
    draw: (s) => (
      <>
        <rect width="320" height="200" fill="#5E4B3E" />
        <path d="M0 40 Q80 30 160 42 T320 36" stroke="#4E3E33" strokeWidth="10" fill="none" />
        <path d="M0 160 Q90 150 170 164 T320 156" stroke="#4E3E33" strokeWidth="10" fill="none" />
        {/* 1: magma cools, crystals grow */}
        <g style={fade(s === 0)}>
          <ellipse key={`m${s}`} className="sc-cool" cx="160" cy="100" rx="96" ry="54" fill="#8E8A86" />
          {[[110, 86, 0], [140, 112, 30], [176, 84, -20], [200, 110, 50], [158, 98, 10], [124, 120, -40], [214, 90, 15]].map(([x, y, r], i) => (
            <g key={`${i}-${s}`} transform={`rotate(${r} ${x} ${y})`}><rect className="sc-in" x={x - 9} y={y - 5} width="18" height="10" fill={i % 3 === 0 ? "#EDE6DA" : i % 3 === 1 ? "#C9B8A6" : "#3E3A38"} style={{ animationDelay: `${1 + i * 0.35}s` }} /></g>
          ))}
          <text x="122" y="176" style={LAB}>MAGMA COOLS</text>
        </g>
        {/* 2: limestone under a stack of rock turns to marble */}
        <g style={fade(s === 1)}>
          <rect x="40" y="40" width="240" height="60" fill="#7A6656" />
          <path d="M150 20 v18 m-8 -8 l8 8 8 -8" stroke="#F4EFE6" strokeWidth="3" fill="none" />
          <rect key={`l${s}`} className="sc-whiten" x="40" y="100" width="240" height="40" fill="#F2EFEA" />
          {[70, 110, 150, 196, 240].map((x, i) => <polygon points={`${x},116 ${x + 4},118 ${x + 4},122 ${x},124 ${x - 4},122 ${x - 4},118`} fill={i % 2 ? "#D9708A" : "#C0283C"} className="sc-in" key={`r${i}-${s}`} style={{ animationDelay: `${2 + i * 0.3}s` }} />)}
          {[0, 1, 2].map((i) => <circle key={i} className="sc-fire" cx={80 + i * 80} cy={168} r="8" fill="#E39A4F" opacity=".5" style={{ animationDelay: `${i * 0.3}s` }} />)}
          <text x="48" y="94" style={LAB}>ROCK PRESSING DOWN</text>
          <text x="48" y="134" style={{ ...LAB, fill: "#3A2E24" }}>LIMESTONE → MARBLE</text>
          <text x="118" y="192" style={LAB}>HEAT FROM BELOW</text>
        </g>
        {/* 3: warm water in a crack, crystals grow inward */}
        <g style={fade(s === 2)}>
          <path d="M150 0 L138 60 L156 110 L140 200 L190 200 L204 110 L186 60 L196 0 Z" fill="#7FB0C2" />
          <g className="sc-drip">{[0, 1, 2].map((i) => <circle key={i} cx={168 + (i - 1) * 8} cy={30 + i * 50} r="2.4" fill="#E6F2F5" />)}</g>
          {[[144, 64, 1], [150, 100, 1], [146, 150, 1], [182, 66, -1], [196, 106, -1], [186, 156, -1]].map(([x, y, d], i) => (
            <polygon points={`${x},${y - 5} ${x + d * 11},${y} ${x},${y + 5}`} fill="#EEF0F2" stroke="#B9C4CA" strokeWidth=".8" className="sc-in" key={`c${i}-${s}`} style={{ animationDelay: `${0.8 + i * 0.35}s` }} />
          ))}
          <text x="214" y="40" style={LAB}>HOT WATER</text>
        </g>
        {/* 4: close-up, small six-sided rubies on white marble */}
        <g style={fade(s === 3)}>
          <rect width="320" height="200" fill="#F1EEE8" />
          <path d="M0 60 Q100 80 200 50 T320 70 M0 140 Q120 120 220 150 T320 130" stroke="#DCD6CC" strokeWidth="3" fill="none" />
          {[[100, 96, 1], [170, 110, 0.8], [226, 86, 0.65], [140, 144, 0.55]].map(([x, y, k], i) => (
            <g key={i} transform={`translate(${x} ${y}) scale(${k})`}>
              <polygon points="-18,0 -9,-15 9,-15 18,0 9,15 -9,15" fill="#B0182E" />
              <polygon points="-9,-15 9,-15 4,-6 -4,-6" fill="#E04C5E" />
            </g>
          ))}
          <text x="16" y="186" style={{ ...LAB, fill: "#3A2E24" }}>RUBY IN MARBLE · NEAR KARIMABAD · ABOUT 1 CM</text>
        </g>
      </>
    ),
  },
  flyway: {
    steps: [
      "In autumn, ducks and wading birds leave their nesting places far to the north and fly south.",
      "Some stop to rest and feed at the high lakes of the Shimshal Pamir.",
      "To cross the mountains, bar-headed geese mostly fly through the valleys, even at night. Some go higher than 7,000 metres.",
      "They winter in the warm south. In spring they fly all the way back north.",
    ],
    draw: (s) => {
      const pos = [[210, 26], [196, 92], [150, 120], [210, 30]][s];
      const night = s === 2;
      return (
        <>
          <rect width="320" height="200" fill={night ? "#1F2D44" : "#CFE0E6"} style={{ transition: "fill 1.4s ease" }} />
          <g style={fade(night)}>{[[30, 20], [80, 40], [260, 24], [290, 60], [220, 14], [120, 18]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="1.2" fill="#fff" />)}</g>
          {/* north land, mountains with a valley gap, south land */}
          <path d="M0 0 H320 V44 Q240 54 160 46 T0 48 Z" fill={night ? "#3A4A5E" : "#B7C7A6"} style={{ transition: "fill 1.4s ease" }} />
          <path d="M0 132 L30 92 L56 116 L84 78 L112 112 L134 90 L148 120 L160 128 L172 120 L186 88 L212 114 L238 80 L266 110 L292 86 L320 120 L320 132 Z" fill={night ? "#4A5568" : "#8A7562"} style={{ transition: "fill 1.4s ease" }} />
          <path d="M78 86 L84 78 L90 86 Z M232 88 L238 80 L244 88 Z M286 94 L292 86 L298 94 Z" fill="#F4F1EA" />
          <path d="M0 132 H320 V200 H0 Z" fill={night ? "#3E4A3A" : "#D9C9A6"} style={{ transition: "fill 1.4s ease" }} />
          <path d="M150 132 Q160 160 140 200" stroke="#6FA6B8" strokeWidth="4" fill="none" />
          <ellipse cx="206" cy="104" rx="12" ry="4" fill="#5E9DB4" />
          <text x="12" y="32" style={{ ...LAB, fill: night ? "#fff" : "#3A2E24" }}>NESTING LANDS (NORTH)</text>
          <text x="206" y="124" textAnchor="middle" style={{ ...LAB, fill: "#fff" }}>SHIMSHAL PAMIR</text>
          <text x="12" y="190" style={{ ...LAB, fill: night ? "#fff" : "#3A2E24" }}>INDUS VALLEY → TO THE SEA</text>
          <text x="308" y="190" textAnchor="end" style={{ ...LAB, fill: night ? "#fff" : "#3A2E24" }}>{["AUTUMN", "AUTUMN", "AUTUMN · NIGHT", "SPRING"][s]}</text>
          {/* the flock */}
          <g style={{ ...T(2600), transform: `translate(${pos[0]}px, ${pos[1]}px)` }}>
            {[[0, 0], [-9, -6], [9, -6], [-18, -12], [18, -12]].map(([x, y], i) => (
              <path key={i} d={`M${x - 5} ${y - (s === 3 ? -3 : 3)} l5 ${s === 3 ? -3 : 3} l5 ${s === 3 ? 3 : -3}`} stroke={night ? "#fff" : "#2A2420"} strokeWidth="1.8" fill="none" />
            ))}
          </g>
          <path d={s === 3 ? "M16 86 v-28 m-6 8 l6 -8 6 8" : "M16 58 v28 m-6 -8 l6 8 6 -8"} stroke={night ? "#fff" : "#3A2E24"} strokeWidth="2.5" fill="none" />
        </>
      );
    },
  },
  foodweb: {
    steps: [
      "It all starts with plants. They make their food from sunlight.",
      "Plant eaters eat the plants. Each arrow points from the one that is eaten to the one that eats.",
      "Hunters eat the plant eaters. Snow leopards mostly hunt ibex and blue sheep. Foxes and eagles catch marmots.",
      "Bearded vultures eat the bones. Tiny living things in the soil turn what is left back into food for plants.",
    ],
    draw: (s) => {
      const N: Record<string, [number, number]> = { plants: [190, 172], ibex: [30, 112], bsheep: [100, 112], marmot: [180, 112], herds: [270, 112], leopard: [56, 40], wolf: [140, 40], fox: [206, 40], eagle: [276, 40], vulture: [78, 152], bones: [26, 182] };
      const L: Record<string, string> = { plants: "PLANTS", ibex: "IBEX", bsheep: "BLUE SHEEP", marmot: "MARMOT", herds: "LIVESTOCK", leopard: "SNOW LEOPARD", wolf: "WOLF", fox: "RED FOX", eagle: "GOLDEN EAGLE", vulture: "BEARDED VULTURE", bones: "BONES" };
      const show: Record<string, number> = { plants: 0, ibex: 1, bsheep: 1, marmot: 1, herds: 1, leopard: 2, wolf: 2, fox: 2, eagle: 2, vulture: 3, bones: 3 };
      const links: [string, string, number][] = [
        ["plants", "ibex", 1], ["plants", "bsheep", 1], ["plants", "marmot", 1], ["plants", "herds", 1],
        ["ibex", "leopard", 2], ["bsheep", "leopard", 2], ["ibex", "wolf", 2], ["bsheep", "wolf", 2], ["marmot", "fox", 2], ["marmot", "eagle", 2], ["bones", "vulture", 3],
      ];
      const arrow = (a: [number, number], b: [number, number]) => {
        const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy), ux = dx / len, uy = dy / len;
        const x1 = a[0] + ux * 14, y1 = a[1] + uy * 10, x2 = b[0] - ux * 14, y2 = b[1] - uy * 10;
        return `M${x1} ${y1} L${x2} ${y2} m${-ux * 6 - uy * 4} ${-uy * 6 + ux * 4} L${x2} ${y2} l${-ux * 6 + uy * 4} ${-uy * 6 - ux * 4}`;
      };
      return (
        <>
          {sky("#BFD9E2", "#DCE8D2")}
          <path d="M0 150 Q80 136 160 146 T320 140 V200 H0 Z" fill="#8FAE6A" />
          <rect y="186" width="320" height="14" fill="#6E5A48" />
          <g style={fade(s === 3)}>{[0, 1, 2, 3, 4, 5, 6, 7].map((i) => <circle key={i} className="sc-fire" cx={20 + i * 40} cy={193} r="2" fill="#F2D27A" style={{ animationDelay: `${i * 0.2}s` }} />)}</g>
          {links.map(([a, b, k], i) => <path key={i} d={arrow(N[a], N[b])} stroke="#3A2E24" strokeWidth="1.6" fill="none" style={{ ...fade(s >= k), transitionDelay: `${(i % 6) * 0.18}s` }} />)}
          {Object.entries(N).map(([k, [x, y]]) => {
            const w = L[k].length * 5.6 + 12;
            return (
              <g key={k} style={fade(s >= show[k])}>
                <rect x={x - w / 2} y={y - 9} width={w} height="18" rx="9" fill={k === "plants" ? "#4F7A3A" : k === "bones" ? "#B8AC98" : show[k] === 2 ? "#8E3B2E" : show[k] === 3 ? "#5B4A3A" : "#B0864E"} />
                <text x={x} y={y + 2.8} textAnchor="middle" style={{ ...LAB, fontSize: 7.5, letterSpacing: ".05em" }}>{L[k]}</text>
              </g>
            );
          })}
        </>
      );
    },
  },
  argali: {
    steps: [
      "Marco Polo sheep live on high, open plateaus. The rams carry huge, curling horns.",
      "In summer, some used to walk from China into Khunjerab National Park to graze.",
      "Then a wire fence went up along the border. Fewer came each year: 168 were counted in 1992, only 41 in 2012.",
      "Scientists hope that safe gaps in the fence will let them pass again.",
    ],
    draw: (s) => {
      const x = [40, 120, 96, 200][s];
            return (
        <>
          {sky("#B9D3DE", "#EDE5D2")}
          <path d="M0 110 Q60 84 120 100 T240 92 T320 104 V200 H0 Z" fill="#C4AE84" />
          <path d="M170 132 Q240 120 320 130 V200 H170 Z" fill="#9DB872" />
          {[[60, 150], [220, 160], [280, 140]].map(([a, b], i) => <ellipse key={i} cx={a} cy={b} rx="7" ry="4" fill="#8A7562" />)}
          {/* border and fence */}
          <path d="M158 96 L162 200" stroke="#5B4A3A" strokeWidth="1" strokeDasharray="4 4" />
          <g style={fade(s >= 2)}>
            {[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={157 + i * 0.6} y={100 + i * 14} width="2.4" height="16" fill="#3A2E24" style={i === 3 || i === 4 ? fade(s === 2) : undefined} />)}
            {[0, 1, 2].map((j) => <path key={j} d={`M158 ${104 + j * 5} L162 ${200 + j * 5}`} stroke="#3A2E24" strokeWidth=".8" style={{ strokeDasharray: s === 3 ? "40 30 200" : "none" }} />)}
          </g>
          <text x="20" y="190" style={{ ...LAB, fill: "#3A2E24" }}>CHINA</text>
          <text x="190" y="190" style={{ ...LAB, fill: "#3A2E24" }}>KHUNJERAB, PAKISTAN</text>
          {/* small herd */}
          <g style={{ ...T(3000), transform: `translate(${x}px, 0px)` }}>
            {[[0, 140, 1], [18, 132, 0], [30, 146, 0], [44, 136, 1]].map(([dx, y, ram], i) => (
              <g key={i} transform={`translate(${dx} ${y}) scale(${s === 2 ? -1 : 1} 1)`}>
                <ellipse cx="0" cy="0" rx="9" ry="5" fill="#8A6A48" />
                <path d="M-9 2 Q0 6 9 2" stroke="#F2EDE2" strokeWidth="2.4" fill="none" />
                <path d="M-6 4 v7 M-2 4 v7 M4 4 v7 M7 4 v7" stroke="#5B4A3A" strokeWidth="1.2" />
                <path d="M8 -3 L13 -8 L16 -4 L11 0 Z" fill="#8A6A48" />
                {ram ? <circle cx="12" cy="-7" r="4.2" fill="none" stroke="#D9C9A6" strokeWidth="2.2" /> : <path d="M12 -8 q2 -4 4 -2" stroke="#D9C9A6" strokeWidth="1.4" fill="none" />}
              </g>
            ))}
          </g>
          {/* count bar */}
          <g style={fade(s === 2)}>
            <rect x="222" y="20" width="84" height="50" rx="10" fill="#fff" opacity=".85" />
            <text x="230" y="34" style={{ ...LAB, fill: "#3A2E24", fontSize: 7.5 }}>COUNTED</text>
            <text x="230" y="49" style={{ ...LAB, fill: "#3A2E24" }}>1992</text>
            <rect x="256" y="42" width="40" height="8" rx="3" fill="#B35C3E" />
            <text x="230" y="62" style={{ ...LAB, fill: "#3A2E24" }}>2012</text>
            <rect key={`b${s}`} className="sc-in" x="256" y="55" width="10" height="8" rx="3" fill="#B35C3E" style={{ animationDelay: "1s" }} />
            <text x="270" y="62" style={{ ...LAB, fill: "#3A2E24" }}>41</text>
            <text x="300" y="49" textAnchor="end" style={{ ...LAB, fill: "#fff", fontSize: 7 }}>168</text>
          </g>
        </>
      );
    },
  },
  marmot: {
    steps: [
      "Late spring: the snow melts. Marmots climb out of their burrow and stand up to look around.",
      "Early summer: the pups come out. A fox! One sharp whistle and they dive underground.",
      "All summer they eat and grow fat. In autumn they drag dry grass down into the burrow.",
      "Then the whole family sleeps together under the snow. They are awake only about four and a half months a year.",
    ],
    draw: (s) => {
      const winter = s === 3;
      const pupsUp = s === 1;
      return (
        <>
          {sky(winter ? "#C9D3DA" : "#AFD3E0", winter ? "#EEF1F3" : "#E6ECD6")}
          <path d="M0 120 Q100 106 200 116 T320 112 V200 H0 Z" fill={winter ? "#F4F6F7" : s === 0 ? "#B9C48E" : s === 2 ? "#C9B26E" : "#8FB062"} style={{ transition: "fill 1.6s ease" }} />
          <g style={fade(s === 0)}>{[[30, 122], [250, 118], [290, 124]].map(([a, b], i) => <ellipse key={i} cx={a} cy={b} rx="22" ry="4" fill="#F4F6F7" />)}</g>
          {/* burrow mound and underground room */}
          <path d="M110 122 Q140 104 170 122 Z" fill="#9A7E5E" />
          <ellipse cx="140" cy="122" rx="8" ry="5" fill="#3A2E24" />
          <path d="M140 126 Q150 150 180 160" stroke="#6E5A48" strokeWidth="10" fill="none" style={fade(winter || s === 2)} />
          <ellipse cx="200" cy="166" rx="34" ry="16" fill="#6E5A48" style={fade(winter || s === 2)} />
          <g style={fade(winter)}>{[[188, 168], [202, 164], [214, 170], [196, 174]].map(([a, b], i) => <ellipse key={i} cx={a} cy={b} rx="9" ry="6" fill="#D98B3E" stroke="#8A4E22" strokeWidth=".8" />)}</g>
          <text x="200" y="196" textAnchor="middle" style={{ ...LAB, fill: "#3A2E24", ...fade(winter) }}>ASLEEP TOGETHER</text>
          <path d="M150 128 l6 6 m40 26 l6 6" stroke="#D9C9A6" strokeWidth="2" style={fade(s === 2)} />
          {/* standing adult */}
          <g style={fade(!winter)} transform="translate(120 118)">
            <ellipse cx="0" cy="-12" rx="6" ry="11" fill="#D98B3E" />
            <circle cx="0" cy="-25" r="4.5" fill="#C97A30" />
            <path d="M3 -2 q10 4 14 -4" stroke="#4A3626" strokeWidth="3" fill="none" />
            <path d="M6 -30 q10 -6 18 -4 M6 -26 q12 0 18 4" stroke="#3A2E24" strokeWidth="1.4" fill="none" style={fade(s === 1)} />
          </g>
          {/* pups */}
          <g style={{ ...T(600), transform: `translateY(${pupsUp ? 0 : 14}px)`, opacity: s === 1 || s === 2 ? 1 : 0 }}>
            <circle cx="136" cy="116" r="3.4" fill="#E8A35A" /><circle cx="146" cy="117" r="3.4" fill="#E8A35A" />
          </g>
          {/* fox at the edge */}
          <g style={fade(s === 1)} transform="translate(262 110)">
            <ellipse cx="0" cy="0" rx="11" ry="5" fill="#C4562A" />
            <path d="M10 -2 l8 -4 2 4 -6 4 z" fill="#C4562A" />
            <path d="M-10 0 q-12 2 -16 -4" stroke="#C4562A" strokeWidth="4" fill="none" />
            <path d="M-6 4 v6 M6 4 v6" stroke="#3A2E24" strokeWidth="1.4" />
          </g>
          {/* yak grazing nearby */}
          <g style={fade(s === 2)} transform="translate(250 104)">
            <ellipse cx="0" cy="0" rx="16" ry="9" fill="#2E2622" />
            <path d="M14 -2 l8 6 -2 6 -8 -4 z" fill="#2E2622" />
            <path d="M-10 6 v8 M-4 6 v8 M6 6 v8 M10 6 v8" stroke="#2E2622" strokeWidth="2.2" />
          </g>
          <g style={fade(winter)}>{[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} className="sc-snow" cx={20 + i * 52} cy={0} r="2" fill="#fff" style={{ animationDelay: `${i * 0.4}s` }} />)}</g>
          <text x="308" y="22" textAnchor="end" style={{ ...LAB, fill: "#1E2A2E" }}>{["LATE SPRING", "EARLY SUMMER", "SUMMER → AUTUMN", "WINTER"][s]}</text>
        </>
      );
    },
  },
  vulture: {
    steps: [
      "A bearded vulture glides along a cliff on long, narrow wings, holding a bone in its feet.",
      "It flies up high, then lets the bone fall onto flat rock.",
      "The bone cracks into pieces, and the bird swallows them. Most of its food is bone.",
      "Its orange chest comes from bathing in iron-rich red mud. Without that, the feathers stay white.",
    ],
    draw: (s) => {
      const bird = [[70, 70], [176, 28], [222, 114], [80, 132]][s];
      return (
        <>
          {sky("#A8C9D8", "#E8E2D4")}
          <path d="M240 0 L320 0 L320 200 L250 200 L262 150 L244 110 L258 60 Z" fill="#7E6A58" />
          <path d="M160 150 L250 150 L250 162 L160 162 Z" fill="#9C8E7C" />
          <path d="M0 162 L320 162 V200 H0 Z" fill="#8A7562" />
          <ellipse cx="80" cy="168" rx="26" ry="5" fill="#A4503A" style={fade(s === 3)} />
          {/* the bone: falls in step 2, lies broken in step 3 */}
          {s === 1 && <g key="drop" className="sc-drop"><rect x="170" y="143" width="20" height="5" rx="2.5" fill="#F7F2E8" stroke="#8A7562" strokeWidth=".8" /></g>}
          {s === 2 && <g>{[[170, 146, 20], [182, 148, -30], [194, 145, 60]].map(([x, y, r], i) => <rect key={i} x={x} y={y} width="9" height="4" rx="2" fill="#F7F2E8" stroke="#8A7562" strokeWidth=".8" transform={`rotate(${r} ${x} ${y})`} />)}</g>}
          {/* the bird */}
          <g style={{ ...T(2400), transform: `translate(${bird[0]}px, ${bird[1]}px)` }}>
            {s === 2 || s === 3 ? (
              <g>
                <ellipse cx="0" cy="22" rx="8" ry="14" fill="#3A3430" />
                <ellipse cx="2" cy="16" rx="6" ry="9" fill={s === 3 ? "#E39A4F" : "#E8C08A"} style={{ transition: "fill 2s ease 1s" }} />
                <circle cx="3" cy="4" r="5" fill={s === 3 ? "#F0C890" : "#F2E4C8"} />
                <path d="M7 4 l6 2 -6 2" fill="#5B4A3A" />
                <path d="M4 2 h4" stroke="#1E1A18" strokeWidth="1.6" />
                <path d="M-6 36 l12 0" stroke="#5B4A3A" strokeWidth="2" />
              </g>
            ) : (
              <g>
                <path d="M-46 0 Q-20 -6 0 0 Q20 -6 46 0 Q20 4 0 4 Q-20 4 -46 0 Z" fill="#3A3430" />
                <path d="M-6 2 L-18 12 L-12 14 L-4 6 Z" fill="#3A3430" />
                <ellipse cx="4" cy="3" rx="7" ry="4" fill="#E8C08A" />
                <circle cx="12" cy="2" r="3" fill="#F2E4C8" />
                <path d="M14 3 l3 3" stroke="#1E1A18" strokeWidth="1.2" />
                <rect x="-2" y="8" width="20" height="5" rx="2.5" fill="#F7F2E8" stroke="#8A7562" strokeWidth=".8" style={fade(s === 0)} />
              </g>
            )}
          </g>
          <text x="12" y="22" style={{ ...LAB, fill: "#1E2A2E" }}>{["GLIDING", "DROPPING THE BONE", "BREAKFAST", "A MUD BATH"][s]}</text>
          <text x="58" y="190" style={{ ...LAB, ...fade(s === 3) }}>RED, IRON-RICH MUD</text>
        </>
      );
    },
  },
  fossils: {
    steps: [
      "About 290 to 260 million years ago, a shallow sea covered this place. Shelled animals and sea lilies lived on its floor.",
      "Mud and sand buried the shells. Layer by layer, they hardened into striped rock.",
      "Much later, India pushed into Asia. The old sea floor was folded and lifted into mountains.",
      "Today a gully near the Shimshal bridge cuts through these rocks. Look closely: shells from that old sea.",
    ],
    draw: (s) => (
      <>
        {sky(s <= 1 ? "#5E9DB4" : "#B4D0DA", s <= 1 ? "#3E7E96" : "#E6E0D2")}
        {/* sea floor scene */}
        <g style={fade(s <= 1)}>
          <rect y="150" width="320" height="50" fill="#D9C9A6" />
          {[[40, 1], [96, 0], [150, 1], [212, 0], [270, 1]].map(([x, rib], i) => (
            <g key={i} transform={`translate(${x} 148)`}>
              <path d="M-9 0 Q0 -12 9 0 Z" fill="#E8DCC4" stroke="#8A7562" strokeWidth="1" />
              <path d="M-8 0 Q0 5 8 0" fill="#D6C7AA" stroke="#8A7562" strokeWidth="1" />
              {rib ? <path d="M-4 -1 l-2 -6 M0 -1 v-8 M4 -1 l2 -6" stroke="#8A7562" strokeWidth=".7" /> : null}
            </g>
          ))}
          {[[70, 0], [182, 1], [244, 0]].map(([x, k], i) => (
            <g key={i} transform={`translate(${x} 150)`}>
              <path d={`M0 0 Q${k ? 6 : -6} -30 0 -56`} stroke="#B35C3E" strokeWidth="2" fill="none" />
              <path d="M0 -56 q-10 -8 -12 -18 M0 -56 q-4 -12 -2 -22 M0 -56 q6 -12 10 -20 M0 -56 q10 -6 14 -14" stroke="#C96A4A" strokeWidth="2" fill="none" />
            </g>
          ))}
          {[0, 1, 2, 3, 4, 5, 6].map((i) => <ellipse key={i} className="sc-snow" cx={30 + i * 42} cy={60} rx="2.4" ry="1.2" fill="#F2EDE2" style={{ animationDelay: `${i * 0.35}s` }} />)}
          {/* burying layers */}
          {[0, 1, 2, 3].map((i) => <rect key={i} x="0" y={150 - (i + 1) * 14} width="320" height="14" fill={i % 2 ? "#BFA98A" : "#A99478"} style={{ ...fade(s === 1, 700), transitionDelay: `${0.4 + i * 0.5}s` }} />)}
        </g>
        {/* folded mountains */}
        <g style={fade(s >= 2)}>
          <path style={{ ...T(2600), transformBox: "fill-box", transformOrigin: "bottom", transform: `scaleY(${s >= 2 ? 1 : 0.2})` }} d="M0 190 L60 80 L110 120 L170 50 L230 110 L280 70 L320 120 L320 200 L0 200 Z" fill="#9A8468" />
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M20 ${178 - i * 18} Q90 ${120 - i * 18} 150 ${160 - i * 18} T300 ${150 - i * 18}`} stroke={i % 2 ? "#B8A282" : "#7E6A58"} strokeWidth="5" fill="none" opacity=".8" />)}
          <path d="M150 200 L158 120 L172 200 Z" fill="#6E5A48" style={fade(s === 3)} />
          <path d="M136 190 h52" stroke="#3A2E24" strokeWidth="3" style={fade(s === 3)} />
          <text x="194" y="194" style={{ ...LAB, ...fade(s === 3) }}>BRIDGE</text>
        </g>
        {/* magnifier */}
        <g style={fade(s === 3)}>
          <circle cx="250" cy="60" r="34" fill="#E8DCC4" stroke="#3A2E24" strokeWidth="4" />
          <path d="M226 84 L200 110" stroke="#3A2E24" strokeWidth="6" />
          <path d="M234 66 Q250 38 266 66 Z" fill="#F2EDE2" stroke="#6E5A48" strokeWidth="1.4" />
          <path d="M242 64 l-2 -10 M250 64 v-14 M258 64 l2 -10" stroke="#6E5A48" strokeWidth="1" />
          <path d="M236 66 Q250 74 264 66" stroke="#6E5A48" strokeWidth="1.4" fill="none" />
        </g>
        <text x="12" y="22" style={{ ...LAB, fill: s <= 1 ? "#fff" : "#1E2A2E" }}>{["ABOUT 270 MILLION YEARS AGO", "MILLIONS OF YEARS PASS", "SINCE ABOUT 50 MILLION YEARS AGO", "TODAY"][s]}</text>
      </>
    ),
  },
  seasons: {
    steps: [
      "The Earth is tilted, and the tilt always points the same way as it travels round the Sun. Spring: days grow longer.",
      "June: our half of the Earth leans toward the Sun. Near Shimshal the longest day lasts about 14 and a half hours. Herds are up on the summer pastures.",
      "Autumn: days shorten. Families bring in the harvest and the herds walk home.",
      "December: our half leans away. The shortest day lasts under 10 hours. Snow covers the roofs and wood fires keep homes warm.",
    ],
    draw: (s) => {
      // orbit seen from a little above. June on the left of the Sun, December on the right; axis top tilts right.
      const P = [[80, 64], [28, 92], [80, 122], [132, 92]][s];
      const arc = ["M184 150 Q250 76 316 150", "M174 150 Q250 50 326 150", "M184 150 Q250 76 316 150", "M200 150 Q250 104 300 150"][s];
      const sunPos = [[250, 113], [250, 100], [250, 113], [250, 127]][s];
      return (
        <>
          <rect width="320" height="200" fill="#1E2A3C" />
          <ellipse cx="80" cy="92" rx="52" ry="30" fill="none" stroke="#5A6A80" strokeWidth="1" strokeDasharray="3 3" />
          <circle cx="80" cy="92" r="11" fill="#FFC24A" />
          <circle cx="80" cy="92" r="17" fill="#FFC24A" opacity=".25" />
          <g style={{ ...T(2600), transform: `translate(${P[0]}px, ${P[1]}px)` }}>
            <circle r="10" fill="#4E86B8" />
            <path d={s === 1 ? "M0 -10 A10 10 0 0 0 0 10 Z" : s === 3 ? "M0 -10 A10 10 0 0 1 0 10 Z" : s === 2 ? "M-10 0 A10 10 0 0 0 10 0 Z" : ""} fill="#0E1624" opacity=".7" />
            <g transform="rotate(23.4)">
              <path d="M0 -15 V15" stroke="#E9EEF2" strokeWidth="1.2" />
              <circle cx="0" cy="-5.9" r="2" fill="#F26B4A" />
            </g>
          </g>
          <text x="8" y="186" style={LAB}>{["MARCH", "JUNE", "SEPTEMBER", "DECEMBER"][s]}</text>
          <text x="8" y="22" style={{ ...LAB, fill: "#AFC0D2" }}>RED DOT = SHIMSHAL, ABOUT 36° N</text>
          {/* Shimshal panel */}
          <rect x="170" y="30" width="150" height="170" fill={s === 3 ? "#9FB2C4" : "#9CC5D3"} style={{ transition: "fill 1.6s ease" }} />
          <path d={arc} stroke="#FFE3A0" strokeWidth="1.4" strokeDasharray="3 4" fill="none" style={{ transition: "d 2s ease" }} />
          <circle cx={sunPos[0]} cy={sunPos[1] - 30} r="7" fill="#FFC24A" style={{ transition: "cy 2s ease" }} />
          <path d="M170 150 L210 110 L240 132 L270 96 L320 140 V150 Z" fill="#7E6A58" />
          <path d="M262 106 L270 96 L278 106 Z" fill="#F4F1EA" />
          <rect x="170" y="150" width="150" height="50" fill={["#B7A27E", "#8DB25A", "#C9A64E", "#F2F4F6"][s]} style={{ transition: "fill 1.6s ease" }} />
          <path d="M196 166 h22 v-10 l-11 -8 -11 8 z" fill="#D9CBB2" stroke="#6E5A48" strokeWidth=".8" />
          <path d="M196 156 l11 -8 11 8" stroke={s === 3 ? "#fff" : "#6E5A48"} strokeWidth={s === 3 ? 3 : 0.8} fill="none" />
          <g style={fade(s === 3)}>{[0, 1, 2].map((i) => <circle key={i} className="sc-snow" cx={212 + i * 3} cy={140} r="2.4" fill="#C9C4BC" style={{ animationDelay: `${i * 0.5}s`, animationDirection: "reverse" }} />)}</g>
          <g style={{ ...T(2600), transform: `translate(${s === 1 ? 44 : 0}px, ${s === 1 ? -44 : 0}px)`, opacity: s === 3 ? 0 : 1 }}>
            {[0, 1, 2].map((i) => <ellipse key={i} cx={236 + i * 8} cy={170} rx="3.4" ry="2.2" fill={i === 0 ? "#3A2E24" : "#F2EDE2"} stroke="#3A2E24" strokeWidth=".6" />)}
          </g>
          <text x="178" y="194" style={{ ...LAB, fill: s === 3 ? "#3A2E24" : "#F4EFE6" }}>{["SOWING SOON", "GREEN FIELDS", "HARVEST", "SNOW AND FIRES"][s]}</text>
          <text x="232" y="46" style={{ ...LAB, fill: "#1E2A2E" }}>{["DAYS GROWING", "ABOUT 14½ H", "DAYS SHORTER", "UNDER 10 H"][s]}</text>
        </>
      );
    },
  },
};

/** Which scene belongs to which story. Others show still art. */
export const SCENE_FOR: Record<string, string> = {
  "EDU-001": "collide", "EDU-002": "uplift", "EDU-003": "collide", "EDU-004": "fault", "EDU-005": "uplift",
  "EDU-006": "glacier", "EDU-007": "surge", "EDU-009": "glof", "EDU-010": "river", "EDU-019": "glacier",
  "EDU-021": "pamir", "EDU-023": "pamir", "EDU-032": "melt", "EDU-043": "glof",
  "EDU-011": "crystals", "EDU-015": "flyway", "EDU-041": "flyway", "EDU-016": "foodweb", "EDU-034": "argali",
  "EDU-037": "marmot", "EDU-038": "vulture", "EDU-046": "fossils", "EDU-049": "seasons",
};

export function StoryScene({ id }: { id: string }) {
  const sc = SCENES[id];
  const still = typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const [s, setS] = useState(still ? sc.steps.length - 1 : 0);
  const [auto, setAuto] = useState(!still);
  useEffect(() => {
    if (!auto) return;
    const t = setInterval(() => setS((x) => (x + 1) % sc.steps.length), Math.max(5000, Math.max(...sc.steps.map((x) => x.length)) * 60));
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
