# Deploying to WordPress (Azure App Service or Local)

Tools used to deploy this site through WordPress Admin, without SSH or FTP.

## 1. Build the zips

```
python tools/deploy/build_zips.py
```

This writes `dist/home-care-physio-theme.zip`, `dist/hcp-page-sync.zip` and `dist/hcp-ops.zip`. `dist/` is not committed.

## 2. Back up first

In WordPress Admin go to Tools → Export → All content, and keep the file.

## 3. Update the theme

Appearance → Themes → Add New Theme → Upload Theme → choose `home-care-physio-theme.zip` → Install Now → **Replace active with uploaded**.

## 4. Update the page content (one-time plugin)

`hcp-page-sync` reads the bundled `home-care-physio-import.xml` and, for each page, matched by slug:
- updates the title, content, menu order and the `_hcp_meta_description` / `_hcp_schema_json` / `_hcp_front_page` meta, and publishes it (this also publishes WordPress's default draft Privacy Policy page instead of creating a duplicate);
- creates the page if no page has that slug.

It never deletes pages. It also sets the timezone to Europe/London, closes comments and pingbacks on new posts, makes sure search engines are allowed, points the Privacy Policy setting at `privacy-policy`, and moves the default "Hello world" post and "Sample Page" to the Trash.

Plugins → Add New Plugin → Upload Plugin → `hcp-page-sync.zip` → Activate. Then Tools → HCP Page Sync → **Run page sync**, and check the log. Then deactivate and **delete** the plugin.

## 5. robots.txt on Azure (one-time plugin)

The theme returns robots.txt through WordPress, but Azure's nginx answers `/robots.txt` itself with a 404 unless a real file exists. `hcp-ops` shows server facts (paths, key wp-config constants, permissions) and has a **Write robots.txt** button that writes the file to `/home/site/wwwroot` and the WordPress root. It backs up an existing robots.txt first. `robots.txt` in this folder shows the content it writes for the Azure site.

Install and activate it the same way, use Tools → HCP Server Check, then deactivate and **delete** it.

## 6. Finish

Purge the W3 Total Cache caches (admin bar → Performance → Purge All Caches) and check the site logged out.

## Local (LocalWP)

Copy `wp-content/themes/home-care-physio` over the site's theme. For the pages, unzip `dist/hcp-page-sync.zip` (the plugin needs the XML next to it) and run the sync with WP-CLI:

```
wp --path="<Local site>/app/public" eval 'require "<unzipped>/hcp-page-sync/hcp-page-sync.php"; echo hcp_page_sync_run();'
```
