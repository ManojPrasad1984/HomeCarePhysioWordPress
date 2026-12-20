# Home Care Physio website: developer guide

Everything a developer needs to run, edit, rebuild or duplicate this site.

## 1. What it is
- A static website: plain HTML, one CSS file and a little vanilla JavaScript.
- No framework, no build step, no database, no server code. About 7.5 MB in total.
- 15 pages (plus a 404 page). Start page: `index.html`.
- Fully responsive (checked on every page at 320, 360, 390, 414, 768, 1024, 1280 and 1920 px wide with no sideways scrolling). Has an automatic dark mode.
- Works on current Chrome, Edge, Safari and Firefox. It uses modern CSS (`color-mix()`, `clamp()`, grid, `aspect-ratio`), so Chrome 111+, Safari 16.2+, Firefox 113+.

## 2. Run it locally
```
cd website-folder
python3 -m http.server 8000      # then open http://localhost:8000
```
Opening `index.html` by double-click also works, but serve over HTTP to test video autoplay properly.

## 3. Duplicate or deploy it
1. Copy the whole folder exactly as it is (keep the folder structure; pages link to each other by file name).
2. Upload it to any static host: Azure Static Web Apps, Netlify, cPanel `public_html`, etc. See `README-DEPLOY.txt`.
3. For Azure Static Web Apps keep `staticwebapp.config.json` (custom 404 page, cache headers).

## 4. Files
| File / folder | Purpose |
|---|---|
| `index.html` | Home page |
| `about.html`, `physios.html`, `services.html`, `pricing.html`, `contact.html` | Main pages |
| `joint-muscle-pain.html`, `neurological-physiotherapy.html`, `sports-injury-rehabilitation.html`, `occupational-health-physiotherapy.html`, `post-operative-rehabilitation.html`, `falls-prevention-balance.html`, `mobility-walking-rehabilitation.html`, `care-home-physiotherapy.html`, `home-visits-all-ages.html` | The 9 service pages (same layout) |
| `404.html` | Page not found |
| `style.css` | All styling (about 900 lines) for every page |
| `site.js` | Mobile menu, enquiry form stub, video autoplay when scrolled into view |
| `areas.js` | The service-area map on the Contact page (self-drawn SVG, no map library, no internet needed) |
| `images/` | Photos and the spine illustration (`svc-*.jpg` = service pages, `why-*`, `approach-*`, `carousel-*`, `trust-team.jpg`, `physio-session.jpg`) |
| `videos/` | 9 short `physio-N.mp4` clips, each with a `physio-N.jpg` poster image |
| `favicon.svg`, `robots.txt`, `staticwebapp.config.json` | Site extras |

## 5. Page structure (main `<section>` blocks)
- **Home:** `.hero` (welcome text, buttons, banner card `.hb`, and the Step 1/2/3 box `.flow`), services cards (`.card.hc`), `.band.whyband` (Why Choose Us), `.cond` (conditions tags), `.approach`, `.trust`, `.cta-band`.
- **About / Physios / Services / Pricing:** each opens with `.ahero`, then content sections, then `.cta-band`.
- **Service pages:** `.svc` (content), `.journey`, `.cta-band`.
- **Contact:** `.ahero`, `.cform` (enquiry form + contact cards), `.door` ("delivered to your door" cards), `.areas` (map).
- **Every page** repeats the same top bar, header and footer markup (see section 9).

## 6. Design system (all in the top of `style.css`)
Colours (CSS variables, `:root`):
- Navy `--navy/--ink` #011E45, Green `--green` #419B57 and `--green-d` #2F7F45, Top bar green `--green-bar` #71A656, Coral accent `--coral` #DE795B.
- Neutrals: `--bg` #fff, `--surface` #F7F6F6, `--surface2` #EFF2F3, `--text` #2a3442, `--muted` #566274, `--line` #d9dee3.
- Dark bands: `--band` #272727, `--band2` #3D4856.
- Icon circle colours (inline `--c`): pink #E8438F, green #3FA34D, purple #8E4FC9, teal #1FA79B, orange #F08C12, blue #3E8FE0, violet #7B5BD6.

