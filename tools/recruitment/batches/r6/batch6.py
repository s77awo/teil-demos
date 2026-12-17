"""Recruitment Brand Toolkit, batch 6 (agencies-100.xlsx rows 53 to 62).
Writes /home/claude/batch1/r6/cfg/<slug>.json for build_recruit.py."""
import json, sys
sys.path.insert(0, '/home/claude/recruit'); import sectors
sys.path.insert(0, '/home/claude/batch1'); import meta_x
def C(btn, deep, sub, vivid): return dict(btn=btn, deep=deep, sub=sub, vivid=vivid)
def figs(imp, eng, rate, fol, g): return [["Impressions", imp, "18%"], ["Engagements", eng, "22%"], ["Engagement rate", rate, "0.5 pts"], ["Followers", fol, g]]
SINGLE = {'Varela Round', 'Secular One', 'Anton'}
CONS = "Constructionline or CHAS"
def post(icon, role, line, site, tags): return "%s Now hiring: %s\n\n%s\n\n👉 Apply now: %s\n\n%s" % (icon, role, line, site, tags)
MED = "NHS framework or REC"
def K(spot, insight=None):
    d = {'Candidate Spotlight': spot}
    if insight: d['Market Insight'] = insight
    return d
FIN = 'REC'
A = [
 dict(slug='afr-consulting', name='AFR Consulting', short='AFR Consulting', tag='AFRConsulting', site='afrconsulting.co.uk',
      sector='financial', area='Lancashire', logo='afr.png', white=False, font='Poppins', frac=0.36,
      cols=[C('Plum', '#8D1251', '#D9A3BF', '#F6E6EE')]*2, accreds=FIN,
      k1=["Live Roles", "Accountants wanted in Lancashire"],
      d1=post("📊", "Management Accountant in Blackburn", "[Salary] · [hybrid pattern] · [sector]", "afrconsulting.co.uk", "#AccountancyJobs #Lancashire #AFRConsulting"),
      figures=figs("1,400", "80", "5.7%", "1,100", "12 this month"),
      advice=["Numbers are your life, people are ours: make it your sign-off line.",
              "Director-led since 2004. Put that on a pinned LinkedIn graphic.",
              "Only LinkedIn is linked from your site. Add Instagram for juniors.",
              "Give Blackburn, Preston and North Manchester their own templates.",
              "Your blog posts can become short LinkedIn carousels each month."]),
 dict(kfix=K('Compliance professional, open to offers', 'What compliance hiring looks like in 2027'), slug='ajb-executive-search', name='AJB Executive Search', short='AJB', tag='AJBExecutiveSearch', site='ajbfinancialrecruitment.co.uk',
      sector='financial', area='London', logo='ajb.png', white=True, font='Ubuntu', frac=0.56,
      cols=[C('Navy', '#202634', '#8FCDE7', '#E2F2F9'), C('Blue', '#1B6F94', '#8FCDE7', '#E2F2F9')], accreds=FIN,
      k1=["Live Roles", "Compliance roles in London"],
      d1=post("🏦", "Compliance Officer in London", "[Salary] · [firm type] · [start date]", "ajbfinancialrecruitment.co.uk", "#ComplianceJobs #FinancialServices #AJBExecutiveSearch"),
      figures=figs("1,500", "75", "5.0%", "1,300", "11 this month"),
      advice=["A boutique since 2003. Lead every client post with that line.",
              "You're on Facebook and LinkedIn. One template set fits both.",
              "Give compliance, company secretarial and banking their own templates.",
              "Your trusted clients make a strong logo wall graphic, once approved.",
              "Post each new role on LinkedIn the day it goes live."]),
 dict(slug='alf-recruit', name='ALF Recruit', short='ALF Recruit', tag='ALFRecruit', site='alfrecruit.co.uk',
      sector='financial', area='Manchester', logo='alf.png', white=True, font='Poppins', frac=0.46,
      cols=[C('Ink', '#172221', '#9BD7D8', '#E3F4F4'), C('Slate', '#4F5B66', '#9BD7D8', '#E3F4F4')], accreds=FIN,
      k1=["Live Roles", "Finance roles in Manchester"],
      d1=post("📈", "Financial Controller in Manchester", "[Salary] · [hybrid pattern] · [sector]", "alfrecruit.co.uk", "#FinanceJobs #Manchester #ALFRecruit"),
      figures=figs("1,100", "70", "6.4%", "800", "10 this month"),
      advice=["No social channels are linked from your site. Add LinkedIn first.",
              "Your North West salary guide deserves its own launch post series.",
              "Search. Recruit. Retain. makes a strong three-part graphic.",
              "Give permanent, temporary and executive roles their own templates.",
              "Quality over quantity is your line. Put it on a pinned post."]),
 dict(kfix=K('Insurance professional, open to offers', 'What insurance hiring looks like in 2027'), slug='arthur', name='Arthur', short='Arthur', tag='ArthurRecruitment', site='arthur.co.uk',
      sector='financial', area='London', logo='arthur.png', white=True, font='Manrope', frac=0.40,
      cols=[C('Black', '#141414', '#F28AA8', '#FCE4EC'), C('Red', '#B5003A', '#F28AA8', '#FCE4EC')], accreds='Sunday Times Best Places to Work',
      k1=["Live Roles", "Insurance roles in London"],
      d1=post("🛡️", "Claims Manager in London", "[Salary] · [market or carrier] · [start date]", "arthur.co.uk", "#InsuranceJobs #LondonMarket #Arthur"),
      figures=figs("3,600", "170", "4.7%", "3,400", "28 this month"),
      advice=["Insuring talent. is a great line. Use it as your sign-off.",
              "Sunday Times Best Places to Work: put it on a pinned graphic.",
              "You're on LinkedIn and Instagram. One template set fits both.",
              "Give claims, underwriting, actuarial and compliance own templates.",
              "Keep the red mark on every post so Arthur is known in the feed."]),
 dict(kfix=K('Practice-trained accountant, open to offers', 'What audit and tax hiring looks like in 2027'), slug='baker-thornton', name='Baker Thornton', short='Baker Thornton', tag='BakerThornton', site='bakerthornton.com',
      sector='financial', area='the UK', logo='baker.png', white=False, font='Inter', frac=0.50,
      cols=[C('Navy', '#15295A', '#A7B6D8', '#E8EDF7')]*2, accreds=FIN,
      k1=["Live Roles", "Audit and tax roles open now"],
      d1=post("🧾", "Audit Manager in [location]", "[Salary] · [firm size] · [hybrid pattern]", "bakerthornton.com", "#AuditJobs #TaxJobs #BakerThornton"),
      figures=figs("1,600", "85", "5.3%", "1,300", "13 this month"),
      advice=["Practice-trained talent only. Lead every post with that focus.",
              "UK, US and Canada is a rare reach. Show all three on a graphic.",
              "You're on LinkedIn and Instagram. One template set fits both.",
              "Give audit, tax and advisory roles their own templates.",
              "Top 10 to 100 firms is a strong client line. Pin it."]),
 dict(kfix=K('Banking professional, open to offers', 'What banking hiring looks like in 2027'), slug='campbell-and-fletcher', name='Campbell & Fletcher', short='Campbell & Fletcher', tag='CampbellFletcher', site='cfrecruitment.co.uk',
      sector='financial', area='Manchester', logo='cf.png', white=False, font='Playfair Display', frac=0.40,
      cols=[C('Navy', '#36345F', '#8FCBEA', '#E2F2FA')]*2, accreds='Women in Finance Charter',
      k1=["Live Roles", "Banking roles in Manchester"],
      d1=post("🏦", "Relationship Manager in Manchester", "[Salary] · [bank type] · [start date]", "cfrecruitment.co.uk", "#BankingJobs #Manchester #CampbellFletcher"),
      figures=figs("900", "60", "6.7%", "600", "9 this month"),
      advice=["No social channels are linked from your site. Add LinkedIn first.",
              "Alison's 20 years in senior banking is your strongest post.",
              "Recruitment without compromise: make it your sign-off line.",
              "Your Women in Finance Charter work deserves its own post series.",
              "Give banking, financial services and commercial their own templates."]),
 dict(kfix=K('Wealth manager, open to offers', 'What wealth hiring looks like in 2027'), slug='credencia-talent-partners', name='Credencia Talent Partners', short='Credencia', tag='CredenciaTalent', site='credenciatalent.com',
      sector='financial', area='London', logo='credencia.png', white=False, font='Playfair Display', frac=0.40,
      cols=[C('Navy', '#203A65', '#FFE07A', '#FFF6D6')]*2, accreds=FIN,
      k1=["Live Roles", "Wealth roles in London"],
      d1=post("💼", "Investment Manager in London", "[Salary] · [firm type] · [start date]", "credenciatalent.com", "#WealthManagement #FinanceJobs #Credencia"),
      figures=figs("1,000", "70", "7.0%", "650", "10 this month"),
      advice=["Sixteen years as in-house head of recruiting. Lead with that story.",
              "Your site is written in your own voice. Keep posts in it too.",
              "Give retained, embedded and contingent search their own templates.",
              "Only LinkedIn is linked from your site. Post there three times a week.",
              "Keep the gold C on every post so Credencia is known in the feed."]),
 dict(kfix=K('Insurance professional, open to offers', 'What insurance hiring looks like in 2027'), slug='f-squared-recruitment', name='F Squared Recruitment', short='F Squared', tag='FSquaredRecruitment', site='fsquaredrecruitment.co.uk',
      sector='financial', area='London', logo='f2.png', white=False, font='Roboto', frac=0.20,
      cols=[C('Navy', '#032E42', '#F2A79E', '#FCE7E4')]*2, accreds=FIN,
      k1=["Live Roles", "Insurance roles in London"],
      d1=post("🛡️", "Underwriter in London", "[Salary] · [market or carrier] · [start date]", "fsquaredrecruitment.co.uk", "#InsuranceJobs #LondonMarket #FSquared"),
      figures=figs("1,300", "75", "5.8%", "1,000", "11 this month"),
      advice=["Founded by market-leading recruiters in 2018: say it on every post.",
              "Your client testimonials belong on social as weekly quote graphics.",
              "Your benchmarking service makes a strong monthly client post.",
              "Introduce the directors one at a time with a short profile post.",
              "Keep the red F squared on every post so it's known in the feed."]),
 dict(kfix=K('Wealth manager, open to offers', 'What wealth hiring looks like in 2027'), slug='fram-search', name='Fram Search', short='Fram Search', tag='FramSearch', site='framexec.com',
      sector='financial', area='London and Manchester', logo='fram.png', white=True, font='Lato', frac=0.24,
      cols=[C('Slate', '#434F58', '#D8E07A', '#F4F7D9'), C('Charcoal', '#2A2F33', '#D8E07A', '#F4F7D9')], accreds=FIN,
      k1=["Live Roles", "Wealth roles open now"],
      d1=post("🔎", "Head of Distribution in London", "[Salary] · [firm type] · [start date]", "framexec.com", "#WealthManagement #AssetManagement #FramSearch"),
      figures=figs("1,700", "90", "5.3%", "1,500", "13 this month"),
      advice=["A 100% retained completion rate is a strong pinned graphic.",
              "Founded in 2010: 15 years of specialist search. Lead with it.",
              "Your Research and Insight articles can become LinkedIn carousels.",
              "Give wealth, asset management and VC roles their own templates.",
              "Ahead, Forth, Forward is a great line. Use it as your sign-off."]),
 dict(kfix=K('Solicitor or accountant, open to offers', 'What legal and practice hiring looks like in 2027'), slug='hawthorne-finch', name='Hawthorne-Finch Talent Solutions', short='Hawthorne-Finch', tag='HawthorneFinch', site='h-fts.com',
      sector='financial', area='York', logo='hf.png', white=True, font='Montserrat', frac=0.60,
      cols=[C('Green', '#365F00', '#B5CF8F', '#EEF5E4'), C('Charcoal', '#3D3B3A', '#B5CF8F', '#EEF5E4')], accreds=FIN,
      k1=["Live Roles", "Legal and practice roles"],
      d1=post("⚖️", "Solicitor in [location]", "[Salary] · [practice area] · [firm size]", "h-fts.com", "#LegalJobs #AccountancyJobs #HawthorneFinch"),
      figures=figs("1,100", "70", "6.4%", "800", "10 this month"),
      advice=["Introduce David and Lee with a short post each. People buy people.",
              "You're on LinkedIn and Instagram. One template set fits both.",
              "Give legal practice and accountancy practice their own templates.",
              "Trustworthy, transparent, customised: a strong three-part series.",
              "Post roles by region: London, Yorkshire, North West and Midlands."]),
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
    fq = {'Ubuntu': 'Ubuntu:wght@400;500;700', 'Lato': 'Lato:wght@400;700;900'}.get(a['font'], fq)
    hw = 400 if (a['font'] in SINGLE or a['font'] == 'DM Serif Display') else 700
    d = dict(name=a['name'], short=a['short'], tag=a['tag'], slug=a['slug'], logo='r6/logos/' + a['logo'], logo_white=a['white'],
             font=a['font'], font_q=fq, head_weight=hw,
             colours=a['cols'], kickers=kick, drafts=drafts, photo=photo, accreds=a['accreds'],
             figures=a['figures'], advice=a['advice'], plat=meta_x.plat_from(a['figures']),
             **({'frac': a['frac']} if 'frac' in a else {}))
    json.dump(d, open('/home/claude/batch1/r6/cfg/%s.json' % a['slug'], 'w'), indent=1, ensure_ascii=False)
print('ok', len(A))
