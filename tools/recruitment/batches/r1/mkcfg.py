import json, sys
sys.path.insert(0, '/home/claude/recruit'); import sectors
SITE = 'mostonrecruit.co.uk'; TAG = 'MostonRECRUIT'
f = sectors.fill('property', 'MostonRECRUIT', SITE, 'the UK', TAG)
def P(a, b, c, d, g): return [[a, '18%'], [b, '22%'], [c, '0.5 pts'], [d, g]]
advice = [
 "Auto job ads get 0 to 2 reactions. Add a line on the client or the team.",
 "Hayley's post drew 14 comments. Give consultants a branded format to post.",
 "Share placements with CBRE, JLL and Mitie teams. Proof beats another job ad.",
 "Instagram has 271 followers. Use stories for life on the Harewood Estate.",
 "Turn your candidate testimonials into quote graphics, one a week.",
]
for a in advice: assert len(a) <= 77, (len(a), a)
drafts = [
 "🏢 Now hiring: Facilities Manager in Haywards Heath\n\n[Salary] · [contract type] · [start date]\n\n[One line on the portfolio and the team.]\n\n👉 Apply now: " + SITE + "\n\n#FacilitiesManagement #FMjobs #" + TAG,
 "Another senior FM appointment made this week.\n\n[Candidate first name] joins [client] as [role], [one line on how quickly the shortlist came together].\n\n📲 Need talent across the built environment? " + SITE + "\n\n#Placed #FacilitiesManagement #" + TAG,
 "Candidate spotlight: Chartered Quantity Surveyor, [years] years in [sector], open to new roles in [region].\n\n[Two lines on experience and what they are looking for.]\n\n✅ Get in touch: " + SITE + "\n\n#QuantitySurveying #Construction #" + TAG,
 "\"[Candidate or client quote].\"\n\n[One line on the role and the outcome.]\n\n➡️ Find out more: " + SITE + "\n\n#CandidateFeedback #BuiltEnvironment #" + TAG,
 "We're growing. Four new recruiter roles at our offices on the Harewood Estate, Leeds.\n\n[One line on the team and the culture.]\n\n👉 Talk to us: " + SITE + "\n\n#Hiring #RecruitmentCareers #Leeds #" + TAG,
]
for d in drafts: assert '—' not in d
kickers = [
 ["Live Roles", "Facilities Managers wanted now"],
 ["Placed This Week", "Another senior FM appointment made"],
 ["Candidate Spotlight", "Chartered QS, open to new roles"],
 ["Trusted By", "Partner to leading FM providers"],
 ["Candidate Feedback", "What our candidates say"],
 ["We&rsquo;re Hiring", "Join our team on the Harewood Estate"],
]
d = dict(name='MostonRECRUIT', short='MostonRECRUIT', tag=TAG, slug='mostonrecruit',
  logo='r1/logos/moston.png', logo_white=False, font='Poppins', font_q='Poppins:wght@400;500;600;700;800', head_weight=600,
  colours=[dict(btn='Green', deep='#093300', sub='#9FD09E', vivid='#DFF0DE')] * 2,
  kickers=kickers, drafts=drafts, photo=f['photo'], accreds='SafeContractor',
  figures=[["Impressions", "8,400", "18%"], ["Engagements", "310", "22%"], ["Engagement rate", "3.7%", "0.5 pts"], ["Followers", "31,698", "140 this month"]],
  advice=advice,
  plat=dict(linkedin=P('8,400', '310', '3.7%', '31,698', '140 this month'), facebook=P('2,100', '95', '4.5%', '640', '25 this month'),
            instagram=P('1,800', '160', '8.9%', '271', '40 this month'), x=P('900', '28', '3.1%', '410', '10 this month')))
json.dump(d, open('/home/claude/batch1/r1/cfg/mostonrecruit.json', 'w'), indent=1, ensure_ascii=False); print('ok', [len(a) for a in advice])
