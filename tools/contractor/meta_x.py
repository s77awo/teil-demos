"""Meta and X sizes, shared by the contractor and recruitment toolkits.
apply(s) adds to a toolkit page (if not already there):
  1. a size dropdown: LinkedIn post, Facebook post, Instagram post (portrait),
     Instagram and Facebook story, X post (landscape), A4 cover
  2. type and logos scaled from the shorter side; photo sits higher on X
  3. LinkedIn / Facebook / Instagram / X tabs on the performance card
     (figures come from var HX_PLAT, filled by the builder)
Usage on the contractor master: python3 meta_x.py /home/claude/scapes/echelon.html"""
import re, sys

def plat_from(figures):
    """Example figures for each platform from the LinkedIn ones, for configs
    with no 'plat' key. figures = [[label, value, delta] x 4]."""
    num = lambda v: float(v.replace(',', '').replace('%', ''))
    imp, eng, fol = num(figures[0][1]), num(figures[1][1]), num(figures[3][1])
    def fmt(x): return '{:,}'.format(int(round(x / 10.0) * 10)) if x >= 100 else str(int(round(x)))
    out = {'linkedin': [[f[1], f[2]] for f in figures]}
    for p, ki, ke, kf in (('facebook', 0.75, 0.8, 0.7), ('instagram', 1.3, 1.6, 1.4), ('x', 0.5, 0.35, 0.4)):
        i, e = imp * ki, eng * ke
        out[p] = [[fmt(i), figures[0][2]], [fmt(e), figures[1][2]],
                  ['%.1f%%' % (100 * e / i if i else 0), figures[2][2]], [fmt(fol * kf), figures[3][2]]]
    return out

def apply(s, a4_label='A4 cover'):
    if 'id="sizeSel"' in s: return s
    def rep(old, new):
        nonlocal s
        c = s.count(old); assert c == 1, (c, old[:100]); s = s.replace(old, new)
    # 1. size dropdown
    rep('''          <div class="segment" id="sizeSeg">
            <button data-v="square" class="on">LinkedIn Post</button>
            <button data-v="a4">A4 Cover</button>
          </div>''', '''          <select id="sizeSel" class="hx-sizesel">
            <option value="square" selected>LinkedIn post (square)</option>
            <option value="fbsq">Facebook post (square)</option>
            <option value="portrait">Instagram post (portrait)</option>
            <option value="story">Instagram and Facebook story</option>
            <option value="x">X post (landscape)</option>
            <option value="a4">%s</option>
          </select>''' % a4_label)
    rep("var SIZES = { square:[1080,1080], a4:[1240,1754] };",
        "var SIZES = { square:[1080,1080], fbsq:[1080,1080], portrait:[1080,1350], story:[1080,1920], x:[1600,900], a4:[1240,1754] };")
    i = s.index("wireSeg('sizeSeg'"); j = s.index(';', i)
    rep(s[i:j+1], "$('sizeSel').addEventListener('change',function(){ state.size=this.value; startTime=performance.now(); updateSizeUI(); });")
    # 2. scale from the shorter side
    a = s.index('function drawFrame(ctx,W,H,t,cfg){'); b = s.index('function getConfig(){')
    body = s[a:b]
    body = body.replace('ctx.clearRect(0,0,W,H);', 'ctx.clearRect(0,0,W,H);\n  var U=Math.min(W,H*1.1);', 1)
    body = re.sub(r'\bW\*(?=[0-9]|CONFIG)', 'U*', body)
    body = body.replace('var dx=(W-dw)/2+photoOff.x*(dw-W)/2, dy=(H-dh)/2+', 'var dx=(W-dw)/2+photoOff.x*(dw-W)/2, dy=(H-dh)*(W>H*1.2?0.2:0.5)+').replace('dy2=(H-dh2)/2+', 'dy2=(H-dh2)*(W>H*1.2?0.2:0.5)+')
    assert body.count('W>H*1.2') == 2
    s = s[:a] + body + s[b:]
    rep("""  var s=SIZES[state.size], W=s[0];
  var c=document.createElement('canvas').getContext('2d');
  c.font=CONFIG.HEAD_WEIGHT+' '+(W*0.082)+'px '+CONFIG.ASSET_FONT+', sans-serif';
  var n=wrapText(c,$('headline').value,W-(W*0.075)*2).length;""",
"""  var s=SIZES[state.size], W=s[0], U=Math.min(W,s[1]*1.1);
  var c=document.createElement('canvas').getContext('2d');
  c.font=CONFIG.HEAD_WEIGHT+' '+(U*0.082)+'px '+CONFIG.ASSET_FONT+', sans-serif';
  var n=wrapText(c,$('headline').value,W-(U*0.075)*2).length;""")
    # 3. performance by platform
    rep('''            <p class="tbk-cardnote">Example figures</p>
            <div class="tbk-figs">''', '''            <p class="tbk-cardnote">Example figures</p>
            <div class="hx-plat" id="platSeg" role="tablist">
              <button type="button" class="on" data-p="linkedin">LinkedIn</button>
              <button type="button" data-p="facebook">Facebook</button>
              <button type="button" data-p="instagram">Instagram</button>
              <button type="button" data-p="x">X</button>
            </div>
            <div class="tbk-figs" id="platFigs">''')
    css = '''
#teilx .hx-plat { display:flex; gap:3px; margin-top:8px; flex-wrap:wrap; }
#teilx .hx-plat button { font:inherit; font-size:11px; font-weight:600; padding:4px 8px; border-radius:999px;
  border:1px solid #D6DAE0; background:#fff; color:#4A5260; cursor:pointer; line-height:1.3; }
#teilx .hx-plat button.on { background:#111827; border-color:#111827; color:#fff; }
#teilx select.hx-sizesel { width:100%; }
</style>'''
    k = s.index('</style>'); s = s[:k] + css + s[k+len('</style>'):]
    js = '''
/* Performance by platform: the tabs swap the four example figures. */
var HX_PLAT = {};
(function(){
  var seg=document.getElementById('platSeg'); if(!seg) return;
  var vals=[].slice.call(document.querySelectorAll('#platFigs .tx-stile-v')),
      dels=[].slice.call(document.querySelectorAll('#platFigs .tx-sdelta'));
  HX_PLAT.linkedin = HX_PLAT.linkedin || vals.map(function(v,i){ return [v.textContent, dels[i].innerHTML.replace(/^&uarr;\\s*|^\\u2191\\s*/,'')]; });
  seg.addEventListener('click',function(e){
    var b=e.target.closest('button'); if(!b) return;
    [].forEach.call(seg.children,function(x){ x.classList.toggle('on', x===b); });
    var f=HX_PLAT[b.getAttribute('data-p')]; if(!f) return;
    f.forEach(function(p,i){ if(vals[i]){ vals[i].textContent=p[0]; dels[i].innerHTML='&uarr; '+p[1]; } });
  });
})();
'''
    k = s.rindex('</script>'); s = s[:k] + js + s[k:]
    return s

if __name__ == '__main__':
    p = sys.argv[1]; s = open(p).read(); t = apply(s)
    open(p, 'w').write(t); print('patched' if t != s else 'already patched', p)
