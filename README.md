# Home Care Physio WordPress

WordPress theme conversion of the supplied responsive Home Care Physio HTML site. The original HTML, source assets, and helper scripts are retained under `source-html/`; the active WordPress theme is in `wp-content/themes/home-care-physio/`.

## Install

1. Install WordPress 6.0+ with PHP 7.4+ and a MySQL-compatible database.
2. Copy this repository's `wp-content/themes/home-care-physio` directory into the WordPress installation's `wp-content/themes/` directory, then activate **Home Care Physio** under **Appearance → Themes**.
3. Copy `source-html/images` and `source-html/videos` into the theme's `assets/` folder if replacing the assets in the checkout.
4. From the repository root, run `python tools/export-wordpress.py` to create `home-care-physio-import.xml`.
5. In WordPress admin, install/enable the bundled **WordPress Importer** via **Tools → Import → WordPress** and import that WXR file. Assign the imported pages to the current administrator when prompted.
6. Set **Settings → Reading → Your homepage displays → A static page → Home Care Physio**. Set **Settings → Permalinks** to **Post name** and save.
7. Create or assign a menu in **Appearance → Menus** if you want to customize the primary navigation. The theme provides a working default menu when none is assigned.

The importer brings across all supplied HTML pages other than the standalone 404 page. Page body content remains editable in the WordPress page editor, including the original semantic HTML. Page descriptions and FAQ structured data are preserved as page metadata. Site-wide layout and styles live in the theme. Images and video are served from the theme assets. No field-builder plugin is required.

## Editing

- Edit page text and markup in **Pages**. For exact layout, use the Code editor for existing HTML blocks; retain the original class names when modifying layout.
- Update menus under **Appearance → Menus**. Change the shared phone number, email and WhatsApp number (for the chat & quick enquiry widget) under **Appearance → Customize → Home Care Physio contact details**. Shared shell markup is in `legacy/header.html` and `legacy/footer.html`.
- Replace or update media in `wp-content/themes/home-care-physio/assets/images/` and `assets/videos/`, keeping filenames stable, or update image URLs in page content.
- CSS and vanilla JavaScript are in `assets/style.css`, `assets/site.js`, and `assets/areas.js`.

## Updating an existing site

Page content lives in the WordPress database, so after pulling content changes from `source-html/` either re-import `home-care-physio-import.xml` into a fresh install or paste the changed page HTML (for example Home, Pricing, Contact, FAQ and Satisfaction guarantee) into each page's Code editor. Theme files (styles, scripts, header, footer) update when the theme folder is replaced.

## Local preview

Install WordPress locally (for example with LocalWP, XAMPP, or a Docker WordPress setup), activate the theme, and import the WXR content as above. Compare every page at the same viewport widths as the source. The source includes its own static preview instructions in `source-html/DEVELOPER-GUIDE.md`.

The current development environment does not include PHP, WP-CLI, or a running WordPress installation, so the theme could not be rendered against a local WordPress runtime in this checkout.
