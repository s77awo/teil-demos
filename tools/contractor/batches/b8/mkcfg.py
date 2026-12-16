import json,sys
sys.path.insert(0,'/home/claude/batch1/b8'); from content import B
def C(btn,deep,sub,vivid): return dict(btn=btn,deep=deep,sub=sub,vivid=vivid)
FQ=lambda f:f+':wght@400;500;600;700;800'
V={
 'pbm-wales':('pbm.png',False,'Figtree',[C('Brown','#7A331F','#F0C2B2','#F8E3DB')]*2),
 'adever':('adever.png',False,'Manrope',[C('Navy','#000042','#B4E58F','#E2F5D3')]*2),
 'ma-hartley-roofing':('hartley.png',False,'Montserrat',[C('Blue','#004E9E','#A9C9F0','#DDEAF9')]*2),
 'hcs-water-treatment':('hcs.png',True,'Figtree',[C('Blue','#1F5F9E','#A8D3F0','#DDEFFA'),C('Navy','#14284A','#A8D3F0','#DDEFFA')]),
 'sun-realm-heating':('sunrealm.png',False,'Montserrat',[C('Red','#B01A23','#FFC2C6','#FFE3E5')]*2),
 'ansa-elevators':('ansa.png',False,'Outfit',[C('Green','#3F7F22','#BFE5A8','#E3F4D8')]*2),
 'volsen':('volsen.png',False,'Manrope',[C('Navy','#1E2A32','#70B5D9','#D3EAF6')]*2),
 'cmc-firestopping':('cmc.png',False,'Inter',[C('Red','#C0040F','#FFC0C4','#FFE2E4')]*2),
 'firelink':('firelink.png',False,'Figtree',[C('Charcoal','#343A40','#F2A3AB','#FAD9DD')]*2),
 'hexa-projects':('hexa.png',False,'Outfit',[C('Slate','#1C252D','#E0E721','#F3F6B8')]*2),
}
for b in B:
    logo,white,font,cols=V[b['slug']]
    d=dict(font=font,font_q=FQ(font),head_weight=700,platforms=["linkedin"],body="",name=b['name'],short=b['short'],tag=b['tag'],
      logo='b8/logos/'+logo,logo_white=white,colours=cols,kickers=b['kickers'],accreds=b['accreds'],figures=b['figures'],advice=b['advice'],drafts=b['drafts'],slug=b['slug'])
    json.dump(d,open(f"/home/claude/batch1/b8/cfg/{b['slug']}.json","w"),indent=1,ensure_ascii=False)
print('ok')
