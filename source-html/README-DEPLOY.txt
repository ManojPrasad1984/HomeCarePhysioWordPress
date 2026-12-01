HOME CARE PHYSIO WEBSITE - HOW TO PUT IT ONLINE
================================================
This is a plain static website (HTML, CSS, a little JavaScript, images, videos).
No build step and no server are needed. Upload the whole folder as it is.
Start page: index.html

OPTION A - Azure Static Web Apps (what your designers already use)
  1. Put these files in the GitHub repo connected to the Static Web App
     (replace the old files; keep staticwebapp.config.json).
  2. Commit and push. Azure publishes it automatically in a few minutes.
  3. In Azure > Static Web App > Custom domains, add your domain.

OPTION B - Netlify (easiest, free)
  1. Go to app.netlify.com/drop and drag this unzipped folder onto the page.
  2. Add your domain under Domain settings.

OPTION C - Normal web hosting (cPanel / FTP)
  1. Open File Manager (or FTP) and go to public_html.
  2. Upload everything from this folder into public_html.

BEFORE YOU GO LIVE
  - Enquiry form (Contact page): it is not connected yet. It shows a "nothing was
    sent" message. Connect it to a form service (Formspree, Web3Forms, Azure
    Functions, or your host's form tool).
  - Social icons (top right): they link to "#". Replace with your real
    Facebook, Twitter/X, LinkedIn and Instagram addresses.
  - Replace the AI-style photos with real photos of your team if you can.
  - Confirm prices, phone number (0333 339 9024) and email on every page.
  - Add a Privacy Policy page and link it in the footer (needed for the form).
