import os
OUT=os.path.join(os.path.dirname(__file__), '..', 'canvas') + '/'
B='/_blob/'
IMG=dict(leopard='48ee53484157f5a41a2296f35952b1ea',ibex='b66a5a3478f85fd1e929e95347e1a6ab',bluesheep='1763d9602026dbe685d2e821fb502616',marmot='a736856cfafaaf914bebc8466debe409',snowcock='338c21babbab306b19a46f9896d967f3',eagle='0608d3889a533082a41805567ecf553b',wallcreeper='6323fff835463bdc70b71913ecdfb31e',finch='1f33d1a97593631948a1823d22396fdc',edelweiss='a6b157bfdb00288261907acd4df6ecf1',pyrite='3ec4917c8e82a28ff8ca94ca6523eb98',lake='bdf8727c23cef8948037a5fd49217ee1',village='c129a22cfa754b720880054f44260b9e',autumn='5a6fb00532784caff9b7906657894418',winter='afeeac272838cf345ba5b232c1323eae',a15='783657d8657e413a18bec6bc3b46fa81',a17='0242be4ed849778229b75fb71aa05f51',k1925='45f28f78c3d481a3927e90b2fd9e9646',gold='0a9e33bd37864c72097d2768e6214026')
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
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..600,0..100;1,9..144,300..500,0..100&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
body{margin:0}
a{color:inherit}
.p{--bg:#F4F1EA;--card:#FFFFFF;--ink:#131819;--soft:#5B6260;--hair:rgba(19,24,25,.10);--juniper:#1F4A3D;--gold:#B9864F;--goldText:#8C5A23;--mist:#ECEFEA;--glass:rgba(255,255,255,.62);
 --birds:#2B6488;--mammals:#8E5718;--plants:#356B40;--rocks:#8A3449;--places:#1F6673;--reptiles:#5F5D1A;
 --sh:0 1px 1px rgba(19,24,25,.04),0 2px 4px rgba(19,24,25,.04),0 18px 40px -16px rgba(19,24,25,.22);
 background:var(--bg);color:var(--ink);font-family:Figtree,system-ui,sans-serif;font-feature-settings:'tnum' 1;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.p.dark{--bg:#0C100F;--card:#151B1A;--ink:#EEF0EC;--soft:#A3ACA8;--hair:rgba(238,240,236,.10);--juniper:#8CC8B0;--gold:#D8A877;--goldText:#E3B98C;--mist:#1A2321;--glass:rgba(21,27,26,.62);
 --birds:#8CC0E2;--mammals:#E2AE70;--plants:#93CD99;--rocks:#E897AB;--places:#7FC8D4;--reptiles:#CFCB7A;--sh:0 1px 0 rgba(255,255,255,.04) inset,0 18px 40px -16px rgba(0,0,0,.7)}
.d{font-family:Fraunces,Georgia,serif;font-variation-settings:'SOFT' 30,'opsz' 144;font-weight:400;letter-spacing:-0.025em}
.di{font-family:Fraunces,Georgia,serif;font-style:italic;font-variation-settings:'SOFT' 50,'opsz' 96;font-weight:350}
.lab{font-size:11px;font-weight:600;letter-spacing:.18em;text-transform:uppercase}
.card{background:var(--card);border-radius:24px;box-shadow:var(--sh)}
.glass{background:var(--glass);backdrop-filter:blur(22px) saturate(1.5);-webkit-backdrop-filter:blur(22px) saturate(1.5);border:1px solid rgba(255,255,255,.45)}
.hair{height:1px;background:var(--hair)}
.grain{position:absolute;inset:0;pointer-events:none;opacity:.22;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
.contour{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Cg fill='none' stroke='%231F4A3D' stroke-opacity='.10' stroke-width='.8'%3E%3Cpath d='M-10 150 C50 110 100 160 160 125 S260 75 320 110'/%3E%3Cpath d='M-10 125 C50 85 100 135 160 100 S260 50 320 85'/%3E%3Cpath d='M-10 100 C50 60 100 110 160 75 S260 25 320 60'/%3E%3Cpath d='M-10 175 C50 135 100 185 160 150 S260 100 320 135'/%3E%3Cpath d='M-10 75 C50 35 100 85 160 50 S260 0 320 35'/%3E%3C/g%3E%3C/svg%3E")}
.tap{transition:transform .35s cubic-bezier(.2,.8,.2,1)}.tap:active{transform:scale(.975)}
@keyframes up{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes settle{from{transform:scale(1.12)}to{transform:scale(1.0)}}
@keyframes drift{from{transform:scale(1.06) translate(0,0)}to{transform:scale(1.14) translate(-2%,-1%)}}
@keyframes pop{0%{transform:scale(.7);opacity:0}70%{transform:scale(1.04)}100%{transform:scale(1);opacity:1}}
@keyframes burst{0%{transform:translate(0,0) scale(1);opacity:1}100%{transform:translate(var(--dx),var(--dy)) scale(.3);opacity:0}}
@keyframes ring{from{stroke-dashoffset:var(--c)}}
@keyframes stamp{0%{transform:scale(2.2) rotate(-18deg);opacity:0}60%{transform:scale(.94) rotate(-8deg);opacity:1}100%{transform:scale(1) rotate(-8deg)}}
@keyframes sheen{0%{transform:translateX(-120%) skewX(-18deg)}55%,100%{transform:translateX(320%) skewX(-18deg)}}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(185,134,79,.6)}100%{box-shadow:0 0 0 16px rgba(185,134,79,0)}}
@keyframes wiggle{0%,100%{transform:translateX(0)}25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
@keyframes breathe{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@keyframes fill{from{width:0}}
g.unlit .bc{opacity:.12}
g.lit .bc{opacity:1;animation:flicker 1.4s ease-in-out var(--d) infinite;transform-box:fill-box;transform-origin:center}
@keyframes flicker{0%,100%{opacity:.85;transform:scale(1)}40%{opacity:1;transform:scale(1.12)}70%{opacity:.7;transform:scale(.95)}}
input[type=range].climb{-webkit-appearance:none;appearance:none;width:100%;height:44px;background:transparent;margin:0}
input[type=range].climb::-webkit-slider-runnable-track{height:3px;border-radius:2px;background:var(--hair)}
input[type=range].climb::-webkit-slider-thumb{-webkit-appearance:none;width:30px;height:30px;margin-top:-13px;border-radius:15px;background:var(--card);border:1px solid var(--hair);box-shadow:0 4px 14px rgba(0,0,0,.22);cursor:grab}
input.search{width:100%;height:52px;border:0;border-radius:18px;padding:0 16px 0 46px;font:500 17px Figtree,sans-serif;color:var(--ink);background:var(--card);box-shadow:var(--sh);outline:none;box-sizing:border-box}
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
EMPTY='class Component extends DCLogic {\n  renderVals() { return {}; }\n}'
def page(fn,title,w,h,body,script=EMPTY):
    open(OUT+fn,'w').write(HEAD.replace('TITLE',title)+body+TAIL.replace('W',str(w)).replace('H',str(h)).replace('SCRIPT',script))
E='cubic-bezier(.2,.8,.2,1)'
def up(i,base=0.0): return f'animation:up .9s {E} {base+0.07*i:.2f}s both'
def trust(level):
    lab={1:'Confirmed',2:'Confirmed',3:'Local knowledge',4:'Likely nearby',5:'Unconfirmed'}[level]
    col={1:'var(--juniper)',2:'var(--juniper)',3:'var(--goldText)',4:'var(--soft)',5:'var(--soft)'}[level]
    dots=''.join(f'<span style="width:5px;height:5px;border-radius:3px;background:{col if i<=6-level else "var(--hair)"}"></span>' for i in range(1,6))
    return f'<span style="display:inline-flex;align-items:center;gap:7px;font-size:12px;font-weight:600;letter-spacing:.02em;color:{col}"><span style="display:inline-flex;gap:3px" aria-hidden="true">{dots}</span>{lab}</span>'
def ring(pct,col,size=40,label='',num=''):
    r=size/2-3; c=2*3.14159*r
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-label="{label}"><circle cx="{size/2}" cy="{size/2}" r="{r:.1f}" fill="rgba(255,255,255,.18)" stroke="rgba(255,255,255,.35)" stroke-width="2"></circle><circle cx="{size/2}" cy="{size/2}" r="{r:.1f}" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="{c:.1f}" stroke-dashoffset="{c*(1-pct):.1f}" transform="rotate(-90 {size/2} {size/2})" style="--c:{c:.1f};animation:ring 1.6s {E} .5s both"></circle><text x="{size/2}" y="{size/2+4}" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF" font-family="Figtree">{num}</text></svg>'
def altitude(lo,hi,col,w=300,uid=''):
    x0=w*lo/6000; x1=w*hi/6000; vx=w*3078/6000
    P=f"M0 40 L{w*.16:.0f} 35 L{w*.3:.0f} 30 L{w*.44:.0f} 24 L{w*.56:.0f} 16 L{w*.66:.0f} 20 L{w*.78:.0f} 8 L{w*.88:.0f} 13 L{w} 3 L{w} 40 Z"
    return f'''<svg width="{w}" height="44" viewBox="0 0 {w} 44" role="img" aria-label="Lives from {lo:,} to {hi:,} metres"><defs><clipPath id="m{uid}{lo}"><path d="{P}"></path></clipPath><linearGradient id="g{uid}{lo}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}"></stop><stop offset="1" stop-color="{col}" stop-opacity=".55"></stop></linearGradient></defs>
      <path d="{P}" fill="var(--mist)"></path><rect x="{x0:.0f}" y="0" width="{x1-x0:.0f}" height="44" fill="url(#g{uid}{lo})" clip-path="url(#m{uid}{lo})" style="animation:fill 1.4s {E} .3s both"></rect>
      <line x1="{vx:.0f}" y1="0" x2="{vx:.0f}" y2="40" stroke="var(--ink)" stroke-width=".8" stroke-dasharray="2 3"></line></svg>'''
def backbtn(href,label='Back',onphoto=False):
    cls='glass' if onphoto else ''
    bg='' if onphoto else 'background:var(--card);box-shadow:var(--sh);'
    return f'<a href="{href}" aria-label="{label}" class="{cls}" style="{bg}width:44px;height:44px;border-radius:22px;display:flex;align-items:center;justify-content:center;color:var(--ink)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg></a>'
NAVI=[('Explore','PHome.dc.html','M3 11l9-7 9 7v9h-6v-6H9v6H3z'),('Map','PMap.dc.html','M9 4l6 2 6-2v16l-6 2-6-2-6 2V6z M9 4v16 M15 6v16'),('Learn','PLearn.dc.html','M12 3l10 5-10 5L2 8z M6 10v6c3 3 9 3 12 0v-6'),('My finds','PFinds.dc.html','M12 21s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 11c0 5.5-7 10-7 10z')]
def nav(active,h=844):
    items=''.join(f'<a href="{href}" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;text-decoration:none;font-size:11px;font-weight:600;letter-spacing:.02em;color:{"var(--ink)" if n==active else "var(--soft)"}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{1.9 if n==active else 1.5}" aria-hidden="true"><path d="{p}"></path></svg>{n}</a>' for n,href,p in NAVI)
    return f'<nav aria-label="Main" class="glass" style="position:absolute;left:16px;right:16px;top:{h-92}px;height:64px;border-radius:32px;display:grid;grid-template-columns:repeat(4,1fr);box-shadow:0 12px 30px -10px rgba(19,24,25,.3)">{items}</nav>'
CATS=[('Birds','birds',84,I['snowcock'],6),('Mammals','mammals',20,I['ibex'],4),('Plants','plants',292,I['edelweiss'],11),('Rocks & minerals','rocks',24,I['pyrite'],2),('Places & ice','places',68,I['lake'],5),('Reptiles & frogs','reptiles',6,None,0)]

# ===================== HOME =====================
def tile(name,key,n,img,met,i,big=False):
    h=196 if big else 150
    pic=f'<img src="{img}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s {E}">' if img else '<span class="contour" style="position:absolute;inset:0;background-color:var(--mist)"></span>'
    shade='linear-gradient(180deg,rgba(8,12,12,.05) 30%,rgba(8,12,12,.72))' if img else 'none'
    col='#FFFFFF' if img else 'var(--ink)'
    rg=ring(met/n,'#fff',34,f'{met} of {n} met',str(met)) if img else ''
    href='PBrowse.dc.html'
    return f'''<a href="{href}" class="tap" style="position:relative;display:block;height:{h}px;border-radius:24px;overflow:hidden;text-decoration:none;box-shadow:var(--sh);{up(i,.35)}">
      {pic}<span style="position:absolute;inset:0;background:{shade}"></span><span class="grain"></span>
      <span style="position:absolute;right:10px;top:10px">{rg}</span>
      <span style="position:absolute;left:14px;right:12px;bottom:12px;color:{col}"><span class="lab" style="display:flex;align-items:center;gap:6px;opacity:.9"><span style="width:6px;height:6px;border-radius:3px;background:var(--{key});box-shadow:0 0 0 2px rgba(255,255,255,.8)"></span>{n}</span><span class="d" style="display:block;font-size:{26 if big else 21}px;line-height:1.02;margin-top:4px">{name}</span></span></a>'''
t=[tile(*c[:4],c[4],i,big=(i<2)) for i,c in enumerate(CATS)]
home=f'''<div class="p" style="width:390px;height:1420px">
  <div style="position:relative;height:430px;overflow:hidden">
    <img src="{I['winter']}" alt="Shimshal village under snow" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:drift 18s ease-in-out infinite alternate">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.62) 0%,rgba(8,12,12,.25) 45%,rgba(244,241,234,0) 70%,var(--bg) 100%)"></span><span class="grain"></span>
    <div style="position:absolute;left:24px;right:24px;top:62px;color:#fff;text-shadow:0 1px 14px rgba(0,0,0,.35)">
      <div class="lab" style="opacity:.9;animation:fade 1.2s ease-out .2s both">Winter · Monday evening</div>
      <div class="d" style="font-size:44px;line-height:.98;margin-top:10px;animation:up 1s {E} .3s both">Good evening,<br><span class="di">Zahra.</span></div>
      <div style="font-size:16px;line-height:1.45;margin-top:14px;max-width:290px;opacity:.95;animation:up 1s {E} .45s both">Alpine choughs come down to the villages in winter. Look out for them near the fields.</div>
    </div>
    <span style="position:absolute;right:16px;top:64px;font-size:10px;color:#fff;opacity:.75">Shimshalee · CC BY-SA 3.0</span>
  </div>
  <div style="position:relative;margin-top:-92px;padding:0 16px">
    <a href="PSearch.dc.html" class="glass tap" style="display:flex;align-items:center;gap:12px;height:56px;border-radius:28px;padding:0 20px;text-decoration:none;color:var(--soft);font-size:16px;box-shadow:var(--sh);{up(0,.5)}"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>Search 496 entries</a>
    <sc-if value="{{{{welcome}}}}" hint-placeholder-val="{{{{ true }}}}">
      <div class="card" style="margin-top:12px;padding:16px 48px 16px 18px;position:relative;{up(1,.55)}">
        <div class="lab" style="color:var(--goldText)">Welcome back</div>
        <div style="font-size:15px;line-height:1.45;margin-top:4px">Your streak took a rest while you were away. It starts again whenever you do.</div>
        <button onClick="{{{{dismiss}}}}" aria-label="Dismiss" style="position:absolute;right:6px;top:6px;width:42px;height:42px;border:0;background:transparent;color:var(--soft);font-size:22px;cursor:pointer">×</button>
      </div>
    </sc-if>
    <div style="margin-top:22px">
      <div class="lab" style="color:var(--soft)">How much time do you have?</div>
      <div role="radiogroup" aria-label="Time available" style="display:flex;gap:8px;margin-top:10px">
        <sc-for list="{{{{moods}}}}" as="m" hint-placeholder-count="3"><button role="radio" aria-checked="{{{{m.on}}}}" onClick="{{{{m.pick}}}}" style="{{{{m.style}}}}">{{{{m.label}}}}</button></sc-for>
      </div>
      <a href="{{{{pick.href}}}}" class="card tap" style="margin-top:12px;display:flex;align-items:center;gap:14px;padding:12px;text-decoration:none;animation:up .6s {E} both">
        <span style="position:relative;width:72px;height:72px;border-radius:18px;overflow:hidden;flex-shrink:0"><img src="{{{{pick.img}}}}" alt="" style="width:100%;height:100%;object-fit:cover"></span>
        <span style="flex:1"><span class="lab" style="display:block;color:var(--goldText)">{{{{pick.kicker}}}}</span><span class="d" style="display:block;font-size:20px;line-height:1.12;margin-top:4px">{{{{pick.title}}}}</span></span>
        <span style="width:44px;height:44px;border-radius:22px;background:var(--ink);color:var(--bg);display:flex;align-items:center;justify-content:center;flex-shrink:0;animation:pulse 2.4s ease-out infinite" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 5l7 7-7 7"></path></svg></span>
      </a>
    </div>
    <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:30px"><span class="d" style="font-size:30px">Explore</span><span style="font-size:13px;color:var(--soft)">28 met so far</span></div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px">{t[0]}{t[1]}</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px">{t[2]}{t[3]}{t[4]}{t[5]}</div>
  </div>
  {nav('Explore',1420)}
</div>
'''
hs=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ welcome: true, mood: 'one' }}; }}
  renderVals() {{
    const P = {{
      one: {{ label: '1 minute', kicker: 'Daily guess', title: 'Who lives in burrows and comes out by day?', img: '{I['marmot']}', href: 'PQuiz.dc.html' }},
      five: {{ label: '5 minutes', kicker: 'Meet one animal', title: 'The snow leopard, and why it is so hard to see', img: '{I['leopard']}', href: 'PSpecies.dc.html' }},
      wander: {{ label: 'Just looking', kicker: 'A story', title: 'When the ice blocked the river', img: '{I['a17']}', href: 'PPlace.dc.html' }}
    }};
    const m = this.state.mood;
    return {{
      welcome: this.state.welcome, dismiss: () => this.setState({{ welcome: false }}), pick: P[m],
      moods: Object.keys(P).map((k) => ({{ label: P[k].label, on: m === k ? 'true' : 'false', pick: () => this.setState({{ mood: k }}),
        style: 'height: 40px; padding: 0 16px; border-radius: 20px; cursor: pointer; font: 600 14px Figtree, sans-serif; transition: all .4s {E}; ' + (m === k ? 'background: var(--ink); color: var(--bg); border: 1px solid var(--ink)' : 'background: transparent; color: var(--ink); border: 1px solid var(--hair)') }}))
    }};
  }}
}}'''
page('PHome.dc.html','Premium · Home',390,1420,home,hs)

# ===================== BROWSE (mammals + climber) =====================
browse=f'''<div class="p" style="width:390px;height:970px">
  <div style="position:relative;height:250px;overflow:hidden">
    <img src="{I['ibex']}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%;animation:settle 2.4s {E} both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.45),rgba(8,12,12,.15) 50%,var(--bg))"></span><span class="grain"></span>
    <div style="position:absolute;left:20px;right:20px;top:54px;display:flex;align-items:center;justify-content:space-between">{backbtn('PHome.dc.html','Back to Explore',True)}{ring(4/20,'#fff',44,'4 of 20 met','4')}</div>
    <div style="position:absolute;left:24px;bottom:22px;color:var(--ink)"><div class="lab" style="color:var(--mammals)">Mammals · 13 confirmed</div><div class="d" style="font-size:40px;line-height:1;margin-top:6px">You've met <span class="di">4</span> of 20</div></div>
  </div>
  <section style="padding:6px 16px 0">
    <div class="card" style="padding:18px 18px 12px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="d" style="font-size:22px">Climb the valley</span><span class="d" style="font-size:28px;color:var(--mammals)">{{{{hLabel}}}}</span></div>
      <div style="font-size:14px;color:var(--soft);margin-top:4px;min-height:40px;line-height:1.4">{{{{hLine}}}}</div>
      <div style="position:relative;height:150px;margin-top:4px">
        <svg width="322" height="150" viewBox="0 0 322 150" style="position:absolute;inset:0" aria-hidden="true">
          <defs><linearGradient id="mtn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--mist)"></stop><stop offset="1" stop-color="var(--hair)"></stop></linearGradient></defs>
          <path d="M0 150 L36 134 L66 118 L94 124 L128 86 L150 96 L176 54 L196 66 L222 20 L240 34 L262 8 L290 40 L322 26 L322 150 Z" fill="url(#mtn)"></path>
          <path d="M214 32 L222 20 L232 32 Z M254 20 L262 8 L272 22 Z M170 62 L176 54 L184 64 Z" fill="#FFFFFF"></path>
          <line x1="0" y1="{150-3078/6000*140:.0f}" x2="322" y2="{150-3078/6000*140:.0f}" stroke="var(--ink)" stroke-width=".8" stroke-dasharray="2 4" opacity=".6"></line>
          <text x="2" y="{150-3078/6000*140-6:.0f}" font-size="10" letter-spacing="1.5" fill="var(--soft)" font-family="Figtree">VILLAGE · 3,078 M</text>
        </svg>
        <div style="{{{{bandStyle}}}}"></div>
        <div style="{{{{markerStyle}}}}" aria-hidden="true"><span style="display:block;width:18px;height:18px;border-radius:9px;background:var(--gold);border:3px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.3);animation:breathe 2s ease-in-out infinite"></span></div>
      </div>
      <input class="climb" type="range" min="0" max="6000" step="100" value="{{{{h}}}}" onInput="{{{{onClimb}}}}" aria-label="Height in metres">
      <div style="display:flex;justify-content:space-between;font-size:11px;color:var(--soft);letter-spacing:.04em"><span>0 m</span><span>Ranges are for the whole species</span><span>6,000 m</span></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px">
      <sc-for list="{{{{animals}}}}" as="a" hint-placeholder-count="4">
        <a href="PSpecies.dc.html" class="tap" style="{{{{a.style}}}}">
          <img src="{{{{a.img}}}}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
          <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,0) 40%,rgba(8,12,12,.75))"></span>
          <span style="position:absolute;left:12px;right:10px;bottom:10px;color:#fff"><span class="d" style="display:block;font-size:19px;line-height:1.05">{{{{a.name}}}}</span><span style="font-size:11px;letter-spacing:.04em;opacity:.9">{{{{a.range}}}} · {{{{a.met}}}}</span></span>
        </a>
      </sc-for>
    </div>
  </section>
