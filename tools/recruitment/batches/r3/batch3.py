"""Recruitment Brand Toolkit, batch 3 (agencies-100.xlsx rows 23 to 32).
Writes /home/claude/batch1/r3/cfg/<slug>.json for build_recruit.py."""
import json, sys
sys.path.insert(0, '/home/claude/recruit'); import sectors
sys.path.insert(0, '/home/claude/batch1'); import meta_x
def C(btn, deep, sub, vivid): return dict(btn=btn, deep=deep, sub=sub, vivid=vivid)
def figs(imp, eng, rate, fol, g): return [["Impressions", imp, "18%"], ["Engagements", eng, "22%"], ["Engagement rate", rate, "0.5 pts"], ["Followers", fol, g]]
SINGLE = {'Varela Round', 'Secular One', 'Anton'}
CONS = "Constructionline or CHAS"
def post(icon, role, line, site, tags): return "%s Now hiring: %s\n\n%s\n\n👉 Apply now: %s\n\n%s" % (icon, role, line, site, tags)
MED = "NHS framework or REC"
A = [
 dict(slug='tsa-surveying', name='TSA Surveying', short='TSA Surveying', tag='TSASurveying', site='tsasurveying.com',
      sector='property', photo='generic', area='Yorkshire', logo='tsa.png', white=False, font='Montserrat', frac=0.42,
      cols=[C('Maroon', '#963E52', '#B3DAEB', '#E4F2F8')]*2, accreds='RICS or REC',
      k1=["Live Roles", "Building Surveyors wanted"],
      d1=post("📏", "Building Surveyor in Leeds", "[Salary] · [consultancy type] · [start date]", "tsasurveying.com", "#Surveying #RICS #TSASurveying"),
      figures=figs("1,500", "80", "5.3%", "1,200", "14 this month"),
      advice=["Over 20 years in surveying recruitment. Share an archive post monthly.",
              "Only LinkedIn is linked from your site. Add Instagram and Facebook.",
              "Give building, quantity and property surveyors their own templates.",
              "Post surveyor roles with salary, city and practice type each week.",
              "Share RICS pathway tips for graduates. It builds a future network."]),
 dict(slug='vesta-recruitment', name='Vesta Recruitment', short='Vesta', tag='VestaRecruitment', site='vestarecruitment.co.uk',
      sector='property', photo='generic', area='the UK', logo='vesta.png', white=True, font='Comfortaa', frac=0.36,
      cols=[C('Blue', '#046BD2', '#FCB040', '#FEEBC9'), C('Black', '#111111', '#FCB040', '#FEEBC9')], accreds='Propertymark',
      k1=["Live Roles", "Self-employed agents wanted"],
      d1=post("🏡", "Self-employed Estate Agent in [area]", "[Territory] · full training · [start date]", "vestarecruitment.co.uk", "#EstateAgents #PropertyJobs #VestaRecruitment"),
      figures=figs("2,100", "110", "5.2%", "1,600", "20 this month"),
      advice=["Three decades in estate agency. Make that the line on every post.",
              "You're on Facebook, LinkedIn and Instagram. One template keeps them alike.",
              "Post territories as a map graphic so agents spot their own patch.",
              "Share a monthly story from an agent who went self-employed.",
              "Keep the orange flame on every post so it's known in the feed."]),
 dict(slug='avalon-by-spirehouse', name='Avalon by Spirehouse', short='Avalon', tag='AvalonBySpirehouse', site='avalonhousing.co.uk',
      sector='property', photo='generic', area='the UK', logo='avalon.png', white=True, font='DM Serif Display', frac=0.52,
      cols=[C('Teal', '#005E78', '#FEDC56', '#FFF5CC'), C('Deep teal', '#003A4A', '#FEDC56', '#FFF5CC')], accreds='CIH or REC',
      k1=["Round Table", "Social Housing Round Table"],
      d1=post("🏘️", "Housing Officer in [location]", "[Salary or day rate] · [landlord type] · [start date]", "avalonhousing.co.uk", "#SocialHousing #HousingJobs #Avalon"),
      figures=figs("2,400", "130", "5.4%", "2,000", "22 this month"),
      advice=["Your weekly Round Table deserves a branded graphic every Tuesday.",
              "Matt Baird hosts each week. Share a quote from him after each one.",
              "Only LinkedIn is linked from your site. Add Instagram for housing teams.",
              "Post interim and permanent housing roles with landlord type each week.",
              "Keep the yellow accent on every post so Avalon is known in the feed."]),
 dict(slug='ljb-and-co', name='LJB & Co', short='LJB & Co', tag='LJBandCo', site='ljbrecruit.com',
      sector='property', area='London', logo='ljb.png', white=False, font='Inter', frac=0.46,
      cols=[C('Navy', '#122D52', '#8FB0DA', '#DDE7F4')]*2, accreds=CONS,
      k1=["Live Roles", "MEP Project Managers wanted"],
      d1=post("🏗️", "MEP Project Manager in London", "[Salary] · [main contractor] · [start date]", "ljbrecruit.com", "#MEP #ConstructionJobs #LJBandCo"),
      figures=figs("3,200", "150", "4.7%", "2,800", "26 this month"),
      advice=["35 years in construction recruitment. Lead with it on client posts.",
              "Give data centres and life sciences their own premium templates.",
              "Your site links X. Post each new role there as well as LinkedIn.",
              "Post MEP and project roles with salary and project type weekly.",
              "Keep the blue &Co. box on every post so LJB is known in the feed."]),
 dict(slug='athona', name='Athona', short='Athona', tag='Athona', site='athona.com',
      sector='medical', area='the UK', logo='athona.png', white=False, font='Lato', frac=0.40,
      cols=[C('Navy', '#21325C', '#50AECB', '#D6EEF5')]*2, accreds='ISO 9001 and REC',
      k1=["Live Roles", "Psychiatrists wanted now"],
      d1=post("🩺", "Locum Consultant Psychiatrist", "[Trust] · [duration] · [start date]", "athona.com", "#Psychiatry #LocumJobs #Athona"),
      figures=figs("4,600", "210", "4.6%", "5,200", "38 this month"),
      advice=["Recruiter Fast 50 and REC Corporate Member: put both on a graphic.",
              "You're on four platforms. One template set keeps them consistent.",
              "Give doctors, psychiatry and AHP roles their own templates.",
              "Post locum roles with trust, specialty and start date each week.",
              "20 years in healthcare staffing deserves a monthly archive post."]),
 dict(slug='apex-recruit', name='Apex Recruit', short='Apex Recruit', tag='ApexRecruit', site='apex-recruit.co.uk',
      sector='medical', area='the UK', logo='apex.png', white=True, font='Nunito Sans', frac=0.30,
      cols=[C('Charcoal', '#1E2A2C', '#5DB9C3', '#D7EEF0'), C('Teal', '#2F7D86', '#5DB9C3', '#D7EEF0')], accreds=MED,
      k1=["Live Roles", "Care home nurses wanted"],
      d1=post("💙", "Nurse for care homes in [area]", "[Shift pattern] · [care home type] · [start date]", "apex-recruit.co.uk", "#CareJobs #NursingJobs #ApexRecruit"),
      figures=figs("1,400", "80", "5.7%", "900", "18 this month"),
      advice=["Only Facebook is linked from your site. Add LinkedIn and Instagram.",
              "30 years in care staffing. Make that the line on every post.",
              "Post shifts as weekly graphics: area, shift pattern and start date.",
              "Thank a carer or nurse by name each month with a shout-out post.",
              "Keep the teal peak on every post so Apex is known in the feed."]),
 dict(slug='camhs-professionals', name='CAMHS Professionals', short='CAMHS Professionals', tag='CAMHSPros', site='camhsprofessionals.co.uk',
      sector='medical', area='the UK', logo='camhs.png', white=False, font='Nunito', frac=0.40,
      cols=[C('Navy', '#231E5D', '#57C1B5', '#D8F1EE')]*2, accreds=MED,
      k1=["Live Roles", "CAMHS clinicians wanted"],
      d1=post("🧠", "CAMHS Nurse in [location]", "[Band] · [trust or service] · [start date]", "camhsprofessionals.co.uk", "#CAMHS #MentalHealthJobs #CAMHSPros"),
      figures=figs("1,900", "120", "6.3%", "1,400", "24 this month"),
      advice=["The UK's first and only CAMHS staffing agency: lead every post with it.",
              "Your TikTok suits short clinician stories. Reuse them on Instagram.",
              "Give nurses, psychologists and therapists their own templates.",
              "Post CAMHS roles with band, service and location each week.",
              "Keep the five CAMHS colours on every post so it's known at a glance."]),
 dict(kfix={'Placed This Week': 'Another social worker placed', 'Candidate Spotlight': 'Meet one of our social care team', 'Client Testimonial': 'What our social care clients say'}, slug='cha-recruitment', name='CHA Recruitment', short='CHA', tag='CHARecruitment', site='charecruitment.com',
      sector='medical', area='the UK', logo='cha.png', white=True, font='Epilogue', frac=0.50,
      cols=[C('Charcoal', '#1F1F1F', '#C9C9C9', '#EFEFEF'), C('Graphite', '#3A3A3A', '#C9C9C9', '#EFEFEF')], accreds='REC',
      k1=["Live Roles", "Social Workers wanted"],
      d1=post("🤝", "Social Worker in [local authority]", "[Team] · [duration] · [start date]", "charecruitment.com", "#SocialWork #SocialCareJobs #CHARecruitment"),
      figures=figs("1,700", "95", "5.6%", "1,300", "17 this month"),
      advice=["No social channels are linked from your site. Add LinkedIn first.",
              "Your reviews page is strong. Turn the best into quote graphics.",
              "Give early years, social care, social work and fostering own templates.",
              "Turn each case study into a short LinkedIn carousel.",
              "Post social work roles with authority, team and start date weekly."]),
 dict(kfix={'Placed This Week': 'Another care leader placed'}, slug='compass-associates', name='Compass Associates', short='Compass', tag='CompassAssociates', site='compass-associates.com',
      sector='medical', area='the UK', logo='compass.png', white=False, font='Inter', frac=0.46,
      cols=[C('Navy', '#040C20', '#396FFB', '#DCE6FE')]*2, accreds='REC',
      k1=["Live Roles", "Care home managers wanted"],
      d1=post("🧭", "Registered Manager in [location]", "[Salary] · [service type] · [start date]", "compass-associates.com", "#CareJobs #RegisteredManager #CompassAssociates"),
      figures=figs("2,200", "110", "5.0%", "2,100", "19 this month"),
      advice=["Award-winning: put your awards on a graphic and pin it.",
              "No social channels are linked from your site. Add LinkedIn first.",
              "Your Insights articles can become LinkedIn carousels in minutes.",
              "Give health, care and specialist education their own templates.",
              "Post leadership roles with service type and location each week."]),
 dict(slug='cucumber-recruitment', name='Cucumber Recruitment', short='Cucumber', tag='CucumberRecruitment', site='cucumber-recruitment.co.uk',
      sector='medical', area='the UK', logo='cucumber.png', white=False, font='Poppins', frac=0.50,
      cols=[C('Green', '#286125', '#A6D58A', '#E6F4DE')]*2, accreds=MED,
      k1=["Live Roles", "Mental health nurses wanted"],
      d1=post("🥒", "Mental Health Nurse in [location]", "[Band] · [shift pattern] · [start date]", "cucumber-recruitment.co.uk", "#MentalHealthNursing #NursingJobs #CucumberRecruitment"),
      figures=figs("2,000", "115", "5.8%", "1,500", "21 this month"),
      advice=["You're on LinkedIn, Instagram and Facebook. One template set fits all.",
              "Give mental health nurses and midwives their own templates.",
              "Post shifts weekly with band, area and pattern on one graphic.",
              "Thank a nurse by name each month with a shout-out post.",
              "Keep the green speech bubble on every post so it's known in the feed."]),
]
PH = '/home/claude/recruit/photos/'
for a in A:
    f = sectors.fill(a['sector'], a['short'], a['site'], a['area'], a['tag'])
    kick = [a['k1']] + [k for k in f['kickers'][1:] if k[0] != a['k1'][0]]
    kick = [[k, a.get('kfix', {}).get(k, e)] for k, e in kick]
    drafts = [a['d1']] + f['drafts'][1:]
    photo = PH + {'generic': 'generic.png'}[a['photo']] if 'photo' in a else f['photo']
    for x in a['advice']: assert len(x) <= 77, (len(x), x)
    for d in drafts: assert '—' not in d
    assert len(a['k1'][1]) <= 34, a['k1']
    fq = a['font'].replace(' ', '+') + ('' if a['font'] in SINGLE else ':wght@400;500;600;700;800')
    if a['font'] == 'DM Serif Display': fq = 'DM+Serif+Display'
    hw = 400 if (a['font'] in SINGLE or a['font'] == 'DM Serif Display') else 700
    d = dict(name=a['name'], short=a['short'], tag=a['tag'], slug=a['slug'], logo='r3/logos/' + a['logo'], logo_white=a['white'],
             font=a['font'], font_q=fq, head_weight=hw,
             colours=a['cols'], kickers=kick, drafts=drafts, photo=photo, accreds=a['accreds'],
             figures=a['figures'], advice=a['advice'], plat=meta_x.plat_from(a['figures']),
             **({'frac': a['frac']} if 'frac' in a else {}))
    json.dump(d, open('/home/claude/batch1/r3/cfg/%s.json' % a['slug'], 'w'), indent=1, ensure_ascii=False)
print('ok', len(A))
