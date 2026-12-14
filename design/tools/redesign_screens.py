# Row 11: owner feedback on the built app (map in a card with three views, animated greeting,
# Places & ice, chunked species page with art, illustrated story, micro-animations).
# Map images are rendered from EOX Sentinel-2 cloudless 2016 (CC BY 4.0), Mapzen Terrarium elevation
# tiles and the sourced outlines in data/geojson/map-layers.geojson. Pins come from catalogue coordinates.
import json, os, sys
sys.argv = [sys.argv[0]]
sys.path.insert(0, os.path.dirname(__file__))
import premium_screens as P  # reuses the approved row-10 tokens and helpers (regenerates row 10 unchanged)
from premium_screens import I, E, trust, nav, up, page, altitude

B = '/_blob/'
V = dict(sat=B + '2522d8c67a85ec6a2cad654864f18e00', alt=B + 'b31b7cd1705e228df63174d0fb457e76', rel=B + '658c396327c602e25c17ef6c43d72ba1')
CROP = dict(zard=B + 'b64bb19469c7ba259df842b3557c927f', shuij=B + '80f8a8a07b38917ffe09e8bfe28c1a5a', lakes=B + '69332c95824f86af12213c982bb8470e', pamirtang=B + '73fe47e1fdd3d2c6af883e0a85f77df7')
PINS = json.load(open('/private/tmp/claude-501/s/292579117059/scratchpad/mock/pins.json'))
EXTRA_CSS = '''<style>
@keyframes rise{from{opacity:0;transform:translateY(.5em) rotate(2deg);filter:blur(6px)}to{opacity:1;transform:none;filter:none}}
@keyframes sunarc{0%{transform:rotate(-70deg)}100%{transform:rotate(70deg)}}
@keyframes underline{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes drop{0%{transform:translateY(-14px) scale(.6);opacity:0}70%{transform:translateY(2px) scale(1.05)}100%{transform:none;opacity:1}}
@keyframes ping{0%{transform:scale(.6);opacity:.7}100%{transform:scale(2.4);opacity:0}}
@keyframes slideIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes plate{0%{transform:translateX(-62px)}60%,100%{transform:translateX(0)}}
@keyframes crumple{0%,30%{transform:scaleY(.15)}70%,100%{transform:scaleY(1)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
@keyframes grow{from{width:0}}
@keyframes tick{from{transform:rotate(-120deg)}}
@keyframes shimmer{0%{background-position:-200% 0}100%{background-position:200% 0}}
.sheenbtn{position:relative;overflow:hidden}
.sheenbtn::after{content:"";position:absolute;top:0;bottom:0;left:0;width:40%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);animation:sheen 3.2s cubic-bezier(.4,0,.2,1) 1s infinite}
.seg{display:flex;gap:2px;padding:3px;border-radius:16px}
.seg b{flex:1;text-align:center;font:600 12px Figtree,sans-serif;padding:7px 0;border-radius:13px;cursor:pointer;transition:all .3s}
</style>'''

def head_extra(fn):
    s = open(P.OUT + fn).read().replace('</helmet>', EXTRA_CSS + '</helmet>', 1)
    open(P.OUT + fn, 'w').write(s)

def back(href='PHome.dc.html', glass=False):
    return P.backbtn(href, 'Back', glass)

PIN_COL = dict(glacier='#BFE3F2', peak='#FFFFFF', lake='#6FC3E8', river='#6FC3E8', pasture='#A8D672', pass_='#F0A35E', settlement='#F7E3B5')

