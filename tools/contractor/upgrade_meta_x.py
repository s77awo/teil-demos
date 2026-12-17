import sys, re, json
sys.path.insert(0, '/home/claude/teil-demos/tools/contractor'); import meta_x
ok = bad = 0
for p in sys.argv[1:]:
    s = open(p).read()
    if 'id="sizeSel"' in s or 'id="sizeSeg"' not in s: continue
    try:
        t = meta_x.apply(s)
        figs = re.findall(r'<div class="tx-stile-l">([^<]*)</div>\s*<div class="tx-stile-v">([^<]*)</div>\s*<div class="tx-sdelta is-up">&uarr; ([^<]*)</div>', t)
        assert len(figs) >= 4, len(figs)
        plat = meta_x.plat_from([list(f) for f in figs[:4]])
        assert t.count("var HX_PLAT = {};") == 1
        t = t.replace("var HX_PLAT = {};", "var HX_PLAT = %s;" % json.dumps(plat), 1)
        open(p, 'w').write(t); ok += 1
    except Exception as e:
        bad += 1; print('FAIL', p, repr(e)[:200])
print('ok', ok, 'fail', bad)
