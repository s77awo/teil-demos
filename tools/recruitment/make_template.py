"""Builds the recruitment master template from the contractor one.
The contractor template (/home/claude/scapes/echelon.html) is not changed."""
import re
s = open('/home/claude/scapes/echelon.html').read()
def rep(old, new, count=1):
    global s
    c = s.count(old); assert c == count, (c, old[:100]); s = s.replace(old, new)

# 1. Sizes: a dropdown covering LinkedIn, Meta and X
rep('''          <div class="segment" id="sizeSeg">
            <button data-v="square" class="on">LinkedIn Post</button>
            <button data-v="a4">A4 Cover</button>
          </div>''', '''          <select id="sizeSel" class="hx-sizesel">
            <option value="square" selected>LinkedIn post (square)</option>
            <option value="fbsq">Facebook post (square)</option>
            <option value="portrait">Instagram post (portrait)</option>
            <option value="story">Instagram and Facebook story</option>
            <option value="x">X post (landscape)</option>
            <option value="a4">A4 job spec cover</option>
          </select>''')
rep("var SIZES = { square:[1080,1080], a4:[1240,1754] };",
    "var SIZES = { square:[1080,1080], fbsq:[1080,1080], portrait:[1080,1350], story:[1080,1920], x:[1600,900], a4:[1240,1754] };")
i = s.index("wireSeg('sizeSeg'"); j = s.index(';', i)
old = s[i:j+1]
rep(old, "$('sizeSel').addEventListener('change',function(){ state.size=this.value; startTime=performance.now(); updateSizeUI(); });")

# 2. Scale type and logos from the shorter side, so landscape and story read the same as square
a = s.index('function drawFrame(ctx,W,H,t,cfg){'); b = s.index('function getConfig(){')
body = s[a:b]
body = body.replace('ctx.clearRect(0,0,W,H);', 'ctx.clearRect(0,0,W,H);\n  var U=Math.min(W,H*1.1);', 1)
body = re.sub(r'\bW\*(?=[0-9]|CONFIG)', 'U*', body)
body = body.replace('var dx=(W-dw)/2+photoOff.x*(dw-W)/2, dy=(H-dh)/2+', 'var dx=(W-dw)/2+photoOff.x*(dw-W)/2, dy=(H-dh)*(W>H*1.2?0.2:0.5)+').replace('dy2=(H-dh2)/2+', 'dy2=(H-dh2)*(W>H*1.2?0.2:0.5)+')
assert body.count('W>H*1.2')==2
body = body.replace('logoW*(mark.naturalHeight', 'logoW*(mark.naturalHeight')
s = s[:a] + body + s[b:]
rep("""  var s=SIZES[state.size], W=s[0];
  var c=document.createElement('canvas').getContext('2d');
  c.font=CONFIG.HEAD_WEIGHT+' '+(W*0.082)+'px '+CONFIG.ASSET_FONT+', sans-serif';
  var n=wrapText(c,$('headline').value,W-(W*0.075)*2).length;""",
"""  var s=SIZES[state.size], W=s[0], U=Math.min(W,s[1]*1.1);
  var c=document.createElement('canvas').getContext('2d');
  c.font=CONFIG.HEAD_WEIGHT+' '+(U*0.082)+'px '+CONFIG.ASSET_FONT+', sans-serif';
  var n=wrapText(c,$('headline').value,W-(U*0.075)*2).length;""")

# 3. Performance by platform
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
#teilx .hx-plat { display:flex; gap:4px; margin-top:8px; flex-wrap:wrap; }
#teilx .hx-plat button { font:inherit; font-size:11.5px; font-weight:600; padding:4px 10px; border-radius:999px;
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

# 4. Pricing: £250 a month, 3 months free annually
rep('<small>From</small> &pound;450 <em>per month</em>', '&pound;250 <em>per month</em>')
rep('<span class="hx-tag is-line">2 months free</span>', '<span class="hx-tag is-line">3 months free</span>')
rep('''                <div class="hx-plan-price">&pound;450 <em>per month, effective</em></div>
                <p class="hx-plan-note">&pound;5,400 for the year &middot; <b>save &pound;1,080</b></p>
                <dl class="hx-rows">
                  <div><dt>Headline rate</dt><dd>&pound;540/month</dd></div>
                  <div><dt>What you pay</dt><dd>&pound;540 &times; 10 = &pound;5,400</dd></div>
                  <div><dt>Effective monthly</dt><dd>&pound;450</dd></div>''',
'''                <div class="hx-plan-price">&pound;187.50 <em>per month, effective</em></div>
                <p class="hx-plan-note">&pound;2,250 for the year &middot; <b>save &pound;750</b></p>
                <dl class="hx-rows">
                  <div><dt>Headline rate</dt><dd>&pound;250/month</dd></div>
                  <div><dt>What you pay</dt><dd>&pound;250 &times; 9 = &pound;2,250</dd></div>
                  <div><dt>Effective monthly</dt><dd>&pound;187.50</dd></div>''')
rep('''                <div class="hx-plan-price">&pound;540 <em>per month</em></div>
                <p class="hx-plan-note">&pound;6,480 over 12 months</p>
                <dl class="hx-rows">
                  <div><dt>Headline rate</dt><dd>&pound;540/month</dd></div>
                  <div><dt>What you pay</dt><dd>&pound;540 &times; 12 = &pound;6,480</dd></div>
                  <div><dt>Effective monthly</dt><dd>&pound;540</dd></div>''',
'''                <div class="hx-plan-price">&pound;250 <em>per month</em></div>
                <p class="hx-plan-note">&pound;3,000 over 12 months</p>
                <dl class="hx-rows">
                  <div><dt>Headline rate</dt><dd>&pound;250/month</dd></div>
                  <div><dt>What you pay</dt><dd>&pound;250 &times; 12 = &pound;3,000</dd></div>
                  <div><dt>Effective monthly</dt><dd>&pound;250</dd></div>''')
rep('<span>Contract wins, recruitment and more</span>', '<span>Live roles, placements and more</span>')
rep('<span>Post, image, video and GIF templates</span>', '<span>LinkedIn, Facebook, Instagram and X templates</span>')
open('/home/claude/recruit/template-recruit.html', 'w').write(s)
print('ok', len(s))
