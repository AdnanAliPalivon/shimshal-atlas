import os; exec(open(os.path.join(os.path.dirname(__file__), 'theme_screens.py')).read())
EXTRA='''@keyframes stamp{0%{transform:scale(2.2) rotate(-18deg);opacity:0}60%{transform:scale(.92) rotate(-8deg);opacity:1}100%{transform:scale(1) rotate(-8deg)}}
@keyframes ring{from{stroke-dashoffset:var(--c)}}
@keyframes wiggle{0%,100%{transform:rotate(0)}25%{transform:rotate(-4deg)}75%{transform:rotate(4deg)}}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(232,131,58,.55)}100%{box-shadow:0 0 0 14px rgba(232,131,58,0)}}
@keyframes breathe{0%,100%{transform:scale(1)}50%{transform:scale(1.04)}}
input[type=range].climb{-webkit-appearance:none;appearance:none;width:100%;height:44px;background:transparent;margin:0}
input[type=range].climb::-webkit-slider-thumb{-webkit-appearance:none;width:36px;height:36px;border-radius:18px;background:var(--apricot);border:4px solid #fff;box-shadow:0 3px 10px rgba(0,0,0,.25);cursor:grab}
input[type=range].climb::-webkit-slider-runnable-track{height:8px;border-radius:4px;background:var(--line)}
input[type=range].climb::-webkit-slider-thumb{margin-top:-14px}
'''
HEAD2=HEAD.replace('@media (prefers-reduced-motion',EXTRA+'@media (prefers-reduced-motion')
def page2(fn,title,w,h,body,script='class Component extends DCLogic {\n  renderVals() { return {}; }\n}'):
    open(OUT+fn,'w').write(HEAD2.replace('TITLE',title)+body+TAIL.replace('W',str(w)).replace('H',str(h)).replace('SCRIPT',script))

def ring(pct,col,size=40,label='',num=''):
    r=size/2-4; c=2*3.14159*r
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-label="{label}"><circle cx="{size/2}" cy="{size/2}" r="{r:.1f}" fill="rgba(255,255,255,.9)" stroke="var(--line)" stroke-width="4"></circle><circle cx="{size/2}" cy="{size/2}" r="{r:.1f}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-dasharray="{c:.1f}" stroke-dashoffset="{c*(1-pct):.1f}" transform="rotate(-90 {size/2} {size/2})" style="--c:{c:.1f};animation:ring 1.2s ease-out .4s both"></circle><text x="{size/2}" y="{size/2+4}" text-anchor="middle" font-size="12" font-weight="800" fill="#1E2427" font-family="Figtree">{num}</text></svg>'
BACK=lambda href,label='Back': f'<a href="{href}" aria-label="{label}" style="width:44px;height:44px;border-radius:22px;background:var(--card);display:flex;align-items:center;justify-content:center;box-shadow:0 1px 0 var(--line)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg></a>'

# ================= HOME =================
MET={'birds':(6,84),'mammals':(4,20),'plants':(11,292),'rocks':(2,24),'places':(5,68),'reptiles':(0,6)}
def ftile(name,key,n,conf,img,href,i):
    m,t=MET[key]
    pic=f'<img src="{img}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">' if img else '<span class="contour" style="position:absolute;inset:0;background-color:var(--tint)"></span>'
    shade='linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(10,14,16,.8))' if img else 'none'
    txt='#FFFFFF' if img else 'var(--ink)'
    met=f'{m} met' if m else 'Start here'
    return f'''<a href="{href}" class="tap" style="position:relative;display:block;height:124px;border-radius:20px;overflow:hidden;text-decoration:none;animation:up .5s ease-out {0.07*i:.2f}s both">
        {pic}<span style="position:absolute;inset:0;background:{shade}"></span>
        <span style="position:absolute;right:8px;top:8px">{ring(m/t if t else 0,f"var(--{key})",34,f"{m} of {t} met",str(m))}</span>
        <span style="position:absolute;left:10px;right:8px;bottom:9px;color:{txt}"><span class="h1" style="display:block;font-size:17px;line-height:1.05">{name}</span><span style="font-size:12px;font-weight:600;opacity:.95">{met} · {n}</span></span>
      </a>'''
