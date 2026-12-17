"""Brand Toolkit prospect demo in the original Echelon style (Fade / Solid /
Banner, LinkedIn post and A4 cover), for one company.
Usage: python3 build_echelon_style.py <config.json> <out.html>
Two colourways. A coloured logo stays exactly as supplied: on the White
colourway it sits straight on the white fade; on the brand colourway it
sits on a small white plate. A white logo (Prestige) needs no plate."""
import base64, io, json, re, sys
from PIL import Image, ImageDraw

C = json.load(open(sys.argv[1])); OUT = sys.argv[2]
s = open('/home/claude/recruit/template-recruit.html').read()
n = 0
def rep(old, new, count=1):
    global s, n
    c = s.count(old); assert c == count, (c, old[:110]); s = s.replace(old, new); n += 1
def png(im):
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

NAME, SHORT, TAG = C['name'], C['short'], C['tag']
logo = Image.open('/home/claude/batch1/' + C['logo']).convert('RGBA')
logo = logo.crop(logo.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())
W0, H0 = logo.size
def plated(im):
    p = int(max(im.size) * 0.07) + 6
    c = Image.new('RGBA', (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0))
    ImageDraw.Draw(c).rounded_rectangle([0, 0, c.width - 1, c.height - 1], radius=int(p * 0.8), fill=(255, 255, 255, 255))
    c.alpha_composite(im, (p, p)); return c
