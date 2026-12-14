OUT='/private/tmp/claude-501/s/292579117059/scratchpad/design/canvas/project/'
B='/_blob/'
IMG=dict(leopard='48ee53484157f5a41a2296f35952b1ea',ibex='b66a5a3478f85fd1e929e95347e1a6ab',bluesheep='1763d9602026dbe685d2e821fb502616',marmot='a736856cfafaaf914bebc8466debe409',snowcock='338c21babbab306b19a46f9896d967f3',eagle='0608d3889a533082a41805567ecf553b',wallcreeper='6323fff835463bdc70b71913ecdfb31e',finch='1f33d1a97593631948a1823d22396fdc',edelweiss='a6b157bfdb00288261907acd4df6ecf1',pyrite='3ec4917c8e82a28ff8ca94ca6523eb98',lake='bdf8727c23cef8948037a5fd49217ee1',village='c129a22cfa754b720880054f44260b9e',autumn='5a6fb00532784caff9b7906657894418',winter='afeeac272838cf345ba5b232c1323eae')
I={k:B+v for k,v in IMG.items()}

HEAD='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>TITLE</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,500..700,100&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
body{margin:0}
a{color:inherit}
.app{--paper:#F7F4EE;--card:#FFFFFF;--ink:#1E2427;--soft:#5A605F;--line:#E4DED3;--juniper:#2E5E4E;--apricot:#E8833A;--apricotText:#A4500E;--tint:#EEF3F1;
 --birds:#2F6F96;--mammals:#9A5F1C;--plants:#3B7446;--rocks:#933A50;--places:#23707F;--reptiles:#6C6A1E;
 background:var(--paper);color:var(--ink);font-family:Figtree,system-ui,sans-serif;position:relative;overflow:hidden}
