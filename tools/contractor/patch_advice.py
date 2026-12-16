import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
css='''
/* What to post next: each tip as its own row, with a divider and the
   Draft button at its right. */
#teilx .tx-advicelist li.hx-hasdraft { display:grid; grid-template-columns:1fr auto; column-gap:10px; align-items:center; padding:7px 0 7px 16px; margin:0; border-top:1px solid #EEF0F3; }
#teilx .tx-advicelist li.hx-hasdraft:first-child { border-top:0; padding-top:0; }
#teilx .tx-advicelist li.hx-hasdraft::before { top:14px; }
#teilx .tx-advicelist li.hx-hasdraft:first-child::before { top:7px; }
#teilx .hx-draftsp { display:none; }
#teilx .hx-draftbtn { position:static; display:flex; width:max-content; margin:0; padding:2px 9px 2px 7px; font-size:10.5px; gap:4px; }
@media (min-width:1360px) and (max-width:1600px) { #teilx .hx-draftbtn { font-size:0; gap:0; padding:5px; } #teilx .hx-draftbtn svg { width:11px; height:11px; } #teilx .tx-advicelist li.hx-hasdraft { padding-top:6px; padding-bottom:6px; } #teilx .tx-advicelist li.hx-hasdraft:first-child { padding-top:0; } #teilx .tx-advicelist li.hx-hasdraft::before { top:13px; } #teilx .tx-advicelist li.hx-hasdraft:first-child::before { top:7px; } }
#teilx .tx-advicenote { margin-top:2px; padding-top:9px; border-top:1px solid #EEF0F3; }
'''
a="#teilx .hx-draftbtn svg { width:9px; height:9px; }"
assert s.count(a)==1; s=s.replace(a,a+css)
old="""    lis.forEach(function (li) { li.style.marginBottom = ''; });"""
new="""    lis.forEach(function (li) { li.style.paddingTop = ''; li.style.paddingBottom = ''; });"""
assert s.count(old)==1; s=s.replace(old,new)
old="""    var base = parseFloat(getComputedStyle(lis[0]).marginBottom) || 0, each = diff / (lis.length - 1);
    for (var i = 0; i < lis.length - 1; i++) lis[i].style.marginBottom = (base + each) + 'px';"""
new="""    var half = diff / (lis.length - 1) / 2;
    for (var i = 0; i < lis.length - 1; i++) {
      var a = lis[i], b = lis[i + 1];
      a.style.paddingBottom = (parseFloat(getComputedStyle(a).paddingBottom) + half) + 'px';
      b.style.paddingTop = (parseFloat(getComputedStyle(b).paddingTop) + half) + 'px';
    }"""
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w',encoding='utf-8').write(s)
