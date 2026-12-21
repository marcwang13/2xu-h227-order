# -*- coding: utf-8 -*-
"""下單指南產生器（通用版，2026-12-21，照 DESCENTE 27FW 鞋類 Main Order 指南做）。
用法：python3 tools/guide/gen.py tools/guide/cfg/<站>.py
- 系列地圖、款式圖、色數、價格帶讀該站 tree/index.html 的 const B（樹狀圖重產後要再跑這支）。
- 分級 GR、各系列下法 HOW、市場數字、專賣店重點、店型建議、送單前檢查都寫在 cfg。
- 給經銷看：不寫雙數、金額、打折、正價、賣出率，不放資料說明；店點一律寫「專賣店」；品牌端建議寫「品牌」。
- 網頁原始碼經銷看得到，cfg 裡的內部註解不會輸出。"""
import json, os, sys, html, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
cfgp = sys.argv[1]
C = runpy.run_path(cfgp)
ROOT = os.path.abspath(os.path.join(os.path.dirname(cfgp), C.get('ROOT_REL', '../../..')))
tree_html = open(os.path.join(ROOT, C['TREE'], 'index.html'), encoding='utf-8').read()
a = tree_html.index('const B=') + 8
B = json.JSONDecoder().raw_decode(tree_html[a:])[0]
IMG = C.get('IMG_PREFIX', '../tree/')
keep_line = C.get('KEEP_LINE', lambda b, l: True)
lines = []
for b in B:
    for l in b['lines']:
        if not keep_line(b, l) or not l['series']:
            continue
        ss = l['series']
        order = (C.get('ORDER') or {}).get(l['name'])
        if order:
            ss = sorted(ss, key=lambda s: order.index(s['name']) if s['name'] in order else 99)
        lines.append(dict(name=C.get('LINE_NAME', {}).get(l['name'], l['name']), t=l.get('t', ''), cat=b.get('t', ''),
                          series=[dict(name=s['name'], role=s.get('role', ''), styles=s['styles'], colors=s['colors'],
                                       pmin=s['pmin'], pmax=s['pmax'], pos=s.get('pos', ''),
                                       sty=[dict(no=y['no'], zh=y['zh'], c=y['c'], img=(IMG + y['img']) if y.get('img') else '') for y in s['sty']])
                                  for s in ss]))
NS = sum(len(l['series']) for l in lines)
NST = sum(len(s['sty']) for l in lines for s in l['series'])
all_no = {y['no'] for l in lines for s in l['series'] for y in s['sty']}
GR = C['GR']
bad = [k for k in GR if k not in all_no]
if bad:
    sys.exit(f'GR 有款號不在樹狀圖裡：{bad}')
HOW = C.get('HOW', {})
e = html.escape
acc = C.get('ACC', '#8a5a2b')
G1 = C.get('G1', '★ 必下'); G2 = C.get('G2', '☆ 建議')
n1 = sum(1 for v in GR.values() if v[0] == 1); n2 = sum(1 for v in GR.values() if v[0] == 2)
DL = C.get('DEADLINE', '')
dl_txt = f'交單截止 {DL}' if DL else '照業務通知的時間交單'
WHY, OURS, STORES, CHECK = C.get('WHY'), C.get('OURS'), C.get('STORES', []), C.get('CHECK', [])
sec = []  # (id, short, title, sub)
if WHY: sec.append(('why', '為什麼值得下', WHY['short']))
sec.append(('map', '這季有什麼', f'{len(lines)} 條產品線、{NS} 個系列'))
if OURS: sec.append(('ours', OURS.get('nav', '專賣店賣得好的'), OURS['short']))
sec.append(('pick', '怎麼下', f'<i class="gb g1">★ {n1} 款</i> <i class="gb g2">☆ {n2} 款</i>'))
sec.append(('check', '送單前檢查', '交單前看一遍'))
steps = ''.join(f'<a href="#{i}"><i>{k+1:02d}</i><b>{t}</b>{s}</a>' for k, (i, t, s) in enumerate(sec))
toc = ''.join(f'<a href="#{i}">{k+1:02d} {t}</a>' for k, (i, t, s) in enumerate(sec))
num = {i: f'{k+1:02d}' for k, (i, t, s) in enumerate(sec)}
css = open(os.path.join(HERE, 'style.css'), encoding='utf-8').read().replace('var(--brown)', 'var(--acc)').replace('--brown:#8a5a2b', f'--brown:{acc};--acc:{acc}')
if '--acc' not in css:
    css = css.replace(':root{', f':root{{--acc:{acc};', 1)