# ===================== MAP (interactive) =====================
def map_screen(fn, title, view='sat', drawer=False, pick='SA-PAS-0004'):
    h = 844
    body = f'''<div class="p" style="width:390px;height:{h}px">
  <header style="padding:54px 16px 0;display:flex;align-items:center;gap:12px">
    {back()}
    <div style="flex:1"><div class="lab" style="color:var(--soft)">Shimshal</div><div class="d" style="font-size:30px;line-height:1;margin-top:3px">Map</div></div>
    <button onClick="{{{{toggleDrawer}}}}" class="tap" style="{{{{layersBtn}}}}"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5z M3 13l9 5 9-5"></path></svg>Layers<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="{{{{chev}}}}" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></button>
  </header>
  <div style="position:relative;margin:14px 16px 0;height:440px;border-radius:28px;overflow:hidden;box-shadow:var(--sh);background:#1b2224">
    <img src="{{{{viewImg}}}}" alt="Map of Shimshal" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity .5s">
    <sc-if value="{{{{showZones}}}}"><sc-for list="{{{{zones}}}}" as="z" hint-placeholder-count="5"><span style="{{{{z.style}}}}">{{{{z.name}}}}</span></sc-for></sc-if>
    <sc-for list="{{{{pins}}}}" as="p" hint-placeholder-count="12"><button onClick="{{{{p.pick}}}}" aria-label="{{{{p.n}}}}" style="{{{{p.style}}}}"><span style="{{{{p.dot}}}}"></span></button></sc-for>
    <div class="seg glass" style="position:absolute;left:12px;right:12px;top:12px;box-shadow:0 6px 18px rgba(0,0,0,.18)">
      <sc-for list="{{{{views}}}}" as="v" hint-placeholder-count="3"><b onClick="{{{{v.pick}}}}" style="{{{{v.style}}}}">{{{{v.label}}}}</b></sc-for>
    </div>
    <sc-if value="{{{{altLegend}}}}"><div class="glass" style="position:absolute;left:12px;bottom:12px;border-radius:14px;padding:8px 10px;font-size:10px;font-weight:600;display:flex;gap:6px;align-items:center">
      <span style="width:84px;height:8px;border-radius:4px;background:linear-gradient(90deg,#CEB080,#DEC492,#AAB896,#80988C,#96AAB6,#C6D4E0,#FFFFFF)"></span><span>2,300 → 7,800 m · a ring every 500 m</span></div></sc-if>
    <span style="position:absolute;right:10px;bottom:8px;font-size:8.5px;color:#fff;opacity:.8;text-shadow:0 1px 3px rgba(0,0,0,.6)">{{{{attr}}}}</span>
    <sc-if value="{{{{drawer}}}}"><div class="glass" style="position:absolute;right:12px;top:58px;width:220px;border-radius:22px;padding:8px;box-shadow:0 18px 40px -12px rgba(0,0,0,.45);animation:slideIn .35s {E} both">
      <div class="lab" style="color:var(--soft);padding:8px 10px 4px">Show on the map</div>
      <sc-for list="{{{{layers}}}}" as="l" hint-placeholder-count="9"><button onClick="{{{{l.toggle}}}}" style="display:flex;align-items:center;gap:10px;width:100%;height:42px;border:0;background:none;padding:0 10px;font:500 14px Figtree,sans-serif;color:var(--ink);cursor:pointer;border-radius:12px"><span style="{{{{l.sw}}}}"></span><span style="flex:1;text-align:left">{{{{l.label}}}}</span><span style="{{{{l.tog}}}}"><span style="{{{{l.knob}}}}"></span></span></button></sc-for>
    </div></sc-if>
  </div>
  <sc-if value="{{{{cur}}}}"><a href="PPlace.dc.html" class="card tap" style="display:flex;align-items:center;gap:12px;margin:12px 16px 0;padding:10px 12px 10px 10px;text-decoration:none;color:var(--ink);animation:slideIn .35s {E} both">
    <img src="{{{{cur.img}}}}" alt="" style="width:58px;height:58px;border-radius:16px;object-fit:cover;flex-shrink:0">
    <span style="flex:1;min-width:0"><span class="lab" style="color:var(--soft);font-size:10px">{{{{cur.kind}}}}</span><span class="d" style="display:block;font-size:20px;line-height:1.1;margin-top:2px">{{{{cur.n}}}}</span><span style="display:block;margin-top:3px">{trust(1)}</span></span>
    <span style="height:38px;padding:0 16px;border-radius:19px;background:var(--ink);color:var(--bg);display:flex;align-items:center;font-weight:600;font-size:13px">Open</span>
  </a></sc-if>
  <p style="font-size:11px;color:var(--soft);margin:10px 22px 0;line-height:1.4">Tap a pin. Dashed rings mean the sources give the position only roughly.</p>
  {nav('Map', h)}
</div>
'''
    pins = [p for p in PINS if p['c'] != 'river']
    imgs = {'SA-PAS-0004': CROP['zard'], 'SA-SET-0002': CROP['shuij'], 'SA-LAK-0001': CROP['lakes']}
    script = '''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { view: %s, drawer: %s, pick: %s, on: {valley:1,glacier:1,peak:1,pasture:1,settlement:1,lake:1,pass:1,zones:0,fault:0} }; }
  renderVals() {
    const PINS = %s, IMG = %s, V = %s, CROPDEF = %s;
    const LAYERS = [["zones","Zones","#B9864F"],["valley","Valley outline","#FFD98A"],["glacier","Glaciers","#BFE3F2"],["peak","Peaks","#FFFFFF"],["lake","Lakes & rivers","#6FC3E8"],["pasture","Pastures","#A8D672"],["pass","Passes","#F0A35E"],["settlement","Settlements","#F7E3B5"],["fault","Faults","#E86F5A"]];
    const COL = {glacier:"#BFE3F2",peak:"#FFFFFF",lake:"#6FC3E8",pasture:"#A8D672",pass:"#F0A35E",settlement:"#F7E3B5"};
    const KIND = {glacier:"Glacier",peak:"Peak",lake:"Lake",pasture:"Pasture",pass:"Pass",settlement:"Settlement"};
    const s = this.state, light = s.view !== "sat";
    const cur = PINS.find((p) => p.id === s.pick);
    const ZONES = [["Village and fields",169,139],["Shimshal Valley",95,70],["Shimshal Pamir",318,100],["Mountains and glaciers",200,215]];
    return {
      viewImg: V[s.view], drawer: s.drawer, showZones: !!s.on.zones, altLegend: s.view === "alt",
      attr: s.view === "sat" ? "EOxCloudless 2016 · EOX · Copernicus Sentinel" : "Elevation: Mapzen Terrain Tiles (SRTM, GMTED)",
      toggleDrawer: () => this.setState({ drawer: !s.drawer }),
      chev: "transition:transform .3s;transform:" + (s.drawer ? "rotate(180deg)" : "none"),
      layersBtn: "display:flex;align-items:center;gap:7px;height:40px;padding:0 14px;border-radius:20px;border:0;font:600 13px Figtree,sans-serif;cursor:pointer;" + (s.drawer ? "background:var(--ink);color:var(--bg)" : "background:var(--card);color:var(--ink);box-shadow:var(--sh)"),
      views: [["sat","Satellite"],["alt","Altitude"],["rel","Relief"]].map(([k,l]) => ({ label: l, pick: () => this.setState({ view: k }), style: s.view === k ? "background:var(--ink);color:var(--bg)" : "color:var(--ink)" })),
      layers: LAYERS.map(([k,l,c]) => ({ label: l, toggle: () => this.setState({ on: { ...s.on, [k]: s.on[k] ? 0 : 1 } }),
        sw: "width:12px;height:12px;border-radius:6px;background:" + c + ";box-shadow:0 0 0 1px rgba(0,0,0,.25)",
        tog: "position:relative;width:36px;height:22px;border-radius:11px;transition:background .3s;background:" + (s.on[k] ? "var(--juniper)" : "var(--hair)"),
        knob: "position:absolute;top:2px;left:" + (s.on[k] ? 16 : 2) + "px;width:18px;height:18px;border-radius:9px;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.3);transition:left .3s cubic-bezier(.2,.8,.2,1)" })),
      zones: ZONES.map(([n,x,y]) => ({ name: n, style: "position:absolute;left:" + (x-60) + "px;top:" + (y-14) + "px;width:120px;text-align:center;font:600 10px Figtree,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.8);padding:6px 0;border-radius:40px;background:radial-gradient(closest-side,rgba(185,134,79,.55),rgba(185,134,79,0))" })),
      pins: PINS.filter((p) => s.on[p.c]).map((p, i) => {
        const sel = p.id === s.pick, c = COL[p.c] || "#fff", peak = p.c === "peak";
        return { n: p.n, pick: () => this.setState({ pick: p.id }),
          style: "position:absolute;left:" + (p.x - 15) + "px;top:" + (p.y - 15) + "px;width:30px;height:30px;border:0;background:none;padding:0;cursor:pointer;animation:drop .5s cubic-bezier(.2,.8,.2,1) " + (i * 0.03).toFixed(2) + "s both;" + (sel ? "z-index:3" : ""),
          dot: peak ? "display:block;margin:8px auto 0;width:0;height:0;border-left:7px solid transparent;border-right:7px solid transparent;border-bottom:12px solid " + (light ? "#3A3F3E" : "#fff") + ";filter:drop-shadow(0 0 1.5px rgba(0,0,0,.6))" + (sel ? ";transform:scale(1.5)" : "")
            : "display:block;margin:8px;width:14px;height:14px;border-radius:7px;background:" + c + ";box-shadow:0 0 0 2px " + (sel ? "#fff" : "rgba(0,0,0,.45)") + ",0 2px 8px rgba(0,0,0,.5)" + (sel ? ";transform:scale(1.35)" : "") + (p.p !== "exact" ? ";outline:1.5px dashed " + c + ";outline-offset:5px" : "") };
      }),
      cur: cur ? { n: cur.n.replace(/ \\(.*\\)/, ""), kind: KIND[cur.c] || cur.c, img: IMG[cur.id] || CROPDEF } : null,
    };
  }
}''' % (json.dumps(view), 'true' if drawer else 'false', json.dumps(pick), json.dumps(pins), json.dumps(imgs), json.dumps(dict(sat=V['sat'], alt=V['alt'], rel=V['rel'])), json.dumps(CROP['pamirtang']))
    page(fn, title, 390, h, body, script)
    head_extra(fn)

