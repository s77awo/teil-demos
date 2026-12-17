"""Recruitment Brand Toolkit, batch 5 (agencies-100.xlsx rows 43 to 52).
Writes /home/claude/batch1/r5/cfg/<slug>.json for build_recruit.py."""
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
CARE = {'Placed This Week': 'Another carer placed this week', 'Candidate Spotlight': 'Meet one of our care team', 'Client Testimonial': 'What our care clients say'}
A = [
 dict(kfix=CARE, slug='new-way-recruitment', name='New Way Recruitment', short='New Way', tag='NewWayRecruitment', site='newwayrecruitment.com',
      sector='medical', area='the UK', logo='newway.png', white=True, font='Outfit', frac=0.36,
      cols=[C('Forest', '#27403A', '#FE96B1', '#FFE3EB'), C('Pink', '#B8516E', '#FE96B1', '#FFE3EB')], accreds='REC',
      k1=["Live Roles", "Support Workers wanted"],
      d1=post("💗", "Support Worker in [location]", "[Service type] · [shift pattern] · [start date]", "newwayrecruitment.com", "#SocialCare #SupportWorker #NewWayRecruitment"),
      figures=figs("1,000", "70", "7.0%", "600", "13 this month"),
      advice=["Care should feel human, not transactional. Lead every post with it.",
              "You're on LinkedIn and Instagram. One template set fits both.",
              "Give elderly care, learning disabilities and mental health templates.",
              "Post supported living and homecare roles weekly with location.",
              "Keep the pink and white mark on every post so it's known in the feed."]),
 dict(slug='nurses-group', name='Nurses Group', short='Nurses Group', tag='NursesGroup', site='nursesgroup.co.uk',
      sector='medical', area='Yeovil', logo='nurses.png', white=False, font='Nunito', frac=0.46,
      cols=[C('Navy', '#002858', '#7CC4EA', '#DFF1FB')]*2, accreds='RCPA and CQC',
      k1=["Live Roles", "Nurses wanted in Somerset"],
      d1=post("🩺", "Registered Nurse in Yeovil", "[Setting] · [shift pattern] · [start date]", "nursesgroup.co.uk", "#NursingJobs #Somerset #NursesGroup"),
      figures=figs("1,700", "95", "5.6%", "1,300", "16 this month"),
      advice=["Family owned and RCPA registered. Put both on a pinned graphic.",
              "You're on four platforms. One template set keeps them consistent.",
              "Give Yeovil, Weymouth, Plymouth and Dorchester their own templates.",
              "Round-the-clock support makes a strong weekly client graphic.",
              "Keep the orange and blue wordmark on every post so it's known."]),
 dict(kfix={'Placed This Week': 'Another therapist placed', 'Candidate Spotlight': 'Meet one of our clinicians'}, slug='recruit-therapists', name='Recruit Therapists', short='Recruit Therapists', tag='RecruitTherapists', site='recruittherapists.co.uk',
      sector='medical', area='Luton', logo='rt.png', white=False, font='Bricolage Grotesque', frac=0.40,
      cols=[C('Purple', '#7B2CBF', '#C9A6EC', '#F1E8FB')]*2, accreds='REC',
      k1=["Live Roles", "Physiotherapists wanted"],
      d1=post("💪", "Physiotherapist in [location]", "[Clinic type] · [hours] · [start date]", "recruittherapists.co.uk", "#Physiotherapy #AlliedHealth #RecruitTherapists"),
      figures=figs("1,200", "80", "6.7%", "700", "15 this month"),
      advice=["Real people, real relationships, no nonsense: put it on a graphic.",
              "Your reviews section belongs on social as weekly quote graphics.",
              "Give physio, sports therapy and wellness roles their own templates.",
              "You're on three platforms. One template set keeps them consistent.",
              "Introduce the people behind Recruit Therapists, one a month."]),
 dict(kfix=SC, slug='sanctuary-personnel', name='Sanctuary Personnel', short='Sanctuary', tag='SanctuaryPersonnel', site='sanctuarypersonnel.com',
      sector='medical', area='the UK', logo='sanctuary.png', white=False, font='Jost', frac=0.50,
      cols=[C('Charcoal', '#404041', '#9CC8EE', '#E3F0FB')]*2, accreds='REC',
      k1=["Live Roles", "Social Workers wanted now"],
      d1=post("🤝", "Children's Social Worker in [local authority]", "[Team] · [locum or permanent] · [start date]", "sanctuarypersonnel.com", "#SocialWork #SocialWorkJobs #SanctuaryPersonnel"),
      figures=figs("5,200", "240", "4.6%", "6,500", "40 this month"),
      advice=["538 live jobs is a strong weekly number. Post it on a graphic.",
              "Never too big to care is a great line. Make it your sign-off.",
              "Your testimonials from team managers belong on quote graphics.",
              "Your site links X. Post each new role there as well as LinkedIn.",
              "Keep the four-colour mark on every post so Sanctuary is known."]),
 dict(kfix={'Placed This Week': 'Another GP placed this week', 'Candidate Spotlight': 'Meet one of our primary care team'}, slug='shr-group', name='SHR Group', short='SHR Group', tag='SHRGroup', site='shrgroup.uk',
      sector='medical', area='London', logo='shr.png', white=False, font='Montserrat', frac=0.56,
      cols=[C('Charcoal', '#1A1A1A', '#7FB6FE', '#E8F1FF')]*2, accreds='NHS framework',
      k1=["Live Roles", "GPs and ANPs wanted now"],
      d1=post("🩺", "Salaried GP in [location]", "[Sessions] · [practice or PCN] · [start date]", "shrgroup.uk", "#GPJobs #PrimaryCare #SHRGroup"),
      figures=figs("1,500", "90", "6.0%", "1,000", "17 this month"),
      advice=["166 five-star reviews and 96% satisfaction: put both on a graphic.",
              "NHS framework approved is your strongest client line. Lead with it.",
              "Your Guides and Insights articles can become LinkedIn carousels.",
              "Give GP, nursing, NHS 111 and PCN roles their own templates.",
              "Meritocracy, accountability and initiative suit a values series."]),
 dict(slug='skyhaven-healthcare', name='SkyHaven Healthcare', short='SkyHaven', tag='SkyHavenHealthcare', site='skyhavenhealthcare.com',
      sector='medical', area='Bolton', logo='skyhaven.png', white=False, font='Inter', frac=0.34,
      cols=[C('Teal', '#00799A', '#7FDAF0', '#DDF5FB')]*2, accreds='CQC-ready staff',
      k1=["Live Roles", "Care Assistants wanted"],
      d1=post("💙", "Care Assistant in Bolton", "[Setting] · [shift pattern] · [start date]", "skyhavenhealthcare.com", "#CareJobs #NorthWest #SkyHavenHealthcare"),
      figures=figs("900", "60", "6.7%", "500", "11 this month"),
      advice=["Your free reading and wellbeing sessions are a great candidate post.",
              "You're on three platforms. One template set keeps them consistent.",
              "Give each North West town you cover its own job template.",
              "24/7 staffing support makes a strong weekly client graphic.",
              "Keep the sky blue mark on every post so SkyHaven is known."]),
 dict(kfix=CARE, slug='sl-health-care-agency', name='SL Health Care Agency', short='SL Health Care', tag='SLHealthCare', site='slhealthcareagency.co.uk',
      sector='medical', area='Cardiff', logo='sl.png', white=False, font='Poppins', frac=0.34,
      cols=[C('Navy', '#292461', '#7FCFF1', '#DFF4FC')]*2, accreds=MED,
      k1=["Live Roles", "Carers wanted in Cardiff"],
      d1=post("💙", "Care Assistant in Cardiff", "[Setting] · [shift pattern] · [start date]", "slhealthcareagency.co.uk", "#CareJobs #Cardiff #SLHealthCare"),
      figures=figs("800", "55", "6.9%", "400", "10 this month"),
      advice=["No social channels are linked from your site. Add Facebook first.",
              "Your gallery page has real photos. Use them on every post.",
              "Enhanced DBS checks on every carer is a strong client graphic.",
              "Post shifts weekly with setting, area and start date.",
              "Trusted health care agency, Wales: make it your sign-off line."]),
 dict(kfix=CARE, slug='standby-healthcare', name='Standby Healthcare', short='Standby', tag='StandbyHealthcare', site='standbyhealthcare.com',
      sector='medical', area='Newcastle', logo='standby.png', white=True, font='Montserrat', frac=0.40,
      cols=[C('Purple', '#352C54', '#E6A5CD', '#F6E6F0'), C('Magenta', '#BD488F', '#E6A5CD', '#F6E6F0')], accreds=MED,
      k1=["Live Roles", "Support Workers wanted"],
      d1=post("⏻", "Residential Support Worker in [location]", "[Service type] · [shift pattern] · [start date]", "standbyhealthcare.com", "#SupportWorker #CareJobs #StandbyHealthcare"),
      figures=figs("1,300", "80", "6.2%", "900", "14 this month"),
      advice=["We're ready to Standby you is a great line. Make it your sign-off.",
              "You're on three platforms. One template set keeps them consistent.",
              "Give complex support, elderly care and children's residential templates.",
              "Supporting young people towards independence suits a story series.",
              "Keep the power-button mark on every post so it's known in the feed."]),
 dict(kfix=CARE, slug='pin-point-health', name='Pin Point Health', short='Pin-Point', tag='PinPointHealth', site='pinpoint-health.co.uk',
      sector='medical', area='Gateshead', logo='pinpoint.png', white=False, font='Figtree', frac=0.46,
      cols=[C('Blue', '#1E4FCB', '#8BE3E6', '#E1F7F8')]*2, accreds='CCS supplier',
      k1=["Live Roles", "Care workers wanted now"],
      d1=post("📍", "Care Worker in [location]", "[Setting] · [shift pattern] · [start date]", "pinpoint-health.co.uk", "#CareJobs #NorthEast #PinPointHealth"),
      figures=figs("2,100", "115", "5.5%", "1,700", "20 this month"),
      advice=["2,500+ care workers and a 98% fill rate: put both on a graphic.",
              "A 15 minute emergency response is a strong client post on its own.",
              "Your client success stories belong on weekly quote graphics.",
              "Give complex children's care and elderly care their own templates.",
              "Promote your care staff training with its own monthly post."]),
 dict(slug='accountancy-capital', name='Accountancy Capital', short='Accountancy Capital', tag='AccountancyCapital', site='accountancycapital.co.uk',
      sector='financial', area='London', logo='ac.png', white=False, font='Inter', frac=0.50,
      cols=[C('Navy', '#071C3C', '#9DB9D6', '#E8F0F7')]*2, accreds='ICAEW Fellow-founded',
      k1=["Live Roles", "Financial Controllers wanted"],
      d1=post("📊", "Financial Controller in London", "[Permanent, interim or fractional] · [sector] · [start date]", "accountancycapital.co.uk", "#FinanceJobs #FinancialController #AccountancyCapital"),
      figures=figs("2,600", "130", "5.0%", "2,400", "22 this month"),
      advice=["Founded by an ICAEW Fellow. Put Adrian on posts as your face.",
              "Your recent briefs make a strong weekly series. Post one a week.",
              "Give permanent, interim and fractional roles their own templates.",
              "Your YouTube playlist can be cut into short LinkedIn clips.",
              "FCA-regulated firms are a niche. Give them their own post series."]),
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
    d = dict(name=a['name'], short=a['short'], tag=a['tag'], slug=a['slug'], logo='r5/logos/' + a['logo'], logo_white=a['white'],
             font=a['font'], font_q=fq, head_weight=hw,
             colours=a['cols'], kickers=kick, drafts=drafts, photo=photo, accreds=a['accreds'],
             figures=a['figures'], advice=a['advice'], plat=meta_x.plat_from(a['figures']),
             **({'frac': a['frac']} if 'frac' in a else {}))
    json.dump(d, open('/home/claude/batch1/r5/cfg/%s.json' % a['slug'], 'w'), indent=1, ensure_ascii=False)
print('ok', len(A))
