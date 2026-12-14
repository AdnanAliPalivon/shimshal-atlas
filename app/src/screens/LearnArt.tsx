import type { ReactNode } from "react";
/* Small animated drawings, one per story theme. Pure decoration: hidden from screen readers. */
const SKY: Record<string, [string, string]> = {
  geology: ["#6B4E3D", "#C98F5E"], glaciology: ["#2D5A6E", "#9CC5D3"], hydrology: ["#1F4E63", "#5FA3B8"],
  ecology: ["#3A5B3A", "#9DBB7A"], biology: ["#4A5A3A", "#C8B26A"], climate: ["#6E3B2E", "#E0A25E"], culture: ["#5A3F2E", "#D2A574"],
};
export function ThemeArt({ theme, big }: { theme: string; big?: boolean }) {
  const [a, b] = SKY[theme] || SKY.geology;
  const id = `g${theme}${big ? "b" : ""}`;
  return (
    <svg viewBox="0 0 160 100" preserveAspectRatio="xMidYMid slice" width="100%" height="100%" aria-hidden="true" className={big ? "art big" : "art"} style={{ display: "block" }}>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={b} /><stop offset="1" stopColor={a} /></linearGradient></defs>
      <rect width="160" height="100" fill={`url(#${id})`} />
      <circle cx="128" cy="24" r="9" fill="#FFE9C4" opacity=".85" className="a-breathe" />
      {ART[theme] || ART.geology}
    </svg>
  );
}
const ART: Record<string, ReactNode> = {
  geology: (
    <g>
      <g className="a-push-r"><path d="M-10 100 L-10 70 L40 66 L70 70 L76 100Z" fill="#3D2B22" /></g>
      <g className="a-push-l"><path d="M170 100 L170 72 L110 66 L84 70 L78 100Z" fill="#4A3428" /></g>
      <path d="M58 72 L80 34 L102 72Z" fill="#7A5A44" className="a-rise" />
      <path d="M74 45 L80 34 L86 45 L82 43 L80 46 L77 43Z" fill="#F4F1EA" className="a-rise" />
    </g>
  ),
  glaciology: (
    <g>
      <path d="M0 100 L0 44 L30 24 L52 40 L80 18 L110 38 L160 26 L160 100Z" fill="#41697A" />
      <path d="M70 26 C74 50 60 64 66 100 L96 100 C90 70 100 50 90 30Z" fill="#E8F1F4" />
      <g className="a-flow"><path d="M76 40 h8 M72 56 h10 M70 72 h12 M72 88 h12" stroke="#9CC5D3" strokeWidth="2" strokeLinecap="round" /></g>
    </g>
  ),
  hydrology: (
    <g>
      <path d="M0 100 L0 50 L40 30 L80 52 L120 28 L160 46 L160 100Z" fill="#2E5D6E" />
      <g className="a-wave"><path d="M-20 80 q10 -6 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" stroke="#CDE7EE" strokeWidth="3" fill="none" /></g>
      <g className="a-wave slow"><path d="M-20 90 q10 -5 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" stroke="#8FC2D0" strokeWidth="2" fill="none" /></g>
    </g>
  ),
  ecology: (
    <g>
      <path d="M0 100 L0 70 C40 60 80 74 160 64 L160 100Z" fill="#2F4A2F" />
      {[24, 56, 92, 126].map((x, i) => (
        <g key={x} className="a-sway" style={{ transformOrigin: `${x}px 80px`, animationDelay: `${i * 0.4}s` }}>
          <path d={`M${x} 82 V64`} stroke="#9DBB7A" strokeWidth="2" /><circle cx={x} cy="62" r="5" fill={i % 2 ? "#F2D9B5" : "#E7B7C8"} />
        </g>
      ))}
    </g>
  ),
  biology: (
    <g>
      <path d="M0 100 L0 62 L40 40 L70 58 L110 36 L160 56 L160 100Z" fill="#3F4D33" />
      <g className="a-fly"><path d="M0 0 q6 -6 12 0 q6 -6 12 0" stroke="#1E2420" strokeWidth="2.2" fill="none" strokeLinecap="round" /></g>
      <g className="a-fly late"><path d="M0 0 q4 -4 8 0 q4 -4 8 0" stroke="#1E2420" strokeWidth="1.8" fill="none" strokeLinecap="round" /></g>
    </g>
  ),
  climate: (
    <g>
      <path d="M0 100 L0 58 L36 34 L64 50 L96 28 L130 46 L160 38 L160 100Z" fill="#5A3328" />
      <path d="M86 34 L96 28 L104 34 Z" fill="#F4F1EA" className="a-melt" />
      <rect x="20" y="20" width="8" height="40" rx="4" fill="#F4F1EA" opacity=".9" />
      <rect x="22" y="40" width="4" height="18" rx="2" fill="#D9573F" className="a-temp" />
      <circle cx="24" cy="62" r="6" fill="#D9573F" />
    </g>
  ),
  culture: (
    <g>
      <path d="M0 100 L0 66 C50 56 100 70 160 60 L160 100Z" fill="#4A3426" />
      <g transform="translate(30 66)"><path d="M0 14 V4 L10 -4 L20 4 V14Z" fill="#E9DCC8" /><rect x="8" y="7" width="4" height="7" fill="#4A3426" /></g>
      <g className="a-walk"><ellipse cx="0" cy="0" rx="9" ry="5" fill="#1F1813" /><circle cx="9" cy="-3" r="3" fill="#1F1813" /><path d="M-6 4v5M-2 4v5M3 4v5M7 4v5" stroke="#1F1813" strokeWidth="1.6" /></g>
    </g>
  ),
};