map_screen('RMap.dc.html', 'Row 11 · Map in a card (satellite)')
map_screen('RMapLayers.dc.html', 'Row 11 · Map · layers drawer open', view='alt', drawer=True, pick='SA-SET-0002')
map_screen('RMapRelief.dc.html', 'Row 11 · Map · relief view', view='rel', pick='SA-LAK-0001')

# ===================== HOME HERO =====================
words = ['Good', 'afternoon']
greet = ''.join(f'<span style="display:inline-block;animation:rise 1.1s {E} {0.35 + 0.18 * i:.2f}s both">{w}&nbsp;</span>' for i, w in enumerate(words))
home = f'''<div class="p" style="width:390px;height:844px">
  <div style="position:relative;height:600px;overflow:hidden">
    <img src="{I['village']}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:drift 22s ease-in-out infinite alternate">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.38) 0%,rgba(8,12,12,0) 34%,rgba(8,12,12,0) 58%,var(--bg) 100%)"></span>
    <span class="grain"></span>
    <svg width="58" height="34" viewBox="0 0 58 34" style="position:absolute;left:22px;top:62px;overflow:visible" aria-hidden="true">
      <path d="M3 31 A26 26 0 0 1 55 31" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="1" stroke-dasharray="2 4"></path>
      <g style="transform-origin:29px 31px;animation:sunarc 6s {E} .2s both"><circle cx="29" cy="5" r="5" fill="#F2D9B5"></circle><circle cx="29" cy="5" r="9" fill="#F2D9B5" opacity=".25" style="transform-origin:29px 5px;animation:breathe 3s ease-in-out infinite"></circle></g>
    </svg>
    <div style="position:absolute;left:22px;right:22px;top:104px;color:#fff">
      <div class="d" style="font-size:46px;line-height:1;text-shadow:0 2px 24px rgba(0,0,0,.35)">{greet}</div>
      <span style="display:block;height:1.5px;width:120px;margin-top:14px;background:linear-gradient(90deg,#F2D9B5,transparent);transform-origin:left;animation:underline 1.2s {E} 1s both"></span>
    </div>
    <span style="position:absolute;right:14px;top:58px;font-size:10px;color:#fff;opacity:.75">Your photo · credit here</span>
    <div class="glass" style="position:absolute;left:16px;right:16px;bottom:56px;height:52px;border-radius:26px;display:flex;align-items:center;gap:10px;padding:0 18px;color:var(--ink);font-size:16px;animation:up .9s {E} 1.2s both"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg><span style="color:var(--soft)">Search 513 entries</span></div>
  </div>
  <div style="padding:0 16px">
    <div class="lab" style="color:var(--soft);margin-top:4px">How much time do you have?</div>
    <div style="display:flex;gap:8px;margin-top:10px">{''.join(f'<span class="tap" style="height:40px;padding:0 16px;border-radius:20px;display:flex;align-items:center;font-weight:600;font-size:14px;{"background:var(--ink);color:var(--bg)" if i == 0 else "background:var(--card);box-shadow:var(--sh)"}">{t}</span>' for i, t in enumerate(['1 minute', '5 minutes', 'Just looking']))}</div>
  </div>
  {nav('Explore')}
</div>
'''
page('RHome.dc.html', 'Row 11 · Explore hero, animated greeting', 390, 844, home)
head_extra('RHome.dc.html')

