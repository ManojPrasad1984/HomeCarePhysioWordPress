#!/usr/bin/env python3
"""Build every FAQ on the site from tools/faq_data.py.

    python3 tools/build_faq.py      (then)      python3 tools/build.py

What it does (safe to run many times):
  * writes faq.html (the full FAQ page)
  * adds / refreshes the FAQ section on index.html, pricing.html and the 9 service pages
  * adds / refreshes FAQPage structured data (helps Google show the answers)
Each block sits between <!--@faq--> ... <!--@end faq--> markers, so you can move a block
by cutting and pasting the markers. No dependencies.
"""
import re, os, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faq_data as D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n): return open(os.path.join(ROOT, n), encoding="utf-8").read()
def wr(n, s): open(os.path.join(ROOT, n), "w", encoding="utf-8").write(s)

def plain(a):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", a))).strip()

def items(qas, group):
    out = []
    for q, a in qas:
        out.append('<details class="fq" name="%s"><summary><span>%s</span></summary><div class="fa"><p>%s</p></div></details>' % (group, q, a))
    return "\n".join(out)

def ld(qas):
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in qas]}
    return '<!--@faqld--><script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script><!--@end faqld-->'

def section(qas, group, title, lede, alt=False, eyebrow="FAQs"):
    return ('<!--@faq-->\n<section class="faq-sec%s" id="faq"><div class="wrap faqgrid">'
            '<div class="faqintro"><span class="eyebrow">%s</span><h2>%s</h2><p class="lede">%s</p>'
            '<div class="faqhelp"><b>Still have questions?</b><p>Our friendly team is happy to help.</p>'
            '<div class="row"><a class="btn green" href="%s">Call %s</a><a class="btn ghost" href="faq.html">View all FAQs</a></div></div></div>'
            '<div class="faqlist">\n%s\n</div></div></section>\n<!--@end faq-->'
            % (" alt" if alt else "", eyebrow, title, lede, D.PHONE_LINK, D.PHONE, items(qas, group)))

def inject(name, block, ldblock):
    s = rd(name)
    # structured data in <head>
    if "<!--@faqld-->" in s:
        s = re.sub(r"<!--@faqld-->.*?<!--@end faqld-->", lambda m: ldblock, s, flags=re.S)
    else:
        s = s.replace("</head>", ldblock + "</head>", 1)
    # visible section, placed just before the call-to-action band
    if "<!--@faq-->" in s:
        s = re.sub(r"<!--@faq-->.*?<!--@end faq-->", lambda m: block, s, flags=re.S)
    else:
        s = s.replace('<section class="cta-band">', block + '\n<section class="cta-band">', 1)
    wr(name, s)

# ---- home, pricing, services
inject("index.html", section(D.HOME, "faq-home", "Questions? We&rsquo;ve got answers",
       "The most common things people ask before booking a home physiotherapy visit."), ld(D.HOME))
inject("pricing.html", section(D.PRICING, "faq-pricing", "Pricing questions",
       "Quick answers about costs, packages and insurance.", alt=True), ld(D.PRICING))
for slug, qas in D.SERVICES.items():
    inject(slug + ".html", section(qas, "faq-svc", "Frequently asked questions",
           "Common questions about this service.", eyebrow="Good to know"), ld(qas))

# ---- the full FAQ page
allqas = [qa for _, _, g in D.FULL for qa in g]
pricing = rd("pricing.html")
head = pricing[:pricing.index("<body")]
head = re.sub(r"<title>.*?</title>", "<title>FAQs | Home Care Physio</title>", head)
head = re.sub(r'<meta name="description" content=".*?">',
              '<meta name="description" content="Answers to common questions about home physiotherapy: what happens at a visit, prices, insurance, our physiotherapists and the areas we cover.">', head)
head = re.sub(r"<!--@faqld-->.*?<!--@end faqld-->", "", head, flags=re.S).replace("</head>", ld(allqas) + "</head>")
cta = re.search(r'<section class="cta-band">.*?</section>', pricing, flags=re.S).group(0)

chips = "".join('<a href="#%s">%s</a>' % (i, t) for i, t, _ in D.FULL)
cats = ""
for i, t, g in D.FULL:
    cats += ('<section class="fcat" id="%s"><div class="wrap fcatgrid"><h2>%s</h2><div class="faqlist">\n%s\n</div></div></section>\n'
             % (i, t, items(g, "faq-" + i)))

body = ('<body><!--@include header-->\n<!--@end header-->\n<main>'
 '<section class="fhero"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / FAQs</div>'
 '<span class="eyebrow">FAQs</span><h1>Your questions, <span>answered</span></h1>'
 '<p class="lede">Everything you need to know about home physiotherapy with Home Care Physio, from your first visit to prices, insurance and where we visit.</p>'
 '<form class="fsearch" role="search" onsubmit="return false"><label for="faq-q" class="sr">Search the FAQs</label>'
 '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'
 '<input id="faq-q" type="search" placeholder="Search questions, e.g. insurance, cost, stroke" autocomplete="off"></form>'
 '<nav class="fchips" aria-label="FAQ topics">' + chips + '</nav></div></section>\n'
 + cats +
 '<p class="fnone wrap" id="faq-none" hidden>No questions match your search. Call <a href="' + D.PHONE_LINK + '">' + D.PHONE + '</a> and we&rsquo;ll be glad to help.</p>\n'
 + cta + '\n</main>\n<!--@include footer-->\n<!--@end footer-->\n<script src="site.js"></script></body></html>\n')
wr("faq.html", head + body)
print("FAQ built: %d questions on the FAQ page, home %d, pricing %d, %d service pages." % (len(allqas), len(D.HOME), len(D.PRICING), len(D.SERVICES)))
