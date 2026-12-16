import json,sys
sys.path.insert(0,'/home/claude/batch1/b5'); from content import B
def C(btn,deep,sub,vivid): return dict(btn=btn,deep=deep,sub=sub,vivid=vivid)
FQ=lambda f:f+':wght@400;500;600;700;800'
V={
 'ukgs':('ukgs.png',False,'Figtree',[C('Orange','#B54A0C','#FFD2B0','#FFE9D8')]*2),
 'amber-construction':('amber.png',False,'Montserrat',[C('Navy','#003349','#FFB866','#FFE2C2')]*2),
 'ark-fire-protection':('ark.png',True,'Manrope',[C('Charcoal','#252931','#E2C36B','#F3E6BF'),C('Black','#14171C','#E2C36B','#F3E6BF')]),
 'blakedown-landscapes':('blakedown.png',False,'Figtree',[C('Green','#3B6340','#B9D9BC','#E2F0E3')]*2),
 'eco-providers':('eco-providers.png',False,'Outfit',[C('Forest','#182C29','#AAC81E','#E3EDB6')]*2),
 'ecogee':('ecogee.png',False,'Manrope',[C('Slate','#33454B','#7FD9D8','#D3F2F2')]*2),
 'ecosafe-group':('ecosafe.png',True,'Outfit',[C('Teal','#038494','#B7E8EE','#DDF4F7'),C('Green','#3B8A38','#CDEBCB','#E6F5E5')]),
 'frank-rogers':('frank-rogers.png',True,'Inter',[C('Red','#C42037','#FFC9D0','#FFE4E8'),C('Charcoal','#333333','#F27C8C','#FFD6DC')]),
 'hydraclean':('hydraclean.png',False,'Figtree',[C('Navy','#1F255F','#9FB7F0','#DCE6FB')]*2),
 'liftec-express':('liftec.png',True,'Montserrat',[C('Midnight','#160F29','#F2707F','#FFD6DB'),C('Navy','#1E2D74','#AFC0FF','#DCE3FF')]),
}
for b in B:
    logo,white,font,cols=V[b['slug']]
    d=dict(font=font,font_q=FQ(font),head_weight=700,platforms=["linkedin"],body="",name=b['name'],short=b['short'],tag=b['tag'],
      logo='b5/logos/'+logo,logo_white=white,colours=cols,kickers=b['kickers'],accreds=b['accreds'],figures=b['figures'],advice=b['advice'],drafts=b['drafts'],slug=b['slug'])
    json.dump(d,open(f"/home/claude/batch1/b5/cfg/{b['slug']}.json","w"),indent=1,ensure_ascii=False)
print('ok')