# ===================== PLACES & ICE =====================
def pcard(name, kind, img, sat=False, w=150, h=196, i=0, lvl=1):
    tag = '<span class="glass" style="position:absolute;left:8px;top:8px;font-size:9px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;padding:4px 8px;border-radius:10px;color:var(--ink)">Satellite</span>' if sat else ''
    return f'''<a href="PPlace.dc.html" class="tap" style="flex-shrink:0;position:relative;width:{w}px;height:{h}px;border-radius:22px;overflow:hidden;text-decoration:none;color:#fff;box-shadow:var(--sh);{up(i, .2)}">
      <img src="{img}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
      <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.72))"></span>{tag}
      <span style="position:absolute;left:12px;right:10px;bottom:10px"><span class="lab" style="font-size:9px;opacity:.85">{kind}</span><span class="d" style="display:block;font-size:19px;line-height:1.05;margin-top:3px">{name}</span></span></a>'''

def row(title, n, cards, i):
    return f'''<section style="margin-top:22px;{up(i)}"><div style="display:flex;justify-content:space-between;align-items:baseline;padding:0 20px"><span class="d" style="font-size:22px">{title}</span><span style="font-size:13px;color:var(--soft)">{n} ›</span></div>
    <div style="display:flex;gap:10px;overflow:hidden;padding:12px 16px 4px">{cards}</div></section>'''

places = f'''<div class="p" style="width:390px;height:1180px">
  <div style="position:relative;height:300px;overflow:hidden">
    <img src="{I['lake']}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:settle 3s {E} both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,0) 40%,var(--bg))"></span><span class="grain"></span>
    <div style="position:absolute;left:16px;top:54px">{back('PHome.dc.html', True)}</div>
    <div style="position:absolute;left:20px;bottom:18px"><div class="lab" style="color:var(--places)">68 entries</div><div class="d" style="font-size:44px;line-height:1">Places &amp; ice</div></div>
  </div>
  <div style="display:flex;gap:8px;overflow:hidden;padding:4px 16px 0">{''.join(f'<span style="flex-shrink:0;height:34px;padding:0 14px;border-radius:17px;display:flex;align-items:center;font-size:13px;font-weight:600;{"background:var(--ink);color:var(--bg)" if i == 0 else "background:var(--card);box-shadow:var(--sh)"}">{t}</span>' for i, t in enumerate(['All', 'Glaciers', 'Peaks', 'Lakes', 'Pastures', 'Passes']))}</div>
  {row('Glaciers', 11, pcard('Khurdopin', 'Glacier', I['a17'], i=0) + pcard('Yazghil', 'Glacier', I['a15'], i=1) + pcard('Virjerab', 'Glacier', I['winter'], i=2), 0)}
  {row('Pastures', 12, pcard('Zardgarben', 'Pasture', CROP['zard'], True, i=0) + pcard('Shuijerab', 'Settlement', CROP['shuij'], True, i=1) + pcard('Shimshal Pamir', 'Summer pasture', I['autumn'], i=2), 1)}
  {row('Lakes &amp; rivers', 9, pcard('Shimshal Pass lakes', 'Lake', CROP['lakes'], True, w=230, i=0) + pcard('Pamir-i-Tang', 'River', CROP['pamirtang'], True, i=1), 2)}
  <p style="font-size:12px;color:var(--soft);margin:18px 20px 0;line-height:1.5">Places without a photo show their satellite view instead (Sentinel-2 cloudless 2016, EOX). Tap a row title to see all of them.</p>
  {nav('Explore', 1180)}
</div>
'''
page('RPlaces.dc.html', 'Row 11 · Places & ice', 390, 1180, places)
head_extra('RPlaces.dc.html')