</div>
'''
bs=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ h: 3100 }}; }}
  renderVals() {{
    const h = this.state.h, y = (m) => 150 - m / 6000 * 140;
    const A = [
      {{ name: 'Snow leopard', lo: 900, hi: 5500, img: '{I['leopard']}', met: false }},
      {{ name: 'Siberian ibex', lo: 500, hi: 5000, img: '{I['ibex']}', met: true }},
      {{ name: 'Blue sheep', lo: 1200, hi: 6000, img: '{I['bluesheep']}', met: true }},
      {{ name: 'Long-tailed marmot', lo: 1400, hi: 5500, img: '{I['marmot']}', met: true }}
    ];
    const here = A.filter((a) => h >= a.lo && h <= a.hi), near = Math.abs(h - 3078) < 150;
    const line = near ? 'You are at the village. ' + here.length + ' of these four can live at this height.'
      : here.length === 0 ? 'None of these four live this high or this low. Keep climbing.'
      : here.length === 1 ? 'Only the ' + here[0].name.toLowerCase() + ' lives up here.'
      : here.length + ' of these four can live at this height.';
    return {{
      h, hLabel: h.toLocaleString('en') + ' m', hLine: line, onClimb: (e) => this.setState({{ h: Number(e.target.value) }}),
      markerStyle: 'position: absolute; left: ' + (h / 6000 * 304) + 'px; top: ' + (y(h) - 9) + 'px; transition: all .2s {E}',
      bandStyle: 'position: absolute; left: 0; right: 0; top: ' + y(h) + 'px; height: 1px; background: var(--gold); transition: top .2s {E}',
      animals: A.map((a) => {{ const on = h >= a.lo && h <= a.hi; return {{ ...a, range: a.lo.toLocaleString('en') + '–' + a.hi.toLocaleString('en') + ' m', met: a.met ? 'Met' : 'Not met yet',
        style: 'position: relative; display: block; height: 168px; border-radius: 22px; overflow: hidden; text-decoration: none; box-shadow: var(--sh); transition: all .6s {E}; ' + (on ? 'opacity: 1; transform: none; filter: none' : 'opacity: .38; transform: scale(.96); filter: grayscale(1)') }}; }})
    }};
  }}
}}'''
page('PBrowse.dc.html','Premium · Browse a group',390,970,browse,bs)

