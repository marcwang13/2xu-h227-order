import json, collections
REPO='/home/claude/2xu-h227-order'; KEY='2xu-h227'
TITLE='2XU H2-27 系列樹狀圖'; WM='2XU'; H1='H2-27 系列樹狀圖'
LINK='https://marcwang13.github.io/2xu-h227-order/'; PDF='2XU_H227_系列樹狀圖.pdf'
ROOT='2XU H2-27'; ROOTSUB='正式訂貨'; COLS=2
SALES_BRAND='2XU'
FOOT='資料來源：2XU H2-27 訂貨系統，2026/12 版。品類銷售佔比＝WHL 系統專賣店 2025/12–2026/11。建議售價＝台灣建議售價（NTD）。角色標籤依專賣店品類銷售、款色數判斷，為艾盟仕內部整理，供選貨參考。'
_s=open(REPO+'/data.js').read(); _a=_s.index('window.SDR_ITEMS='); _D=json.JSONDecoder().raw_decode(_s[_a+17:])[0]
_multi=collections.defaultdict(set)
for x in _D: _multi[(x['sheet'],x['div'])].add(x['act'])
def series(x):
    k=x['sheet']+(' 配件' if x['div']=='ACC' and x['sheet'] not in ('Vectr','Fluid','Propel','Basics') else '')
    return k+(f'（{x["act"]}）' if len(_multi[(x['sheet'],x['div'])])>1 else '')
DESC={'Aero':'輕量透氣的跑步系列，短褲、背心、短袖與運動內衣，另有遮陽帽與跑步配件。','Light Speed':'跑步壓縮系列，壓縮短褲與緊身褲為主，加上背心與跑步帽。','Aero Trail':'越野跑系列，長短袖、短褲與外套。','Ignition':'保暖跑步系列，刷毛連帽與保暖壓縮。','X Core':'基礎壓縮系列，壓縮上衣與短褲、緊身褲，配件是小腿套與袖套。','Form':'女款訓練壓縮，壓縮短褲、緊身褲與運動內衣。','Force':'訓練系列，短袖、背心與袖套。','Recovery':'恢復壓縮，緊身褲、壓縮襪與小腿套。','Signature':'運動休閒系列，LOGO 短袖、長袖與帽款。','Vectr':'Vectr 機能襪，依運動分跑步與訓練款。','Fluid':'Fluid 訓練襪。','Basics':'基本款襪與小配件。','Propel':'Propel 泳鏡。'}
def intro(name,v): return DESC.get(v[0]['sheet'],'')
A=lambda acts,div:(lambda x:x['act'] in acts and x['div']==div)
BOOKS=[dict(k='app',t='服裝',sub='Apparel',season='H2-27',col='#1d1d1b',mc='APP',lines=[
   dict(name='跑步',match=A(['跑步'],'APP'),t='Aero 輕量跑步、Light Speed 壓縮、Aero Trail 越野與 Ignition 保暖。'),
   dict(name='訓練',match=A(['訓練'],'APP'),t='Form 女款壓縮與 Force 訓練系列。'),
   dict(name='團體運動・恢復・休閒',match=A(['團體運動','恢復','運動休閒'],'APP'),t='X Core 基礎壓縮、Recovery 恢復、Signature 運動休閒。'),
 ]),
 dict(k='acc',t='配件',sub='Accessories',season='H2-27',col='#c8102e',mc='ACC',lines=[
   dict(name='跑步',match=A(['跑步'],'ACC'),t='跑步帽、遮陽帽、小腿套、袖套與機能襪。'),
   dict(name='訓練・其他',match=A(['訓練','恢復','運動休閒','游泳','鐵人三項'],'ACC'),t='訓練襪、恢復壓縮襪、帽款與泳鏡。'),
 ])]
P={
'Aero':dict(role='主力',pos='款數最多的跑步線，短褲、背心是專賣店短褲類（壓縮短褲加一般短褲，約佔服裝四分之一）的主力。'),
'Light Speed':dict(role='主力',pos='壓縮長褲、短褲是 2XU 專賣店最大宗（合計約佔服裝一半），Light Speed 是跑步壓縮主力。'),
'Aero Trail':dict(role='新品',pos='越野跑系列，給越野跑者，建議中等深度。'),
'Ignition':dict(role='補充款',pos='保暖跑步款，秋冬補充。'),
'X Core':dict(role='長銷基本',pos='基礎壓縮衣褲，球類與團體運動客群。'),
'Form':dict(role='補充款',pos='女款訓練壓縮，健身房女性客群。'),
'Force':dict(role='補充款',pos='訓練短袖與背心，款少。'),
'Recovery':dict(role='專業機能',pos='恢復壓縮緊身褲，賽後恢復需求。'),
'Signature':dict(role='長銷基本',pos='LOGO 運動休閒款，日常穿搭。'),
'Aero 配件':dict(role='主力',pos='遮陽帽、跑步帽是跑步配件主力。'),
'Light Speed 配件':dict(role='長銷基本',pos='跑步帽與小腿套。'),
'X Core 配件':dict(role='專業機能',pos='小腿套佔專賣店配件 18%，X Core 小腿套是基本盤。'),
'Aero Trail 配件':dict(role='補充款',pos='越野帽款。'),
'Force 配件':dict(role='加購小物',pos='訓練袖套。'),
'Recovery 配件':dict(role='專業機能',pos='恢復壓縮襪與小腿套。'),
'Signature 配件':dict(role='加購小物',pos='LOGO 帽款。'),
'Vectr（跑步）':dict(role='主力',pos='襪子佔專賣店配件近 5 成，Vectr 跑步襪是走量主力。'),
'Vectr（訓練）':dict(role='長銷基本',pos='Vectr 訓練襪，跟跑步襪一起陳列。'),
'Fluid':dict(role='加購小物',pos='訓練襪加購款。'),
'Basics（運動休閒）':dict(role='加購小物',pos='基本款襪。'),
'Basics（跑步）':dict(role='加購小物',pos='跑步小配件。'),
'Basics（鐵人三項）':dict(role='加購小物',pos='鐵人三項小配件。'),
'Propel':dict(role='新品',pos='泳鏡新品，游泳、鐵人三項客群加購。'),
}