# ===================== SPECIES: chunked, with art =====================
person = '<svg width="22" height="64" viewBox="0 0 22 64" aria-hidden="true"><circle cx="11" cy="6" r="5" fill="var(--soft)"></circle><path d="M5 14h12l-1 22h-3l-1 26h-2l-1-26H6z" fill="var(--soft)"></path></svg>'
ibex_sil = '<svg width="70" height="40" viewBox="0 0 70 40" aria-hidden="true"><path d="M10 18c4-3 14-4 26-3 8 1 14 0 18-3l2-8c1-3 4-4 5-1 1 4-1 9-4 12l2 3-3 1-2 4v15h-3l-1-12c-6 2-14 2-22 1l-3 11h-3l1-12c-4-2-6-5-6-8z" fill="var(--mammals)"></path><path d="M57 5c-4-6-12-6-14 1" fill="none" stroke="var(--mammals)" stroke-width="2.5" stroke-linecap="round"></path></svg>'

def artcard(lab, big, sub, art, i):
    return f'<div class="card" style="padding:14px;{up(i, .2)}"><div class="lab" style="color:var(--soft);font-size:10px">{lab}</div><div style="height:66px;display:flex;align-items:flex-end;gap:6px;margin-top:8px">{art}</div><div class="d" style="font-size:22px;margin-top:8px;line-height:1">{big}</div><div style="font-size:11.5px;color:var(--soft);margin-top:3px;line-height:1.35">{sub}</div></div>'

size_art = f'<span style="display:flex;align-items:flex-end;gap:4px">{person}<span style="position:relative;display:flex;align-items:flex-end">{ibex_sil}<span style="position:absolute;right:-6px;bottom:0;height:38px;border-right:1.5px solid var(--gold)"></span></span></span>'
weight_art = '<svg width="70" height="62" viewBox="0 0 70 62" aria-hidden="true"><path d="M8 56a27 27 0 0 1 54 0" fill="none" stroke="var(--hair)" stroke-width="8" stroke-linecap="round"></path><path d="M8 56a27 27 0 0 1 46-19" fill="none" stroke="var(--gold)" stroke-width="8" stroke-linecap="round" stroke-dasharray="90" style="animation:ring 1.4s cubic-bezier(.2,.8,.2,1) .4s both;--c:90"></path><g style="transform-origin:35px 56px;animation:tick 1.4s cubic-bezier(.2,.8,.2,1) .4s both;transform:rotate(30deg)"><path d="M35 56L35 30" stroke="var(--ink)" stroke-width="2" stroke-linecap="round"></path></g><circle cx="35" cy="56" r="4" fill="var(--ink)"></circle></svg>'
sex_art = '<span style="display:flex;gap:10px;align-items:flex-end"><span style="text-align:center"><svg width="30" height="52" viewBox="0 0 30 52"><path d="M15 50C4 40 2 20 10 6c2-3 6-3 6 1-4 12-3 28 4 40z" fill="var(--mammals)"></path></svg><div style="font-size:10px;color:var(--soft)">♂</div></span><span style="text-align:center"><svg width="20" height="22" viewBox="0 0 20 22"><path d="M10 21C4 17 3 9 7 3c1-1 3-1 3 1-2 5-1 10 2 15z" fill="var(--mammals)" opacity=".6"></path></svg><div style="font-size:10px;color:var(--soft)">♀</div></span></span>'
height_art = altitude(500, 5000, 'var(--mammals)', 70, 'sp')

def acc(icon, title, preview, i):
    return f'<div style="display:flex;align-items:center;gap:12px;padding:14px 16px;{"border-top:1px solid var(--hair);" if i else ""}"><span style="width:34px;height:34px;border-radius:17px;background:color-mix(in srgb,var(--juniper) 12%,transparent);color:var(--juniper);display:flex;align-items:center;justify-content:center;flex-shrink:0"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{icon}"></path></svg></span><span style="flex:1;min-width:0"><span style="display:block;font-weight:600;font-size:15px">{title}</span><span style="display:block;font-size:12.5px;color:var(--soft);white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{preview}</span></span><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="var(--soft)" stroke-width="2"><path d="M6 9l6 6 6-6"></path></svg></div>'

