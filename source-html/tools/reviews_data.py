# -*- coding: utf-8 -*-
"""Patient reviews shown on the home page. Edit, then run:

    python3 tools/build_offers.py && python3 tools/build.py

Add only real reviews, with the patient's permission. Each entry is
(name shown, e.g. "Sarah, Coventry", star rating 1-5, review text, source e.g. "Google").
While the list is empty, the reviews section is left out of the page.
"""

REVIEWS = [
    # ("Sarah, Coventry", 5, "Brilliant physio who came to my home after my knee replacement...", "Google"),
]

# Optional link to your Google (or other) reviews page, e.g. "https://g.page/r/XXXX/review"
REVIEW_LINK = ""