# ===================== SPECIES =====================
def fact(k,v): return f'<div><div class="lab" style="color:var(--soft)">{k}</div><div class="d" style="font-size:22px;margin-top:4px">{v}</div></div>'
sp=f'''<div class="{{{{cls}}}}" style="width:390px;height:1580px">
  <div style="position:relative;height:560px;overflow:hidden">
    <img src="{I['leopard']}" alt="Snow leopard walking through snow towards the camera" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%;animation:settle 3s {E} both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.45),rgba(8,12,12,0) 26%,rgba(8,12,12,0) 62%,rgba(8,12,12,.78))"></span><span class="grain"></span>
    <div style="position:absolute;left:20px;right:20px;top:54px;display:flex;justify-content:space-between">{backbtn('PBrowse.dc.html','Back',True)}
      <button onClick="{{{{toggleDark}}}}" class="glass" style="height:44px;padding:0 16px;border-radius:22px;color:var(--ink);font:600 13px Figtree,sans-serif;cursor:pointer">{{{{darkLabel}}}}</button></div>
    <sc-for list="{{{{pins}}}}" as="p" hint-placeholder-count="2">
      <button onClick="{{{{p.tap}}}}" aria-label="{{{{p.aria}}}}" style="{{{{p.style}}}}"><span style="{{{{p.dot}}}}">{{{{p.n}}}}</span></button>
    </sc-for>
    <sc-if value="{{{{pinOpen}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div class="glass" style="position:absolute;left:20px;right:20px;top:118px;padding:14px 16px;border-radius:18px;color:var(--ink);font-size:15px;line-height:1.4;animation:pop .45s {E} both"><span class="lab" style="color:var(--goldText)">Clue {{{{pinN}}}}</span><br>{{{{pinText}}}}</div>
    </sc-if>
    <div style="position:absolute;left:24px;right:24px;bottom:26px;color:#fff">
      <div class="lab" style="display:flex;align-items:center;gap:8px;opacity:.92"><span style="width:6px;height:6px;border-radius:3px;background:#E2AE70"></span>Mammal · tap the gold dots</div>
      <div class="d" style="font-size:56px;line-height:.95;margin-top:8px;animation:up 1s {E} .2s both">Snow<br>leopard</div>
      <div class="di" style="font-size:18px;margin-top:8px;opacity:.9">Panthera uncia</div>
    </div>
    <span style="position:absolute;right:16px;bottom:30px;font-size:10px;color:#fff;opacity:.7;writing-mode:vertical-rl;transform:rotate(180deg)">Bernard Landgraf · CC BY-SA 3.0 · not from Shimshal</span>
  </div>
  <div style="padding:22px 24px 0">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <button onClick="{{{{toggleTrust}}}}" aria-expanded="{{{{trustOpen}}}}" style="border:0;background:transparent;cursor:pointer;padding:8px 0">{trust(1)}</button>
      <span style="font-size:13px;color:var(--soft)">Wakhi name not yet recorded · <a href="PLearn.dc.html" style="color:var(--juniper);font-weight:600;text-decoration:none">Do you know it?</a></span>
    </div>
    <sc-if value="{{{{trustOpen}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="margin-top:6px;padding:14px 16px;border-radius:18px;background:var(--mist);font-size:15px;line-height:1.5;animation:up .5s {E} both"><span class="d" style="font-size:18px">How sure are we? Very.</span><br>A 2010 survey found its tracks, scent marks and droppings here, and local people know it well. Nobody saw the cat itself during the survey.</div>
    </sc-if>
    <div class="hair" style="margin:16px 0"></div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">{fact('Body','75–150 cm')}{fact('Tail','80–105 cm')}{fact('Weight','25–75 kg')}</div>
    <div style="margin-top:20px">
      <sc-if value="{{{{notMet}}}}" hint-placeholder-val="{{{{ true }}}}">
        <button onClick="{{{{meet}}}}" style="position:relative;overflow:hidden;width:100%;height:56px;border-radius:28px;border:0;background:var(--ink);color:var(--bg);font:600 16px Figtree,sans-serif;cursor:pointer">I've seen signs of one<span aria-hidden="true" style="position:absolute;top:0;left:0;width:60px;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.25),transparent);animation:sheen 3.5s ease-in-out 1.5s infinite"></span></button>
      </sc-if>
      <sc-if value="{{{{met}}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="display:flex;align-items:center;gap:16px">
          <span style="flex-shrink:0;width:76px;height:76px;border-radius:38px;border:1.5px solid var(--gold);box-shadow:inset 0 0 0 4px var(--bg),inset 0 0 0 5px var(--gold);color:var(--goldText);display:flex;align-items:center;justify-content:center;text-align:center;font:600 10px/1.3 Figtree,sans-serif;letter-spacing:.16em;text-transform:uppercase;animation:stamp .7s cubic-bezier(.2,.9,.3,1.25) both">Met<br><span class="d" style="font-size:20px;letter-spacing:0;text-transform:none">No. 5</span></span>
          <span style="font-size:15px;line-height:1.45;animation:up .6s {E} .3s both"><span class="d" style="font-size:20px">Lucky you!</span><br>Where was it? We'll keep the place private.</span>
        </div>
      </sc-if>
    </div>
  </div>
  <section style="padding:26px 16px 0">
    <div class="card" style="padding:20px">
      <div style="display:flex;justify-content:space-between;align-items:center"><span class="d" style="font-size:24px">How big is it?</span>
        <button onClick="{{{{toggleTail}}}}" aria-pressed="{{{{tail}}}}" style="height:36px;padding:0 14px;border-radius:18px;border:1px solid var(--hair);background:transparent;color:var(--ink);font:600 13px Figtree,sans-serif;cursor:pointer">{{{{tailLabel}}}}</button></div>
      <svg width="318" height="150" viewBox="0 0 326 160" style="display:block;margin-top:10px" role="img" aria-label="A snow leopard beside a person, to scale">
        <line x1="0" y1="152" x2="326" y2="152" stroke="var(--hair)" stroke-width="1"></line>
        <g fill="var(--soft)" opacity=".35"><circle cx="34" cy="26" r="11"></circle><rect x="22" y="40" width="24" height="56" rx="10"></rect><rect x="23" y="88" width="9" height="64" rx="4"></rect><rect x="36" y="88" width="9" height="64" rx="4"></rect></g>
        <text x="34" y="9" text-anchor="middle" font-size="9" letter-spacing="1.4" fill="var(--soft)" font-family="Figtree">YOU · 1.7 M</text>
        <g fill="var(--mammals)">
          <path d="M80 152 L84 122 C84 112 92 106 104 106 L170 104 C182 104 188 110 190 118 L192 152 L184 152 L182 128 L176 130 L174 152 L166 152 L164 128 L106 128 L102 152 L94 152 L92 130 L88 152 Z"></path>
          <path d="M184 112 C190 98 200 94 208 96 C214 98 216 104 214 110 C210 116 200 118 190 118 Z"></path><path d="M201 94 L204 88 L208 95 Z"></path>
          <path d="M84 116 C70 118 60 126 56 138 C54 144 58 148 64 146" fill="none" stroke="var(--mammals)" stroke-width="9" stroke-linecap="round" style="{{{{tailStyle}}}}"></path>
        </g>
        <text x="146" y="86" text-anchor="middle" font-size="9" letter-spacing="1.4" fill="var(--soft)" font-family="Figtree">{{{{catLabel}}}}</text>
      </svg>
      <p style="margin:10px 0 0;font-size:15px;line-height:1.5;color:var(--soft)">Its shoulder is about as high as your knee, 56 cm. Its tail is almost as long as its body, and it uses it for balance.</p>
    </div>
    <div class="card" style="padding:20px;margin-top:12px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="d" style="font-size:24px">How high it lives</span><span style="font-size:13px;color:var(--soft)">900–5,500 m</span></div>
      <div style="margin-top:12px">{altitude(900,5500,'var(--mammals)',318,'s')}</div>
      <div style="display:flex;justify-content:space-between;font-size:11px;letter-spacing:.04em;color:var(--soft);margin-top:4px"><span>0 m</span><span>┊ Shimshal village</span><span>6,000 m</span></div>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px">
      <div class="card" style="padding:18px"><div class="lab" style="color:var(--soft)">When to look</div><div class="d" style="font-size:19px;line-height:1.2;margin-top:6px">Dawn, dusk and early evening</div></div>
      <div class="card" style="padding:18px"><div class="lab" style="color:var(--soft)">Listen for</div><div class="d" style="font-size:19px;line-height:1.2;margin-top:6px">A soft “chuff”. It never roars.</div></div>
    </div>
    <div class="card" style="padding:20px;margin-top:12px;display:flex;gap:14px">
      <span style="flex-shrink:0;width:40px;height:40px;border-radius:20px;background:var(--mist);display:flex;align-items:center;justify-content:center;color:var(--juniper)" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 018 0v3"></path></svg></span>
      <span><span class="d" style="display:block;font-size:20px">Why we don't show where</span><span style="display:block;font-size:14px;line-height:1.5;color:var(--soft);margin-top:4px">Vulnerable worldwide (IUCN) and Critically Endangered in Pakistan. Hiding exact places keeps them safe. Everything else, we share.</span></span>
    </div>
  </section>
</div>
'''
ss='''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { dark: false, pin: 0, trust: false, met: false, tail: true }; }
  renderVals() {
    const s = this.state;
    const P = [ { n: 1, x: 196, y: 330, text: 'Pale grey to cream coat with dark rosettes and spots.' }, { n: 2, x: 150, y: 470, text: 'Very large paws, covered in fur.' } ];
    const open = P.find((p) => p.n === s.pin);
    return {
      cls: s.dark ? 'p dark' : 'p', darkLabel: s.dark ? 'Light' : 'Dark', toggleDark: () => this.setState({ dark: !s.dark }),
      pins: P.map((p) => ({ n: String(p.n), aria: 'Clue ' + p.n, tap: () => this.setState({ pin: s.pin === p.n ? 0 : p.n }),
        style: 'position: absolute; left: ' + (p.x - 22) + 'px; top: ' + (p.y - 22) + 'px; width: 44px; height: 44px; border: 0; background: transparent; cursor: pointer; display: flex; align-items: center; justify-content: center',
        dot: 'width: 26px; height: 26px; border-radius: 13px; border: 1.5px solid rgba(255,255,255,.9); display: flex; align-items: center; justify-content: center; font: 700 12px Figtree, sans-serif; color: #131819; ' + (s.pin === p.n ? 'background: #FFFFFF' : 'background: #D8A877; animation: pulse 2.2s ease-out infinite') })),
      pinOpen: !!open, pinN: open ? String(open.n) : '', pinText: open ? open.text : '',
      trustOpen: s.trust, toggleTrust: () => this.setState({ trust: !s.trust }),
      notMet: !s.met, met: s.met, meet: () => this.setState({ met: true }),
      tail: s.tail, toggleTail: () => this.setState({ tail: !s.tail }), tailLabel: s.tail ? 'Hide the tail' : 'Add the tail',
      tailStyle: 'transition: opacity .6s; opacity: ' + (s.tail ? 1 : 0),
      catLabel: s.tail ? 'WITH TAIL · UP TO 2.5 M' : 'BODY · UP TO 1.5 M'
    };
  }
}'''
page('PSpecies.dc.html','Premium · Species page (light and dark)',390,1580,sp,ss)