fhome=f'''<div class="app" style="width:390px;height:844px">
  <div style="position:relative;height:236px;overflow:hidden">
    <img src="{I['winter']}" alt="Shimshal village under snow" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:zoom 7s ease-out both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,16,.45),rgba(10,14,16,.05) 55%,var(--paper))"></span>
    <div style="position:absolute;left:20px;right:20px;top:56px;color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.5)">
      <div class="cap">Winter in Shimshal · evening</div>
      <div class="h1" style="font-size:31px;line-height:1.05;margin-top:4px">Good evening, Zahra.</div>
      <div style="font-size:15px;margin-top:6px;max-width:300px">Alpine choughs come down to the villages in winter. Look out for them.</div>
    </div>
    <span style="position:absolute;right:12px;bottom:40px;font-size:10px;color:#1E2427;opacity:.8">Shimshalee, CC BY-SA 3.0</span>
  </div>
  <sc-if value="{{{{showWelcome}}}}" hint-placeholder-val="{{{{ true }}}}">
    <div class="card" style="position:relative;margin:-26px 16px 0;padding:12px 44px 12px 14px;display:flex;gap:10px;align-items:center;animation:up .5s ease-out .3s both">
      <span style="flex-shrink:0;width:36px;height:36px;border-radius:18px;background:#FCE9DA;display:flex;align-items:center;justify-content:center" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#A4500E" stroke-width="2"><path d="M12 3c-4 5-6 8-6 11a6 6 0 0012 0c0-3-2-6-6-11z"></path></svg></span>
      <span style="font-size:14px;line-height:1.35"><b>Welcome back.</b> Your streak took a rest while you were away. It starts again whenever you do.</span>
      <button onClick="{{{{dismiss}}}}" aria-label="Dismiss" style="position:absolute;right:4px;top:4px;width:40px;height:40px;border:0;background:transparent;color:var(--soft);font-size:20px;cursor:pointer">×</button>
    </div>
  </sc-if>
  <div style="padding:16px 16px 0">
    <div style="font-size:14px;font-weight:600;color:var(--soft)">How much time do you have?</div>
    <div role="radiogroup" aria-label="Time available" style="display:flex;gap:8px;margin-top:8px">
      <sc-for list="{{{{moods}}}}" as="m" hint-placeholder-count="3"><button role="radio" aria-checked="{{{{m.on}}}}" onClick="{{{{m.pick}}}}" style="{{{{m.style}}}}">{{{{m.label}}}}</button></sc-for>
    </div>
    <a href="{{{{pick.href}}}}" class="card tap" style="margin-top:10px;display:flex;align-items:center;gap:12px;padding:10px;text-decoration:none;animation:up .35s ease-out both">
      <img src="{{{{pick.img}}}}" alt="" style="width:60px;height:60px;border-radius:16px;object-fit:cover">
      <span style="flex:1"><span class="cap" style="display:block;color:var(--apricotText)">{{{{pick.kicker}}}}</span><span class="h1" style="display:block;font-size:17px;line-height:1.15">{{{{pick.title}}}}</span></span>
      <span style="width:40px;height:40px;border-radius:20px;background:var(--apricot);color:#1E2427;display:flex;align-items:center;justify-content:center;font-weight:800;animation:pulse 1.8s ease-out infinite" aria-hidden="true">›</span>
    </a>
    <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:16px"><span class="h1" style="font-size:20px">Explore</span><span style="font-size:13px;color:var(--soft)">28 met so far</span></div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin-top:8px">
      {''.join(ftile(*c[:5],'FBrowse.dc.html' if c[1]=='mammals' else 'TBrowse.dc.html',i) for i,c in enumerate(CATS))}
    </div>
  </div>
  <nav aria-label="Main" style="position:absolute;left:0;right:0;bottom:0;height:76px;background:var(--card);border-top:1px solid var(--line);display:grid;grid-template-columns:repeat(4,1fr);padding-bottom:12px;box-sizing:border-box">
    {''.join(f'<a href="{h}" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;text-decoration:none;font-size:12px;font-weight:600;color:{"var(--juniper)" if i==0 else "var(--soft)"}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="{p}"></path></svg>{n}</a>' for i,(n,h,p) in enumerate([('Explore','FHome.dc.html','M3 11l9-7 9 7v9h-6v-6H9v6H3z'),('Map','Atlas.dc.html','M9 4l6 2 6-2v16l-6 2-6-2-6 2V6z M9 4v16 M15 6v16'),('Learn','FQuiz.dc.html','M12 3l10 5-10 5L2 8z M6 10v6c3 3 9 3 12 0v-6'),('My finds','FieldJournal.dc.html','M5 4h11l3 3v13H5z M9 9h6 M9 13h6')]))}
  </nav>
</div>
'''
fhscript=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ welcome: true, mood: 'one' }}; }}
  renderVals() {{
    const P = {{
      one: {{ label: '1 minute', kicker: 'Daily guess', title: 'Who lives in burrows and comes out by day?', img: '{I['marmot']}', href: 'FQuiz.dc.html' }},
      five: {{ label: '5 minutes', kicker: 'Meet one animal', title: 'The snow leopard: why it is so hard to see', img: '{I['leopard']}', href: 'FSpecies.dc.html' }},
      wander: {{ label: 'Just looking', kicker: 'Wander', title: 'Climb the valley and see who lives at each height', img: '{I['ibex']}', href: 'FBrowse.dc.html' }}
    }};
    const m = this.state.mood;
    return {{
      showWelcome: this.state.welcome, dismiss: () => this.setState({{ welcome: false }}),
      pick: P[m],
      moods: Object.keys(P).map((k) => ({{ label: P[k].label, on: m === k ? 'true' : 'false', pick: () => this.setState({{ mood: k }}),
        style: 'height: 38px; padding: 0 14px; border-radius: 19px; cursor: pointer; font: 600 14px Figtree, sans-serif; transition: all .2s; ' + (m === k ? 'background: var(--juniper); color: #FFFFFF; border: 1.5px solid var(--juniper)' : 'background: var(--card); color: var(--ink); border: 1.5px solid var(--line)') }}))
    }};
  }}
}}'''
page2('FHome.dc.html','Fun · Home that reads the moment',390,844,fhome,fhscript)

# ================= BROWSE (Mammals) with the valley climber =================
fbrowse=f'''<div class="app" style="width:390px;height:830px">
  <header class="contour" style="padding:56px 18px 14px;background-color:var(--tint)">
    <div style="display:flex;align-items:center;gap:10px">{BACK('FHome.dc.html','Back to Explore')}<span style="width:12px;height:12px;border-radius:6px;background:var(--mammals)"></span><span class="cap" style="color:var(--mammals)">Mammals</span><span style="margin-left:auto">{ring(4/20,'var(--mammals)',40,'4 of 20 met','4')}</span></div>
    <div class="h1" style="font-size:28px;line-height:1.05;margin-top:10px">You've met 4 of 20</div>
    <div style="font-size:14px;color:var(--soft);margin-top:4px">13 are confirmed in Shimshal.</div>
  </header>
  <section style="padding:14px 16px 0">
    <div class="card" style="padding:14px 14px 10px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="h1" style="font-size:19px">Climb the valley</span><span style="font-size:22px;font-weight:800;color:var(--mammals)">{{{{hLabel}}}}</span></div>
      <div style="font-size:14px;color:var(--soft);margin-top:2px;min-height:38px">{{{{hLine}}}}</div>
      <div style="position:relative;height:170px;margin-top:6px">
        <svg width="326" height="170" viewBox="0 0 326 170" style="position:absolute;inset:0" aria-hidden="true">
          <path d="M0 170 L40 150 L70 132 L96 140 L130 96 L150 108 L176 60 L196 74 L222 22 L240 38 L262 10 L290 46 L326 30 L326 170 Z" fill="var(--line)"></path>
          <path d="M214 34 L222 22 L232 34 Z M254 22 L262 10 L272 24 Z M170 68 L176 60 L184 70 Z" fill="#FFFFFF"></path>
          <line x1="0" y1="{170-3078/6000*160:.0f}" x2="326" y2="{170-3078/6000*160:.0f}" stroke="var(--ink)" stroke-dasharray="3 4" opacity=".5"></line>
          <text x="4" y="{170-3078/6000*160-5:.0f}" font-size="11" fill="var(--soft)" font-family="Figtree">village 3,078 m</text>
        </svg>
        <div style="{{{{bandStyle}}}}"></div>
        <div style="{{{{markerStyle}}}}" aria-hidden="true"><span style="display:block;width:22px;height:22px;border-radius:11px;background:var(--apricot);border:3px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,.3);animation:breathe 1.6s ease-in-out infinite"></span></div>
      </div>
      <input class="climb" type="range" min="0" max="6000" step="100" value="{{{{h}}}}" onInput="{{{{onClimb}}}}" aria-label="Height in metres">
      <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--soft)"><span>0 m</span><span>Ranges are for the whole species</span><span>6,000 m</span></div>
    </div>
  </section>
  <section style="padding:14px 16px 0">
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">
      <sc-for list="{{{{animals}}}}" as="a" hint-placeholder-count="5">
        <a href="FSpecies.dc.html" class="card tap" style="{{{{a.style}}}}">
          <img src="{{{{a.img}}}}" alt="" style="display:block;width:100%;height:110px;object-fit:cover">
          <span style="display:flex;flex-direction:column;gap:2px;padding:8px 10px 10px"><span class="h1" style="font-size:16px;line-height:1.1">{{{{a.name}}}}</span><span style="font-size:12px;color:var(--soft)">{{{{a.range}}}}</span><span style="font-size:12px;font-weight:700;color:var(--juniper)">{{{{a.met}}}}</span></span>
        </a>
      </sc-for>
    </div>
  </section>