def tile(bg):
    t = Image.new('RGBA', (240, 240), bg); k = min(200 / W0, 150 / H0)
    im = logo.resize((int(W0 * k), int(H0 * k)), Image.LANCZOS); t.alpha_composite(im, ((240 - im.width) // 2, (240 - im.height) // 2)); return png(t)
asp = W0 / H0
FRAC = 0.16 if asp < 1.2 else (0.26 if asp < 2.2 else (0.33 if asp < 3.5 else 0.37))
FRAC = C.get('frac', FRAC)   # per-company override for logos that read small
c0, c1 = C['colours'][0], C['colours'][1]
if C.get('logo_white'):
    BR = [dict(btn=c0['btn'], c=c0['deep'], ink=c0['deep'], knock=png(logo), tile=tile(c0['deep']), frac=FRAC),
          dict(btn=c1['btn'], c=c1['deep'], ink=c1['deep'], knock=png(logo), tile=tile(c0['deep']), frac=FRAC)]
else:
    BR = [dict(btn='White', c='#FFFFFF', ink=c0['deep'], knock=png(logo), tile=tile('#FFFFFF'), frac=FRAC),
          dict(btn=c0['btn'], c=c0['deep'], ink=c0['deep'], knock=png(plated(logo)), tile=tile('#FFFFFF'), frac=FRAC * 1.12)]

# ── header comment, title, footer
a = s.index("     TEIL - BRAND TOOLKIT, ECHELON"); b = s.index("     The page is shared with prospects")
s = s[:a] + "     TEIL - BRAND TOOLKIT, %s  (standalone page)\n     Paste into a single Squarespace code block on this page.\n\n     PROSPECT DEMO for %s in the Teil toolkit style: Fade, Solid and\n     Banner layouts; the company logo exactly as supplied.\n\n" % (NAME.upper(), NAME) + s[b:]; n += 1
rep("<h1>Welcome to your Brand Toolkit, Echelon</h1>", "<h1>Welcome to your Brand Toolkit, %s</h1>" % SHORT)
rep("<span>Prepared for Echelon Group</span>", "<span>Prepared for %s</span>" % NAME)

# ── font and config
rep("family=Source+Sans+3:wght@600;700;800&family=Poppins", "family=%s&family=Poppins" % C['font_q'])
rep("""  ASSET_FONT: '"Source Sans 3"'""", """  ASSET_FONT: '"%s"'""" % C['font'])
rep("  HEAD_WEIGHT: 700,     // Source Sans 3 Bold, to sit with the HERON wordmark", "  HEAD_WEIGHT: %d,     // headline weight" % C['head_weight'])
rep("  ACCENT: '#009FE3',    // Echelon blue. The switch sets each group brand's colour (EIP #42FF99 and the others).",
    "  ACCENT: '%s',    // first colourway; the switch sets the other." % BR[0]['c'])
rep("  LOGO_FRAC: 0.11,      // logo width as a fraction of the canvas.\n                        // The Echelon logo is stacked, taller than wide.",
    "  LOGO_FRAC: %.2f,      // logo width as a fraction of the canvas, set per colourway." % BR[0]['frac'])

# ── brand box
s = re.sub(r'<img class="hx-brandtile" src="data:[^"]+" alt="Echelon Consultancy logo">',
           lambda m: '<img class="hx-brandtile" src="%s" alt="%s logo">' % (BR[0]['tile'], NAME), s, count=1); n += 1
a = s.index('            <button class="hx-sw on" data-c="#009FE3"'); b = s.index('</button>', s.index('data-b="3"')) + len('</button>')
s = s[:a] + '\n'.join('            <button class="hx-sw%s" data-c="%s" data-b="%d" aria-pressed="%s"><i style="background:%s%s"></i>%s</button>'
                      % (' on' if i == 0 else '', B['c'], i, 'true' if i == 0 else 'false', B['c'],
                         ';box-shadow:inset 0 0 0 1px #D0D0D0' if B['c'] == '#FFFFFF' else '', B['btn']) for i, B in enumerate(BR)) + s[b:]; n += 1
a = s.index("/* Echelon Group: the four brands share one style."); b = s.index("HX_BRANDS.forEach")
brands = [{'name': NAME, 'slug': C['slug'], 'ink': B['ink'], 'frac': B['frac'], 'knock': B['knock'], 'tile': B['tile']} for B in BR]
s = s[:a] + """/* %s: the logo exactly as supplied, in two colourways from the
   company's own website. The switch sets the logo version, its size and
   the headline ink on light colours. */
var HX_BRAND_SLUG = '%s', HX_BRAND_NAME = '%s', HX_INK = '%s';
window.hxDraftTag = function(){ return '%s'; };   /* company hashtag on draft posts */
var HX_BRANDS = %s;
""" % (NAME, C['slug'], NAME.replace("'", "\\'"), BR[0]['ink'], TAG, json.dumps(brands)) + s[b:]; n += 1
rep("  MARK.knock = b.im; MARK.mono = b.im; HX_BRAND_SLUG = b.slug; HX_BRAND_NAME = b.name;",
    "  MARK.knock = b.im; MARK.mono = b.im; HX_BRAND_SLUG = b.slug; HX_BRAND_NAME = b.name; HX_INK = b.ink; CONFIG.LOGO_FRAC = b.frac;")
rep("  return L > 0.45 ? '#111111' : '#FFFFFF';", "  return L > 0.45 ? (typeof HX_INK !== 'undefined' ? HX_INK : '#111111') : '#FFFFFF';")
s = re.sub(r"(var LOGOS = \{\n  KNOCK: ')data:[^']+(')", lambda m: m.group(1) + brands[0]['knock'] + m.group(2), s, count=1); n += 1

# ── kickers
K = C['kickers']
old = s[s.index('<select id="kicker">'):s.index('</select>', s.index('<select id="kicker">'))]
rep(old, '<select id="kicker">\n' + ''.join('            <option value="%s"%s>%s</option>\n' % (k, ' selected' if i == 0 else '', k) for i, (k, e) in enumerate(K))
    + '            <option value="__custom">Something else&hellip;</option>\n            <option value="">None</option>\n          ')
old = s[s.index("var EXAMPLES = {"):s.index("};", s.index("var EXAMPLES = {")) + 2]
rep(old, "var EXAMPLES = {\n" + ",\n".join("  %s: %s" % (json.dumps(k.replace('&rsquo;', '’').replace('&amp;', '&')), json.dumps(e)) for k, e in K) + "\n};")
rep("Your own accreditations and memberships can be added to your toolkit, and we add or remove them as they change.",
    "Your own accreditations, such as %s, can be added to your toolkit, and we add or remove them as they change." % C['accreds'])

# ── figures, advice, drafts
for lab_, v, d in C['figures']:
    s, k = re.subn(r'(<div class="tx-stile-l">%s</div>\s*<div class="tx-stile-v">)[^<]*(</div>\s*<div class="tx-sdelta is-up">&uarr; )[^<]*(</div>)' % lab_,
                   lambda m: m.group(1) + v + m.group(2) + d + m.group(3), s, count=1); assert k == 1; n += 1
old = s[s.index('<ul class="tx-advicelist">'):s.index('</ul>', s.index('<ul class="tx-advicelist">'))]
rep(old, '<ul class="tx-advicelist">\n' + ''.join('                <li>%s</li>\n' % x for x in C['advice']) + '              ')
s, k = re.subn(r"  var DRAFTS = \[.*?\], TAG = 'EchelonConsultancy';", lambda m: '  var DRAFTS = ' + json.dumps(C['drafts'], ensure_ascii=False) + ", TAG = '%s';" % TAG, s, count=1, flags=re.S); assert k == 1; n += 1


# ── recruitment: sector photo and per-platform figures
if C.get('photo'):
    ph = Image.open(C['photo']).convert('RGB'); k = 1600 / max(ph.size)
    if k < 1: ph = ph.resize((int(ph.width * k), int(ph.height * k)), Image.LANCZOS)
    b = io.BytesIO(); ph.save(b, 'JPEG', quality=86)
    s, k2 = re.subn(r"var SEED_PHOTO = 'data:[^']+';", lambda m: "var SEED_PHOTO = 'data:image/jpeg;base64,%s';" % base64.b64encode(b.getvalue()).decode(), s, count=1); assert k2 == 1; n += 1
rep("var HX_PLAT = {};", "var HX_PLAT = %s;" % json.dumps(C.get('plat', {})))

t = re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', s)
bad = re.findall(r'.{30}(?i:echelon|pretium|quantum|\bEIP\b|sureserve).{30}', t)
assert not bad, bad[:5]
open(OUT, 'w').write(s)
print(C['slug'], 'replacements', n, 'size', len(s), 'frac', FRAC)
