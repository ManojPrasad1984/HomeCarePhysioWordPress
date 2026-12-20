# -*- coding: utf-8 -*-
"""HTML for the three offers. Edit text here, then run: python3 tools/build_offers.py && python3 tools/build.py"""
PHONE = "0333 339 9024"; PHONE_LINK = "tel:03333399024"

# ------------------------------------------------------------ price of the joint replacement package
PACKAGE_PRICE_SHORT = '&pound;650'   # post-operative orthopaedic package (6 home sessions)
PACKAGE_PRICE = '<small>Package price</small><strong>' + PACKAGE_PRICE_SHORT + '</strong><em>6 home sessions</em>'   # change the price in PACKAGE_PRICE_SHORT above

TRIAGE = '''<section class="triage" id="triage"><div class="wrap tri-in">
<div class="tri-text"><span class="tri-badge">Free</span><h2>Free 15-minute triage consultation</h2>
<p>Not sure where to start? Send us an enquiry and talk to one of our physiotherapists for 15 minutes, free of charge. Then, if you would like to go ahead, you can book your appointment.</p>
<div class="row"><a class="btn green" href="contact.html?triage=1#enquiry-form">Book your free triage call</a><a class="btn ghost" href="''' + PHONE_LINK + '''">Call ''' + PHONE + '''</a></div></div>
<ol class="tri-steps">
<li><b>Send an enquiry</b><span>Tell us about your problem using our online form or by phone.</span></li>
<li><b>Free 15-minute call</b><span>Talk through your symptoms and the help you need with a physiotherapist.</span></li>
<li><b>Book your appointment</b><span>If you are happy to continue, we arrange your home visit.</span></li>
</ol></div></section>'''

# Home page only: triage and guarantee side by side (other pages keep TRIAGE / GUARANTEE above)
DUO = '''<section class="duo-sec" id="triage"><div class="wrap duo">
<div class="duo-tri"><div class="duo-top"><span class="tri-badge">Free</span><span class="duo-time"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>15 min &middot; no obligation</span></div>
<h2>Free 15-minute <em>triage consultation</em></h2>
<p>Not sure where to start? Send us an enquiry and talk to one of our physiotherapists for 15 minutes, free of charge. Then, if you would like to go ahead, you can book your appointment.</p>
<ol class="tri-steps">
<li><b>Send an enquiry</b><span>Tell us about your problem using our online form or by phone.</span></li>
<li><b>Free 15-minute call</b><span>Talk through your symptoms and the help you need with a physiotherapist.</span></li>
<li><b>Book your appointment</b><span>If you are happy to continue, we arrange your home visit.</span></li>
</ol>
<div class="row"><a class="btn green" href="contact.html?triage=1#enquiry-form">Book your free triage call</a><a class="btn ghost" href="''' + PHONE_LINK + '''">Call ''' + PHONE + '''</a></div></div>
<div class="duo-guar"><span class="duo-seal"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v5.5c0 4.6 3.2 8.4 8 9.5 4.8-1.1 8-4.9 8-9.5V6l-8-3Z"/><path d="m8.6 12.2 2.4 2.4 4.4-4.8"/></svg></span>
<span class="duo-eyebrow">Our promise</span><h2>First visit satisfaction guarantee</h2>
<p>Your physiotherapist completes your initial assessment. If you or your family are not satisfied with the assessment or do not like the service, we will provide another physiotherapist for you.</p>
<ul class="duo-chips"><li>Initial assessment</li><li>Not happy? New physio</li></ul>
<a class="btn green" href="contact.html">Book your first visit</a></div>
</div></section>''' + PHONE_LINK + '''">Call ''' + PHONE + '''</a></div>
<ol class="tri-steps">
<li><b>Send an enquiry</b><span>Tell us about your problem using our online form or by phone.</span></li>
<li><b>Free 15-minute call</b><span>Talk through your symptoms and the help you need with a physiotherapist.</span></li>
<li><b>Book your appointment</b><span>If you are happy to continue, we arrange your home visit.</span></li>
</ol></div>
<div class="duo-guar"><span class="eyebrow">Our promise</span><h2>First visit satisfaction guarantee</h2>
<p>Your physiotherapist completes your initial assessment. If you or your family are not satisfied with the assessment or do not like the service, we will provide another physiotherapist for you.</p>
<a class="btn green" href="contact.html">Book your first visit</a></div>
</div></section>'''