.app.dark{--paper:#111517;--card:#1B2124;--ink:#EEF1EF;--soft:#A9B2AF;--line:#2B3336;--juniper:#7CC2A6;--apricot:#F2A262;--apricotText:#F2A262;--tint:#1F2A27;
 --birds:#86BCE0;--mammals:#E0A867;--plants:#8CCB92;--rocks:#E591A6;--places:#79C6D3;--reptiles:#C9C772}
.h1{font-family:Fraunces,Georgia,serif;font-variation-settings:'SOFT' 100;font-weight:650;letter-spacing:-0.01em}
.cap{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.card{background:var(--card);border-radius:22px;box-shadow:0 1px 0 var(--line),0 8px 24px rgba(30,36,39,.08)}
.chip{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 12px;border-radius:15px;font-size:13px;font-weight:600}
.contour{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='160'%3E%3Cg fill='none' stroke='%232E5E4E' stroke-opacity='.13'%3E%3Cpath d='M-10 120 C40 90 80 130 130 100 S210 60 260 90'/%3E%3Cpath d='M-10 100 C40 70 80 110 130 80 S210 40 260 70'/%3E%3Cpath d='M-10 80 C40 50 80 90 130 60 S210 20 260 50'/%3E%3Cpath d='M-10 140 C40 110 80 150 130 120 S210 80 260 110'/%3E%3Cpath d='M-10 60 C40 30 80 70 130 40 S210 0 260 30'/%3E%3C/g%3E%3C/svg%3E")}
.tap{transition:transform .15s ease}.tap:active{transform:scale(.97)}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes zoom{from{transform:scale(1.08)}to{transform:scale(1)}}
@keyframes pop{0%{transform:scale(.6);opacity:0}70%{transform:scale(1.08)}100%{transform:scale(1);opacity:1}}
@keyframes burst{0%{transform:translate(0,0) scale(1);opacity:1}100%{transform:translate(var(--dx),var(--dy)) scale(.4);opacity:0}}
@keyframes fill{from{width:0}}
@media (prefers-reduced-motion: reduce){*{animation:none !important;transition:none !important}}
</style>
</helmet>
'''
TAIL='''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":W,"height":H}}'>
SCRIPT
</script>
</body>
</html>
'''
def page(fn,title,w,h,body,script='class Component extends DCLogic {\n  renderVals() { return {}; }\n}'):
    open(OUT+fn,'w').write(HEAD.replace('TITLE',title)+body+TAIL.replace('W',str(w)).replace('H',str(h)).replace('SCRIPT',script))

# ---------- shared bits ----------
def trust(level, dark=False):
    lab={1:'Confirmed',2:'Confirmed',3:'Local knowledge',4:'Likely nearby',5:'Unconfirmed'}[level]
    col={1:'var(--juniper)',2:'var(--juniper)',3:'var(--apricotText)',4:'var(--soft)',5:'var(--soft)'}[level]
    dots=''.join(f'<span style="width:7px;height:7px;border-radius:4px;background:{col if i<=6-level else "var(--line)"}"></span>' for i in range(1,6))
    return f'<span style="display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;color:{col}"><span style="display:inline-flex;gap:2px" aria-hidden="true">{dots}</span>{lab}</span>'

def altitude(lo,hi,col='var(--juniper)',w=300):
    # 0..6000 m mountain profile with shaded band
    x0=w*lo/6000; x1=w*hi/6000
    return f'''<svg width="{w}" height="46" viewBox="0 0 {w} 46" role="img" aria-label="Lives from {lo:,} to {hi:,} metres">
      <defs><clipPath id="mt{lo}{hi}"><path d="M0 42 L{w*.18:.0f} 36 L{w*.35:.0f} 28 L{w*.5:.0f} 22 L{w*.62:.0f} 14 L{w*.72:.0f} 18 L{w*.84:.0f} 6 L{w*.92:.0f} 12 L{w} 4 L{w} 42 Z"></path></clipPath></defs>
      <path d="M0 42 L{w*.18:.0f} 36 L{w*.35:.0f} 28 L{w*.5:.0f} 22 L{w*.62:.0f} 14 L{w*.72:.0f} 18 L{w*.84:.0f} 6 L{w*.92:.0f} 12 L{w} 4 L{w} 42 Z" fill="var(--line)"></path>
      <rect x="{x0:.0f}" y="0" width="{x1-x0:.0f}" height="46" fill="{col}" clip-path="url(#mt{lo}{hi})" style="animation: fill 1s ease-out both"></rect>
      <line x1="{w*3078/6000:.0f}" y1="0" x2="{w*3078/6000:.0f}" y2="42" stroke="var(--ink)" stroke-dasharray="2 3"></line>
    </svg>'''

# ---------- category set (real counts from the catalogue, 14 Dec 2026) ----------
CATS=[('Birds','birds',84,52,I['snowcock'],'TBrowse.dc.html'),('Mammals','mammals',20,13,I['ibex'],'TBrowse.dc.html'),('Plants','plants',292,241,I['edelweiss'],'TBrowse.dc.html'),
      ('Rocks & minerals','rocks',24,24,I['pyrite'],'TBrowse.dc.html'),('Places & ice','places',68,62,I['lake'],'TBrowse.dc.html'),('Reptiles & frogs','reptiles',6,4,None,'TBrowse.dc.html')]

def cat_tile(name,key,n,conf,img,href,i):
    pic=f'<img src="{img}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">' if img else '<span class="contour" style="position:absolute;inset:0;background-color:var(--tint)"></span>'
    shade='linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(10,14,16,.78))' if img else 'none'
    txt='#FFFFFF' if img else 'var(--ink)'
    return f'''<a href="{href}" class="tap" style="position:relative;display:block;height:132px;border-radius:20px;overflow:hidden;text-decoration:none;animation:up .5s ease-out {0.08*i:.2f}s both">
        {pic}<span style="position:absolute;inset:0;background:{shade}"></span>
        <span style="position:absolute;left:12px;top:12px;width:10px;height:10px;border-radius:5px;background:var(--{key});box-shadow:0 0 0 3px rgba(255,255,255,.85)"></span>
        <span style="position:absolute;left:12px;right:12px;bottom:10px;color:{txt}"><span class="h1" style="display:block;font-size:19px;line-height:1.05">{name}</span><span style="font-size:13px;font-weight:600;opacity:.92">{n}</span></span>
      </a>'''

# ================= THEME SHEET =================
sw=lambda c,n,h: f'<div style="display:flex;flex-direction:column;gap:6px"><span style="height:64px;border-radius:16px;background:{h};box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)"></span><b style="font-size:14px">{n}</b><span style="font-size:12px;color:var(--soft)">{c}</span></div>'
sheet=f'''<div class="app" style="width:1180px;height:800px;padding:44px 48px;box-sizing:border-box">
  <div class="cap" style="color:var(--juniper)">Shimshal Atlas · design DNA</div>
  <div class="h1" style="font-size:46px;line-height:1.05;margin-top:6px">Photo first. Calm paper. One clear mark of trust.</div>
  <p style="margin:10px 0 0;font-size:17px;color:var(--soft);max-width:760px">Every screen is built from the same five parts: a real photo, a paper background, a colour for each kind of thing, the trust mark, and the altitude strip. Nothing else is needed.</p>
  <div style="display:grid;grid-template-columns:1.15fr 1fr;gap:36px;margin-top:30px">
    <div>
      <div class="cap" style="color:var(--soft)">1 · Colour</div>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:10px">
        {sw('Background','Paper','#F7F4EE')}{sw('Text','Ink','#1E2427')}{sw('Main actions','Juniper','#2E5E4E')}{sw('Rewards, streaks','Apricot','#E8833A')}{sw('Quiet panels','Mist','#EEF3F1')}
      </div>
      <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-top:16px">
        {''.join(f'<div style="display:flex;flex-direction:column;gap:6px"><span style="height:34px;border-radius:17px;background:var(--{k})"></span><span style="font-size:12px;font-weight:600">{n}</span></div>' for n,k,*_ in CATS)}
      </div>
      <p style="margin:8px 0 0;font-size:13px;color:var(--soft)">Each kind of thing keeps its colour everywhere: tiles, dots, chips, the altitude band.</p>

      <div class="cap" style="color:var(--soft);margin-top:28px">2 · Type</div>
      <div style="display:flex;gap:28px;align-items:flex-end;margin-top:8px">
        <div><div class="h1" style="font-size:44px;line-height:1">Snow leopard</div><div style="font-size:13px;color:var(--soft);margin-top:4px">Fraunces (soft) · names and headings</div></div>
        <div><div style="font-size:18px;font-weight:600">Pale grey coat with dark rosettes</div><div style="font-size:13px;color:var(--soft);margin-top:4px">Figtree · everything else</div></div>
      </div>

      <div class="cap" style="color:var(--soft);margin-top:28px">3 · Shape &amp; motion</div>
      <div style="display:flex;gap:14px;align-items:center;margin-top:10px">
        <span style="width:84px;height:84px;border-radius:22px;background:var(--card);box-shadow:0 1px 0 var(--line),0 8px 24px rgba(30,36,39,.1)"></span>
        <span style="height:48px;padding:0 22px;border-radius:24px;background:var(--juniper);color:#fff;display:inline-flex;align-items:center;font-weight:700">Main button</span>
        <span class="chip" style="background:var(--tint);color:var(--juniper)">Chip</span>
        <span style="font-size:13px;color:var(--soft);max-width:210px">Rounded 22 px cards. Things rise gently into place; photos settle with a slow zoom; correct answers burst in apricot.</span>
      </div>
    </div>
    <div>
      <div class="cap" style="color:var(--soft)">4 · The trust mark</div>
      <div class="card" style="padding:16px 18px;margin-top:10px;display:flex;flex-direction:column;gap:10px">
        <div style="display:flex;justify-content:space-between">{trust(1)}<span style="font-size:13px;color:var(--soft)">Published survey or verified record</span></div>
        <div style="display:flex;justify-content:space-between">{trust(3)}<span style="font-size:13px;color:var(--soft)">Told by the community</span></div>
        <div style="display:flex;justify-content:space-between">{trust(4)}<span style="font-size:13px;color:var(--soft)">Found near, not yet here</span></div>
        <div style="display:flex;justify-content:space-between">{trust(5)}<span style="font-size:13px;color:var(--soft)">Needs checking</span></div>
      </div>
      <div class="cap" style="color:var(--soft);margin-top:24px">5 · The altitude strip</div>
      <div class="card" style="padding:16px 18px;margin-top:10px">
        <div style="font-size:14px;font-weight:600">Snow leopard · 900–5,500 m</div>
        <div style="margin-top:8px">{altitude(900,5500,'var(--mammals)',420)}</div>
        <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--soft)"><span>0 m</span><span>dashed line: Shimshal village</span><span>6,000 m</span></div>
      </div>
      <div class="cap" style="color:var(--soft);margin-top:24px">The photo rule</div>
      <p style="margin:8px 0 0;font-size:15px;line-height:1.45">A real photo leads every entry, with its credit underneath. If it was not taken in Shimshal, the caption says so. No photo yet? A calm contour panel asks the community for one. No drawings stand in for photos.</p>
    </div>
  </div>
</div>
'''
page('TTheme.dc.html','Theme · design DNA',1180,800,sheet)

# ================= HOME =================
tiles='\n      '.join(cat_tile(*c,i) for i,c in enumerate(CATS))
home=f'''<div class="app" style="width:390px;height:844px">
  <div style="position:relative;height:300px;overflow:hidden">
    <img src="{I['autumn']}" alt="Shimshal village in autumn" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:zoom 6s ease-out both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,16,.35),rgba(10,14,16,0) 40%,rgba(247,244,238,0) 70%,var(--paper))"></span>
    <div style="position:absolute;left:20px;right:20px;top:58px;color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.45)">
      <div class="cap">Shimshal Atlas</div>
      <div class="h1" style="font-size:34px;line-height:1.05;margin-top:4px">What lives in<br>the valley?</div>
    </div>
    <span style="position:absolute;right:14px;top:226px;font-size:10px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.6)">Shimshal in autumn · Goharanwar14, CC BY-SA 4.0</span>
  </div>
  <a href="Search.dc.html" class="card tap" style="position:relative;margin:-38px 18px 0;height:52px;display:flex;align-items:center;gap:10px;padding:0 16px;text-decoration:none;color:var(--soft);font-size:16px">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>Search all 496 entries
  </a>
  <div style="padding:20px 18px 0">
    <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="h1" style="font-size:22px">Explore</span><span style="font-size:13px;color:var(--soft)">Tap a group</span></div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:10px">
      {tiles}
    </div>
    <a href="TQuiz.dc.html" class="card tap" style="margin-top:14px;display:flex;align-items:center;gap:12px;padding:12px;text-decoration:none;animation:up .5s ease-out .5s both">
      <img src="{I['marmot']}" alt="" style="width:62px;height:62px;border-radius:16px;object-fit:cover">
      <span style="flex:1"><span class="cap" style="color:var(--apricotText);display:block">Daily guess · day 3</span><span class="h1" style="font-size:18px;display:block">Who lives in burrows and comes out by day?</span></span>
      <span style="width:40px;height:40px;border-radius:20px;background:var(--apricot);color:#1E2427;display:flex;align-items:center;justify-content:center;font-weight:800" aria-hidden="true">›</span>
    </a>
  </div>
  <nav aria-label="Main" style="position:absolute;left:0;right:0;bottom:0;height:78px;background:var(--card);border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(4,1fr);padding-bottom:14px;box-sizing:border-box">
    {''.join(f'<a href="{h}" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;text-decoration:none;font-size:12px;font-weight:600;color:{"var(--juniper)" if i==0 else "var(--soft)"}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="{p}"></path></svg>{n}</a>' for i,(n,h,p) in enumerate([('Explore','THome.dc.html','M3 11l9-7 9 7v9h-6v-6H9v6H3z'),('Map','Atlas.dc.html','M9 4l6 2 6-2v16l-6 2-6-2-6 2V6z M9 4v16 M15 6v16'),('Learn','TQuiz.dc.html','M12 3l10 5-10 5L2 8z M6 10v6c3 3 9 3 12 0v-6'),('My finds','FieldJournal.dc.html','M5 4h11l3 3v13H5z M9 9h6 M9 13h6')]))}
  </nav>
