import json,sys
sys.path.insert(0,'/home/claude/batch1/b7'); from content import B
def C(btn,deep,sub,vivid): return dict(btn=btn,deep=deep,sub=sub,vivid=vivid)
FQ=lambda f:f+':wght@400;500;600;700;800'
V={
 'aa-molyneux':('molyneux.png',False,'Figtree',[C('Navy','#252B55','#9FD0E8','#DCEFF8')]*2),
 'crescent-roofing':('crescent.png',False,'Montserrat',[C('Blue','#0020BF','#AFC0FF','#DCE3FF')]*2),
 'greens-decorating':('greens.png',False,'Manrope',[C('Green','#137A43','#A8E6C4','#DCF5E8')]*2),
 'magnus-electrical':('magnus.png',False,'Inter',[C('Blue','#2E5C99','#B5CDEE','#DDE8F7')]*2),
 'nautilus':('nautilus.png',True,'Outfit',[C('Taupe','#615651','#E2D6CF','#F2ECE8'),C('Charcoal','#2B2624','#E2D6CF','#F2ECE8')]),
 'rw-projects':('rw-projects.png',True,'Montserrat',[C('Purple','#342151','#F2A5A8','#FBDDDE'),C('Red','#C21C22','#FFD1D3','#FFE7E8')]),
 'greenfield-removals':('greenfield.png',False,'Figtree',[C('Green','#0F6B54','#A6E3D2','#DCF3EC')]*2),
 'opus-waterproofing':('opus.png',False,'Manrope',[C('Green','#1E6B36','#A9DCB7','#DDF2E3')]*2),
 'expert-refurbishments':('expert-refurb.png',False,'Figtree',[C('Black','#1A1A1A','#FAE637','#FDF6B8')]*2),
 'decor-developments':('decor.png',True,'Outfit',[C('Navy','#193340','#B9D3DF','#E0ECF2'),C('Charcoal','#2A2A2A','#E6DED1','#F3EFE8')]),
}
for b in B:
    logo,white,font,cols=V[b['slug']]
    d=dict(font=font,font_q=FQ(font),head_weight=700,platforms=["linkedin"],body="",name=b['name'],short=b['short'],tag=b['tag'],
      logo='b7/logos/'+logo,logo_white=white,colours=cols,kickers=b['kickers'],accreds=b['accreds'],figures=b['figures'],advice=b['advice'],drafts=b['drafts'],slug=b['slug'])
    json.dump(d,open(f"/home/claude/batch1/b7/cfg/{b['slug']}.json","w"),indent=1,ensure_ascii=False)
print('ok')
