"""Recruitment Brand Toolkit, batch 4 (agencies-100.xlsx rows 33 to 42).
Writes /home/claude/batch1/r4/cfg/<slug>.json for build_recruit.py."""
import json, sys
sys.path.insert(0, '/home/claude/recruit'); import sectors
sys.path.insert(0, '/home/claude/batch1'); import meta_x
def C(btn, deep, sub, vivid): return dict(btn=btn, deep=deep, sub=sub, vivid=vivid)
def figs(imp, eng, rate, fol, g): return [["Impressions", imp, "18%"], ["Engagements", eng, "22%"], ["Engagement rate", rate, "0.5 pts"], ["Followers", fol, g]]
SINGLE = {'Varela Round', 'Secular One', 'Anton'}
CONS = "Constructionline or CHAS"
def post(icon, role, line, site, tags): return "%s Now hiring: %s\n\n%s\n\n👉 Apply now: %s\n\n%s" % (icon, role, line, site, tags)
MED = "NHS framework or REC"
SC = {'Placed This Week': 'Another social worker placed', 'Candidate Spotlight': 'Meet one of our social care team', 'Client Testimonial': 'What our social care clients say'}
A = [
 dict(kfix={'Placed This Week': 'Another GP locum placed'}, slug='dr-locums', name='Dr Locums', short='Dr Locums', tag='DrLocums', site='drlocums.com',
      sector='medical', area='London', logo='drlocums.png', white=True, font='Montserrat', frac=0.46,
      cols=[C('Charcoal', '#1F1F1F', '#7FFFFC', '#D9FFFE'), C('Graphite', '#454545', '#7FFFFC', '#D9FFFE')], accreds='REC',
      k1=["Live Roles", "GP locums wanted in London"],
      d1=post("🩺", "GP Locum in [London borough]", "[Sessions] · [practice type] · [start date]", "drlocums.com", "#GPLocum #PrimaryCare #DrLocums"),
      figures=figs("1,300", "70", "5.4%", "800", "12 this month"),
      advice=["Supporting providers since 2002. Make that the line on every post.",
              "No social channels are linked from your site. Add LinkedIn first.",
              "Give GPs, practice nurses and medics their own templates.",
              "Post locum sessions weekly with borough, days and start date.",
              "One of London's fastest growing practice nurse suppliers: say so."]),
 dict(slug='fenwick-healthcare', name='Fenwick Healthcare', short='Fenwick Healthcare', tag='FenwickHealthcare', site='fenwickhealthcare.co.uk',
      sector='medical', area='London', logo='fenwick.png', white=False, font='Bricolage Grotesque', frac=0.40,
      cols=[C('Navy', '#00183A', '#72D0FF', '#DDF3FF')]*2, accreds='REC',
      k1=["Live Roles", "Healthcare Assistants wanted"],
      d1=post("💙", "Healthcare Assistant in [location]", "[Setting] · [shift pattern] · [start date]", "fenwickhealthcare.co.uk", "#HealthcareJobs #CareJobs #FenwickHealthcare"),
      figures=figs("1,200", "70", "5.8%", "700", "14 this month"),
      advice=["No social channels are linked from your site. Add LinkedIn first.",
              "Your News and Insights articles can become LinkedIn carousels.",
              "Post live roles weekly with setting, shift pattern and location.",
              "Give NHS, private hospital and care home roles their own templates.",
              "Keep the two-cross mark on every post so Fenwick is known in the feed."]),
 dict(slug='fidelis-healthcare', name='Fidelis Healthcare', short='Fidelis', tag='FidelisHealthcare', site='fidelishealthcare.co.uk',
      sector='medical', area='the UK', logo='fidelis.png', white=True, font='Inter', frac=0.50,
      cols=[C('Navy', '#0C2340', '#6AACE2', '#DCEBF8'), C('Blue', '#2A5080', '#6AACE2', '#DCEBF8')], accreds='CQC registration',
      k1=["Live Roles", "Care workers wanted"],
      d1=post("🛡️", "Support Worker in [location]", "[Care setting] · [shift pattern] · [start date]", "fidelishealthcare.co.uk", "#CareJobs #SupportWorker #FidelisHealthcare"),
      figures=figs("2,100", "110", "5.2%", "1,500", "20 this month"),
      advice=["CQC regulated is your strongest line. Put it on every client post.",
              "Your client testimonials deserve quote graphics, one a week.",
              "You're on four platforms. One template set keeps them consistent.",
              "24/7 availability and rapid response make a strong client graphic.",
              "Give care, specialist and workforce solutions their own templates."]),
 dict(kfix=SC, slug='first-for-support', name='First for Support', short='First for Support', tag='FirstForSupport', site='firstforsupport.co.uk',
      sector='medical', area='Hampshire', logo='ffs.png', white=False, font='Montserrat', frac=0.40,
      cols=[C('Navy', '#0B0926', '#7FD6F6', '#DDF4FC')]*2, accreds='REC',
      k1=["Live Roles", "Support Workers wanted"],
      d1=post("💙", "Support Worker in [location]", "[Setting] · [shift pattern] · [start date]", "firstforsupport.co.uk", "#SocialCare #SupportWorker #FirstForSupport"),
      figures=figs("1,600", "95", "5.9%", "1,100", "18 this month"),
      advice=["Best Social Care Recruitment Agency 2023: put it on a pinned graphic.",
              "Two awards in two years. Make that the line on every client post.",
              "Your YouTube channel is linked. Reuse each video as a LinkedIn clip.",
              "Give social care and social housing their own templates.",
              "Turn your case studies and reviews into quote graphics."]),
 dict(kfix={'Placed This Week': 'Another AHP placed this week', 'Candidate Spotlight': 'Meet one of our allied health team'}, slug='hunter-gatherer-ahp', name='Hunter Gatherer AHP', short='Hunter Gatherer AHP', tag='HunterGathererAHP', site='hg-ahp.com',
      sector='medical', area='the UK', logo='hg.png', white=True, font='Outfit', frac=0.58,
      cols=[C('Teal', '#19323D', '#A9B9FF', '#E4E9FF'), C('Purple', '#833CA3', '#A9B9FF', '#E4E9FF')], accreds=MED,
      k1=["Live Roles", "Locum AHPs wanted now"],
      d1=post("🦴", "Locum Band 6 Physiotherapist", "[Trust or provider] · [duration] · [start date]", "hg-ahp.com", "#AlliedHealth #Physiotherapy #HunterGathererAHP"),
      figures=figs("2,300", "120", "5.2%", "1,900", "22 this month"),
      advice=["Right job. Right pay. Right time. Put that line on every graphic.",
              "Only LinkedIn is linked from your site. Add Instagram for clinicians.",
              "Give Spark Clinical and HG Primary Care their own templates.",
              "Your Insights on PAYE and umbrella suit a LinkedIn carousel.",
              "Post AHP roles with band, specialty and location each week."]),
 dict(kfix=SC, slug='liquid-personnel', name='Liquid Personnel', short='Liquid Personnel', tag='LiquidPersonnel', site='liquidpersonnel.com',
      sector='medical', area='the UK', logo='liquid.png', white=True, font='Cabin', frac=0.26,
      cols=[C('Navy', '#1D2445', '#7FC7DF', '#DCF0F7'), C('Teal', '#007EA7', '#7FC7DF', '#DCF0F7')], accreds='REC',
      k1=["Live Roles", "Social Workers wanted now"],
      d1=post("🤝", "Adults Social Worker in [local authority]", "[Team] · [duration] · [start date]", "liquidpersonnel.com", "#SocialWork #SocialWorkJobs #LiquidPersonnel"),
      figures=figs("4,200", "200", "4.8%", "4,800", "35 this month"),
      advice=["Rated 4.5 out of 5 from 83 reviews. Turn the best into graphics.",
              "The UK's number one social work agency: lead client posts with it.",
              "Your exclusive CPD and training is a strong candidate post series.",
              "Give social work, social care and SEN their own templates.",
              "You're on three platforms. One template set keeps them consistent."]),
 dict(kfix={'Placed This Week': 'Another GP locum placed'}, slug='locum-meds', name='Locum Meds', short='Locum Meds', tag='LocumMedsGP', site='locummedsgp.co.uk',
      sector='medical', area='London', logo='locummeds.png', white=False, font='Kumbh Sans', frac=0.46,
      cols=[C('Teal', '#056789', '#A6D96A', '#E8F6D6')]*2, accreds=MED,
      k1=["Live Roles", "GP locum sessions this week"],
      d1=post("🩺", "GP Locum sessions in [area]", "[Days] · [practice] · [start date]", "locummedsgp.co.uk", "#GPLocum #PrimaryCare #LocumMedsGP"),
      figures=figs("1,900", "100", "5.3%", "1,400", "16 this month"),
      advice=["The UK's leading primary care recruitment agency: say it every time.",
              "Promote Refer a Friend with its own monthly post and graphic.",
              "Your GP feedback quotes belong on social as weekly graphics.",
              "Your site links X. Post each new session there as well as LinkedIn.",
              "Keep the blue and green wordmark on every post so it's known."]),
 dict(slug='medical-resource-partners', name='Medical Resource Partners', short='mrp', tag='MedicalResourcePartners', site='medicalresourcepartners.co.uk',
      sector='medical', area='Wales and London', logo='mrp.png', white=False, font='Montserrat', frac=0.30,
      cols=[C('Navy', '#0C1532', '#8DA4FD', '#E2E8FF')]*2, accreds='RM6281 framework supplier',
      k1=["Live Roles", "Nurses, GPs and AHPs wanted"],
      d1=post("🩺", "Registered Nurse in [location]", "[Band] · [setting] · [start date]", "medicalresourcepartners.co.uk", "#NursingJobs #Healthcare #mrp"),
      figures=figs("2,000", "105", "5.3%", "1,700", "19 this month"),
      advice=["An RM6281 framework supplier: put that on every client post.",
              "Five-star clinician reviews on your site belong on quote graphics.",
              "Give mrp + Nurses, mrp + GPs and mrp + AHPs their own templates.",
              "Promote Refer and Earn with its own monthly post and graphic.",
              "Your News and Insights articles can become LinkedIn carousels."]),
 dict(slug='minerva-nursing', name='Minerva Nursing', short='Minerva', tag='MinervaNursing', site='minervanursing.co.uk',
      sector='medical', area='Croydon', logo='minerva.png', white=False, font='Inter', frac=0.44,
      cols=[C('Navy', '#1F4E86', '#67ABD4', '#DCECF6')]*2, accreds='NHS framework',
      k1=["Live Roles", "Mental health nurses wanted"],
      d1=post("🩺", "RMN in [location]", "[Setting] · [shift pattern] · [start date]", "minervanursing.co.uk", "#MentalHealthNursing #NursingJobs #MinervaNursing"),
      figures=figs("1,500", "85", "5.7%", "1,200", "15 this month"),
      advice=["An NHS framework agency: put that line on every nurse post.",
              "24 hours, 365 days is in your logo. Make it a client graphic too.",
              "Give mental health, general nursing and HCA roles own templates.",
              "Promote friend referral with its own monthly post and graphic.",
              "Your site links X. Post each new role there as well as Facebook."]),
 dict(kfix={'Placed This Week': 'Another clinician placed', 'Candidate Spotlight': 'Meet one of our clinicians'}, slug='mindmatch-recruitment', name='MindMatch Recruitment', short='MindMatch', tag='MindMatchRecruitment', site='mindmatchrecruitment.co.uk',
      sector='medical', area='the UK', logo='mindmatch.png', white=True, font='Anton', frac=0.62,
      cols=[C('Forest', '#0A130D', '#B5E96D', '#EDF9DC'), C('Green', '#2E5A34', '#B5E96D', '#EDF9DC')], accreds='REC',
      k1=["Live Roles", "Psychologists wanted now"],
      d1=post("🧠", "Clinical Psychologist in [location]", "[Service] · [locum or permanent] · [start date]", "mindmatchrecruitment.co.uk", "#MentalHealth #Psychology #MindMatch"),
      figures=figs("1,100", "75", "6.8%", "650", "15 this month"),
      advice=["Demand up 44% while supply lags: a strong stat graphic for clients.",
              "Direct access to your founder is rare. Put Olivia on your posts.",
              "Only LinkedIn is linked from your site. Add Instagram for clinicians.",
              "Give neuro, forensic and eating disorder roles their own templates.",
              "Post locum and permanent roles with service type each week."]),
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
    d = dict(name=a['name'], short=a['short'], tag=a['tag'], slug=a['slug'], logo='r4/logos/' + a['logo'], logo_white=a['white'],
             font=a['font'], font_q=fq, head_weight=hw,
             colours=a['cols'], kickers=kick, drafts=drafts, photo=photo, accreds=a['accreds'],
             figures=a['figures'], advice=a['advice'], plat=meta_x.plat_from(a['figures']),
             **({'frac': a['frac']} if 'frac' in a else {}))
    json.dump(d, open('/home/claude/batch1/r4/cfg/%s.json' % a['slug'], 'w'), indent=1, ensure_ascii=False)
print('ok', len(A))