# ===================== QUIZ =====================
qz=f'''<div class="p" style="width:390px;height:844px;background:#0C100F;color:#EEF0EC">
  <img src="{I['marmot']}" alt="A large golden-brown animal lying on stony ground near a hole" style="{{{{imgFx}}}}">
  <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.55) 0%,rgba(8,12,12,.05) 30%,rgba(8,12,12,.3) 50%,rgba(12,16,15,.97) 72%)"></span><span class="grain"></span>
  <header style="position:absolute;left:20px;right:20px;top:54px;display:flex;align-items:center;gap:14px">
    <a href="PLearn.dc.html" aria-label="Close" class="glass" style="width:44px;height:44px;border-radius:22px;display:flex;align-items:center;justify-content:center;color:var(--ink)"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg></a>
    <div style="flex:1;height:3px;border-radius:2px;background:rgba(255,255,255,.25);overflow:hidden" aria-hidden="true"><span style="{{{{progress}}}}"></span></div>
    <span class="lab" style="color:#E3B98C">Day 1 · fresh start</span>
  </header>
  <span style="position:absolute;right:16px;top:110px;font-size:10px;opacity:.7">Amit kapil · CC BY-SA 4.0</span>
  <sc-if value="{{{{showHint}}}}" hint-placeholder-val="{{{{ false }}}}">
    <div class="glass" style="position:absolute;left:20px;top:130px;padding:10px 14px;border-radius:16px;color:var(--ink);font-size:14px;animation:pop .45s {E} both"><span class="lab" style="color:var(--goldText)">Hint</span><br>Look at the hole behind it.</div>
  </sc-if>
  <sc-if value="{{{{right}}}}" hint-placeholder-val="{{{{ false }}}}">
    <span aria-hidden="true" style="position:absolute;left:50%;top:260px">{''.join(f'<span style="position:absolute;width:8px;height:8px;border-radius:4px;background:{c};--dx:{dx}px;--dy:{dy}px;animation:burst 1.1s {E} both"></span>' for c,dx,dy in [('#D8A877',-140,-90),('#8CC8B0',120,-100),('#D8A877',150,40),('#FFFFFF',-150,60),('#E3B98C',0,-130),('#8CC8B0',-70,110),('#D8A877',80,110),('#FFFFFF',40,-60)])}</span>
  </sc-if>
  <div style="position:absolute;left:24px;right:24px;top:430px">
    <div class="lab" style="color:#E2AE70">Mammals · 3 of 5</div>
    <div class="d" style="font-size:40px;line-height:1;margin-top:8px">Who is this?</div>
    <div style="display:flex;flex-direction:column;gap:10px;margin-top:18px">
      <sc-for list="{{{{opts}}}}" as="o" hint-placeholder-count="3"><button onClick="{{{{o.pick}}}}" style="{{{{o.style}}}}">{{{{o.label}}}}</button></sc-for>
    </div>
    <sc-if value="{{{{canHint}}}}" hint-placeholder-val="{{{{ true }}}}"><button onClick="{{{{hint}}}}" style="margin-top:10px;height:40px;padding:0;border:0;background:transparent;color:#E3B98C;font:600 14px Figtree,sans-serif;cursor:pointer">Give me a hint</button></sc-if>
    <sc-if value="{{{{feedback}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="margin-top:12px;animation:up .6s {E} both"><div class="d" style="{{{{fbTitleStyle}}}}">{{{{fbTitle}}}}</div><p style="margin:6px 0 0;font-size:15px;line-height:1.5;color:#C9D0CC">{{{{fbText}}}}</p></div>
    </sc-if>
  </div>
</div>
'''
qs=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ wrong: [], done: false, hint: false, last: null }}; }}
  renderVals() {{
    const s = this.state, R = 'Long-tailed marmot', O = ["Royle's pika", R, 'Siberian ibex'];
    const why = {{ "Royle's pika": 'Easy mix-up: both live among rocks. But a pika is only 17–22 cm long, and this one is much bigger.', 'Siberian ibex': 'Good guess for the slopes, but an ibex is a wild goat with big curved horns. This one has none.' }};
    const base = 'height: 56px; border-radius: 28px; font: 600 16px Figtree, sans-serif; cursor: pointer; text-align: left; padding: 0 22px; transition: all .5s {E}; ';
    return {{
      opts: O.map((o) => {{ const w = s.wrong.includes(o), r = s.done && o === R;
        return {{ label: o, pick: () => {{ if (s.done || w) return; o === R ? this.setState({{ done: true, last: o }}) : this.setState({{ wrong: [...s.wrong, o], last: o }}); }},
          style: base + (r ? 'background: #EEF0EC; color: #0C100F; border: 1px solid #EEF0EC' : w ? 'background: transparent; color: rgba(238,240,236,.4); border: 1px dashed rgba(238,240,236,.25); text-decoration: line-through; animation: wiggle .35s ease-in-out' : s.done ? 'background: transparent; color: rgba(238,240,236,.4); border: 1px solid rgba(238,240,236,.15)' : 'background: rgba(255,255,255,.06); color: #EEF0EC; border: 1px solid rgba(238,240,236,.22)') }}; }}),
      right: s.done, canHint: !s.done && !s.hint, showHint: s.hint && !s.done, hint: () => this.setState({{ hint: true }}),
      feedback: s.last !== null,
      fbTitle: s.done ? (s.wrong.length ? 'You got there.' : 'First try.') : 'Not this one. Try again.',
      fbTitleStyle: 'font-size: 24px; color: ' + (s.done ? '#8CC8B0' : '#E3B98C'),
      fbText: s.done ? 'A long-tailed marmot: a big, box-shaped burrowing rodent with short legs and small ears. Marmots live in colonies and come out by day.' : (why[s.last] || ''),
      imgFx: 'position: absolute; left: 0; top: 0; width: 100%; height: 470px; object-fit: cover; transition: transform 1.4s {E}; ' + (s.done ? 'transform: scale(1.08)' : 'transform: scale(1)'),
      progress: 'display: block; height: 100%; background: #D8A877; transition: width .8s {E}; width: ' + (s.done ? '60%' : '40%')
    }};
  }}
}}'''
page('PQuiz.dc.html','Premium · Daily guess',390,844,qz,qs)

# ===================== WELCOME =====================
wel=f'''<div class="p" style="width:390px;height:844px;background:#0C100F">
  <sc-for list="{{{{slides}}}}" as="s" hint-placeholder-count="3"><img src="{{{{s.img}}}}" alt="" style="{{{{s.style}}}}"></sc-for>
  <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.35),rgba(8,12,12,0) 30%,rgba(8,12,12,.2) 50%,rgba(8,12,12,.92) 80%)"></span><span class="grain"></span>
  <div style="position:absolute;left:24px;right:24px;top:60px;display:flex;justify-content:space-between;color:#fff"><span class="lab">Shimshal Atlas</span><button onClick="{{{{skip}}}}" style="border:0;background:transparent;color:#fff;font:600 14px Figtree,sans-serif;cursor:pointer;height:32px">Skip</button></div>
  <div style="position:absolute;left:24px;right:24px;bottom:48px;color:#fff">
    <div class="lab" style="color:#E3B98C">{{{{cur.kicker}}}}</div>
    <div class="d" style="font-size:42px;line-height:1;margin-top:10px;animation:up .9s {E} both">{{{{cur.title}}}}</div>
    <p style="font-size:16px;line-height:1.5;margin:14px 0 0;color:#D5DBD7;max-width:320px">{{{{cur.text}}}}</p>
    <div style="display:flex;align-items:center;justify-content:space-between;margin-top:28px">
      <div style="display:flex;gap:6px" aria-hidden="true"><sc-for list="{{{{dots}}}}" as="d" hint-placeholder-count="3"><span style="{{{{d}}}}"></span></sc-for></div>
      <button onClick="{{{{next}}}}" style="height:56px;padding:0 28px;border-radius:28px;border:0;background:#F4F1EA;color:#131819;font:600 16px Figtree,sans-serif;cursor:pointer">{{{{nextLabel}}}}</button>
    </div>
  </div>
  <span style="position:absolute;left:24px;top:96px;font-size:10px;color:#fff;opacity:.6">{{{{cur.credit}}}}</span>