IC = dict(eat='M5 19c0-8 5-13 14-14-1 9-6 14-14 14zM5 19l7-7', where='M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z', cal='M4 6h16v14H4zM4 10h16M9 3v5M15 3v5', move='M4 12h13M13 7l5 5-5 5', shield='M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z', doc='M4 4h12l4 4v12H4zM8 10h8M8 14h8', heart='M12 21s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 11c0 5.5-7 10-7 10z')
sp = f'''<div class="p" style="width:390px;height:1640px">
  <div style="position:relative;height:430px;overflow:hidden">
    <img src="{I['ibex']}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%;animation:settle 3s {E} both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.3),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 55%,rgba(0,0,0,.7))"></span><span class="grain"></span>
    <div style="position:absolute;left:16px;right:16px;top:54px;display:flex;justify-content:space-between">{back('PBrowse.dc.html', True)}<span class="glass" style="width:44px;height:44px;border-radius:22px;display:flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 3h12v18l-6-4-6 4z"></path></svg></span></div>
    <div style="position:absolute;left:22px;bottom:22px;color:#fff"><div class="lab" style="opacity:.9">Mammal · Ungulate</div><div class="d" style="font-size:50px;line-height:.95;margin-top:6px">Siberian ibex</div><div class="di" style="font-size:18px;margin-top:6px;opacity:.9">Capra sibirica</div></div>
  </div>
  <div style="padding:16px 16px 0">
    <div style="display:flex;justify-content:space-between;align-items:center">{trust(1)}<span style="font-size:12px;color:var(--soft)">Wakhi: not yet recorded</span></div>
    <div class="sheenbtn tap" style="margin-top:14px;height:54px;border-radius:27px;background:var(--ink);color:var(--bg);display:flex;align-items:center;justify-content:center;font-weight:600;font-size:16px;animation:pulse 2.4s ease-out 1.5s 2">I've met one</div>
    <div class="d" style="font-size:24px;margin:26px 4px 0">At a glance</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px">
      {artcard('Size', '88–110 cm', 'males, at the shoulder · females 67–92 cm', size_art, 0)}
      {artcard('Weight', '60–130 kg', 'males · females 34–56 kg', weight_art, 1)}
      {artcard('Horns', 'to 148 cm', 'males, curved back · females to c. 38 cm', sex_art, 2)}
      {artcard('Lives', '500–5,000 m', 'Shimshal village is at 3,078 m', height_art, 3)}
    </div>
    <div class="card" style="margin-top:12px;padding:18px;{up(4, .2)}">
      <div style="display:flex;align-items:center;gap:10px"><span style="width:34px;height:34px;border-radius:17px;background:color-mix(in srgb,var(--juniper) 12%,transparent);color:var(--juniper);display:flex;align-items:center;justify-content:center"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"></path><circle cx="12" cy="12" r="3"></circle></svg></span><span class="d" style="font-size:21px">How to spot one</span></div>
      <div style="display:flex;flex-direction:column;gap:8px;margin-top:12px">{''.join(f'<div style="display:flex;gap:10px;align-items:flex-start"><span style="width:22px;height:22px;border-radius:11px;background:var(--mist);font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;flex-shrink:0">{i + 1}</span><span style="font-size:15px;line-height:1.4">{t}</span></div>' for i, t in enumerate(['Huge horns curving back, ridged on the front', 'Stout body, short neck', 'Coat colour varies a lot']))}</div>
    </div>
    <div class="card" style="margin-top:12px;padding:18px;background:var(--ink);color:var(--bg);{up(5, .2)}">
      <div class="lab" style="color:var(--gold)">In Shimshal</div>
      <div style="display:flex;align-items:baseline;gap:10px;margin-top:8px"><span class="d" style="font-size:52px;line-height:1">254</span><span style="font-size:14px;line-height:1.35;opacity:.85">ibex counted in Shimshal in 2010–11, the most of seven study areas</span></div>
      <div style="height:6px;border-radius:3px;background:rgba(255,255,255,.12);margin-top:12px;overflow:hidden"><span style="display:block;height:100%;width:28%;background:var(--gold);animation:grow 1.4s {E} .6s both"></span></div>
      <div style="font-size:10.5px;opacity:.55;margin-top:8px">28% of all ibex counted in the study</div>
    </div>
    <div class="d" style="font-size:22px;margin:24px 4px 10px">More</div>
    <div class="card" style="overflow:hidden">
      {acc(IC['eat'], 'What it eats', 'Alpine grasses, sedges and herbs; more browse in winter', 0)}
      {acc(IC['cal'], 'Breeding', 'Rut late October to early January · one kid', 1)}
      {acc(IC['move'], 'On the move', 'Moves down as snow builds up', 2)}
      {acc(IC['where'], 'Where it lives', 'Steep rocky slopes and cliffs', 3)}
      {acc(IC['shield'], 'Conservation', 'Near Threatened worldwide', 4)}
      {acc(IC['doc'], 'How we know', '3 records · 5 sources', 5)}
    </div>
  </div>
  {nav('Explore', 1640)}
</div>
'''
page('RSpecies.dc.html', 'Row 11 · Species, chunked with art', 390, 1640, sp)
head_extra('RSpecies.dc.html')

