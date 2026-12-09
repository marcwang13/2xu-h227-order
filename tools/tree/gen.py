# 通用系列樹狀圖產生器：python3 gen.py cfg/<brand>.py
# 讀訂單系統 data.js → 依設定檔分組（大類 → 產品線 → 系列）→ out/<key>/index.html＋img/＋PDF
import json, os, sys, importlib.util, collections, asyncio
from PIL import Image
spec = importlib.util.spec_from_file_location('cfg', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
R = C.REPO.rstrip('/') + '/'
s = open(R + 'data.js').read(); a = s.index('window.SDR_ITEMS='); D = json.JSONDecoder().raw_decode(s[a + 17:])[0]
D = [x for x in D if getattr(C, 'keep', lambda x: True)(x)]
for x in D: x['S'] = C.series(x)
by = collections.defaultdict(list)
for x in D: by[x['S']].append(x)
OUT = f'out/{C.KEY}/'; os.makedirs(OUT + 'img', exist_ok=True)
miss = set(by) - set(C.P)
if miss: sys.exit(f'P 缺系列：{miss}')
PEND = getattr(C, 'PEND', lambda p: not p)
def sdata(name):
    v = by[name]; p = C.P[name]
    seen, imgs = set(), []
    for x in v:
        if x.get('doll') and x['style'] not in seen: seen.add(x['style']); imgs.append(x['doll'])
    for x in v:
        if x.get('doll') and x['doll'] not in imgs: imgs.append(x['doll'])
    def area(h):
        p = R + 'big/' + h + '.jpg'
        if not os.path.exists(p): return 0
        w, hh = Image.open(p).size; return w * hh
    first = [h for h in imgs if area(h) > 135 * 135] or imgs
    rest = [h for h in first if h not in imgs[:len({x['style'] for x in v})]]
    imgs = sorted(first, key=lambda h: (imgs.index(h) >= len(seen), -min(area(h), 400 * 400)))
    out = []
    for h in imgs[:4]:
        f = f'img/{h}.jpg'
        if not os.path.exists(OUT + f):
            src = R + 'big/' + h + '.jpg'
            if not os.path.exists(src): continue
            im = Image.open(src).convert('RGB'); im.thumbnail((220, 220)); im.save(OUT + f, quality=82)
        out.append(f)
    ps = [x['price'] for x in v if x.get('price') and not PEND(x['price'])]
    st = collections.OrderedDict()
    for x in v: st.setdefault(x['style'], []).append(x)
    sty = []
    for k, xs in st.items():
        h = next((x['doll'] for x in xs if x.get('doll') and os.path.exists(R + 'big/' + x['doll'] + '.jpg')), None)
        f = ''
        if h:
            f = f'img/s_{h}.jpg'
            if not os.path.exists(OUT + f):
                im = Image.open(R + 'big/' + h + '.jpg').convert('RGB'); im.thumbnail((200, 200)); im.save(OUT + f, quality=80)
        pp = sorted({x['price'] for x in xs if x.get('price') and not PEND(x['price'])})
        sty.append(dict(no=k, zh=xs[0].get('zh') or xs[0].get('en', ''), c=len(xs), p=[pp[0], pp[-1]] if pp else None, img=f, cat=xs[0].get('cat', ''), gen=xs[0].get('gen', '')))
    return dict(sty=sty, name=name, styles=len({x['style'] for x in v}), colors=len(v), fa=0,
                pmin=min(ps) if ps else None, pmax=max(ps) if ps else None, pend=sum(1 for x in v if not x.get('price') or PEND(x['price'])),
                bag=p.get('scope', 0), inmap=p.get('map', 0), role=p['role'], tag2=p.get('tag2', ''), ctx=p.get('ctx', 0), tier=p.get('tier', 0),
                pos=p['pos'], intro=p.get('intro') or C.intro(name, v), key=p.get('key') or '', img=out)
SALES = None
if getattr(C, 'SALES_BRAND', None):
    import sales; SALES = sales.summary(C.SALES_BRAND, getattr(C, 'SALES_CHAINS', ('直營',)), line_of=getattr(C, 'SALES_LINE', None))
books = []
for b in C.BOOKS:
    L = []
    for ln in b['lines']:
        names = ln.get('series') or sorted({x['S'] for x in D if ln['match'](x)}, key=lambda n: -len(by[n]))
        names = [n for n in names if n in by]
        if not names: continue
        L.append(dict(name=ln['name'], t=ln.get('t', ''), k=ln.get('k', ''), series=[sdata(n) for n in names], sales=(SALES['lines'].get(ln.get('sl', ln['name'])) if SALES else None), snote=ln.get('snote', '')))
    books.append(dict(k=b['k'], t=b['t'], sub=b['sub'], season=b.get('season', ''), col=b['col'], span=b.get('span', 0), lines=L, sales=(dict(SALES['by'].get(b['mc']) or {}, period=SALES['period'], lines=sorted([[k, v['share']] for k, v in SALES['lines'].items() if v['mc'] == b['mc'] and len([1 for x in SALES['lines'].values() if x['mc'] == b['mc']]) > 1], key=lambda z: -z[1])) if SALES and b.get('mc') else None)))
used = {n for b in books for l in b['lines'] for n in [s['name'] for s in l['series']]}
if set(by) - used: sys.exit(f'沒放進樹的系列：{set(by)-used}')
M = getattr(C, 'MAP', None)
cfg = dict(tops=[dict(name=nm, col=col, period=SALES['period'], top=SALES['by'][mc]['top'], lines=[]) for mc, nm, col in getattr(C, 'TOP_SALES', []) if SALES and mc in SALES['by']], scope=getattr(C, 'SCOPE', None), cols=C.COLS, short=getattr(C, 'SHORT', {}),
           xl=M['xl'] if M else [], yl=M['yl'] if M else [])
t = open(getattr(C,'TPL','tpl.html')).read()
for k, v in {'__TITLE__': C.TITLE, '__WM__': C.WM, '__H1__': C.H1, '__LINK__': C.LINK, '__PDF__': C.PDF,
             '__SEGHIDE__': '' if cfg['scope'] else 'hidden', '__SCOPE__': cfg['scope'] or '', '__ROOT__': C.ROOT, '__ROOTSUB__': C.ROOTSUB,
             '__MAPHIDE__': '' if M else 'hidden', '__MAPT__': M['t'] if M else '', '__MAPD__': M['d'] if M else '', '__FOOT__': C.FOOT}.items():
    assert k in t, k; t = t.replace(k, v)
t = t.replace('/*DATA*/', json.dumps(books, ensure_ascii=False)).replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False))
open(OUT + 'index.html', 'w').write(t)
from playwright.async_api import async_playwright
async def pdf():
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={'width': 1840, 'height': 1200})
        await pg.goto('file://' + os.path.abspath(OUT + 'index.html'))
        await pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(1500)
        await pg.emulate_media(media='print'); h = await pg.evaluate('document.documentElement.scrollHeight')
        await pg.pdf(path=OUT + C.PDF, width='1840px', height=f'{h+40}px', print_background=True)
        await pg.set_viewport_size({'width': 1840, 'height': min(h, 16000)}); await pg.screenshot(path=f'out/{C.KEY}_full.png', full_page=True)
        if M: await pg.locator('section.map').screenshot(path=f'out/{C.KEY}_map.png')
        await br.close(); print(C.KEY, 'series', len(used), 'h', h)
asyncio.run(pdf())
