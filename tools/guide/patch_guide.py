# -*- coding: utf-8 -*-
"""把「下單指南」入口＋進站先跳出指南套到收單站 index.html（2026-12-21，照 DSTC 鞋類站）。
用法：python3 tools/guide/patch_guide.py <index.html> <sessionStorage 鍵前綴，例 bys>
- config.js 設 GUIDE（指南網址，相對於頁面 base）、GUIDE_TITLE（視窗標題）就會啟用；沒設 GUIDE 不影響。
- 頁首「系列樹狀圖」(#v-tree) 後面加「本次下單-下單指南」按鈕；每次進站（同一分頁一次）先跳出，按關閉或指南裡的「開始下單」回到下單頁。
- 已套過（有 v-dguide）就跳過；找不到錨點就停。
- 手機版頁首按鈕變多會超出畫面，所以 .views 在 760px 以下改成可換行。"""
import re, sys
p, key = sys.argv[1], sys.argv[2]
s = open(p, encoding='utf-8').read()
if 'v-dguide' in s:
    print(p, '已經有下單指南入口，略過'); sys.exit()
CSS = """.panel.gdp{max-width:1440px;width:96vw;height:92vh;margin:auto;display:flex;flex-direction:column;gap:10px;border-radius:10px}.gdp iframe{flex:1;width:100%;border:0;border-radius:10px;background:#f4f2ee}
@media (max-width:760px){.views{flex-wrap:wrap;row-gap:4px;border-radius:16px}.views button{flex:1 1 auto;min-width:0}}
@media (max-width:600px){.panel.gdp{width:100vw;height:94vh;padding:10px}.gdp .phead h2{font-size:17px;white-space:nowrap}.gdp .gdl{display:none}.gdp .phead [data-close]{margin-left:auto}.gdp .phead a{display:none}}
"""
JS = """
/* 2026-12-21 下單指南（config.js GUIDE＋GUIDE_TITLE）：頁首入口；每次進站（同一分頁一次）先跳出指南，按關閉才開始下單。tools/guide/patch_guide.py 套用 */
(function(){ const C=window.SDR_CONFIG||{}, G=C.GUIDE; if(!G||!document.querySelector('#v-tree')) return;
  const b=document.createElement('button'); b.type='button'; b.id='v-dguide'; b.textContent='本次下單-下單指南'; document.querySelector('#v-tree').after(b);
  const open=()=>{ document.querySelector('#overlay').innerHTML=`<div class="scrim"><div class="panel gdp" role="dialog" aria-label="下單指南"><div class="phead"><h2><span class="gdl">下單前先看：</span>${C.GUIDE_TITLE||'下單指南'}</h2><a class="btn sm" href="${G}" target="_blank" rel="noopener" style="margin-left:auto">新分頁開啟</a><button class="btn sm pri" data-close>關閉，開始下單</button></div><iframe src="${G}" title="下單指南"></iframe></div></div>`; };
  b.addEventListener('click',open);
  window.addEventListener('message',e=>{ if(e.origin===location.origin&&e.data==='guide-start') closeOverlay(); });
  if(!location.hash && !document.querySelector('#overlay').innerHTML.trim()){ let seen=0; try{ seen=sessionStorage.getItem('__KEY__-guideSeen'); sessionStorage.setItem('__KEY__-guideSeen','1'); }catch(e){} if(!seen) open(); }
})();
""".replace('__KEY__', key)
assert s.count('</style>') >= 1
i = s.index('</style>')
s = s[:i] + CSS + s[i:]
m = list(re.finditer(r"\$\('#v-tree'\)\.addEventListener\('click'[^\n]*\n", s))
if len(m) != 1:
    sys.exit(f'{p}: 找不到唯一的 #v-tree 點擊錨點（{len(m)}）')
s = s[:m[0].end()] + JS + s[m[0].end():]
if 'function closeOverlay' not in s:
    sys.exit(f'{p}: 沒有 closeOverlay()')
open(p, 'w', encoding='utf-8').write(s)
print(p, '已加下單指南入口')