# ===================== STORY =====================
collide = f'''<svg viewBox="0 0 358 210" width="358" height="210" aria-label="India drifts north and pushes into Asia, folding up mountains">
  <defs><linearGradient id="sea" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2D5F73"></stop><stop offset="1" stop-color="#173845"></stop></linearGradient></defs>
  <rect width="358" height="210" fill="#0F1A1D"></rect>
  <rect y="120" width="358" height="90" fill="url(#sea)" opacity=".55"></rect>
  <g style="animation:plate 6s {E} .3s infinite alternate"><path d="M-20 128 L150 128 L170 150 L-20 150Z" fill="#C9A46A"></path><text x="34" y="144" font-size="11" fill="#2A1F10" font-family="Figtree" font-weight="700" letter-spacing="2">INDIA</text></g>
  <path d="M172 128 L380 128 L380 156 L190 156Z" fill="#8FA39A"></path><text x="258" y="146" font-size="11" fill="#13201C" font-family="Figtree" font-weight="700" letter-spacing="2">ASIA</text>
  <g style="transform-origin:200px 128px;animation:crumple 6s {E} .3s infinite alternate"><path d="M168 128 L182 92 L194 112 L206 70 L220 104 L232 84 L248 128Z" fill="#E9ECEA"></path><path d="M206 70 L214 86 L201 84Z" fill="#fff"></path></g>
  <text x="206" y="58" text-anchor="middle" font-size="10" fill="#F2D9B5" font-family="Figtree" letter-spacing="1.5">KARAKORAM</text>
  <path d="M110 186 h40" stroke="#F2D9B5" stroke-width="1.5" marker-end="url(#a)"></path><text x="96" y="190" text-anchor="end" font-size="10" fill="#F2D9B5" font-family="Figtree">still pushing north</text>
  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#F2D9B5"></path></marker></defs>
</svg>'''
facts = [('≈50 million years', 'ago, India crashed into Asia.', 'Searle & Hacker 2018'), ('2,000 km', 'India has pushed into Asia since then, and it is still moving.', 'Searle & Hacker 2018'), ('700 km', 'long: the Karakoram granite belt.', 'Searle & Hacker 2018'), ('Not a volcano', 'The granite cooled deep underground and was lifted up later.', 'Searle & Hacker 2018')]
story = f'''<div class="p" style="width:390px;height:1240px">
  <header style="padding:54px 16px 0;display:flex;align-items:center;gap:12px">{back('PLearn.dc.html')}<span class="lab" style="color:var(--soft)">Stories of the valley · Rocks</span></header>
  <div class="d" style="font-size:36px;line-height:1.02;margin:14px 20px 0">How the Karakoram was made</div>
  <div style="margin:16px 16px 0;border-radius:26px;overflow:hidden;box-shadow:var(--sh)">{collide}</div>
  <p style="font-size:17px;line-height:1.6;margin:18px 20px 0">Long ago, a giant piece of land carrying India drifted north and crashed into Asia. The crash squeezed the rocks and pushed them up, like a rug wrinkling when you push it.</p>
  <p style="font-size:17px;line-height:1.6;margin:10px 20px 0">The mountains around Shimshal are one of those wrinkles, and they are <b>still being squeezed today</b>.</p>
  <div class="d" style="font-size:24px;margin:26px 20px 0">Fun facts</div>
  <div style="display:flex;gap:10px;overflow:hidden;padding:12px 16px 6px">{''.join(f'<div class="card tap" style="flex-shrink:0;width:200px;padding:18px;{up(i, .3)}"><div class="d" style="font-size:30px;line-height:1;color:var(--goldText)">{a}</div><div style="font-size:15px;line-height:1.4;margin-top:8px">{b}</div><div style="font-size:10.5px;color:var(--soft);opacity:.75;margin-top:10px">{c}</div></div>' for i, (a, b, c) in enumerate(facts))}</div>
  <div class="card" style="margin:16px 16px 0;padding:18px;display:flex;gap:14px;align-items:center"><span style="font-size:26px">🏔</span><span><span class="lab" style="color:var(--juniper)">In Shimshal</span><span style="display:block;font-size:15px;line-height:1.45;margin-top:4px">The rocks of the Shimshal valley are an old seabed that broke away from a southern supercontinent.</span></span></div>
  {nav('Learn', 1240)}
</div>
'''
page('RStory.dc.html', 'Row 11 · Story, illustrated, one level', 390, 1240, story)
head_extra('RStory.dc.html')

# ===================== MICRO-ANIMATIONS =====================
def demo(title, desc, el):
    return f'<div class="card" style="padding:18px;display:flex;flex-direction:column;gap:12px"><div style="height:96px;display:flex;align-items:center;justify-content:center;border-radius:16px;background:var(--mist)">{el}</div><div><div style="font-weight:600;font-size:15px">{title}</div><div style="font-size:12.5px;color:var(--soft);line-height:1.4;margin-top:3px">{desc}</div></div></div>'