</div>
'''
ws=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ i: 0 }}; }}
  renderVals() {{
    const S = [
      {{ img: '{I['lake']}', kicker: 'Welcome', title: 'A valley, recorded with care.', text: 'Birds, animals, plants, stones and places of Shimshal, gathered from surveys, records and the people who live here.', credit: 'Shimshal Pamir lake · Parvaiz Amin · CC BY-SA 4.0' }},
      {{ img: '{I['autumn']}', kicker: 'Honest by design', title: 'Every entry says how sure we are.', text: 'Five dots and a plain word. Confirmed, local knowledge, likely nearby or still unconfirmed. Doubt is allowed here.', credit: 'Shimshal in autumn · Goharanwar14 · CC BY-SA 4.0' }},
      {{ img: '{I['leopard']}', kicker: 'Some things stay secret', title: 'We protect the shy ones.', text: 'For threatened animals we never show exact places. You will always see why.', credit: 'Bernard Landgraf · CC BY-SA 3.0 · not from Shimshal' }}
    ];
    const i = this.state.i, last = i === S.length - 1;
    return {{
      cur: S[i],
      slides: S.map((s, k) => ({{ img: s.img, style: 'position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transition: opacity 1.2s {E}, transform 6s ease-out; opacity: ' + (k === i ? 1 : 0) + '; transform: scale(' + (k === i ? 1.0 : 1.1) + ')' }})),
      dots: S.map((_, k) => 'display: block; height: 4px; border-radius: 2px; transition: all .6s {E}; width: ' + (k === i ? 28 : 8) + 'px; background: ' + (k === i ? '#F4F1EA' : 'rgba(244,241,234,.35)')),
      next: () => this.setState({{ i: last ? 0 : i + 1 }}), nextLabel: last ? 'Begin' : 'Next', skip: () => this.setState({{ i: S.length - 1 }})
    }};
  }}
}}'''
page('PWelcome.dc.html','Premium · Welcome',390,844,wel,ws)

# ===================== SEARCH =====================
IDX=[('Snow leopard','Panthera uncia','mammals','Mammal',1,'PSpecies.dc.html'),('Siberian ibex','Capra sibirica','mammals','Mammal',1,'PSpecies.dc.html'),('Blue sheep','Pseudois nayaur','mammals','Mammal',1,'PSpecies.dc.html'),('Long-tailed marmot','Marmota caudata','mammals','Mammal',1,'PSpecies.dc.html'),("Royle's pika",'Ochotona roylei','mammals','Mammal',1,'PSpecies.dc.html'),
     ('Himalayan Snowcock','khirz','birds','Bird',1,'PSpecies.dc.html'),('Golden Eagle','bospur','birds','Bird',1,'PSpecies.dc.html'),('Bearded Vulture','yirgot','birds','Bird',1,'PSpecies.dc.html'),('Alpine Chough','qarga','birds','Bird',1,'PSpecies.dc.html'),('Red-billed Chough','qarga','birds','Bird',1,'PSpecies.dc.html'),('Wallcreeper','Tichodroma muraria','birds','Bird',1,'PSpecies.dc.html'),
     ('Edelweiss','Leontopodium ochroleucum','plants','Plant',1,'PSpecies.dc.html'),('Juniper','Juniperus excelsa','plants','Plant',1,'PSpecies.dc.html'),
     ('Pyrite','FeS2 · detrital','rocks','Mineral',1,'PStone.dc.html'),('Gold','placer gold','rocks','Mineral',1,'PStone.dc.html'),('Andalusite','mineral','rocks','Mineral',1,'PStone.dc.html'),
     ('Khurdopin Glacier','surge-type glacier','places','Glacier',1,'PPlace.dc.html'),('Shimshal Pass','4,7xx m pass','places','Pass',1,'PPlace.dc.html'),('Shimshal Pamir lakes','lake','places','Lake',1,'PPlace.dc.html')]
IDX=[x if x[0]!='Shimshal Pass' else ('Shimshal Pass','pass to the Pamir','places','Pass',1,'PPlace.dc.html') for x in IDX]
import json as _j
srch=f'''<div class="p" style="width:390px;height:844px">
  <header style="padding:58px 16px 0">
    <div style="display:flex;align-items:center;gap:10px">{backbtn('PHome.dc.html','Back')}<span class="d" style="font-size:30px">Search</span></div>
    <div style="position:relative;margin-top:16px">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="var(--soft)" stroke-width="1.6" style="position:absolute;left:16px;top:17px" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>
      <input class="search" type="search" value="{{{{q}}}}" onInput="{{{{onQ}}}}" placeholder="Try ‘qarga’, ‘glacier’ or ‘eagle’" aria-label="Search the atlas">
    </div>
    <div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap">
      <sc-for list="{{{{chips}}}}" as="c" hint-placeholder-count="4"><button onClick="{{{{c.pick}}}}" style="{{{{c.style}}}}">{{{{c.label}}}}</button></sc-for>
    </div>
  </header>
  <div style="padding:18px 16px 0">
    <div class="lab" style="color:var(--soft)">{{{{countLine}}}}</div>
    <div class="card" style="margin-top:10px;overflow:hidden">
      <sc-for list="{{{{results}}}}" as="r" hint-placeholder-count="6">
        <a href="{{{{r.href}}}}" style="display:flex;align-items:center;gap:12px;padding:13px 16px;border-bottom:1px solid var(--hair);text-decoration:none;animation:fade .4s ease-out both">
          <span style="{{{{r.dot}}}}"></span>
          <span style="flex:1;min-width:0"><span class="d" style="display:block;font-size:18px">{{{{r.name}}}}</span><span style="font-size:12px;color:var(--soft)">{{{{r.sub}}}}</span></span>
          <span class="lab" style="color:var(--soft)">{{{{r.kind}}}}</span>
        </a>
      </sc-for>
      <sc-if value="{{{{none}}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="padding:22px 18px"><div class="d" style="font-size:20px">Nothing yet for “{{{{q}}}}”.</div><div style="font-size:14px;color:var(--soft);margin-top:6px;line-height:1.45">It may not be recorded in Shimshal. If you know it from here, you can tell us and we'll check.</div></div>
      </sc-if>
    </div>
  </div>
</div>
'''
idx=_j.dumps([dict(name=a,sub=b,key=c,kind=d,href=f) for a,b,c,d,e,f in IDX])
srs=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ q: '' }}; }}
  renderVals() {{
    const X = {idx};
    const q = this.state.q.trim().toLowerCase();
    const hits = q ? X.filter((x) => (x.name + ' ' + x.sub + ' ' + x.kind).toLowerCase().includes(q)) : X.slice(0, 7);
    return {{
      q: this.state.q, onQ: (e) => this.setState({{ q: e.target.value }}),
      chips: ['qarga', 'glacier', 'eagle', 'mineral'].map((c) => ({{ label: c, pick: () => this.setState({{ q: c }}), style: 'height: 34px; padding: 0 14px; border-radius: 17px; cursor: pointer; font: 500 14px Figtree, sans-serif; ' + (q === c ? 'background: var(--ink); color: var(--bg); border: 1px solid var(--ink)' : 'background: transparent; color: var(--ink); border: 1px solid var(--hair)') }})),
      countLine: q ? hits.length + (hits.length === 1 ? ' match' : ' matches') : 'Recently viewed',
      results: hits.map((h) => ({{ ...h, dot: 'flex-shrink: 0; width: 8px; height: 8px; border-radius: 4px; background: var(--' + h.key + ')' }})),
      none: q && hits.length === 0
    }};
  }}
}}'''
page('PSearch.dc.html','Premium · Search (type to filter)',390,844,srch,srs)

# ===================== PLACE: Khurdopin =====================
BEAC=[(20,130),(52,118),(80,124),(108,104),(138,110),(166,92),(196,98),(224,80),(252,86),(282,66),(306,72)]
pl=f'''<div class="p" style="width:390px;height:1580px">
  <div style="position:relative;height:520px;overflow:hidden">
    <img src="{I['a15']}" alt="Satellite view, August 2015" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
    <img src="{I['a17']}" alt="Satellite view, May 2017" style="{{{{img17}}}}">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.5),rgba(8,12,12,0) 25%,rgba(8,12,12,0) 60%,rgba(8,12,12,.8))"></span>
    <div style="position:absolute;left:20px;right:20px;top:54px;display:flex;justify-content:space-between;align-items:center">{backbtn('PHome.dc.html','Back',True)}<span class="glass lab" style="padding:8px 12px;border-radius:14px;color:var(--ink)">{{{{yearLabel}}}}</span></div>
    <div style="position:absolute;left:24px;right:24px;bottom:88px;color:#fff">
      <div class="lab" style="opacity:.9;display:flex;gap:8px;align-items:center"><span style="width:6px;height:6px;border-radius:3px;background:#7FC8D4"></span>Glacier · zone 5</div>
      <div class="d" style="font-size:50px;line-height:.95;margin-top:8px">Khurdopin<br><span class="di">Glacier</span></div>
    </div>
    <div class="glass" style="position:absolute;left:16px;right:16px;bottom:16px;height:54px;border-radius:27px;display:flex;align-items:center;gap:10px;padding:0 16px">
      <span class="lab" style="color:var(--ink)">2015</span><input class="climb" type="range" min="0" max="100" value="{{{{mix}}}}" onInput="{{{{onMix}}}}" aria-label="Fade from 2015 to 2017" style="flex:1"><span class="lab" style="color:var(--ink)">2017</span>
    </div>
  </div>
  <div style="padding:16px 24px 0;display:flex;justify-content:space-between;font-size:11px;color:var(--soft)"><span>NASA ASTER · 20 Aug 2015 / 21 May 2017 · public domain</span></div>
  <div style="padding:12px 24px 0">
    <div style="display:flex;justify-content:space-between;align-items:center">{trust(1)}<span style="font-size:13px;color:var(--soft)">Surge-type, debris-covered</span></div>
    <div class="hair" style="margin:16px 0"></div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">{fact('Area','~190 km²')}{fact('Flows','North')}{fact('Surges','~20 yrs')}</div>
    <p style="font-size:16px;line-height:1.6;margin:20px 0 0">Every couple of decades, Khurdopin wakes up. Its tongue pushes into the valley and can block the Virjerab River, filling a lake behind the ice. In 2017 the lake drained by early August.</p>
  </div>
  <section style="padding:24px 16px 0">
    <div class="card" style="padding:20px">
      <div class="d" style="font-size:24px">The surges</div>
      <div style="position:relative;margin-top:18px;height:70px">
        <div style="position:absolute;left:0;right:0;top:20px;height:1px;background:var(--hair)"></div>
        {''.join(f'<div style="position:absolute;left:{x}%;top:0;transform:translateX(-50%);text-align:center;{up(i,.2)}"><span style="display:block;width:10px;height:10px;margin:15px auto 0;border-radius:5px;background:var(--places);box-shadow:0 0 0 4px var(--card)"></span><span class="d" style="display:block;font-size:17px;margin-top:8px">{y}</span></div>' for i,(x,y) in enumerate([(6,'1800s'),(40,'1979'),(68,'1999'),(94,'2017')]))}
      </div>
      <p style="margin:12px 0 0;font-size:14px;line-height:1.5;color:var(--soft)">Surges are documented since the late 1800s. Return period about 20 years.</p>
    </div>
    <div class="card" style="padding:20px;margin-top:12px;background:#10171A;color:#EEF0EC;position:relative;overflow:hidden">
      <div class="lab" style="color:#E3B98C">A story from the valley · local knowledge</div>
      <div class="d" style="font-size:28px;line-height:1.08;margin-top:8px">When the lake broke, the mountains lit up.</div>
      <p style="font-size:15px;line-height:1.55;margin:10px 0 0;color:#C9D0CC">To warn people downstream, villagers of Pasu and Shimshal kept more than 30 beacon posts along 90 km of the gorge. One fire lit the next. Today mobile phones do the job, where there is signal.</p>
      <svg width="322" height="150" viewBox="0 0 322 150" style="display:block;margin-top:14px" aria-hidden="true">
        <path d="M0 150 L20 130 L52 118 L80 124 L108 104 L138 110 L166 92 L196 98 L224 80 L252 86 L282 66 L306 72 L322 60 L322 150 Z" fill="#1A2428"></path>
        <g class="{{{{litCls}}}}">{''.join(f'<g class="bc" style="transition:opacity .5s ease {i*0.22:.2f}s;--d:{i*0.22+0.5:.2f}s"><circle cx="{x}" cy="{y}" r="10" fill="#E39A4F" opacity=".25"></circle><circle cx="{x}" cy="{y}" r="3.5" fill="#FFC47A"></circle></g>' for i,(x,y) in enumerate(BEAC))}</g>
      </svg>
      <button onClick="{{{{light}}}}" style="margin-top:12px;height:48px;padding:0 20px;border-radius:24px;border:1px solid rgba(238,240,236,.3);background:transparent;color:#EEF0EC;font:600 15px Figtree,sans-serif;cursor:pointer">{{{{lightLabel}}}}</button>
      <div style="font-size:11px;color:#8E9894;margin-top:10px">Iturrizaga 2005, as cited in the literature · community knowledge (L3)</div>
    </div>
    <div class="card" style="margin-top:12px;overflow:hidden">
      <img src="{I['k1925']}" alt="Black and white photograph of Khurdopin Glacier, 1925" style="display:block;width:100%;height:180px;object-fit:cover;filter:sepia(.25)">
      <div style="padding:14px 18px 16px"><div class="lab" style="color:var(--soft)">1925</div><div class="d" style="font-size:19px;margin-top:4px">A century ago, photographed by the Visser expedition.</div><div style="font-size:11px;color:var(--soft);margin-top:6px">Ph. C. &amp; J. Visser · Nationaal Archief · CC0</div></div>
    </div>
  </section>
