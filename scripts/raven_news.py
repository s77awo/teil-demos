"""Live horizon scan for the Raven Housing Trust Brand Toolkit.

Pulls recent headlines from Google News searches and GOV.UK feeds and
writes them to raven-news.json. Run every few minutes by
.github/workflows/raven-news.yml, which commits the file to the `data`
branch (not main, so the demo pages do not redeploy each time).
Standard library only."""
import email.utils
import html
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

UA = 'Mozilla/5.0 (compatible; TeilHorizonScan/1.0; +https://teil.uk)'
NOW = datetime.now(timezone.utc)
MAX_AGE = {'Raven': 30, 'Political': 30}   # days; everything else 7
CAP = {'Raven': 10, 'Local': 15, 'Political': 10, 'National': 12, 'Trade': 15}
JOBS = re.compile(r'\b(jobs?|vacanc\w*|full time|part time|salary|recruiting for)\b|\|\s*\d{5,}|\d{6,}', re.I)
HOUSING = re.compile(r'hous|home|tenant|resident|landlord|damp|mould|repair|rent|council|regulat|estate|flat|ombudsman|evict|homeless|retrofit|building safety|cladding|fire', re.I)
OFFTOPIC = re.compile(r'€|\bTD\b|Ireland|Irish|Scotland|Scottish|Wales|Welsh|Northern Ireland|by-election|college', re.I)

# (scope, area, search) - Google News, last 7 days
GOOGLE = [
    ('Raven', 'Raven', '"Raven Housing Trust"'),
    ('Local', 'Surrey and Sussex', '("social housing" OR "housing association" OR "council housing") (Surrey OR Sussex OR Redhill OR Reigate OR Horley OR Crawley OR Horsham OR Epsom)'),
    ('Local', 'Outer London and coast', '("social housing" OR "housing association") (Croydon OR Sutton OR Worthing OR "Brighton and Hove")'),
    ('Local', 'Reigate and Banstead', '"Reigate and Banstead" housing'),
    ('National', 'Sector', '"Awaab\'s Law" OR "damp and mould" landlord'),
    ('National', 'Sector', '"Regulator of Social Housing" OR "consumer standards" housing'),
    ('National', 'Sector', '"social housing" (STAIRs OR "tenant access to information" OR transparency)'),
    ('Trade', 'Sector', 'site:insidehousing.co.uk'),
    ('Trade', 'Sector', 'site:housingtoday.co.uk'),
    ('Trade', 'Sector', 'site:24housing.co.uk'),
]
# (scope, area, source label, Atom feed)
GOVUK = [
    ('Political', 'National', 'Regulator of Social Housing', 'https://www.gov.uk/search/news-and-communications.atom?organisations%5B%5D=regulator-of-social-housing'),
    ('Political', 'National', 'Ministry of Housing, Communities and Local Government', 'https://www.gov.uk/search/news-and-communications.atom?organisations%5B%5D=ministry-of-housing-communities-and-local-government'),
    ('Political', 'National', 'Housing Ombudsman', 'https://www.gov.uk/search/news-and-communications.atom?organisations%5B%5D=housing-ombudsman'),
]


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/rss+xml, application/atom+xml, application/xml;q=0.9, */*;q=0.8'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def clean(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    return re.sub(r'\s+', ' ', s).strip()


def parse_date(s):
    if not s:
        return None
    try:
        d = email.utils.parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(s.replace('Z', '+00:00'))
        except ValueError:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    return d.astimezone(timezone.utc)


def google(scope, area, q):
    days = MAX_AGE.get(scope, 7)
    url = 'https://news.google.com/rss/search?' + urllib.parse.urlencode({'q': q + ' when:%dd' % days, 'hl': 'en-GB', 'gl': 'GB', 'ceid': 'GB:en'})
    root = ET.fromstring(get(url))
    out = []
    for it in root.iter('item'):
        title = clean(it.findtext('title'))
        src_el = it.find('source')
        source = clean(src_el.text) if src_el is not None else ''
        if source and title.endswith(' - ' + source):
            title = title[: -len(source) - 3]
        title = re.sub(r'^(News|Home|Opinion|Analysis|Insight)\s+-\s+', '', title)
        out.append({'t': title, 'src': source or 'Google News', 'url': it.findtext('link') or '',
                    'd': parse_date(it.findtext('pubDate')), 'scope': scope, 'area': area})
    return out


def govuk(scope, area, label, url):
    ns = {'a': 'http://www.w3.org/2005/Atom'}
    root = ET.fromstring(get(url))
    out = []
    for e in root.findall('a:entry', ns):
        link = e.find('a:link', ns)
        out.append({'t': clean(e.findtext('a:title', '', ns)), 'src': label,
                    'url': link.get('href') if link is not None else '',
                    'sum': clean(e.findtext('a:summary', '', ns))[:280],
                    'd': parse_date(e.findtext('a:updated', '', ns)), 'scope': scope, 'area': area})
    return out


def key(t):
    return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()[:90]


def main(path):
    items, errors = [], []
    for s, a, q in GOOGLE:
        try:
            items += google(s, a, q)
        except Exception as e:  # one failing feed must not stop the rest
            errors.append(f'Google News {q[:40]}: {e}')
    for s, a, label, url in GOVUK:
        try:
            items += govuk(s, a, label, url)
        except Exception as e:
            errors.append(f'{label}: {e}')
    seen, keep = set(), []
    order = {'Raven': 0, 'Local': 1, 'Political': 2, 'National': 3, 'Trade': 4}
    items.sort(key=lambda x: (order.get(x['scope'], 9), -(x['d'].timestamp() if x['d'] else 0)))
    for it in items:
        k = key(it['t'])
        if not it['t'] or k in seen or not it['d'] or NOW - it['d'] > timedelta(days=MAX_AGE.get(it['scope'], 7)):
            continue
        t = it['t']
        if JOBS.search(t) or re.match(r'(sign in|log in|subscribe)\b', t, re.I) or len(t.split()) < 4 or 'Inside Housing Living' in it['src']:
            continue
        if it['scope'] in ('Local', 'National') and (not HOUSING.search(t) or OFFTOPIC.search(t)):
            continue
        if it['scope'] == 'Trade' and OFFTOPIC.search(t):
            continue
        per = sum(1 for x in keep if x['scope'] == it['scope'])
        if per >= CAP.get(it['scope'], 10):
            continue
        seen.add(k)
        it['d'] = it['d'].strftime('%Y-%m-%dT%H:%M:%SZ')
        keep.append(it)
    keep.sort(key=lambda x: x['d'], reverse=True)
    keep = keep[:60]
    data = {'updated': NOW.strftime('%Y-%m-%dT%H:%M:%SZ'), 'count': len(keep), 'items': keep, 'errors': errors}
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f'{len(keep)} items, {len(errors)} feed errors')
    for e in errors:
        print(' -', e)
    if not keep and errors:
        sys.exit(1)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'raven-news.json')
