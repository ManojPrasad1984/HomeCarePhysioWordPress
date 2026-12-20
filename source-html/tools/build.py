#!/usr/bin/env python3
"""Re-insert the shared header and footer into every page.

Edit partials/header.html or partials/footer.html, then run:
    python3 tools/build.py
Every page is updated between its <!--@include header--> ... <!--@end header-->
(and footer) markers. The current menu item gets aria-current="page" automatically.
No dependencies. Safe to run many times.
"""
import re, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN_NAV = ["index.html", "about.html", "services.html", "physios.html", "pricing.html", "contact.html"]

def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read().rstrip("\n")

header, footer = read("partials/header.html"), read("partials/footer.html")
done = 0
for path in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    name = os.path.basename(path)
    html = open(path, encoding="utf-8").read()
    if "<!--@include header-->" not in html:
        continue
    # service pages light up "Services"; main pages light up themselves
    current = name if name in MAIN_NAV else ("" if name in ("faq.html", "your-3-step-plan.html", "free-15-minute-triage.html", "satisfaction-guarantee.html", "privacy-policy.html", "terms.html") else "services.html")
    h = re.sub(r'(<a class="lnk" href="%s")' % re.escape(current), r'\1 aria-current="page"', header, count=1) if current else header
    html = re.sub(r"<!--@include header-->.*?<!--@end header-->",
                  lambda m: "<!--@include header-->\n" + h + "\n<!--@end header-->", html, flags=re.S)
    html = re.sub(r"<!--@include footer-->.*?<!--@end footer-->",
                  lambda m: "<!--@include footer-->\n" + footer + "\n<!--@end footer-->", html, flags=re.S)
    open(path, "w", encoding="utf-8").write(html)
    done += 1
print("Updated header and footer in %d pages." % done)
