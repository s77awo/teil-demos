import json,sys
sys.path.insert(0,'/home/claude/batch1/b10'); from content import B
def C(btn,deep,sub,vivid): return dict(btn=btn,deep=deep,sub=sub,vivid=vivid)
FQ=lambda f:f+':wght@400;500;600;700;800'
V={
 'hindley-contractors':('hindley.png',False,'Montserrat',[C('Blue','#1C7FB5','#A5DDF3','#DDF2FB')]*2),
 'fire-compliance-plus':('fcp.png',False,'Manrope',[C('Navy','#202944','#F5B59E','#FBE0D5')]*2),
 'shellen-security':('shellen.png',True,'Inter',[C('Navy','#163B56','#F5B9A6','#FBE1D8'),C('Orange','#B9472A','#F5B9A6','#FBE1D8')]),
 'true-compliance':('truecomp.png',False,'Inter',[C('Blue','#2D68C4','#A9C3EC','#DCE7F8')]*2),
 'ashton-fire':('ashton.png',False,'Montserrat',[C('Blue','#1E5F9E','#A6C8E8','#DCEAF6')]*2),
 'firntec-building-compliance':('firntec.png',False,'Outfit',[C('Teal','#1A3C44','#A6D9A9','#DCF0DD')]*2),
 'openview-security-solutions':('openview.png',False,'Figtree',[C('Navy','#24205E','#B3B0DD','#E0DFF2')]*2),
 'ecg-facilities-services':('ecg.png',True,'Outfit',[C('Charcoal','#2F343E','#F7B48F','#FCE0D0'),C('Orange','#B94C12','#F7B48F','#FCE0D0')]),
 'envirocure':('envirocure.png',False,'Figtree',[C('Navy','#24396E','#B5DEAB','#E1F2DC')]*2),
 'european-asbestos-services':('eas.png',False,'Inter',[C('Blue','#1F2F8F','#A9DDB0','#E1F3E3')]*2),
 'adl-lift-services':('adl.png',True,'Montserrat',[C('Charcoal','#252318','#D9D2B4','#EFEBDD'),C('Gold','#6E6646','#D9D2B4','#EFEBDD')]),
 'aspect-contracts':('aspect.png',True,'Montserrat',[C('Navy','#022350','#F4E39A','#FAF2CF'),C('Midnight','#001228','#F4E39A','#FAF2CF')]),
 'bardon-environmental':('bardon.png',False,'Manrope',[C('Blue','#1B5B7C','#A9CFE2','#DCEBF3')]*2),
 'sgd-fire-protection':('sgd.png',False,'Montserrat',[C('Navy','#173554','#E3CFA6','#F3EAD7')]*2),
 'churches-fire-security':('churches.png',False,'Outfit',[C('Red','#C8161F','#F4A9AD','#FBDCDE')]*2),
 'newmay-electrical-services':('newmay.png',False,'Figtree',[C('Blue','#245C9E','#B9D5F3','#E1EDFA')]*2),
 'ats-gas-services':('ats.png',False,'Inter',[C('Blue','#0758AA','#F2A4A8','#FADADC')]*2),
 'rothwell-plumbing-services':('rothwell.png',False,'Montserrat',[C('Blue','#00539A','#A3C5E6','#DAE8F5')]*2),
 'total-clean-services':('totalclean.png',False,'Outfit',[C('Teal','#0D8186','#DCEB8A','#F1F7CF')]*2),
 'wetton-cleaning-services':('wetton.png',True,'Figtree',[C('Navy','#031630','#A9DCD7','#DDF1EF'),C('Teal','#2F7F78','#A9DCD7','#DDF1EF')]),
 'mcintyre-compliance-services':('mcintyre.png',False,'Manrope',[C('Orange','#C2410C','#FBC2A6','#FDE3D6')]*2),
 'solid-state-security':('solidstate.png',False,'Inter',[C('Blue','#295C89','#FFC48C','#FFE5CC')]*2),
 'checkmate-fire-solutions':('checkmate.png',False,'Figtree',[C('Teal','#00707F','#F2A9A6','#FADBDA')]*2),
 'approved-design-group':('approved.png',False,'Outfit',[C('Indigo','#14008A','#A9E6D7','#DDF5EF')]*2),
 'pcms-cleaning-services':('pcms.png',False,'Manrope',[C('Navy','#2B1F65','#BDB5E6','#E3DFF5')]*2),
 'interclean-estate-management-services':('interclean.png',False,'Figtree',[C('Purple','#694F8E','#C9B8E8','#E9E1F6')]*2),
}
for b in B:
    logo,white,font,cols=V[b['slug']]
    d=dict(font=font,font_q=FQ(font),head_weight=700,platforms=["linkedin"],body="",name=b['name'],short=b['short'],tag=b['tag'],
      logo='b10/logos/'+logo,logo_white=white,colours=cols,kickers=b['kickers'],accreds=b['accreds'],figures=b['figures'],advice=b['advice'],drafts=b['drafts'],slug=b['slug'])
    json.dump(d,open(f"/home/claude/batch1/b10/cfg/{b['slug']}.json","w"),indent=1,ensure_ascii=False)
print('ok')