</div>
'''
fbscript=f'''class Component extends DCLogic {{
  constructor(p) {{ super(p); this.state = {{ h: 3100 }}; }}
  renderVals() {{
    const h = this.state.h, y = (m) => 170 - m / 6000 * 160;
    const A = [
      {{ name: 'Snow leopard', lo: 900, hi: 5500, img: '{I['leopard']}', met: '' }},
      {{ name: 'Siberian ibex', lo: 500, hi: 5000, img: '{I['ibex']}', met: 'Met' }},
      {{ name: 'Blue sheep', lo: 1200, hi: 6000, img: '{I['bluesheep']}', met: 'Met' }},
      {{ name: 'Long-tailed marmot', lo: 1400, hi: 5500, img: '{I['marmot']}', met: 'Met' }}
    ];
    const here = A.filter((a) => h >= a.lo && h <= a.hi);
    const near = Math.abs(h - 3078) < 150;
    const line = near ? 'You are at the village. ' + here.length + ' of these animals can live at this height.'
      : here.length === 0 ? 'None of these four live this high or low. Keep climbing.'
      : here.length === 1 ? 'Only the ' + here[0].name.toLowerCase() + ' lives up here.'
      : here.length + ' of these animals can live at this height.';
    return {{
      h, hLabel: h.toLocaleString('en') + ' m', hLine: line,
      onClimb: (e) => this.setState({{ h: Number(e.target.value) }}),
      markerStyle: 'position: absolute; left: ' + (h / 6000 * 300) + 'px; top: ' + (y(h) - 11) + 'px; transition: all .15s',
      bandStyle: 'position: absolute; left: 0; right: 0; top: ' + y(h) + 'px; height: 2px; background: var(--apricot); opacity: .7; transition: top .15s',
      animals: A.map((a, i) => {{ const on = h >= a.lo && h <= a.hi; return {{ ...a, range: a.lo.toLocaleString('en') + '–' + a.hi.toLocaleString('en') + ' m', met: a.met ? 'You have met it' : 'Not met yet',
        style: 'display: block; overflow: hidden; text-decoration: none; transition: all .35s; ' + (on ? 'opacity: 1; transform: none' : 'opacity: .32; transform: scale(.95); filter: grayscale(1)') }}; }})
    }};
  }}
}}'''
page2('FBrowse.dc.html','Fun · Browse with the valley climber',390,830,fbrowse,fbscript)

# ================= SPECIES =================
fspecies=f'''<div class="{{{{cls}}}}" style="width:390px;height:1310px">
  <div style="position:relative;height:460px;overflow:hidden">
    <img src="{I['leopard']}" alt="Snow leopard walking through snow towards the camera" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%;animation:zoom 5s ease-out both">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,16,.4),rgba(10,14,16,0) 28%)"></span>
    <div style="position:absolute;left:16px;right:16px;top:54px;display:flex;justify-content:space-between">
      <a href="FBrowse.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:22px;background:rgba(255,255,255,.92);color:#1E2427;display:flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg></a>
      <button onClick="{{{{toggleDark}}}}" style="height:44px;padding:0 14px;border-radius:22px;border:0;background:rgba(255,255,255,.92);color:#1E2427;font:600 13px Figtree,sans-serif;cursor:pointer">{{{{darkLabel}}}}</button>
    </div>
    <div style="position:absolute;left:16px;top:124px;padding:6px 12px;border-radius:14px;background:rgba(255,255,255,.92);color:#1E2427;font-size:13px;font-weight:700;animation:up .5s ease-out 1s both">Tap the dots to spot the clues</div>
    <sc-for list="{{{{pins}}}}" as="p" hint-placeholder-count="2">
      <button onClick="{{{{p.tap}}}}" aria-label="{{{{p.aria}}}}" style="{{{{p.style}}}}"><span style="{{{{p.dot}}}}">{{{{p.n}}}}</span></button>
    </sc-for>
    <sc-if value="{{{{pinOpen}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="position:absolute;left:16px;right:16px;bottom:44px;padding:12px 14px;border-radius:16px;background:rgba(255,255,255,.96);color:#1E2427;font-size:15px;line-height:1.35;animation:pop .3s ease-out both"><b>Clue {{{{pinN}}}}.</b> {{{{pinText}}}}</div>
    </sc-if>
    <span style="position:absolute;right:16px;top:104px;font-size:10px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.7)">Bernard Landgraf, CC BY-SA 3.0 · reference photo, not from Shimshal</span>
  </div>
  <div class="card" style="position:relative;margin:-22px 14px 0;padding:16px 18px">
    <div style="display:flex;justify-content:space-between;align-items:center"><span class="chip" style="background:var(--tint);color:var(--mammals)"><span style="width:8px;height:8px;border-radius:4px;background:var(--mammals)"></span>Mammal</span>
      <button onClick="{{{{toggleTrust}}}}" aria-expanded="{{{{trustOpen}}}}" style="border:0;background:transparent;cursor:pointer;padding:6px 0">{trust(1)}</button></div>
    <sc-if value="{{{{trustOpen}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="margin-top:8px;padding:10px 12px;border-radius:14px;background:var(--tint);font-size:14px;line-height:1.4;animation:up .3s ease-out both"><b>How sure are we?</b> Very. A 2010 survey found its tracks, scent marks and droppings here, and local people know it well. Nobody saw the cat itself during the survey.</div>
    </sc-if>
    <div class="h1" style="font-size:34px;line-height:1;margin-top:10px">Snow leopard</div>
    <div style="font-size:15px;color:var(--soft);margin-top:4px"><i>Panthera uncia</i> · Wakhi name not yet recorded. <a href="PlayElder.dc.html" style="color:var(--juniper);font-weight:600">Do you know it?</a></div>
    <div style="display:flex;gap:10px;margin-top:14px">
      <sc-if value="{{{{notMet}}}}" hint-placeholder-val="{{{{ true }}}}">
        <button onClick="{{{{meet}}}}" style="flex:1;height:50px;border-radius:25px;border:0;background:var(--juniper);color:#FFFFFF;font:700 16px Figtree,sans-serif;cursor:pointer">I've seen signs of one</button>
      </sc-if>
      <sc-if value="{{{{met}}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="flex:1;display:flex;align-items:center;gap:12px">
          <span style="flex-shrink:0;width:64px;height:64px;border-radius:32px;border:3px solid var(--apricot);color:var(--apricotText);display:flex;align-items:center;justify-content:center;text-align:center;font:800 12px/1.1 Figtree,sans-serif;text-transform:uppercase;animation:stamp .55s cubic-bezier(.2,.9,.3,1.3) both">Met<br>No. 5</span>
          <span style="font-size:14px;line-height:1.35;animation:up .4s ease-out .3s both">Lucky you! <b>Where was it?</b> We'll keep the place private.</span>
        </div>
      </sc-if>
    </div>
  </div>

  <section style="padding:18px 16px 0">
    <div class="card" style="padding:14px 16px">
      <div style="display:flex;justify-content:space-between;align-items:center"><span class="h1" style="font-size:19px">How big is it?</span>
        <button onClick="{{{{toggleTail}}}}" aria-pressed="{{{{tail}}}}" style="height:34px;padding:0 12px;border-radius:17px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);font:600 13px Figtree,sans-serif;cursor:pointer">{{{{tailLabel}}}}</button></div>
      <svg width="326" height="160" viewBox="0 0 326 160" style="display:block;margin-top:8px" role="img" aria-label="A snow leopard is about as tall as a person's knee, and with its tail longer than a person is tall">
        <line x1="0" y1="152" x2="326" y2="152" stroke="var(--line)" stroke-width="2"></line>
        <g fill="var(--soft)" opacity=".55"><circle cx="34" cy="26" r="11"></circle><rect x="22" y="40" width="24" height="56" rx="10"></rect><rect x="23" y="88" width="9" height="64" rx="4"></rect><rect x="36" y="88" width="9" height="64" rx="4"></rect></g>
        <text x="34" y="10" text-anchor="middle" font-size="11" fill="var(--soft)" font-family="Figtree">person 1.7 m</text>
        <g fill="var(--mammals)">
          <path d="M80 152 L84 122 C84 112 92 106 104 106 L170 104 C182 104 188 110 190 118 L192 152 L184 152 L182 128 L176 130 L174 152 L166 152 L164 128 L106 128 L102 152 L94 152 L92 130 L88 152 Z"></path>
          <path d="M184 112 C190 98 200 94 208 96 C214 98 216 104 214 110 C210 116 200 118 190 118 Z"></path>
          <path d="M201 94 L204 88 L208 95 Z"></path>
          <path d="M84 116 C70 118 60 126 56 138 C54 144 58 148 64 146" fill="none" stroke="var(--mammals)" stroke-width="9" stroke-linecap="round" style="{{{{tailStyle}}}}"></path>
        </g>
        <text x="146" y="88" text-anchor="middle" font-size="11" fill="var(--soft)" font-family="Figtree">{{{{catLabel}}}}</text>
      </svg>
      <p style="margin:6px 0 0;font-size:14px;line-height:1.4">Its shoulder is about as high as your knee (56 cm), but its tail is almost as long as its body. It uses it for balance.</p>
    </div>
  </section>

  <section style="padding:14px 16px 0">
    <div class="card" style="padding:14px 16px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="h1" style="font-size:19px">How high it lives</span><span style="font-size:13px;color:var(--soft)">900–5,500 m</span></div>
      <div style="margin-top:8px">{altitude(900,5500,'var(--mammals)',326)}</div>
      <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--soft)"><span>0 m</span><span>- - Shimshal village</span><span>6,000 m</span></div>
    </div>
  </section>

  <section style="padding:14px 16px 0">
    <div class="card" style="padding:14px 16px;display:flex;gap:12px;align-items:flex-start">
      <span style="flex-shrink:0;width:40px;height:40px;border-radius:20px;background:var(--tint);display:flex;align-items:center;justify-content:center;color:var(--juniper)" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 018 0v3"></path></svg></span>
      <span><span class="h1" style="display:block;font-size:18px">Why we don't show where</span><span style="display:block;font-size:14px;line-height:1.4;margin-top:4px">Snow leopards are Vulnerable worldwide and Critically Endangered in Pakistan. Hiding their exact places keeps them safe. Everything else, we share.</span></span>
    </div>
  </section>

  <section style="padding:14px 16px 0;display:grid;grid-template-columns:1fr 1fr;gap:12px">
    <div class="card" style="padding:14px"><div style="font-size:12px;font-weight:700;color:var(--soft)">Best time to look</div><div style="font-size:16px;font-weight:700;margin-top:4px">Dawn, dusk and early evening</div></div>
    <div class="card" style="padding:14px"><div style="font-size:12px;font-weight:700;color:var(--soft)">Listen for</div><div style="font-size:16px;font-weight:700;margin-top:4px">A soft "chuff". It never roars.</div></div>
  </section>

  <section style="padding:20px 0 0 16px">
    <div class="h1" style="font-size:21px">Its neighbours on the slopes</div>
    <div style="display:flex;gap:12px;margin-top:10px;overflow:hidden">
      {''.join(f'<a href="FSpecies.dc.html" class="card tap" style="flex-shrink:0;width:150px;overflow:hidden;text-decoration:none"><img src="{im}" alt="" style="display:block;width:100%;height:96px;object-fit:cover"><span style="display:block;padding:8px 10px 10px"><span class="h1" style="display:block;font-size:16px">{n}</span><span style="font-size:12px;font-weight:700;color:var(--juniper)">{m}</span></span></a>' for n,im,m in [('Blue sheep',I['bluesheep'],'You have met it'),('Siberian ibex',I['ibex'],'You have met it'),('Long-tailed marmot',I['marmot'],'You have met it')])}
    </div>
  </section>