</div>
'''
page('THome.dc.html','Theme · Home',390,844,home)

# ================= BROWSE (Birds) =================
BIRDS=[('Himalayan Snowcock','Tetraogallus himalayensis','khirz',1,I['snowcock']),('Golden Eagle','Aquila chrysaetos','bospur',1,I['eagle']),
       ('Wallcreeper','Tichodroma muraria',None,1,I['wallcreeper']),("Brandt's Mountain Finch",'Leucosticte brandti',None,1,I['finch']),
       ('Bearded Vulture','Gypaetus barbatus','yirgot',1,None),('Alpine Chough','Pyrrhocorax graculus','qarga',1,None)]
def bird_card(n,sci,wak,lvl,img,i):
    pic=f'<img src="{img}" alt="" style="display:block;width:100%;height:128px;object-fit:cover">' if img else '<span class="contour" style="display:flex;height:128px;align-items:center;justify-content:center;background-color:var(--tint);color:var(--juniper);font-size:13px;font-weight:700;text-align:center;padding:0 10px">No photo yet<br>Have one? Share it</span>'
    w=f'<span style="font-size:13px;color:var(--birds);font-weight:600">Wakhi: {wak}</span>' if wak else '<span style="font-size:13px;color:var(--soft)">Wakhi name not recorded</span>'
    href='TSpecies.dc.html' if i==0 else 'TSpecies.dc.html'
    return f'''<a href="{href}" class="card tap" style="display:block;overflow:hidden;text-decoration:none;animation:up .45s ease-out {0.06*i:.2f}s both">{pic}
        <span style="display:flex;flex-direction:column;gap:3px;padding:10px 12px 12px"><span class="h1" style="font-size:17px;line-height:1.1">{n}</span><i style="font-size:12px;color:var(--soft)">{sci}</i>{w}{trust(lvl)}</span></a>'''
browse=f'''<div class="app" style="width:390px;height:940px">
  <header class="contour" style="padding:56px 18px 16px;background-color:var(--tint)">
    <div style="display:flex;align-items:center;gap:10px">
      <a href="THome.dc.html" aria-label="Back to Explore" style="width:44px;height:44px;border-radius:22px;background:var(--card);display:flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg></a>
      <span style="width:12px;height:12px;border-radius:6px;background:var(--birds)"></span><span class="cap" style="color:var(--birds)">Birds</span>
    </div>
    <div class="h1" style="font-size:30px;line-height:1.05;margin-top:10px">84 birds, 52 confirmed in Shimshal</div>
    <div role="radiogroup" aria-label="Show" style="display:flex;gap:8px;margin-top:14px;flex-wrap:wrap">
      <sc-for list="{{{{filters}}}}" as="f" hint-placeholder-count="3"><button role="radio" aria-checked="{{{{f.on}}}}" onClick="{{{{f.pick}}}}" style="{{{{f.style}}}}">{{{{f.label}}}}</button></sc-for>
    </div>
  </header>
  <div style="padding:14px 18px 0">
    <div class="card" style="padding:12px 14px">
      <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:600"><span>Where they live</span><span style="color:var(--soft)">drag to filter by height</span></div>
      <div style="margin-top:6px">{altitude(3000,5100,'var(--birds)',326)}</div>
      <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--soft)"><span>0 m</span><span>3,000–5,100 m selected</span><span>6,000 m</span></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px">
      {''.join(bird_card(*b,i) for i,b in enumerate(BIRDS))}
    </div>
  </div>
