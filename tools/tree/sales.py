# 過去一年銷售（WHL 系統）：直營 internal/data/direct_chain_sales.json＋經銷 dealer/data/chain_*_sales.json
# 依品牌×大類（APP/ACC/FTW）彙總品類佔比。row：[店, 日期, 貨號, 尺寸, 數量, 成交金額, 原價金額, ...]
import json, collections
W='/home/claude/emers-whl-system/'
SRC={'直營':W+'internal/data/direct_chain_sales.json','動力':W+'dealer/data/chain_dongli_sales.json','雷根':W+'dealer/data/chain_leigen_sales.json'}
CLS={'衣':'APP','配':'ACC','鞋':'FTW'}
def norm(mc,t):
    if mc=='APP':
        for k,v in [('PO','POLO'),('外套','外套'),('背心','背心'),('短褲','短褲'),('長褲','長褲'),('韻律褲','長褲'),('T','T恤')]:
            if k in t: return v
    if mc=='FTW' and t in ('慢跑鞋','訓練鞋'): return '運動鞋/跑鞋'
    if mc=='ACC' and '襪' in t: return '襪子'
    if mc=='ACC' and '帽' in t: return '帽子'
    if t.startswith('未分類'): return '其他'
    return t
import re
def code(i,k):
    for c in (i.get('style'),i.get('k'),k,i.get('raw')):
        if c and re.match(r'^S[A-Z0-9]{3}\d?[A-Z]',c): return c
    return ''
def summary(brand, chains=('直營',), d0='2025-12-01', d1='2026-11-30', line_of=None):
    LN=collections.defaultdict(lambda:{'amt':0,'t':collections.Counter()})
    A=collections.defaultdict(lambda:{'amt':0,'t':collections.Counter()}); per=[]
    for ch in chains:
        d=json.load(open(SRC[ch])); it=d['items']; lo,hi='9999','0000'
        for r in d['rows']:
            if not (d0<=r[1]<=d1): continue
            i=it.get(r[2])
            if not i or i.get('b')!=brand: continue
            mc=i.get('mc') or CLS.get(i.get('cls'),'其他'); t=i.get('pc') if mc=='ACC' and i.get('pc') else (i.get('t') or i.get('sc') or '其他')
            t=norm(mc,t) if ch=='雷根' or mc!='APP' else t; A[mc]['amt']+=r[5]; A[mc]['t'][t]+=r[5]; lo=min(lo,r[1]); hi=max(hi,r[1])
            if line_of:
                ln=line_of(mc,code(i,r[2]))
                if ln: LN[(mc,ln)]['amt']+=r[5]; LN[(mc,ln)]['t'][t]+=r[5]
        if hi>'0000': per.append((lo,hi))
    out={}
    for mc,a in A.items():
        out[mc]=dict(amt=a['amt'],top=[[k,0,v/a['amt']] for k,v in a['t'].most_common(6) if a['amt'] and v/a['amt']>=0.005])
    lo=min(p[0] for p in per); hi=max(p[1] for p in per)
    lines={}
    for (mc,ln),a in LN.items():
        tot=A[mc]['amt'] or 1
        lines[ln]=dict(mc=mc,share=a['amt']/tot,top=[[k,0,v/a['amt']] for k,v in a['t'].most_common(4) if a['amt'] and v/a['amt']>=0.01])
    return dict(lines=lines,period=f'{lo[:7].replace("-","/")}–{hi[:7].replace("-","/")}',by=out)
if __name__=='__main__':
    import sys; s=summary(sys.argv[1],tuple(sys.argv[2:]) or ('直營',)); print(s['period'])
    for k,v in s['by'].items(): print(k,[(a,round(p*100)) for a,_,p in v['top']])