</div>
'''
pls=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ mix: 100, lit: false }}; }}
  renderVals() {{
    const s = this.state;
    return {{
      mix: s.mix, onMix: (e) => this.setState({{ mix: Number(e.target.value) }}),
      img17: 'position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: ' + (s.mix / 100),
      yearLabel: s.mix > 50 ? 'May 2017 · lake forming' : 'August 2015 · quiet',
      litCls: s.lit ? 'lit' : 'unlit',
      light: () => this.setState({{ lit: !s.lit }}), lightLabel: s.lit ? 'Put them out' : 'Light the beacons'
    }};
  }}
}}'''
page('PPlace.dc.html','Premium · Place: Khurdopin Glacier',390,1580,pl,pls)

# ===================== STONE: Pyrite vs gold =====================
MOHS=[(1,'Talc'),(2,'Gypsum'),(3,'Calcite'),(4,'Fluorite'),(5,'Apatite'),(6,'Orthoclase'),(7,'Quartz'),(8,'Topaz'),(9,'Corundum'),(10,'Diamond')]
st=f'''<div class="p" style="width:390px;height:1220px">
  <div style="position:relative;height:470px;overflow:hidden;background:#0C100F">
    <img src="{{{{m.img}}}}" alt="{{{{m.alt}}}}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:settle 2.4s {E} both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,12,.45),rgba(8,12,12,0) 28%,rgba(8,12,12,0) 58%,rgba(8,12,12,.82))"></span><span class="grain"></span>
    <div style="position:absolute;left:20px;right:20px;top:54px;display:flex;justify-content:space-between">{backbtn('PHome.dc.html','Back',True)}
      <div role="radiogroup" aria-label="Compare" class="glass" style="display:flex;padding:4px;border-radius:24px"><sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="2"><button role="radio" aria-checked="{{{{t.on}}}}" onClick="{{{{t.pick}}}}" style="{{{{t.style}}}}">{{{{t.label}}}}</button></sc-for></div></div>
    <div style="position:absolute;left:24px;right:24px;bottom:26px;color:#fff">
      <div class="lab" style="opacity:.9;display:flex;gap:8px;align-items:center"><span style="width:6px;height:6px;border-radius:3px;background:#E897AB"></span>{{{{m.kicker}}}}</div>
      <div class="d" style="font-size:52px;line-height:.95;margin-top:8px">{{{{m.name}}}}</div>
      <div class="di" style="font-size:18px;margin-top:6px;opacity:.9">{{{{m.formula}}}}</div>
    </div>
    <span style="position:absolute;right:16px;top:110px;font-size:10px;color:#fff;opacity:.7">{{{{m.credit}}}}</span>
  </div>
  <div style="padding:20px 24px 0">
    <div style="display:flex;justify-content:space-between;align-items:center">{trust(1)}<span style="font-size:13px;color:var(--soft)">In river gravels of the valley</span></div>
    <div class="hair" style="margin:16px 0"></div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
      <div><div class="lab" style="color:var(--soft)">Colour</div><div class="d" style="font-size:20px;margin-top:4px">{{{{m.colour}}}}</div></div>
      <div><div class="lab" style="color:var(--soft)">Lustre</div><div class="d" style="font-size:20px;margin-top:4px">Metallic</div></div>
    </div>
  </div>
  <section style="padding:22px 16px 0">
    <div class="card" style="padding:20px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="d" style="font-size:24px">How hard is it?</span><span class="d" style="font-size:28px;color:var(--rocks)">{{{{m.mohsLabel}}}}</span></div>
      <div style="position:relative;margin-top:22px;height:56px">
        <div style="position:absolute;left:0;right:0;top:14px;height:6px;border-radius:3px;background:linear-gradient(90deg,var(--mist),var(--rocks))"></div>
        {''.join(f'<span style="position:absolute;left:{(n-1)/9*100:.1f}%;top:28px;transform:translateX(-50%);font-size:10px;color:var(--soft)">{n}</span>' for n,_ in MOHS)}
        <div style="{{{{m.pin}}}}"><span style="display:block;width:22px;height:22px;border-radius:11px;background:var(--card);border:2px solid var(--rocks);box-shadow:0 4px 12px rgba(0,0,0,.2)"></span></div>
      </div>
      <p style="margin:6px 0 0;font-size:15px;line-height:1.5;color:var(--soft)">{{{{m.hardText}}}}</p>
    </div>
    <div class="card" style="padding:20px;margin-top:12px">
      <div class="lab" style="color:var(--goldText)">Gold or fool's gold?</div>
      <div class="d" style="font-size:24px;line-height:1.15;margin-top:6px">Hardness tells them apart.</div>
      <p style="margin:8px 0 0;font-size:15px;line-height:1.55">Gold is soft (2.5–3) and pyrite is hard (6.5). Gold is a richer yellow; pyrite is a pale brass. Switch between them at the top to compare.</p>
      <p style="margin:10px 0 0;font-size:15px;line-height:1.55">In Shimshal, scientists found that some tiny grains of pyrite in the river gravels actually carry gold inside them.</p>
    </div>
    <div class="card" style="padding:18px 20px;margin-top:12px;display:flex;gap:14px;align-items:flex-start">
      <span style="flex-shrink:0;width:40px;height:40px;border-radius:20px;background:var(--mist);display:flex;align-items:center;justify-content:center;color:var(--juniper)" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"></circle><path d="M12 8v5M12 16h.01"></path></svg></span>
      <span style="font-size:14px;line-height:1.5;color:var(--soft)"><span class="d" style="display:block;font-size:19px;color:var(--ink)">What we don't say</span>The atlas describes what is here. It does not estimate amounts or value.</span>
    </div>
  </section>
</div>
'''
sts=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ k: 'pyrite' }}; }}
  renderVals() {{
    const M = {{
      pyrite: {{ label: 'Pyrite', name: 'Pyrite', kicker: 'Mineral · detrital', formula: 'FeS₂', img: '{I['pyrite']}', alt: 'Shiny cubes of pyrite', credit: 'Ivar Leidus · CC BY-SA 4.0 · not from Shimshal', colour: 'Pale brass yellow', mohs: 6.5, mohsLabel: '6.5', hardText: 'Between orthoclase (6) and quartz (7) on the Mohs scale. A hard mineral.' }},
      gold: {{ label: 'Gold', name: 'Gold', kicker: 'Mineral · placer', formula: 'Au', img: '{I['gold']}', alt: 'A gold nugget', credit: 'Alchemist-hp · CC BY-SA 3.0 de · not from Shimshal', colour: 'Yellow', mohs: 2.75, mohsLabel: '2.5–3', hardText: 'Close to calcite (3) on the Mohs scale. One of the softer minerals.' }}
    }};
    const m = M[this.state.k];
    return {{
      m: {{ ...m, pin: 'position: absolute; top: 6px; left: calc(' + ((m.mohs - 1) / 9 * 100) + '% - 11px); transition: left 1s {E}' }},
      tabs: Object.keys(M).map((k) => ({{ label: M[k].label, on: this.state.k === k ? 'true' : 'false', pick: () => this.setState({{ k }}),
        style: 'height: 36px; padding: 0 14px; border-radius: 18px; border: 0; cursor: pointer; font: 600 13px Figtree, sans-serif; transition: all .4s {E}; ' + (this.state.k === k ? 'background: #131819; color: #F4F1EA' : 'background: transparent; color: #131819') }}))
    }};
  }}
}}'''
page('PStone.dc.html','Premium · Stone: pyrite or gold?',390,1220,st,sts)

# ===================== MAP (schematic zones) =====================
ZN=[('Z1','Village and fields','Shimshal village and its irrigated fields, about 300 hectares at roughly 3,000–3,300 m. One crop a year.',111,214,'places'),
    ('Z2','Shimshal Valley','The river valley from the Hunza confluence upstream past the village to the glacier snouts.',60,196,'plants'),
    ('Z3','Shimshal Pamir','The high summer pastures, the Shimshal Pass and its lakes, and the herders’ settlements.',262,92,'birds'),
    ('Z4','Grazing lands beyond','Traditional pastures outside the valley and the Pamir, some near the border. Edges need local checking.',318,176,'mammals'),
    ('Z5','Mountains and glaciers','Ice and rock whose meltwater reaches the valley: Khurdopin, Virjerab, Yazghil and more.',190,300,'rocks')]
mp=f'''<div class="p" style="width:390px;height:844px">
  <header style="padding:58px 20px 0;display:flex;justify-content:space-between;align-items:flex-end">
    <div><div class="lab" style="color:var(--soft)">Map</div><div class="d" style="font-size:36px;line-height:1;margin-top:6px">The five zones</div></div>
    <span style="font-size:11px;color:var(--soft);text-align:right">Schematic<br>not to scale</span>
  </header>
  <div class="contour" style="position:relative;margin:16px 16px 0;height:380px;border-radius:28px;background-color:var(--mist);overflow:hidden;box-shadow:inset 0 0 0 1px var(--hair)">
    <svg width="358" height="380" viewBox="0 0 358 380" style="position:absolute;inset:0" aria-hidden="true">
      <path d="M150 300 C170 260 210 250 240 290 C270 330 210 370 170 350 Z M250 250 C280 230 330 240 340 290 C330 330 280 320 260 300 Z" fill="var(--rocks)" opacity="{{{{o.Z5}}}}" style="transition:opacity .5s"></path>
      <path d="M230 60 C270 30 330 50 340 100 C340 140 290 150 250 130 C220 110 210 80 230 60 Z" fill="var(--birds)" opacity="{{{{o.Z3}}}}" style="transition:opacity .5s"></path>
      <path d="M300 150 C330 140 356 160 356 200 C350 240 320 230 300 210 Z M200 20 C230 0 260 10 250 40 C230 50 210 45 200 20 Z" fill="var(--mammals)" opacity="{{{{o.Z4}}}}" style="transition:opacity .5s"></path>
      <path d="M0 200 C40 180 80 210 120 205 C170 198 200 170 240 160 C270 150 300 170 320 160 L322 190 C290 200 270 185 240 192 C200 200 170 230 120 236 C80 240 40 222 0 232 Z" fill="var(--plants)" opacity="{{{{o.Z2}}}}" style="transition:opacity .5s"></path>
      <path d="M0 216 C40 200 80 226 120 220 C170 212 200 182 240 175 C270 168 300 178 322 172" fill="none" stroke="#5E9BB8" stroke-width="2.5" stroke-linecap="round"></path>
      <circle cx="111" cy="214" r="16" fill="var(--places)" opacity="{{{{o.Z1}}}}" style="transition:opacity .5s"></circle>
      <circle cx="111" cy="214" r="4" fill="#FFFFFF"></circle>
      <text x="111" y="248" text-anchor="middle" font-size="10" letter-spacing="1.4" fill="var(--ink)" font-family="Figtree">SHIMSHAL</text>
      <text x="8" y="194" font-size="9" letter-spacing="1.2" fill="var(--soft)" font-family="Figtree">TO HUNZA</text>
    </svg>
    <sc-for list="{{{{zones}}}}" as="z" hint-placeholder-count="5"><button onClick="{{{{z.pick}}}}" aria-label="{{{{z.aria}}}}" style="{{{{z.style}}}}">{{{{z.id}}}}</button></sc-for>
  </div>
  <div class="card" style="margin:14px 16px 0;padding:18px 20px;animation:up .5s {E} both">
    <div style="display:flex;justify-content:space-between;align-items:center"><span class="lab" style="{{{{zoneLabStyle}}}}">Zone {{{{cur.n}}}}</span><a href="PBrowse.dc.html" style="font-size:13px;font-weight:600;color:var(--juniper);text-decoration:none">See what lives here ›</a></div>
    <div class="d" style="font-size:26px;margin-top:6px">{{{{cur.name}}}}</div>
    <p style="margin:6px 0 0;font-size:14px;line-height:1.5;color:var(--soft)">{{{{cur.text}}}}</p>
  </div>
  {nav('Map')}
