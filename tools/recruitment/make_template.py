"""Builds the recruitment master template from the contractor one.
The contractor template (/home/claude/scapes/echelon.html) is not changed."""
import re
s = open('/home/claude/scapes/echelon.html').read()
def rep(old, new, count=1):
    global s
    c = s.count(old); assert c == count, (c, old[:100]); s = s.replace(old, new)

# 1-3. Meta and X sizes and platform tabs (shared with the contractor toolkit)
import sys; sys.path.insert(0, '/home/claude/batch1'); import meta_x
s = meta_x.apply(s, 'A4 job spec cover')
s = s.replace('<option value="a4">A4 cover</option>', '<option value="a4">A4 job spec cover</option>')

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