</div>
'''
bscript='''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { f: 'conf' }; }
  renderVals() {
    const F = [['all', 'All 84'], ['conf', 'Confirmed 52'], ['wakhi', 'Has a Wakhi name']];
    return { filters: F.map(([k, label]) => ({ label, on: this.state.f === k ? 'true' : 'false', pick: () => this.setState({ f: k }),
      style: 'height: 36px; padding: 0 14px; border-radius: 18px; border: 0; cursor: pointer; font: 600 14px Figtree, sans-serif; ' + (this.state.f === k ? 'background: var(--birds); color: #FFFFFF' : 'background: var(--card); color: var(--ink)') })) };
  }
}'''
page('TBrowse.dc.html','Theme · Browse a group',390,940,browse,bscript)

# ================= SPECIES =================
fact=lambda k,v: f'<div style="display:flex;flex-direction:column;gap:2px"><span style="font-size:12px;color:var(--soft);font-weight:600">{k}</span><span style="font-size:15px;font-weight:700">{v}</span></div>'
species=f'''<div class="{{{{cls}}}}" style="width:390px;height:1440px">
  <div style="position:relative;height:420px;overflow:hidden">
    <img src="{I['leopard']}" alt="Snow leopard resting on rocks" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:zoom 5s ease-out both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,16,.4),rgba(10,14,16,0) 30%,rgba(10,14,16,0) 75%,rgba(10,14,16,.55))"></span>
    <div style="position:absolute;left:16px;right:16px;top:54px;display:flex;justify-content:space-between">
      <a href="TBrowse.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:22px;background:rgba(255,255,255,.9);color:#1E2427;display:flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg></a>
      <button onClick="{{{{toggleDark}}}}" aria-label="{{{{darkLabel}}}}" style="height:44px;padding:0 14px;border-radius:22px;border:0;background:rgba(255,255,255,.9);color:#1E2427;font:600 13px Figtree,sans-serif;cursor:pointer">{{{{darkLabel}}}}</button>
    </div>
    <span style="position:absolute;left:16px;bottom:36px;font-size:11px;color:#fff">Bernard Landgraf, CC BY-SA 3.0 · reference photo, not taken in Shimshal</span>
  </div>
  <div class="card" style="position:relative;margin:-26px 14px 0;padding:18px 18px 16px;animation:up .5s ease-out .2s both">
    <div style="display:flex;justify-content:space-between;align-items:center"><span class="chip" style="background:var(--tint);color:var(--mammals)"><span style="width:8px;height:8px;border-radius:4px;background:var(--mammals)"></span>Mammal</span>{trust(1)}</div>
    <div class="h1" style="font-size:36px;line-height:1;margin-top:10px">Snow leopard</div>
    <div style="font-size:15px;color:var(--soft);margin-top:4px"><i>Panthera uncia</i> · Wakhi name not yet recorded</div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:16px;padding-top:14px;border-top:1px solid var(--line)">
      {fact('Body','75–150 cm')}{fact('Tail','80–105 cm')}{fact('Weight','25–75 kg')}
    </div>
  </div>

  <section style="padding:22px 18px 0">
    <div class="h1" style="font-size:22px">How to recognise it</div>
    <ul style="margin:10px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px;font-size:16px;line-height:1.4">
      <li style="display:flex;gap:10px"><span style="flex-shrink:0;width:26px;height:26px;border-radius:13px;background:var(--tint);color:var(--mammals);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px">1</span>Pale grey to cream coat with dark rosettes and spots.</li>
      <li style="display:flex;gap:10px"><span style="flex-shrink:0;width:26px;height:26px;border-radius:13px;background:var(--tint);color:var(--mammals);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px">2</span>Very large, furry paws.</li>
      <li style="display:flex;gap:10px"><span style="flex-shrink:0;width:26px;height:26px;border-radius:13px;background:var(--tint);color:var(--mammals);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px">3</span>A very long, thick tail it uses for balance.</li>
    </ul>
  </section>

  <section style="padding:22px 18px 0">
    <div class="card" style="padding:14px 16px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="h1" style="font-size:19px">How high it lives</span><span style="font-size:13px;color:var(--soft)">900–5,500 m</span></div>
      <div style="margin-top:8px">{altitude(900,5500,'var(--mammals)',322)}</div>
      <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--soft)"><span>0 m</span><span>- - Shimshal village</span><span>6,000 m</span></div>
      <p style="margin:8px 0 0;font-size:13px;color:var(--soft)">Range across all its countries, not a Shimshal measurement.</p>
    </div>
  </section>

  <section style="padding:14px 18px 0;display:grid;grid-template-columns:1fr 1fr;gap:12px">
    <div class="card" style="padding:14px"><div style="font-size:12px;font-weight:700;color:var(--soft)">When to look</div><div style="font-size:16px;font-weight:700;margin-top:4px">Dawn, dusk and early evening</div></div>
    <div class="card" style="padding:14px"><div style="font-size:12px;font-weight:700;color:var(--soft)">What it eats</div><div style="font-size:16px;font-weight:700;margin-top:4px">Blue sheep, ibex, marmots</div></div>
  </section>

  <section style="padding:14px 18px 0">
    <div class="card" style="padding:14px 16px">
      <div class="h1" style="font-size:19px">How safe is it?</div>
      <div style="display:flex;gap:4px;margin-top:10px" aria-label="IUCN Red List: Vulnerable">
        {''.join(f'<span style="flex:1;height:30px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;{"background:#9A4F14;color:#fff" if c=="VU" else "background:var(--tint);color:var(--soft)"}">{c}</span>' for c in ['LC','NT','VU','EN','CR','EW','EX'])}
      </div>
      <p style="margin:10px 0 0;font-size:14px;line-height:1.45"><b>Vulnerable</b> worldwide (IUCN). <b>Critically Endangered</b> in Pakistan (Sheikh &amp; Molur 2005). Trade banned under CITES Appendix I.</p>
    </div>
  </section>

  <section style="padding:14px 18px 0">
    <div class="card" style="padding:14px 16px">
      <div style="display:flex;justify-content:space-between;align-items:center"><span class="h1" style="font-size:19px">How we know</span>{trust(1)}</div>
      <p style="margin:8px 0 0;font-size:15px;line-height:1.45">Pug marks, scent marks and droppings were found between the village and the Pamir lake, and local people confirmed it. Nobody saw the cat itself.</p>
      <p style="margin:6px 0 0;font-size:13px;color:var(--soft)">WWF-Pakistan survey, July 2010 · exact places are kept private to protect the cats.</p>
    </div>
  </section>

  <section style="padding:22px 0 0 18px">
    <div class="h1" style="font-size:22px">It hunts</div>
    <div style="display:flex;gap:12px;margin-top:10px;overflow:hidden">
      {''.join(f'<a href="TSpecies.dc.html" class="card tap" style="flex-shrink:0;width:150px;overflow:hidden;text-decoration:none"><img src="{im}" alt="" style="display:block;width:100%;height:100px;object-fit:cover"><span style="display:block;padding:8px 10px 10px"><span class="h1" style="display:block;font-size:16px">{n}</span>{trust(1)}</span></a>' for n,im in [('Blue sheep',I['bluesheep']),('Siberian ibex',I['ibex']),('Long-tailed marmot',I['marmot'])])}
    </div>
  </section>