</div>
'''
mps=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ z: 'Z1' }}; }}
  renderVals() {{
    const Z = {_j.dumps([dict(id=a,name=b,text=c,x=d,y=e,key=f) for a,b,c,d,e,f in ZN])};
    const cur = Z.find((z) => z.id === this.state.z), o = {{}};
    Z.forEach((z) => {{ o[z.id] = z.id === this.state.z ? 0.55 : 0.16; }});
    return {{
      o, cur: {{ ...cur, n: cur.id.slice(1) }},
      zoneLabStyle: 'color: var(--' + cur.key + ')',
      zones: Z.map((z) => ({{ id: z.id, aria: 'Zone ' + z.id.slice(1) + ', ' + z.name, pick: () => this.setState({{ z: z.id }}),
        style: 'position: absolute; left: ' + (z.x - 22) + 'px; top: ' + (z.y - 22) + 'px; width: 44px; height: 44px; border-radius: 22px; cursor: pointer; font: 700 12px Figtree, sans-serif; transition: all .4s {E}; ' + (z.id === this.state.z ? 'background: var(--ink); color: var(--bg); border: 0; transform: scale(1.08); box-shadow: 0 8px 20px rgba(0,0,0,.25)' : 'background: var(--card); color: var(--ink); border: 1px solid var(--hair)') }}))
    }};
  }}
}}'''
page('PMap.dc.html','Premium · Map of the five zones',390,844,mp,mps)