motion = f'''<div class="p" style="width:1280px;height:820px;padding:48px 56px;box-sizing:border-box">
  <div class="lab" style="color:var(--goldText)">Micro-animations · used across the app</div>
  <div class="d" style="font-size:46px;margin-top:10px">Small things that move</div>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:28px">
    {demo('“I’ve met one”', 'A light sweeps across every few seconds; a gold ring pulses twice on arrival.', '<div class="sheenbtn" style="width:200px;height:50px;border-radius:25px;background:var(--ink);color:var(--bg);display:flex;align-items:center;justify-content:center;font-weight:600;animation:pulse 2.4s ease-out infinite">I’ve met one</div>')}
    {demo('Met stamp', 'Stamps down with a slight overshoot and gold confetti.', '<div style="width:74px;height:74px;border-radius:37px;border:2px solid var(--goldText);color:var(--goldText);display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 10px Figtree;letter-spacing:.1em;animation:stamp 1.2s cubic-bezier(.2,.8,.2,1) infinite alternate">MET<span class="d" style="font-size:20px;letter-spacing:0">No. 7</span></div>')}
    {demo('Save', 'The bookmark fills and pops.', '<svg width="34" height="34" viewBox="0 0 24 24" style="animation:pop 1.2s cubic-bezier(.2,.8,.2,1) infinite alternate"><path d="M6 3h12v18l-6-4-6 4z" fill="var(--goldText)"></path></svg>')}
    {demo('Trust dots', 'Dots fill one by one when a page opens.', '<span style="display:flex;gap:6px">' + ''.join(f'<span style="width:10px;height:10px;border-radius:5px;background:var(--juniper);animation:pop .5s cubic-bezier(.2,.8,.2,1) {i*0.15:.2f}s infinite alternate"></span>' for i in range(5)) + '</span>')}
    {demo('Map pins', 'Pins drop in one after another; the chosen one gets a soft ping.', '<span style="position:relative;width:16px;height:16px"><span style="position:absolute;inset:0;border-radius:8px;background:#A8D672;animation:ping 1.6s ease-out infinite"></span><span style="position:absolute;inset:0;border-radius:8px;background:#A8D672;box-shadow:0 0 0 2px #fff;animation:drop .6s cubic-bezier(.2,.8,.2,1) infinite alternate"></span></span>')}
    {demo('Cards', 'Press shrinks slightly; lists rise in, a beat apart.', '<span style="display:flex;gap:8px">' + ''.join(f'<span style="width:44px;height:56px;border-radius:12px;background:var(--card);box-shadow:var(--sh);animation:up .9s cubic-bezier(.2,.8,.2,1) {i*0.12:.2f}s infinite alternate"></span>' for i in range(3)) + '</span>')}
    {demo('Tab bar', 'The chosen tab’s icon bobs once and its label brightens.', '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="var(--ink)" stroke-width="1.8" style="animation:bob 1.2s ease-in-out infinite"><path d="M9 4l6 2 6-2v16l-6 2-6-2-6 2V6z M9 4v16 M15 6v16"></path></svg>')}
    {demo('Numbers', 'Counts and gauges fill from zero when they come into view.', '<div style="width:160px;height:8px;border-radius:4px;background:var(--hair);overflow:hidden"><span style="display:block;height:100%;width:70%;background:var(--gold);animation:grow 1.6s cubic-bezier(.2,.8,.2,1) infinite alternate"></span></div>')}
  </div>
  <p style="font-size:13px;color:var(--soft);margin-top:20px">All motion stops for people who turn on “Reduce motion” on their phone.</p>
</div>
'''
page('RMotion.dc.html', 'Row 11 · Micro-animations', 1280, 820, motion)
head_extra('RMotion.dc.html')

# ===================== canvas =====================
cv = json.load(open(P.OUT + 'canvas.json'))
y = 19900
boards = [('RHome.dc.html', 844, 'Row 11 · Explore hero, animated greeting', 390), ('RMap.dc.html', 844, 'Row 11 · Map in a card · satellite (interactive)', 390),
          ('RMapLayers.dc.html', 844, 'Row 11 · Map · altitude rings + layers drawer', 390), ('RMapRelief.dc.html', 844, 'Row 11 · Map · relief', 390),
          ('RPlaces.dc.html', 1180, 'Row 11 · Places & ice', 390), ('RSpecies.dc.html', 1640, 'Row 11 · Species, chunked with art', 390),
          ('RStory.dc.html', 1240, 'Row 11 · Story, illustrated, one level', 390)]
x = 0
for fn, h, t, w in boards:
    cv['boards'][fn] = dict(x=x, y=y, w=w, h=h, title=t, is_interactive=True)
    if fn not in cv['order']: cv['order'].append(fn)
    x += w + 60
cv['boards']['RMotion.dc.html'] = dict(x=0, y=y + 1760, w=1280, h=820, title='Row 11 · Micro-animations', is_interactive=True)
if 'RMotion.dc.html' not in cv['order']: cv['order'].append('RMotion.dc.html')
json.dump(cv, open(P.OUT + 'canvas.json', 'w'), indent=1)
print('row 11 written')