out = [f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{e(C['TITLE'])}</title>
<style>{css}
.pc img[src=""]{{display:none}}
@media (min-width:1001px){{.steps.s4{{grid-template-columns:repeat(4,1fr)}}.steps.s3{{grid-template-columns:repeat(3,1fr)}}.row3.n2{{grid-template-columns:repeat(2,1fr) 1.2fr}}.row3.n1{{grid-template-columns:1fr 1.2fr}}.pts.c3{{grid-template-columns:repeat(3,1fr)}}.pts.c2{{grid-template-columns:repeat(2,1fr)}}}}
@media print{{nav.toc{{display:none}}.bigcta,.check .bc{{display:none}}section{{break-inside:avoid-page}}body{{background:#fff}}}}
</style>
</head>
<body>
<header class="top"><div class="wrap hd">
 <div>
  <div class="wm">{e(C['WM'])}</div>
  <h1>{e(C['H1'])}</h1>
  <div class="sub">{e(C['SUB'])}・{e(dl_txt)}・EMERS WHL 整理</div>
  <div class="bigcta">
  <a class="bc go" href="{C.get('START', '../')}"><span class="ic">→</span><span><b>開始下單</b><small>{e(dl_txt)}</small></span></a>
  <a class="bc tr" href="{C.get('TREE_LINK', '../tree/')}"><span class="ic">≡</span><span><b>看完整系列樹狀圖</b><small>{NS} 個系列、{NST} 款一次看</small></span></a>
 </div>
 </div>
 <div class="steps s{len(sec)}">{steps}</div>
</div></header>
<nav class="toc"><div class="wrap">{toc}</div></nav>
<main class="wrap">
''']
if WHY:
    mk = ''.join(f'<div class="mk"><div class="n">{e(s["n"])}<small>{e(s.get("unit", ""))}</small></div><div class="l">{e(s["l"])}</div><div class="src">來源：<a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["src"])}</a></div></div>' for s in WHY['stats'])
    out.append(f'''<section id="why">
 <div class="kicker">{num['why']} WHY</div>
 <h2>{e(WHY['h2'])}</h2>
 <div class="row3 n{len(WHY['stats'])}">{mk}<div class="concl">{e(WHY['concl'])}</div></div>
</section>
''')
out.append(f'''<section id="map">
 <div class="kicker">{num['map']} SERIES MAP</div>
 <h2>這季有什麼：{len(lines)} 條產品線、{NS} 個系列、{NST} 款</h2>
 <p class="lead">{e(C.get('MAP_LEAD', '跟系列樹狀圖同一套分法。點系列可以直接跳到下面看款式。'))}</p>
 <div class="map" id="map2"></div>
</section>
''')
if OURS:
    pts = ''.join(f'<div class="pt"><div class="n">{e(n)}</div><div class="t">{e(t)}</div><div class="go">→ {e(g)}</div></div>' for n, t, g in OURS['pts'])
    out.append(f'''<section id="ours">
 <div class="kicker">{num['ours']} {OURS.get('kicker', 'BEST SELLERS')}</div>
 <h2>{e(OURS['h2'])}</h2>
 <p class="lead">{e(OURS['lead'])}</p>
 <div class="pts c{min(4, len(OURS['pts']))}">{pts}</div>
</section>
''')
st = ''.join(f'<div class="store"><h3>{e(h)}</h3><div class="who">{e(w)}</div><ul>{"".join(f"<li>{e(x)}</li>" for x in li)}</ul></div>' for h, w, li in STORES)
out.append(f'''<section id="pick">
 <div class="kicker">{num['pick']} WHAT TO ORDER</div>
 <h2>怎麼下：先下{e(G1.split()[-1])}，再加{e(G2.split()[-1])}，最後依店型挑可選</h2>
 <div class="legend"><span><i class="gb g1">{e(G1)}</i> {e(C['L1'])}</span><span><i class="gb g2">{e(G2)}</i> {e(C['L2'])}</span><span><i class="gb g3">可選</i> 依店型和客群挑</span></div>
 <div id="grades"></div>
''' + (f''' <h3 class="h3">依店型建議的組合</h3>
 <div class="stores">{st}</div>
''' if STORES else '') + '</section>\n')
ck = ''.join(f'<li>{e(x)}</li>' for x in CHECK + ([f'交單截止 {DL}。'] if DL else []))
out.append(f'''<section id="check">
 <div class="kicker">{num['check']} CHECKLIST</div>
 <div class="check">
  <div><h3>送單前檢查</h3><ul>{ck}</ul></div>
  <a class="bc go" href="{C.get('START', '../')}" style="min-width:260px"><span class="ic">→</span><span><b>開始下單</b><small>{e(dl_txt)}</small></span></a>
 </div>
</section>
</main>
''')
J = lambda x: json.dumps(x, ensure_ascii=False)
out.append(f'''<script>
const L={J(lines)};
const GR={J(GR)};
const HOW={J(HOW)};
const G1={J(G1)},G2={J(G2)};
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
const nt=n=>Number(n).toLocaleString('en-US');
const RC={{'主力':'#a63a17','長銷基本':'#1d1d1b','入門走量':'#6b7f5a','補充款':'#8a877f','高單形象':'#3b5b7a','聯名':'#7a3b6a','專業機能':'#4f6f72','新品':'#2f6f4f','潮流話題':'#9a5b16','試單觀察':'#8a877f','加購小物':'#8a877f','限定款':'#7a3b6a','生活帽款':'#6b7f5a'}};
const gOf=no=>(GR[no]||[0])[0];
const GB=g=>g===1?`<i class="gb g1">${{esc(G1)}}</i>`:g===2?`<i class="gb g2">${{esc(G2)}}</i>`:'<i class="gb g3">可選</i>';
const price=s=>s.pmin?'NT$'+nt(s.pmin)+(s.pmax!==s.pmin?'–'+nt(s.pmax):''):'';
const sid=(l,s)=>'g-'+(l+'-'+s).replace(/[^\\w\\u4e00-\\u9fff]+/g,'-');
document.getElementById('map2').innerHTML=L.map(l=>`<div class="ml"><div class="mlh"><b>${{esc(l.name)}}</b><span>${{esc(l.t)}}</span></div><div class="mss">${{l.series.map(s=>{{const c1=s.sty.filter(x=>gOf(x.no)===1).length,c2=s.sty.filter(x=>gOf(x.no)===2).length;return `<a class="ms" href="#${{sid(l.name,s.name)}}"><div class="msn">${{esc(s.name)}}</div>${{s.role?`<span class="role" style="background:${{RC[s.role]||'#8a877f'}}">${{esc(s.role)}}</span>`:''}}<div class="msm">${{s.styles}} 款${{price(s)?'・'+price(s):''}}</div><div class="msg">${{c1?`<i class="gb g1">★ ${{c1}}</i>`:''}}${{c2?`<i class="gb g2">☆ ${{c2}}</i>`:''}}${{!c1&&!c2?'<i class="gb g3">可選</i>':''}}</div></a>`;}}).join('')}}</div></div>`).join('');
document.getElementById('grades').innerHTML=L.map(l=>`<div class="lineh"><b>${{esc(l.name)}}</b><span>${{esc(l.t)}}</span></div>${{l.series.map(s=>{{const st=[...s.sty].sort((a,b)=>((gOf(a.no)||9)-(gOf(b.no)||9)));
 return `<div class="gs" id="${{sid(l.name,s.name)}}"><div class="gsi"><span class="sn">${{esc(s.name)}}</span>${{s.role?`<span class="role" style="background:${{RC[s.role]||'#8a877f'}}">${{esc(s.role)}}</span>`:''}}<div class="cnt">${{s.styles}} 款・${{s.colors}} 色${{price(s)?'・'+price(s):''}}</div><div class="how">${{esc(HOW[s.name]||s.pos||'')}}</div></div>
 <div class="strip">${{st.map(x=>{{const g=gOf(x.no);return `<div class="pc g${{g}}">${{GB(g)}}${{x.img?`<img src="${{x.img}}" alt="" loading="lazy">`:''}}<h4>${{esc(x.zh)}}</h4><div class="c">${{x.c}} 色・${{esc(x.no)}}</div>${{g?`<div class="why">${{esc(GR[x.no][1])}}</div>`:''}}</div>`;}}).join('')}}</div></div>`;}}).join('')}}`).join('');
if(window.top!==window){{document.querySelectorAll('a[href="{C.get('START', '../')}"]').forEach(a=>a.addEventListener('click',ev=>{{ev.preventDefault();parent.postMessage('guide-start',location.origin);}}));document.querySelectorAll('a[href="{C.get('TREE_LINK', '../tree/')}"]').forEach(a=>a.target='_blank');}}
</script>
</body>
</html>
''')
dst = os.path.join(ROOT, C['OUT'])
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w', encoding='utf-8').write(''.join(out))
print(f'{C["OUT"]}：{len(lines)} 線、{NS} 系列、{NST} 款，{G1} {n1}、{G2} {n2}')