# ===================== LEARN =====================
WORDS=[('khirz','Himalayan Snowcock',I['snowcock'],'“ram chukor”'),('bospur','Golden Eagle',I['eagle'],None),('yirgot','Bearded Vulture',None,None),('qarga','chough',None,'kind not named')]
LESS=[('Why glaciers surge','4 min · story',I['a17'],'PPlace.dc.html'),("Gold or fool's gold?",'2 min · compare',I['pyrite'],'PStone.dc.html'),('Reading the trust mark','1 min · basics',I['autumn'],'PWelcome.dc.html')]
ln=f'''<div class="p" style="width:390px;height:1170px">
  <header style="padding:58px 20px 0"><div class="lab" style="color:var(--soft)">Learn</div><div class="d" style="font-size:40px;line-height:1;margin-top:6px">A little each day.</div>
    <div style="display:flex;gap:8px;margin-top:14px" aria-label="This week">{''.join(f'<span style="display:flex;flex-direction:column;align-items:center;gap:6px;flex:1"><span style="width:100%;height:4px;border-radius:2px;background:{"var(--gold)" if i in (0,1,4) else "var(--hair)"}"></span><span style="font-size:11px;color:var(--soft)">{d}</span></span>' for i,d in enumerate('MTWTFSS'))}</div>
    <div style="font-size:13px;color:var(--soft);margin-top:8px">Three days this week. Rest days are part of it.</div>
  </header>
  <section style="padding:22px 16px 0">
    <div style="display:flex;justify-content:space-between;align-items:baseline;padding:0 4px"><span class="d" style="font-size:24px">Wakhi words</span><span class="lab" style="color:var(--soft)">{{{{wPos}}}}</span></div>
    <button onClick="{{{{flip}}}}" aria-label="Flip card" style="display:block;width:100%;margin-top:12px;height:230px;border:0;padding:0;background:transparent;cursor:pointer;perspective:1200px">
      <span style="{{{{inner}}}}">
        <span style="position:absolute;inset:0;border-radius:28px;background:#131819;color:#F4F1EA;backface-visibility:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:var(--sh);overflow:hidden"><span class="grain"></span><span class="lab" style="color:#E3B98C">Wakhi · 1995 Shimshal list</span><span class="d" style="font-size:60px;margin-top:10px">{{{{w.word}}}}</span><span style="font-size:13px;opacity:.7;margin-top:10px">Tap to turn</span></span>
        <span style="position:absolute;inset:0;border-radius:28px;background:var(--card);backface-visibility:hidden;transform:rotateY(180deg);display:flex;align-items:center;gap:16px;padding:18px;box-shadow:var(--sh);text-align:left;color:var(--ink)">
          <span style="{{{{w.picStyle}}}}"></span>
          <span><span class="d" style="display:block;font-size:30px;line-height:1">{{{{w.en}}}}</span><span style="display:block;font-size:13px;color:var(--soft);margin-top:8px">{{{{w.note}}}}</span><span style="display:block;font-size:12px;color:var(--goldText);margin-top:8px;font-weight:600">To be confirmed by Wakhi speakers</span></span>
        </span>
      </span>
    </button>
    <div style="display:flex;justify-content:center;gap:10px;margin-top:12px"><button onClick="{{{{prevW}}}}" aria-label="Previous word" style="width:44px;height:44px;border-radius:22px;border:1px solid var(--hair);background:transparent;color:var(--ink);cursor:pointer">‹</button><button onClick="{{{{nextW}}}}" aria-label="Next word" style="width:44px;height:44px;border-radius:22px;border:1px solid var(--hair);background:transparent;color:var(--ink);cursor:pointer">›</button></div>
  </section>
  <section style="padding:22px 16px 0">
    <a href="PQuiz.dc.html" class="tap" style="position:relative;display:block;height:150px;border-radius:26px;overflow:hidden;text-decoration:none;box-shadow:var(--sh)">
      <img src="{I['marmot']}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"><span style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,12,12,.8),rgba(8,12,12,.1))"></span><span class="grain"></span>
      <span style="position:absolute;left:20px;top:22px;color:#fff"><span class="lab" style="color:#E3B98C">Daily guess · 1 minute</span><span class="d" style="display:block;font-size:28px;line-height:1.05;margin-top:8px">Who is this?</span></span>
    </a>
    <div class="d" style="font-size:24px;margin:24px 4px 0">Short stories</div>
    <div style="display:flex;flex-direction:column;gap:10px;margin-top:12px">
      {''.join(f'<a href="{h}" class="card tap" style="display:flex;align-items:center;gap:14px;padding:10px;text-decoration:none;{up(i,.2)}"><img src="{im}" alt="" style="width:64px;height:64px;border-radius:16px;object-fit:cover"><span style="flex:1"><span class="d" style="display:block;font-size:19px">{t}</span><span style="font-size:12px;color:var(--soft)">{m}</span></span><span style="color:var(--soft);padding-right:8px" aria-hidden="true">›</span></a>' for i,(t,m,im,h) in enumerate(LESS))}
    </div>
  </section>
  {nav('Learn',1170)}
</div>
'''
lns=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ i: 0, flipped: false }}; }}
  renderVals() {{
    const W = {_j.dumps([dict(word=a,en=b,img=c,note=d) for a,b,c,d in WORDS])};
    const s = this.state, w = W[s.i];
    return {{
      wPos: (s.i + 1) + ' of ' + W.length,
      w: {{ ...w, note: w.note ? 'Recorded as ' + w.note : 'As recorded in 1995',
        picStyle: 'flex-shrink: 0; width: 110px; height: 150px; border-radius: 18px; background: ' + (w.img ? 'url(' + w.img + ') center / cover' : 'var(--mist)') }},
      inner: 'position: relative; display: block; width: 100%; height: 100%; transform-style: preserve-3d; transition: transform .9s {E}; transform: rotateY(' + (s.flipped ? 180 : 0) + 'deg)',
      flip: () => this.setState({{ flipped: !s.flipped }}),
      nextW: () => this.setState({{ i: (s.i + 1) % W.length, flipped: false }}),
      prevW: () => this.setState({{ i: (s.i + W.length - 1) % W.length, flipped: false }})
    }};
  }}
}}'''
page('PLearn.dc.html','Premium · Learn',390,1170,ln,lns)

# ===================== MY FINDS =====================
MET=[('Blue sheep',I['bluesheep'],'mammals'),('Siberian ibex',I['ibex'],'mammals'),('Long-tailed marmot',I['marmot'],'mammals'),('Himalayan Snowcock',I['snowcock'],'birds'),('Golden Eagle',I['eagle'],'birds'),('Wallcreeper',I['wallcreeper'],'birds'),('Edelweiss',I['edelweiss'],'plants'),('Pyrite',I['pyrite'],'rocks')]
fd=f'''<div class="p" style="width:390px;height:1060px">
  <header style="padding:58px 20px 0"><div class="lab" style="color:var(--soft)">My finds</div><div class="d" style="font-size:40px;line-height:1;margin-top:6px">Your valley, so far.</div></header>
  <section style="padding:20px 16px 0">
    <div class="card" style="padding:20px;display:grid;grid-template-columns:repeat(3,1fr);text-align:center">
      {''.join(f'<div style="{"border-left:1px solid var(--hair);" if i else ""}"><div class="d" style="font-size:36px">{n}</div><div class="lab" style="color:var(--soft);margin-top:4px">{l}</div></div>' for i,(n,l) in enumerate([('28','Met'),('2','Photos shared'),('1','Name suggested')]))}
    </div>
    <div style="display:flex;justify-content:space-between;align-items:baseline;margin:26px 4px 0"><span class="d" style="font-size:24px">Stamps</span><span style="font-size:13px;color:var(--soft)">Latest first</span></div>
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px 8px;margin-top:14px">
      {''.join(f'<a href="PSpecies.dc.html" style="display:flex;flex-direction:column;align-items:center;gap:8px;text-decoration:none;{up(i,.1)}"><span style="position:relative;width:74px;height:74px;border-radius:37px;padding:3px;background:conic-gradient(from 200deg,var(--gold),#F2D9B5,var(--gold),#8C5A23,var(--gold));box-shadow:0 6px 16px -6px rgba(0,0,0,.35)"><img src="{im}" alt="" style="width:100%;height:100%;border-radius:50%;object-fit:cover;border:2px solid var(--bg);box-sizing:border-box"><span style="position:absolute;right:-2px;bottom:2px;width:14px;height:14px;border-radius:7px;background:var(--{k});border:2px solid var(--bg)"></span></span><span style="font-size:11px;text-align:center;line-height:1.2">{n}</span></a>' for i,(n,im,k) in enumerate(MET))}
    </div>
    <div class="d" style="font-size:24px;margin:28px 4px 0">What you've given</div>
    <div class="card" style="margin-top:12px;overflow:hidden">
      {''.join(f'<div style="display:flex;align-items:center;gap:14px;padding:16px 18px;{"border-top:1px solid var(--hair);" if i else ""}"><span style="width:36px;height:36px;border-radius:18px;background:var(--mist);display:flex;align-items:center;justify-content:center;color:var(--juniper);flex-shrink:0" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="{ic}"></path></svg></span><span style="flex:1"><span style="display:block;font-size:15px;font-weight:600">{t}</span><span style="font-size:13px;color:var(--soft)">{s}</span></span><span class="lab" style="color:{c}">{st}</span></div>' for i,(t,s,st,c,ic) in enumerate([('A Wakhi name for the snow leopard','Sent 2 days ago','With reviewers','var(--goldText)','M4 6h16M4 12h10M4 18h7'),('Photo: edelweiss above the village','Added to the atlas. Thank you.','Added','var(--juniper)','M4 7h4l2-3h4l2 3h4v12H4z'),('Photo: choughs near the fields','Added to the atlas. Thank you.','Added','var(--juniper)','M4 7h4l2-3h4l2 3h4v12H4z')]))}
    </div>
    <p style="font-size:13px;color:var(--soft);line-height:1.5;margin:14px 4px 0">Everything you share is checked before it becomes part of the atlas. Places of threatened animals are never made public.</p>
  </section>
  {nav('My finds',1060)}
</div>
'''
page('PFinds.dc.html','Premium · My finds',390,1060,fd)

# ===================== DNA SHEET =====================
def sw(n,h,d,dark=False): return f'<div><span style="display:block;height:88px;border-radius:20px;background:{h};box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)"></span><div style="font-size:14px;font-weight:600;margin-top:8px">{n}</div><div style="font-size:12px;color:var(--soft)">{d} · {h}</div></div>'
dna=f'''<div class="p" style="width:1280px;height:900px;padding:56px 60px;box-sizing:border-box">
  <div style="display:grid;grid-template-columns:1.2fr 1fr;gap:56px">
    <div>
      <div class="lab" style="color:var(--goldText)">Shimshal Atlas · premium finish</div>
      <div class="d" style="font-size:64px;line-height:.98;margin-top:14px">Quiet luxury<br>for a <span class="di">wild</span> place.</div>
      <p style="font-size:17px;line-height:1.6;color:var(--soft);max-width:540px;margin:18px 0 0">The same structure and the same parts, finished like a museum catalogue: full-bleed photographs, a refined serif, hairline rules, frosted glass over images and slow, springy motion.</p>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-top:34px">
        {sw('Porcelain','#F4F1EA','paper')}{sw('Ink','#131819','text')}{sw('Juniper','#1F4A3D','actions')}{sw('Brass','#B9864F','moments')}{sw('Obsidian','#0C100F','dark mode')}
      </div>
      <div style="display:flex;gap:10px;margin-top:18px">{''.join(f'<span style="display:flex;align-items:center;gap:6px;font-size:12px;font-weight:600"><span style="width:10px;height:10px;border-radius:5px;background:var(--{k})"></span>{n}</span>' for n,k,*_ in CATS)}</div>
    </div>
    <div>
      <div class="lab" style="color:var(--soft)">Type</div>
      <div class="d" style="font-size:84px;line-height:.9;margin-top:10px">Snow<br>leopard</div>
      <div class="di" style="font-size:22px;margin-top:8px;color:var(--soft)">Panthera uncia</div>
      <div style="font-size:13px;color:var(--soft);margin-top:8px">Fraunces 400, tight tracking, italic for Latin and emphasis · Figtree for reading · small caps labels at 0.18em</div>
      <div class="hair" style="margin:26px 0"></div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
        <div class="card" style="padding:18px"><div class="lab" style="color:var(--soft)">Trust mark</div><div style="margin-top:10px;display:flex;flex-direction:column;gap:8px">{trust(1)}{trust(3)}{trust(4)}</div></div>
        <div class="card" style="padding:18px"><div class="lab" style="color:var(--soft)">Altitude strip</div><div style="margin-top:10px">{altitude(900,5500,'var(--mammals)',220,'dna')}</div></div>
        <div style="position:relative;height:120px;border-radius:24px;overflow:hidden"><img src="{I['lake']}" alt="" style="width:100%;height:100%;object-fit:cover"><span class="glass" style="position:absolute;left:12px;right:12px;bottom:12px;height:44px;border-radius:22px;display:flex;align-items:center;padding:0 16px;font-size:13px;font-weight:600">Frosted glass on photos</span></div>
        <div style="display:flex;flex-direction:column;gap:10px;justify-content:center"><span style="height:52px;border-radius:26px;background:var(--ink);color:var(--bg);display:flex;align-items:center;justify-content:center;font-weight:600">Primary</span><span style="height:52px;border-radius:26px;border:1px solid var(--hair);display:flex;align-items:center;justify-content:center;font-weight:600">Secondary</span></div>
      </div>
      <div style="display:flex;gap:18px;align-items:center;margin-top:20px">
        <span style="width:76px;height:76px;border-radius:38px;padding:3px;background:conic-gradient(from 200deg,var(--gold),#F2D9B5,var(--gold),#8C5A23,var(--gold))"><img src="{I['ibex']}" alt="" style="width:100%;height:100%;border-radius:50%;object-fit:cover;border:2px solid var(--bg);box-sizing:border-box"></span>
        <span style="font-size:14px;line-height:1.5;color:var(--soft);max-width:300px"><b style="color:var(--ink)">Brass is for moments only:</b> stamps, streaks, clue dots, the climber. Never for decoration.</span>
      </div>
    </div>
  </div>
</div>
'''
page('PDNA.dc.html','Premium · Design DNA',1280,900,dna)