</div>
'''
fsscript='''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { dark: false, pin: 0, trust: false, met: false, tail: true }; }
  renderVals() {
    const s = this.state;
    const P = [
      { n: 1, x: 186, y: 270, text: 'Pale grey to cream coat with dark rosettes and spots.' },
      { n: 2, x: 140, y: 418, text: 'Very large paws, covered in fur.' }
    ];
    const open = P.find((p) => p.n === s.pin);
    return {
      cls: s.dark ? 'app dark' : 'app', darkLabel: s.dark ? 'Light mode' : 'Dark mode', toggleDark: () => this.setState({ dark: !s.dark }),
      pins: P.map((p) => ({ n: String(p.n), aria: 'Clue ' + p.n, tap: () => this.setState({ pin: s.pin === p.n ? 0 : p.n }),
        style: 'position: absolute; left: ' + (p.x - 22) + 'px; top: ' + (p.y - 22) + 'px; width: 44px; height: 44px; border: 0; background: transparent; cursor: pointer; display: flex; align-items: center; justify-content: center',
        dot: 'width: 28px; height: 28px; border-radius: 14px; border: 3px solid #FFFFFF; display: flex; align-items: center; justify-content: center; font: 800 13px Figtree, sans-serif; color: #1E2427; box-shadow: 0 2px 8px rgba(0,0,0,.35); ' + (s.pin === p.n ? 'background: #FFFFFF' : 'background: #E8833A; animation: pulse 1.8s ease-out infinite') })),
      pinOpen: !!open, pinN: open ? String(open.n) : '', pinText: open ? open.text : '',
      trustOpen: s.trust, toggleTrust: () => this.setState({ trust: !s.trust }),
      notMet: !s.met, met: s.met, meet: () => this.setState({ met: true }),
      tail: s.tail, toggleTail: () => this.setState({ tail: !s.tail }), tailLabel: s.tail ? 'Hide the tail' : 'Add the tail',
      tailStyle: 'transition: opacity .4s; opacity: ' + (s.tail ? 1 : 0),
      catLabel: s.tail ? 'snow leopard with tail, up to 2.5 m' : 'snow leopard body, up to 1.5 m'
    };
  }
}'''
page2('FSpecies.dc.html','Fun · Species page with clues, size and a met stamp',390,1310,fspecies,fsscript)

# ================= QUIZ (kind feedback, hint, try again) =================
fquiz=f'''<div class="app" style="width:390px;height:844px">
  <header style="padding:56px 16px 0;display:flex;align-items:center;gap:12px">
    {BACK('FHome.dc.html','Close')}
    <div style="flex:1;height:10px;border-radius:5px;background:var(--line);overflow:hidden" aria-hidden="true"><span style="{{{{progress}}}}"></span></div>
    <span class="chip" style="background:#FCE9DA;color:#8A3E0B">Fresh start · day 1</span>
  </header>
  <div style="padding:16px 16px 0">
    <div class="cap" style="color:var(--mammals)">Mammals · question 3 of 5</div>
    <div class="h1" style="font-size:27px;line-height:1.1;margin-top:6px">Who is this?</div>
    <div style="position:relative;margin-top:12px;border-radius:22px;overflow:hidden;height:230px">
      <img src="{I['marmot']}" alt="A large golden-brown animal lying on stony ground near a hole" style="{{{{imgFx}}}}">
      <span style="position:absolute;left:10px;bottom:8px;font-size:10px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.8)">Amit kapil, CC BY-SA 4.0 · reference photo</span>
      <sc-if value="{{{{showHint}}}}" hint-placeholder-val="{{{{ false }}}}">
        <span style="position:absolute;right:10px;top:10px;max-width:200px;padding:8px 10px;border-radius:12px;background:rgba(255,255,255,.95);color:#1E2427;font-size:13px;line-height:1.3;animation:pop .3s ease-out both"><b>Hint:</b> look at the hole behind it.</span>
      </sc-if>
      <sc-if value="{{{{right}}}}" hint-placeholder-val="{{{{ false }}}}">
        <span aria-hidden="true" style="position:absolute;left:50%;top:50%">
          {''.join(f'<span style="position:absolute;width:12px;height:12px;border-radius:6px;background:{c};--dx:{dx}px;--dy:{dy}px;animation:burst .9s ease-out both"></span>' for c,dx,dy in [('#E8833A',-120,-80),('#2E5E4E',110,-90),('#E8833A',130,40),('#2F6F96',-130,50),('#F2C744',0,-100),('#2E5E4E',-60,90),('#E8833A',70,90)])}
        </span>
      </sc-if>
    </div>
    <div style="display:flex;flex-direction:column;gap:9px;margin-top:12px">
      <sc-for list="{{{{opts}}}}" as="o" hint-placeholder-count="3"><button onClick="{{{{o.pick}}}}" style="{{{{o.style}}}}">{{{{o.label}}}}</button></sc-for>
    </div>
    <sc-if value="{{{{canHint}}}}" hint-placeholder-val="{{{{ true }}}}">
      <button onClick="{{{{hint}}}}" style="margin-top:10px;height:40px;padding:0 14px;border-radius:20px;border:0;background:transparent;color:var(--juniper);font:700 14px Figtree,sans-serif;cursor:pointer">Give me a hint</button>
    </sc-if>
    <sc-if value="{{{{feedback}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div class="card" style="margin-top:10px;padding:12px 14px;animation:pop .35s ease-out both">
        <div class="h1" style="{{{{fbTitleStyle}}}}">{{{{fbTitle}}}}</div>
        <p style="margin:4px 0 0;font-size:14px;line-height:1.4">{{{{fbText}}}}</p>
      </div>
    </sc-if>
  </div>
