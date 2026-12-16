import json,sys
sys.path.insert(0,'/home/claude/batch1/b9'); from content import B
def C(btn,deep,sub,vivid): return dict(btn=btn,deep=deep,sub=sub,vivid=vivid)
FQ=lambda f:f+':wght@400;500;600;700;800'
V={
 'knowsley-lifts':('knowsley.png',False,'Figtree',[C('Blue','#005F8C','#9FD6F0','#DAF0FA')]*2),
 'asrs':('asrs.png',False,'Manrope',[C('Navy','#1E3F89','#F2A5AB','#FADCDF')]*2),
 'bbr-roofing':('bbr.png',False,'Figtree',[C('Maroon','#6D1C1B','#C9E6A6','#E8F4DA')]*2),
 'sw-lifts':('swlifts.png',True,'Inter',[C('Charcoal','#232823','#A8D68B','#DDF0D1'),C('Green','#3F6B28','#D2EBC2','#EAF5E2')]),
 'civicare':('civicare.png',False,'Outfit',[C('Navy','#1D3B57','#A6D5D2','#DCF0EE')]*2),
 'kingfisher-developments':('kingfisher.png',True,'Montserrat',[C('Navy','#011232','#A9C8E3','#DCE9F4'),C('Blue','#255B82','#C6DDEE','#E3EEF6')]),
 'sherratt-group':('sherratt.png',False,'Figtree',[C('Green','#305124','#D5E27A','#EEF3C8')]*2),
 'ayerst-environmental':('ayerst.png',False,'Manrope',[C('Navy','#0F3A67','#A9DD98','#DEF2D6')]*2),
 'bcs-electrical':('bcs.png',False,'Montserrat',[C('Charcoal','#262626','#7FD6F9','#D5F1FC')]*2),
 'penny-lane-builders':('plb.png',False,'Inter',[C('Red','#841B21','#F2B3B7','#FADDE0')]*2),
}
for b in B:
    logo,white,font,cols=V[b['slug']]
    d=dict(font=font,font_q=FQ(font),head_weight=700,platforms=["linkedin"],body="",name=b['name'],short=b['short'],tag=b['tag'],
      logo='b9/logos/'+logo,logo_white=white,colours=cols,kickers=b['kickers'],accreds=b['accreds'],figures=b['figures'],advice=b['advice'],drafts=b['drafts'],slug=b['slug'])
    json.dump(d,open(f"/home/claude/batch1/b9/cfg/{b['slug']}.json","w"),indent=1,ensure_ascii=False)
print('ok')
