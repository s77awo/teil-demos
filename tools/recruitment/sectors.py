"""Sector themes for recruitment agency demos. Each agency config picks a
sector; its photo, headlines and post ideas come from here unless the agency
config overrides them. {short}, {site}, {area} and {tag} are filled per agency."""
P = '/home/claude/recruit/photos/'
def team(role): return "Meet [name], one of our {role}.\n\n[One line on what they love about the job.]\n\n👉 Talk to the team: {site}\n\n#MeetTheTeam #{tag} #Recruitment".replace('{role}', role)
SECTORS = {
 'property': dict(photo=P + 'property.jpg', label='property services and construction', kickers=[
   ["Live Roles", "Electricians wanted across {area}"],
   ["Placed This Week", "Another trades placement made"],
   ["Candidate Spotlight", "Experienced multi-trader, ready now"],
   ["Contractor Partners", "Trusted by housing contractors"],
   ["Client Testimonial", "What our contractor clients say"],
   ["We&rsquo;re Hiring", "Join our recruitment team"]],
  drafts=[
   "🔨 Now hiring: [trade] in {area}\n\n[Pay rate] · [contract type] · [start date]\n\n👉 Apply now: {site}\n\n#TradesJobs #Construction #{tag}",
   "Another [trade] placed with [contractor] this week.\n\n[One line on how quickly the role was filled.]\n\n📲 Need trades cover? {site}\n\n#Placed #SocialHousing #{tag}",
   "Candidate spotlight: [trade] with [years] years' experience, available now in {area}.\n\n[Two lines on tickets and experience.]\n\n✅ Get in touch: {site}\n\n#CandidateSpotlight #Trades #{tag}",
   "\"[Client quote].\"\n\n[One line on the role we filled.]\n\n➡️ Find out more: {site}\n\n#ClientFeedback #Construction #{tag}",
   team("consultants")]),
 'medical': dict(photo=P + 'medical.png', label='healthcare', kickers=[
   ["Nurses Wanted", "Band 5 nurses needed across {area}"],
   ["Placed This Week", "Another nurse placed in a new role"],
   ["Live Roles", "New healthcare roles this week"],
   ["Candidate Spotlight", "Meet one of our care professionals"],
   ["Client Testimonial", "What our healthcare clients say"],
   ["We&rsquo;re Hiring", "Join our consultant team"]],
  drafts=[
   "🩺 Now hiring: [role] in {area}\n\n[Band or pay] · [shift pattern] · [setting]\n\n👉 Apply now: {site}\n\n#NursingJobs #Healthcare #{tag}",
   "Another [role] placed with [trust or provider] this week.\n\n[One line on the placement.]\n\n📲 Need staff? {site}\n\n#Placed #NHS #{tag}",
   "Shifts available this weekend across {area}.\n\n[Settings and rates.]\n\n✅ Book in: {site}\n\n#AgencyNursing #CareJobs #{tag}",
   "\"[Clinician or client quote].\"\n\n[One line of context.]\n\n➡️ Find out more: {site}\n\n#Healthcare #Recruitment #{tag}",
   team("healthcare consultants")]),
 'financial': dict(photo=P + 'financial.png', label='financial services', kickers=[
   ["Live Roles", "Senior finance roles in {area}"],
   ["Placed This Week", "Another senior appointment made"],
   ["Market Insight", "What finance salaries are doing in 2027"],
   ["Candidate Spotlight", "Qualified accountant, open to offers"],
   ["Client Testimonial", "What our finance clients say"],
   ["We&rsquo;re Hiring", "Join our recruitment team"]],
  drafts=[
   "💼 Now hiring: [job title] in {area}\n\n[Salary] · [hybrid pattern] · [sector]\n\n👉 Apply now: {site}\n\n#FinanceJobs #Accountancy #{tag}",
   "Delighted to have placed a [job title] with [client] this week.\n\n[One line on the search.]\n\n📲 Hiring in finance? {site}\n\n#Placed #FinancialServices #{tag}",
   "Finance salaries: [one figure from the market].\n\n[Two lines on what it means for hiring managers.]\n\n✅ Read more: {site}\n\n#MarketInsight #SalaryGuide #{tag}",
   "\"[Client quote].\"\n\n[One line of context.]\n\n➡️ Find out more: {site}\n\n#ClientFeedback #Recruitment #{tag}",
   team("finance consultants")]),
 'generic': dict(photo=P + 'generic.png', label='recruitment', kickers=[
   ["Live Roles", "New roles across {area} this week"],
   ["Placed This Week", "Another candidate placed"],
   ["Candidate Spotlight", "Meet a candidate ready to start"],
   ["Market Insight", "What candidates want in 2027"],
   ["Client Testimonial", "What our clients say"],
   ["We&rsquo;re Hiring", "Join our recruitment team"]],
  drafts=[
   "📣 Now hiring: [job title] in {area}\n\n[Salary] · [contract] · [location]\n\n👉 Apply now: {site}\n\n#Jobs #Hiring #{tag}",
   "Another placement made this week with [client].\n\n[One line on the role.]\n\n📲 Hiring? {site}\n\n#Placed #Recruitment #{tag}",
   "Candidate spotlight: [job title], available now.\n\n[Two lines on their experience.]\n\n✅ Get in touch: {site}\n\n#CandidateSpotlight #Jobs #{tag}",
   "\"[Client quote].\"\n\n[One line of context.]\n\n➡️ Find out more: {site}\n\n#ClientFeedback #Recruitment #{tag}",
   team("consultants")]),
}
def fill(sector, short, site, area, tag):
    S = SECTORS[sector]; f = lambda x: x.replace('{short}', short).replace('{site}', site).replace('{area}', area).replace('{tag}', tag)
    return dict(photo=S['photo'], kickers=[[k, f(e)] for k, e in S['kickers']], drafts=[f(d) for d in S['drafts']])