GUARANTEE = '''<section class="guar-sec" id="guarantee"><div class="wrap"><div class="guar">
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v5.5c0 4.6 3.2 8.4 8 9.5 4.8-1.1 8-4.9 8-9.5V6l-8-3Z"/><path d="m8.6 12.2 2.4 2.4 4.4-4.8"/></svg>
<div><span class="eyebrow">Our promise</span><h2>First visit satisfaction guarantee</h2>
<p>Your physiotherapist completes your initial assessment. If you or your family are not satisfied with the assessment or do not like the service, we will provide another physiotherapist for you.</p></div>
<a class="btn green" href="contact.html">Book your first visit</a></div></div></section>'''

PACKAGE = '''<section class="pkg-sec" id="joint-replacement-package"><div class="wrap">
<div class="head"><span class="eyebrow">Special package</span><h2>Joint replacement recovery package</h2>
<p class="lede">A lower-priced package for your recovery after joint replacement or spinal surgery.</p></div>
<div class="pkgcard"><div>
<span class="pkgtag">Post-operative orthopaedic package</span>
<h3>6 home physiotherapy sessions</h3>
<p>Specialist rehabilitation at home after orthopaedic surgery, at a lower cost than booking each visit separately.</p>
<div class="pkgchips"><span>Knee replacement</span><span>Hip replacement</span><span>Ankle replacement</span><span>Shoulder replacement</span><span>Spinal surgery</span></div>
<a class="btn green" href="contact.html">Enquire about this package</a></div>
<div class="pkgside"><div class="big">6</div><div class="sub">home physiotherapy sessions</div><div class="pkgprice">''' + PACKAGE_PRICE + '''</div><a class="btn light" href="''' + PHONE_LINK + '''">Call ''' + PHONE + '''</a></div>
</div></div></section>'''


# ------------------------------------------------------------ home page only
# Short "3-step plan" explainer shown directly under the home hero
HOME_PLAN = '''<section class="h3s" id="three-step-plan"><div class="wrap">
<div class="head"><span class="eyebrow">How it works</span><h2>Your 3-step plan</h2>
<p class="lede">Simple, team-based care from your first visit to your recovery.</p></div>
<ol class="h3s-list">
<li style="--c:#2F9E5B"><i>1</i><h3>Comprehensive assessment</h3><p>A specialist physiotherapist visits you at home and assesses your symptoms, movement, lifestyle and goals.</p></li>
<li style="--c:#2B6BD6"><i>2</i><h3>Team-based review</h3><p>Our clinical leads, specialist physios, independent prescriber and injection therapist review your case together.</p></li>
<li style="--c:#DE795B"><i>3</i><h3>Personalised plan</h3><p>You get a clear treatment and exercise plan, delivered at home and adjusted as you progress.</p></li>
</ol>
<div class="h3s-cta"><a class="btn green" href="contact.html">Book your assessment</a><a class="btn ghost" href="your-3-step-plan.html">More about the plan</a></div>
</div></section>'''

# Picture + package spotlight on the home page (same package as on pricing.html)
HOME_PACKAGE = '''<section class="hpkg" id="orthopaedic-package"><div class="wrap hpkg-grid">
<figure class="hpkg-img"><img src="images/svc-post-operative-rehabilitation.jpg" alt="Physiotherapist guiding a patient through a straight-leg raise on a treatment couch" loading="lazy" decoding="async"><figcaption>6 home sessions<strong>''' + PACKAGE_PRICE_SHORT + '''</strong></figcaption></figure>
<div class="hpkg-text"><span class="eyebrow">Special package</span><h2>Post-operative orthopaedic package</h2>
<p>Recovering from a joint replacement or spinal surgery? Get 6 specialist physiotherapy sessions in your own home, for less than booking each visit separately.</p>
<div class="pkgchips"><span>Knee replacement</span><span>Hip replacement</span><span>Ankle replacement</span><span>Shoulder replacement</span><span>Spinal surgery</span></div>
<div class="row"><a class="btn green" href="contact.html">Enquire about this package</a><a class="btn ghost" href="pricing.html#joint-replacement-package">See all prices</a></div></div>
</div></section>'''