</div>
'''
sscript='''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { dark: false }; }
  renderVals() {
    const d = this.state.dark;
    return { cls: d ? 'app dark' : 'app', darkLabel: d ? 'Light mode' : 'Dark mode', toggleDark: () => this.setState({ dark: !d }) };
  }
}'''
page('TSpecies.dc.html','Theme · Species page (light and dark)',390,1440,species,sscript)

# ================= QUIZ =================
quiz=f'''<div class="app" style="width:390px;height:844px">
  <header style="padding:56px 18px 0;display:flex;align-items:center;gap:12px">
    <a href="THome.dc.html" aria-label="Close" style="width:44px;height:44px;border-radius:22px;background:var(--card);display:flex;align-items:center;justify-content:center;box-shadow:0 1px 0 var(--line)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg></a>
    <div style="flex:1;height:10px;border-radius:5px;background:var(--line);overflow:hidden" aria-label="Question 3 of 5"><span style="{{{{progress}}}}"></span></div>
    <span class="chip" style="background:#FCE9DA;color:#8A3E0B">3 day streak</span>
  </header>
  <div style="padding:18px 18px 0">
    <div class="cap" style="color:var(--mammals)">Mammals · question 3 of 5</div>
    <div class="h1" style="font-size:28px;line-height:1.1;margin-top:6px">Which animal is this?</div>
    <div style="position:relative;margin-top:14px;border-radius:22px;overflow:hidden;height:250px">
      <img src="{I['marmot']}" alt="A large golden-brown rodent lying on stony ground near a burrow" style="width:100%;height:100%;object-fit:cover;animation:zoom 4s ease-out both">
      <span style="position:absolute;left:10px;bottom:8px;font-size:10px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.7)">Amit kapil, CC BY-SA 4.0 · reference photo</span>
      <sc-if value="{{{{right}}}}" hint-placeholder-val="{{{{ false }}}}">
        <span aria-hidden="true" style="position:absolute;left:50%;top:50%">
          {''.join(f'<span style="position:absolute;width:12px;height:12px;border-radius:6px;background:{c};--dx:{dx}px;--dy:{dy}px;animation:burst .9s ease-out both"></span>' for c,dx,dy in [('#E8833A',-120,-80),('#2E5E4E',110,-90),('#E8833A',130,40),('#2F6F96',-130,50),('#F2C744',0,-110),('#2E5E4E',-60,90),('#E8833A',70,100)])}
        </span>
      </sc-if>
    </div>
    <div style="display:flex;flex-direction:column;gap:10px;margin-top:16px">
      <sc-for list="{{{{opts}}}}" as="o" hint-placeholder-count="3"><button onClick="{{{{o.pick}}}}" style="{{{{o.style}}}}">{{{{o.label}}}}</button></sc-for>
    </div>
    <sc-if value="{{{{answered}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div class="card" style="margin-top:12px;padding:14px 16px;animation:pop .4s ease-out both">
        <div class="h1" style="{{{{resultColor}}}}">{{{{result}}}}</div>
        <p style="margin:4px 0 0;font-size:15px;line-height:1.4">A big, box-shaped burrowing rodent with short legs and small ears. Marmots live in colonies and come out by day.</p>
      </div>
    </sc-if>
  </div>
