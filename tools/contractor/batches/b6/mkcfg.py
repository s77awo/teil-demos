import json,sys
sys.path.insert(0,'/home/claude/batch1/b6'); from content import B
def C(btn,deep,sub,vivid): return dict(btn=btn,deep=deep,sub=sub,vivid=vivid)
FQ=lambda f:f+':wght@400;500;600;700;800'
V={
 'matthews-tannert':('matthews-tannert.png',True,'Figtree',[C('Burgundy','#600617','#F2B7C2','#FADDE3'),C('Navy','#1E2D3B','#B8C9DA','#DDE6EF')]),
 'pk-murphy':('pk-murphy.png',True,'Montserrat',[C('Charcoal','#3B3E41','#EDEDB7','#F7F7DD'),C('Black','#1F2124','#EDEDB7','#F7F7DD')]),
 'rapid-response-maintenance':('rapid-response.png',False,'Figtree',[C('Red','#B81E1E','#FFC2C2','#FFE2E2')]*2),
 'rock-compliance':('rock.png',False,'Manrope',[C('Navy','#1A1C29','#F2C14E','#FBE7B5')]*2),
 'see-services':('see.png',False,'Montserrat',[C('Navy','#002169','#9FC3F2','#DCE9FB')]*2),
 'sheridan-lifts':('sheridan.png',False,'Inter',[C('Blue','#1B4495','#AFC6F2','#DDE7FB')]*2),
 'smith-byford':('smith-byford.png',False,'Figtree',[C('Charcoal','#3A3A3A','#F0A0A0','#F7DCDC')]*2),
 'stoic-roofing':('stoic.png',True,'Outfit',[C('Navy','#212248','#9EC3FF','#DCE8FF'),C('Blue','#1E5FD0','#CFE0FF','#E6EFFF')]),
 'synergize':('synergize.png',True,'Montserrat',[C('Midnight','#11162A','#7FD3D5','#D3F0F1'),C('Navy','#1A203A','#9BCF7A','#DFF0D3')]),
}
for b in B:
    logo,white,font,cols=V[b['slug']]
    d=dict(font=font,font_q=FQ(font),head_weight=700,platforms=["linkedin"],body="",name=b['name'],short=b['short'],tag=b['tag'],
      logo='b6/logos/'+logo,logo_white=white,colours=cols,kickers=b['kickers'],accreds=b['accreds'],figures=b['figures'],advice=b['advice'],drafts=b['drafts'],slug=b['slug'])
    json.dump(d,open(f"/home/claude/batch1/b6/cfg/{b['slug']}.json","w"),indent=1,ensure_ascii=False)
print('ok')
