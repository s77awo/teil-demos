"""Recruitment Brand Toolkit, batch 7 (agencies-100.xlsx rows 63 to 72).
Writes /home/claude/batch1/r7/cfg/<slug>.json for build_recruit.py."""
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
 dict(kfix=K('Insurance professional, open to offers', 'What insurance hiring looks like in 2027'), slug='harrison-holgate', name='Harrison Holgate', short='Harrison Holgate', tag='HarrisonHolgate', site='harrisonholgate.com',
      sector='financial', area='London', logo='hh.png', white=True, font='Montserrat', frac=0.50,
      cols=[C('Maroon', '#3B1718', '#E2A97F', '#F6E9DF'), C('Black', '#111111', '#E2A97F', '#F6E9DF')], accreds=FIN,
      k1=["Live Roles", "Insurance roles in London"],
      d1=post("🛡️", "Claims Handler in the City", "[Salary] · [Lloyd's or company market] · [hybrid pattern]", "harrisonholgate.com", "#InsuranceJobs #LloydsMarket #HarrisonHolgate"),
      figures=figs("1,600", "85", "5.3%", "1,400", "13 this month"),
      advice=["Specialist advisors since 2006. Pin that line on your LinkedIn page.",
              "You're on TikTok already. Use the story size for quick role videos.",
              "Give broking, underwriting and claims their own job templates.",
              "Your job alerts deserve a monthly post: sign up, get roles first.",
              "Turn London, Lloyd's and regional into a three-market graphic."]),
 dict(slug='headstar', name='Headstar', short='Headstar', tag='Headstar', site='headstar.co.uk',
      sector='financial', area='Leeds', logo='headstar.png', white=True, font='Poppins', frac=0.46,
      cols=[C('Navy', '#1F2A44', '#6FF8CC', '#E3FCF4'), C('Indigo', '#16163F', '#7994D1', '#E6ECF8')], accreds=FIN,
      k1=["Live Roles", "Finance roles in Leeds"],
      d1=post("📊", "Financial Controller in Leeds", "[Salary] · [hybrid pattern] · [sector]", "headstar.co.uk", "#FinanceJobs #Leeds #Headstar"),
      figures=figs("1,300", "75", "5.8%", "1,000", "11 this month"),
      advice=["Founded by qualified FDs. Lead every client post with that line.",
              "Your YouTube videos can become short LinkedIn and Instagram clips.",
              "Give recruitment and part-time FD services their own templates.",
              "The hidden costs of a weak finance team makes a strong carousel.",
              "Your reviews are a ready-made testimonial series. Post one a week."]),
 dict(kfix=K('Banking professional, open to offers', 'What banking hiring looks like in 2027'), slug='market-talent', name='Market Talent', short='Market Talent', tag='MarketTalent', site='markettalent.co.uk',
      sector='financial', area='London', logo='market-talent.png', white=False, font='Rajdhani', frac=0.36,
      cols=[C('Charcoal', '#2B2E34', '#FFD100', '#FFF6CC'), C('Graphite', '#434341', '#FFD100', '#FFF6CC')], accreds=FIN,
      k1=["Live Roles", "Banking roles in London"],
      d1=post("🏦", "Credit Analyst in London", "[Salary] · [bank type] · [hybrid pattern]", "markettalent.co.uk", "#BankingJobs #London #MarketTalent"),
      figures=figs("1,700", "90", "5.3%", "1,500", "14 this month"),
      advice=["Finding Talent, Building Futures is your line. Use it as a sign-off.",
              "You're on Facebook, LinkedIn and X. One template set covers all three.",
              "Give banking, fintech and interim roles their own templates.",
              "Your weekly banking mandates can become a Monday roles round-up.",
              "Clients who have stayed since day one make a strong quote series."]),
 dict(slug='merje', name='MERJE', short='MERJE', tag='MERJE', site='merje.com',
      sector='financial', area='London and Manchester', logo='merje.png', white=False, font='Roboto', frac=0.30,
      cols=[C('Navy', '#001B3D', '#009FB7', '#DDF3F6'), C('Ink', '#03263B', '#FCBA04', '#FFF3D1')], accreds=FIN,
      k1=["Live Roles", "Financial services roles"],
      d1=post("📈", "Financial Crime Manager in London", "[Salary] · [permanent or interim] · [hybrid pattern]", "merje.com", "#FinancialServices #Compliance #MERJE"),
      figures=figs("2,400", "130", "5.4%", "2,100", "18 this month"),
      advice=["You're on LinkedIn and Instagram. Use the portrait size on both.",
              "Give governance, finance, operations and insurance a template each.",
              "Your candidate star ratings make a strong weekly review graphic.",
              "Hot Off the Press posts can become a monthly LinkedIn carousel.",
              "Show your events with a story template and a save-the-date post."]),
 dict(kfix=K('Insurance professional, open to offers', 'What insurance hiring looks like in 2027'), slug='nashrock-insurance-recruitment', name='Nashrock Insurance Recruitment', short='Nashrock', tag='NashrockRecruitment', site='nashrock.co.uk',
      sector='financial', area='London', logo='nashrock.png', white=True, font='Montserrat', frac=0.42,
      cols=[C('Teal', '#0E4446', '#7CC4C4', '#E3F3F3'), C('Rose', '#3A1F2B', '#E07A9C', '#FBE6EE')], accreds=FIN,
      k1=["Live Roles", "Insurance roles in London"],
      d1=post("🛡️", "Account Handler in the City", "[Salary] · [broker, insurer or MGA] · [hybrid pattern]", "nashrock.co.uk", "#InsuranceJobs #LondonMarket #Nashrock"),
      figures=figs("1,200", "70", "5.8%", "1,000", "10 this month"),
      advice=["Your new logo deserves a launch post on all three channels.",
              "Where people and possibility connect: make it your sign-off line.",
              "You're on Facebook, Instagram and LinkedIn. One set fits all three.",
              "Give broking, underwriting and claims their own job templates.",
              "Your referral scheme makes a strong monthly Instagram story."]),
 dict(kfix=K('Fund accountant, open to offers', 'What fund management hiring looks like in 2027'), slug='one-ten-associates', name='One Ten Associates', short='One Ten', tag='OneTenAssociates', site='onetenassociates.com',
      sector='financial', area='London', logo='one-ten.png', white=True, font='Nunito Sans', frac=0.36,
      cols=[C('Black', '#111111', '#E12087', '#FCE3F0'), C('Grey', '#3A3A3C', '#E12087', '#FCE3F0')], accreds=FIN,
      k1=["Live Roles", "Fund management roles"],
      d1=post("📈", "Fund Controller in London", "[Salary] · [hedge, PE or credit fund] · [hybrid pattern]", "onetenassociates.com", "#FundManagement #PrivateEquity #OneTenAssociates"),
      figures=figs("1,100", "65", "5.9%", "900", "9 this month"),
      advice=["No social channels are linked from your site. Add LinkedIn first.",
              "Connected, trustworthy, experienced makes a strong pinned graphic.",
              "London and Dubai each deserve their own role templates.",
              "Give CFO, operations and investor relations roles their own looks.",
              "Award-winning since 2011. Put that line on every client post."]),
 dict(kfix=K('Financial planner, open to offers', 'What wealth hiring looks like in 2027'), slug='roland-dowell', name='Roland Dowell', short='Roland Dowell', tag='RolandDowell', site='rolanddowell.com',
      sector='financial', area='London', logo='roland-dowell.png', white=True, font='Open Sans', frac=0.52,
      cols=[C('Slate', '#313538', '#9FC3E6', '#E6EFF8'), C('Blue', '#04478B', '#B8BDC0', '#EEF0F1')], accreds=FIN,
      k1=["Live Roles", "Wealth roles in London"],
      d1=post("💼", "Chartered Financial Planner in London", "[Salary] · [private bank or IFA] · [hybrid pattern]", "rolanddowell.com", "#WealthManagement #FinancialPlanning #RolandDowell"),
      figures=figs("1,000", "60", "6.0%", "800", "8 this month"),
      advice=["Boutique headhunters since 2001. Lead every client post with that.",
              "Only LinkedIn is linked from your site. Add Instagram for paraplanners.",
              "Your vacancy list can become a weekly LinkedIn roles round-up.",
              "Give planner, paraplanner and BD roles their own templates.",
              "Your client list makes a strong logo wall graphic, once approved."]),
 dict(kfix=K('Corporate finance professional, open to offers', 'What deal team hiring looks like in 2027'), slug='thompson-taylor', name='Thompson Taylor', short='Thompson Taylor', tag='ThompsonTaylor', site='thompsontaylor.co.uk',
      sector='financial', area='London', logo='thompson-taylor.png', white=True, font='PT Serif', frac=0.5,
      cols=[C('Ink', '#1D1E20', '#549CBF', '#E3F0F6'), C('Navy', '#1B2A3A', '#549CBF', '#E3F0F6')], accreds=FIN,
      k1=["Live Roles", "Corporate finance roles"],
      d1=post("📈", "M&A Associate in London", "[Salary] · [advisory or investing] · [deal focus]", "thompsontaylor.co.uk", "#CorporateFinance #MandA #ThompsonTaylor"),
      figures=figs("1,100", "60", "5.5%", "900", "9 this month"),
      advice=["No social channels are linked from your site. Add LinkedIn first.",
              "Twenty years in corporate finance and ECM. Pin that on LinkedIn.",
              "Give advisory, banking and investing roles their own templates.",
              "Your testimonials page makes a ready-made weekly quote series.",
              "Founded in 2009. Mark the anniversary with a team photo post."]),
 dict(slug='tait-mackay', name='Tait Mackay', short='Tait Mackay', tag='TaitMackay', site='taitmackay.co.uk',
      sector='financial', area='Edinburgh', logo='tait-mackay.png', white=False, font='Outfit', frac=0.44,
      cols=[C('Navy', '#1C1B33', '#2FEBC6', '#DDFBF5'), C('Charcoal', '#404040', '#2FEBC6', '#DDFBF5')], accreds=FIN,
      k1=["Live Roles", "Accountancy roles in Scotland"],
      d1=post("📊", "Finance Manager in Edinburgh", "[Salary] · [hybrid pattern] · [sector]", "taitmackay.co.uk", "#AccountancyJobs #Edinburgh #TaitMackay"),
      figures=figs("900", "55", "6.1%", "700", "8 this month"),
      advice=["Only Eddie's own LinkedIn is linked. A company page would help.",
              "Personally managed by Eddie Tait: make it your pinned post line.",
              "Your stag is a strong icon. Use it alone on the square templates.",
              "Give newly qualified through to CFO roles their own templates.",
              "Experienced, proven, reliable makes a strong three-part graphic."]),
 dict(slug='talent-accountancy-finance', name='Talent Accountancy & Finance', short='Talent', tag='TalentRecruitmentGroup', site='talent-finance.co.uk',
      sector='financial', area='Manchester', logo='talent.png', white=False, font='Josefin Sans', frac=0.46,
      cols=[C('Teal', '#1B5F65', '#6BA2A7', '#E4EFF0'), C('Charcoal', '#212121', '#6BA2A7', '#E4EFF0')], accreds=FIN,
      k1=["Live Roles", "Finance roles in Manchester"],
      d1=post("📊", "Management Accountant in Manchester", "[Salary] · [hybrid pattern] · [sector]", "talent-finance.co.uk", "#FinanceJobs #Manchester #TalentRecruitmentGroup"),
      figures=figs("1,000", "60", "6.0%", "800", "9 this month"),
      advice=["Your site links to Talent Education's socials. Add finance pages.",
              "14 day average fill time is a strong stat. Pin it on LinkedIn.",
              "Run by a CIMA-qualified director. Lead every client post with it.",
              "Your Chadderton FC sponsorship makes a great matchday post.",
              "Give permanent, interim and senior roles their own templates."]),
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
    fq = {'Ubuntu': 'Ubuntu:wght@400;500;700', 'Lato': 'Lato:wght@400;700;900', 'Rajdhani': 'Rajdhani:wght@400;500;600;700', 'PT Serif': 'PT+Serif:wght@400;700', 'Josefin Sans': 'Josefin+Sans:wght@400;500;600;700', 'Nunito Sans': 'Nunito+Sans:wght@400;500;600;700;800', 'Open Sans': 'Open+Sans:wght@400;500;600;700;800'}.get(a['font'], fq)
    hw = 400 if (a['font'] in SINGLE or a['font'] == 'DM Serif Display') else 700
    d = dict(name=a['name'], short=a['short'], tag=a['tag'], slug=a['slug'], logo='r7/logos/' + a['logo'], logo_white=a['white'],
             font=a['font'], font_q=fq, head_weight=hw,
             colours=a['cols'], kickers=kick, drafts=drafts, photo=photo, accreds=a['accreds'],
             figures=a['figures'], advice=a['advice'], plat=meta_x.plat_from(a['figures']),
             **({'frac': a['frac']} if 'frac' in a else {}))
    json.dump(d, open('/home/claude/batch1/r7/cfg/%s.json' % a['slug'], 'w'), indent=1, ensure_ascii=False)
print('ok', len(A))