</div>
'''
qscript='''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { a: null }; }
  renderVals() {
    const a = this.state.a, O = ["Royle's pika", 'Long-tailed marmot', 'Siberian ibex'], right = 'Long-tailed marmot';
    const base = 'height: 56px; border-radius: 18px; font: 600 17px Figtree, sans-serif; cursor: pointer; text-align: left; padding: 0 18px; transition: all .25s; ';
    return {
      opts: O.map((o) => ({ label: o + (a && o === right ? '  ✓' : ''), pick: () => this.setState({ a: o }),
        style: base + (a === null ? 'background: var(--card); color: var(--ink); border: 1.5px solid var(--line)' : o === right ? 'background: #2E5E4E; color: #FFFFFF; border: 1.5px solid #2E5E4E' : o === a ? 'background: #F6E1DA; color: #7A2A14; border: 1.5px solid #D9A796' : 'background: var(--card); color: var(--soft); border: 1.5px solid var(--line); opacity: .6') })),
      answered: a !== null, right: a === right,
      result: a === right ? 'Yes! A long-tailed marmot.' : 'Not quite. It is a long-tailed marmot.',
      resultColor: 'font-size: 19px; color: ' + (a === right ? 'var(--juniper)' : '#7A2A14'),
      progress: 'display: block; height: 100%; background: var(--apricot); border-radius: 5px; transition: width .5s; width: ' + (a === null ? '40%' : '60%')
    };
  }
}'''
page('TQuiz.dc.html','Theme · Daily guess',390,844,quiz,qscript)