</div>
'''
fqscript='''class Component extends DCLogic {
  constructor(p) { super(p); this.state = { wrong: [], done: false, hint: false, last: null }; }
  renderVals() {
    const s = this.state, R = 'Long-tailed marmot';
    const O = ["Royle's pika", R, 'Siberian ibex'];
    const why = {
      "Royle's pika": 'Easy mix-up: both live among rocks. But a pika is only 17–22 cm long. This one is much bigger. Try again.',
      'Siberian ibex': 'Good guess for the slopes, but an ibex is a wild goat with big curved horns. This one has no horns. Try again.'
    };
    const base = 'height: 54px; border-radius: 18px; font: 600 17px Figtree, sans-serif; cursor: pointer; text-align: left; padding: 0 18px; transition: all .25s; ';
    return {
      opts: O.map((o) => {
        const isWrong = s.wrong.includes(o), isRight = s.done && o === R;
        return { label: o + (isRight ? '  ✓' : ''), pick: () => { if (s.done || isWrong) return; o === R ? this.setState({ done: true, last: o }) : this.setState({ wrong: [...s.wrong, o], last: o }); },
          style: base + (isRight ? 'background: #2E5E4E; color: #FFFFFF; border: 1.5px solid #2E5E4E' : isWrong ? 'background: var(--card); color: var(--soft); border: 1.5px dashed var(--line); text-decoration: line-through; animation: wiggle .3s ease-in-out 2' : s.done ? 'background: var(--card); color: var(--soft); border: 1.5px solid var(--line); opacity: .6' : 'background: var(--card); color: var(--ink); border: 1.5px solid var(--line)') };
      }),
      right: s.done, canHint: !s.done && !s.hint, showHint: s.hint && !s.done, hint: () => this.setState({ hint: true }),
      feedback: s.last !== null,
      fbTitle: s.done ? (s.wrong.length ? 'You got there. A long-tailed marmot!' : 'First try! A long-tailed marmot.') : 'Not this one',
      fbTitleStyle: 'font-size: 18px; color: ' + (s.done ? 'var(--juniper)' : 'var(--apricotText)'),
      fbText: s.done ? 'A big, box-shaped burrowing rodent with short legs and small ears. Marmots live in colonies and come out by day.' : why[s.last] || '',
      imgFx: 'width: 100%; height: 100%; object-fit: cover; ' + (s.done ? 'animation: zoom 1.2s ease-out both' : ''),
      progress: 'display: block; height: 100%; background: var(--apricot); border-radius: 5px; transition: width .5s; width: ' + (s.done ? '60%' : '40%')
    };
  }
}'''
page2('FQuiz.dc.html','Fun · Daily guess with kind feedback',390,844,fquiz,fqscript)

# ================= COMPONENT SHEET =================
def comp(title,why,demo):
    return f'''<div class="card" style="padding:16px;display:flex;flex-direction:column;gap:10px">
      <div style="min-height:86px;border-radius:16px;background:var(--paper);display:flex;align-items:center;justify-content:center;padding:12px">{demo}</div>
      <div class="h1" style="font-size:18px">{title}</div><div style="font-size:13px;line-height:1.4;color:var(--soft)">{why}</div></div>'''
C=[
 ('Moment greeting','Opens with the season and time of day, and one thing to notice right now.','<span style="text-align:left"><span class="cap" style="color:var(--soft)">Winter · evening</span><br><span class="h1" style="font-size:20px">Good evening, Zahra.</span></span>'),
 ('Time chooser','Asks how much time you have and offers something that fits, so a short visit still feels complete.','<span style="display:flex;gap:6px"><span class="chip" style="background:var(--juniper);color:#fff">1 minute</span><span class="chip" style="background:var(--card);border:1.5px solid var(--line)">5 minutes</span><span class="chip" style="background:var(--card);border:1.5px solid var(--line)">Just looking</span></span>'),
 ('Met ring','Counts what you have met, never what you have missed. Fills in the group colour.',f'<span style="display:flex;gap:12px;align-items:center">{ring(.2,"var(--mammals)",54,"4 of 20 met")}<span style="font-weight:700">4 of 20 met</span></span>'),
 ('Met stamp','Tap "I\'ve seen one" and the entry is stamped into your collection, with a warm word.','<span style="width:64px;height:64px;border-radius:32px;border:3px solid var(--apricot);color:var(--apricotText);display:flex;align-items:center;justify-content:center;text-align:center;font:800 12px/1.1 Figtree,sans-serif;text-transform:uppercase;transform:rotate(-8deg);animation:stamp .6s ease-out .4s both">Met<br>No. 5</span>'),
 ('Trust mark, explained','Tap the dots and it says in plain words how we know, and why it is fine to be unsure.',f'<span style="display:flex;flex-direction:column;gap:6px;align-items:flex-start">{trust(1)}<span style="font-size:12px;padding:6px 8px;border-radius:10px;background:var(--tint)">How sure are we? Very.</span></span>'),
 ('Valley climber','Drag up the mountain and watch who lives at each height. The village is always marked.','<span style="display:flex;flex-direction:column;align-items:center;gap:4px"><span style="font-size:20px;font-weight:800;color:var(--mammals)">3,100 m</span><span style="width:200px;height:8px;border-radius:4px;background:var(--line);position:relative"><span style="position:absolute;left:46%;top:-9px;width:26px;height:26px;border-radius:13px;background:var(--apricot);border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.25)"></span></span></span>'),
 ('Clue dots','Pulsing dots on the real photo. Tap one to learn a field mark where you can see it.','<span style="display:flex;gap:10px"><span style="width:28px;height:28px;border-radius:14px;background:#E8833A;border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.3);display:flex;align-items:center;justify-content:center;font-weight:800;animation:pulse 1.8s infinite">1</span><span style="width:28px;height:28px;border-radius:14px;background:#fff;border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.3);display:flex;align-items:center;justify-content:center;font-weight:800">2</span></span>'),
 ('Size against you','A person beside the animal, to scale. Add or hide the tail to see the surprise.','<svg width="120" height="64" viewBox="0 0 120 64" aria-hidden="true"><g fill="var(--soft)" opacity=".55"><circle cx="14" cy="9" r="6"></circle><rect x="8" y="16" width="12" height="46" rx="5"></rect></g><path d="M30 62 L32 46 C32 40 36 38 42 38 L80 37 C88 37 90 42 90 46 L92 62 Z M88 42 C92 34 98 32 102 34 C104 38 100 42 92 44 Z" fill="var(--mammals)"></path><path d="M32 42 C22 44 18 52 22 58" fill="none" stroke="var(--mammals)" stroke-width="5" stroke-linecap="round"></path></svg>'),
 ('Kind feedback','A wrong answer explains the mix-up and lets you try again. A hint is always one tap away.','<span style="font-size:14px;line-height:1.35;text-align:left"><b style="color:var(--apricotText)">Easy mix-up.</b> A pika is only 17–22 cm long. Try again.</span>'),
 ('A streak that rests','Missing a day never breaks anything. It rests, and starts again when you do.','<span class="chip" style="background:#FCE9DA;color:#8A3E0B">Fresh start · day 1</span>'),
 ('Private, and why','For threatened animals we hide exact places and say why, so the gap feels caring, not broken.','<span style="display:flex;gap:8px;align-items:center;font-size:14px;font-weight:600"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--juniper)" stroke-width="2" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 018 0v3"></path></svg>Why we don\'t show where</span>'),
 ('Ask the valley','Gaps become invitations: "Do you know its Wakhi name?" "Have a photo? Share it."','<span style="font-size:14px">Wakhi name not yet recorded. <b style="color:var(--juniper)">Do you know it?</b></span>'),
]
fcomp=f'''<div class="app" style="width:1180px;height:1180px;padding:40px 44px;box-sizing:border-box">
  <div class="cap" style="color:var(--juniper)">Same theme, now with feeling</div>
  <div class="h1" style="font-size:40px;line-height:1.05;margin-top:6px">Twelve parts that make it fun and kind</div>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:22px">{''.join(comp(*c) for c in C)}</div>
  <div class="card" style="margin-top:18px;padding:16px 20px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px">
    {''.join(f'<div><div class="h1" style="font-size:17px">{t}</div><div style="font-size:13px;line-height:1.4;color:var(--soft);margin-top:4px">{d}</div></div>' for t,d in [('Say it plainly','Short sentences, everyday words, Wakhi names beside English ones.'),('Never shame','No red crosses, no lost streaks, no "wrong!". Mix-ups are normal.'),('Celebrate small wins','A stamp, a ring that fills, a burst of colour on a right answer.'),('Invite, don\'t demand','Every gap is a question the valley can help answer.')])}
  </div>
</div>
'''
page2('FComponents.dc.html','Fun · Components and voice',1180,1180,fcomp)
