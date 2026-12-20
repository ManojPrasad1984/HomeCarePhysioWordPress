#!/usr/bin/env python3
"""Adds the 3 offers (free triage call, satisfaction guarantee, joint replacement package).

    python3 tools/build_faq.py && python3 tools/build_offers.py && python3 tools/build.py

Each block sits between <!--@offer-NAME--> ... <!--@end offer-NAME--> markers, so it is safe to re-run.
"""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import offers_data as O
import reviews_data as R
from html import escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n): return open(os.path.join(ROOT, n), encoding="utf-8").read()
def wr(n, s): open(os.path.join(ROOT, n), "w", encoding="utf-8").write(s)

def put(s, name, html, before):
    block = "<!--@offer-%s-->\n%s\n<!--@end offer-%s-->\n" % (name, html, name)
    pat = re.compile(r"<!--@offer-%s-->.*?<!--@end offer-%s-->\n?" % (name, name), re.S)
    if pat.search(s):
        return pat.sub(lambda m: block, s)
    i = s.index(before)               # insert just before this text
    return s[:i] + block + s[i:]

def reviews_html():
    cards = []
    for name, stars, text, source in R.REVIEWS:
        n = max(1, min(5, int(stars)))
        cards.append('<figure class="rev"><div class="rev-stars" aria-label="%d out of 5 stars">%s</div><blockquote>%s</blockquote><figcaption>%s%s</figcaption></figure>'
                     % (n, "&#9733;" * n + "&#9734;" * (5 - n), escape(text), escape(name), (" &middot; <span>%s</span>" % escape(source)) if source else ""))
    more = '<a class="btn ghost" href="%s" target="_blank" rel="noopener">Read more reviews</a>' % escape(R.REVIEW_LINK) if R.REVIEW_LINK else ""
    return ('<section class="reviews" id="reviews"><div class="wrap"><div class="head"><span class="eyebrow">Reviews</span><h2>What our patients say</h2></div>'
            '<div class="rev-grid">%s</div><div class="rev-cta">%s</div></div></section>') % ("".join(cards), more)

FAQ = "<!--@faq-->"
SERVICES = ["joint-muscle-pain","neurological-physiotherapy","sports-injury-rehabilitation","occupational-health-physiotherapy",
            "post-operative-rehabilitation","falls-prevention-balance","mobility-walking-rehabilitation","care-home-physiotherapy","home-visits-all-ages"]

# home: guarantee, then triage, above the FAQ
s = rd("index.html")
# home: the free triage call and the satisfaction guarantee sit directly under the hero (before the About section)
for _n in ("triage", "guarantee"):
    s = re.sub(r"<!--@offer-%s-->.*?<!--@end offer-%s-->\n?" % (_n, _n), "", s, flags=re.S)
# (the side-by-side triage + guarantee block was removed from the home page on request; the old block is stripped above)
s = put(s, "plan", O.HOME_PLAN, '<section><div class="wrap split">')
s = put(s, "homepackage", O.HOME_PACKAGE, '<section class="band whyband">')
s = re.sub(r"<!--@offer-reviews-->.*?<!--@end offer-reviews-->\n?", "", s, flags=re.S)
if R.REVIEWS:
    s = put(s, "reviews", reviews_html(), FAQ)
wr("index.html", s)
# pricing: package after the Road to Recovery packages, guarantee above the FAQ
s = rd("pricing.html")
s = put(s, "package", O.PACKAGE, '<section><div class="wrap split"><div><span class="eyebrow">For Case Managers')
s = put(s, "guarantee", O.GUARANTEE, FAQ); wr("pricing.html", s)
# contact: triage above the form, guarantee above the "door" section
s = rd("contact.html")
s = put(s, "triage", O.TRIAGE, '<section class="cform">'); s = put(s, "guarantee", O.GUARANTEE, '<section class="alt door">')
if 'id="f-triage"' not in s:
    s = s.replace('<button class="btn" type="submit">Send enquiry</button>',
      '<label class="chk" for="f-triage"><input id="f-triage" type="checkbox"> I would like a free 15-minute triage call with a physiotherapist</label>\n<button class="btn" type="submit">Send enquiry</button>', 1)
wr("contact.html", s)
# service pages: triage above the FAQ (post-op also gets the package)
for slug in SERVICES:
    s = rd(slug + ".html")
    if slug == "post-operative-rehabilitation": s = put(s, "package", O.PACKAGE, FAQ)
    s = put(s, "triage", O.TRIAGE, FAQ); wr(slug + ".html", s)
print("Offers built.")
