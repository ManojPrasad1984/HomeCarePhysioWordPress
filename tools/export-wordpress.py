#!/usr/bin/env python3
"""Create an importable WordPress WXR file from the supplied static HTML pages."""
from pathlib import Path
import re
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'source-html'
OUT = ROOT / 'home-care-physio-import.xml'
SLUGS = {'about': 'about-us', 'index': 'home'}

def cdata(value):
    return '<![CDATA[' + value.replace(']]>', ']]]]><![CDATA[>') + ']]>'

def export_page(path):
    html = path.read_text(encoding='utf-8')
    title = re.search(r'<title>(.*?)</title>', html, re.I | re.S)
    main = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.I | re.S)
    if not main:
        return None
    body = main.group(1)
    # Retain page-specific inline behaviors (carousel, video playback, etc.).
    tail = html[main.end():]
    tail = re.sub(r'<script\s+src=["\'](?:site|areas)\.js["\'][^>]*>\s*</script>', '', tail, flags=re.I)
    scripts = ''.join(re.findall(r'<script\b(?![^>]*\bsrc=)[^>]*>.*?</script>', tail, re.I | re.S))
    body = body + scripts
    description = re.search(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', html, re.I)
    schema = re.search(r'<script\s+type=["\']application/ld\+json["\']>(.*?)</script>', html, re.I | re.S)
    return path.stem, (title.group(1).strip() if title else path.stem.replace('-', ' ').title()), body, (description.group(1) if description else ''), (schema.group(1).strip() if schema else '')

pages = [p for p in sorted(SOURCE.glob('*.html')) if p.stem != '404']
items = []
for path in pages:
    data = export_page(path)
    if not data:
        continue
    slug, title, content, description, schema = data
    slug = SLUGS.get(slug, slug)
    page_type = 'front_page' if path.stem == 'index' else 'page'
    item_id = len(items) + 1
    metas = f'<wp:postmeta><wp:meta_key>_hcp_front_page</wp:meta_key><wp:meta_value>{page_type}</wp:meta_value></wp:postmeta>'
    metas += f'<wp:postmeta><wp:meta_key>_hcp_meta_description</wp:meta_key><wp:meta_value>{cdata(description)}</wp:meta_value></wp:postmeta>'
    if schema:
        metas += f'<wp:postmeta><wp:meta_key>_hcp_schema_json</wp:meta_key><wp:meta_value>{cdata(schema)}</wp:meta_value></wp:postmeta>'
    items.append(f'''<item><title>{escape(title)}</title><link>http://localhost/{escape(slug)}/</link><pubDate>Tue, 01 Dec 2026 00:00:00 +0000</pubDate><dc:creator>admin</dc:creator><guid isPermaLink="false">hcp-{escape(slug)}</guid><description></description><content:encoded>{cdata(content)}</content:encoded><excerpt:encoded><![CDATA[]]></excerpt:encoded><wp:post_id>{item_id}</wp:post_id><wp:post_date>2026-12-01 00:00:00</wp:post_date><wp:post_date_gmt>2026-12-01 00:00:00</wp:post_date_gmt><wp:comment_status>closed</wp:comment_status><wp:ping_status>closed</wp:ping_status><wp:post_name>{escape(slug)}</wp:post_name><wp:status>publish</wp:status><wp:post_parent>0</wp:post_parent><wp:menu_order>{item_id}</wp:menu_order><wp:post_type>page</wp:post_type><wp:is_sticky>0</wp:is_sticky>{metas}</item>''')

header = '''<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">
<channel><title>Home Care Physio</title><link>http://localhost</link><description>Imported website content</description><pubDate>Tue, 01 Dec 2026 00:00:00 +0000</pubDate><language>en-GB</language><wp:wxr_version>1.2</wp:wxr_version><wp:base_site_url>http://localhost</wp:base_site_url><wp:base_blog_url>http://localhost</wp:base_blog_url><wp:author><wp:author_id>1</wp:author_id><wp:author_login>admin</wp:author_login><wp:author_email>admin@example.com</wp:author_email><wp:author_display_name><![CDATA[Administrator]]></wp:author_display_name></wp:author>'''
OUT.write_text(header + ''.join(items) + '</channel></rss>', encoding='utf-8')
print(f'Wrote {len(items)} pages to {OUT}')