Fonts (Google Fonts, linked in each page's `<head>`): **Poppins** 400/500/600/700 for everything; **Caveat** 600/700 for the handwritten lines (`.script`).

Dark mode: every colour is a variable. Dark values are set under `@media (prefers-color-scheme: dark)` and also `:root[data-theme="dark"]`. Add `data-theme="light"` or `"dark"` on `<html>` to force a theme.

Breakpoints used: 480, 560, 620, 800, 820, 900 (main mobile/tablet switch), 960, 980 (menu becomes a burger), 1000, 1160 px. Motion is switched off under `prefers-reduced-motion`.

Reusable classes: `.wrap` (max 1180 px, 20 px side padding), `.btn` (+ `.green`, `.ghost`, `.light`), `.eyebrow`, `.lede`, `.card`, `.cards` (+ `.c4`), `.circ` (coloured icon circle, `--c`), `.tick` (tick list), `.band` / `.band2` (dark sections), `.alt` (grey section), `.cta-band`, `.wave`.

## 7. JavaScript (all vanilla, no libraries)
- `site.js`: burger menu toggle (`#burger`, `#menu`), enquiry form stub (`#enquiry-form`), videos with `data-auto` play when visible and pause when not (skipped if reduced motion is on).
- Inline in `index.html`: photo carousel (`.pcar`) and small fade-in-on-scroll effects (`.rv`, `.rv2`) using IntersectionObserver.
- `areas.js` (Contact page): data for the 12 areas and two SVG map panels is stored at the top of the file. Pins and the list are built from it.

### Adding or moving an area on the map
Pin positions are pre-calculated for each panel's bounds (Web Mercator). Panel "mid": lon -2.50 to -1.74, lat 52.24 to 52.68, size 800 x 760. Panel "sco": lon -4.62 to -3.02, lat 55.60 to 56.16, size 800 x 499. To place a new pin, calculate:
```js
const merc = p => Math.log(Math.tan(Math.PI/4 + p*Math.PI/360)); // lat in degrees
x = (lon - west) / (east - west) * 800;
y = H * (merc(north) - merc(lat)) / (merc(north) - merc(south));
```
Then add `[index, x, y]` to that panel's `pins` and a `[name, region, panel]` row to `clin`. (A different region needs a new panel and new coastline data.)

## 8. Content you will edit most
- **Phone:** 0333 339 9024 (`tel:+443333399024`). **Email:** admins@homecarephysio.co.uk. Search all `.html` files and replace in one go.
- **Prices:** `pricing.html` (Initial £100, follow-ups £115 and £130, 5-pack save 5%, 10-pack save 10%).
- **Orthopaedic package price:** `tools/offers_data.py` (`PACKAGE_PRICE_SHORT`, currently £650), then run the build scripts below. Used on the home page, pricing and post-op pages.
- **Patient reviews:** add real reviews to `tools/reviews_data.py`, then run `python3 tools/build_offers.py && python3 tools/build.py`. The home page reviews section only appears once the list has entries.
- **Chat & quick enquiry widget:** built by `site.js` on every page. It reads the phone, email and WhatsApp number from `<div id="hcp-cfg">` at the end of `partials/footer.html`. Set `data-whatsapp` (international format, e.g. 447700900123) to show the "Send by WhatsApp" button; on WordPress set it under Appearance → Customize → Home Care Physio contact details. The chat assistant's answers are in the `KB` list in `site.js`; keep prices there in step with `pricing.html`.
- **Mobile quick-contact bar:** on screens up to 900px wide every page shows a green bar (Call, Email, Chat, Book, and WhatsApp once `data-whatsapp` is set). Markup is `.mbar` in `partials/footer.html`; styles at the end of `style.css`.
- **Image credit:** the footer credits Magnific (formerly Freepik) for images and videos (`partials/footer.html`).
- **Insurers:** Allianz, Freedom Health Insurance, Cigna (`pricing.html`).
- **Service text:** each service has its own page; the home page cards link to them.

## 9. Things to know (important for maintenance)
- **Header, top bar and footer are copied into all 15 pages.** Change the menu or footer by editing every file (find and replace), or introduce a simple template step (Eleventy, Astro, or a build script) if you want one source.
- **`style.css` has grown by layers.** Later rules intentionally override earlier ones for the same class (for example the home hero was tuned several times). Edit near the end of the file, or tidy and merge the duplicates if you refactor.
- Images and videos are not compressed further; resize/convert to WebP/AV1 if you want faster loading.
- Fonts load from Google Fonts. For stricter UK GDPR compliance, download and self-host them.

## 9b. Production notes (Dec 2026)
- Fonts are self-hosted (`fonts.css` + `fonts/`), so no visitor data goes to Google.
- Privacy Policy (`privacy-policy.html`) and Terms of Use (`terms.html`) are linked from the footer. Have them reviewed for your business before relying on them.
- On WordPress the contact form posts to `admin-ajax.php` (`hcp_enquiry`). Each enquiry is emailed to the Customizer email and saved under **Enquiries** in WP admin. Email delivery needs working mail on the host (an SMTP plugin on Azure). On the static site the form opens the visitor's email app.
- The theme adds security headers, turns off XML-RPC, hides the WordPress version, blocks username lookups (`?author=` and the public users API), closes comments, and serves robots.txt with the sitemap.

## 10. Before launch (not finished yet)
1. **Enquiry form is not connected.** `site.js` blocks the submit and shows a "nothing was sent" message. Connect it to a real service: Formspree, Web3Forms, Azure Functions, or your host's form tool. Example: add `action="https://formspree.io/f/YOUR_ID" method="POST"`, give every input a `name`, and remove the submit handler in `site.js`.
2. **Social icons** (top right) link to `#`. Replace with the real Facebook, Twitter/X, LinkedIn and Instagram URLs (in the top bar markup of each page).
3. **Privacy Policy and Terms pages** do not exist yet.
4. **Photos** look AI-generated; replace with real team photos (keep the same file names, or update the `src` and `alt` text).
5. **Wording to confirm:** the Contact page says services are "nationwide" while other pages say "across the region". The map lists 12 areas taken from an older file. Confirm the real coverage.
6. Add `sitemap.xml`, a canonical URL and analytics once the domain is known.
7. Page titles and meta descriptions are set per page; review them for SEO.

## 11. Accessibility
Visible keyboard focus, alt text on images, `aria-label` on icon links and the map pins (map pins are keyboard-focusable), reduced-motion support, colour contrast tuned for light and dark.

---

## FAQs: how they are built and how to edit them

All FAQ text lives in **one file: `tools/faq_data.py`**. Edit a question or answer there, then run:

    python3 tools/build_faq.py
    python3 tools/build.py

That regenerates, between `<!--@faq-->` markers:
- `faq.html` (full page, with search and topic chips)
- the FAQ section on `index.html`, `pricing.html` and the 9 service pages
- FAQ structured data (JSON-LD) in each page's `<head>`, so Google can show the answers

To add a question: add a `("Question?", "Answer with <a href=...>links</a>")` pair to a list in `faq_data.py`.
To add FAQs to a new service page: add `"your-page-slug": [ ...4 questions... ]` under `SERVICES`.
Prices and the phone number in the answers must match the website; change them in `faq_data.py` (`COST`, `PHONE`) when they change.
