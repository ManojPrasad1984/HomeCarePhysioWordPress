"""Build upload-ready zips for WordPress Admin.

Usage (from the repo root):
    python tools/deploy/build_zips.py [output_dir]

Creates, in output_dir (default: ./dist):
  home-care-physio-theme.zip  - the theme, top folder home-care-physio/
  hcp-page-sync.zip           - one-time page sync plugin + home-care-physio-import.xml
  hcp-ops.zip                 - one-time server check / robots.txt writer plugin
Zip entries always use forward slashes, which WordPress needs.
"""
import os
import sys
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'dist'))


def add_tree(z, folder, arc_root):
    for base, _dirs, files in os.walk(folder):
        for name in files:
            path = os.path.join(base, name)
            rel = os.path.relpath(path, folder).replace(os.sep, '/')
            z.write(path, arc_root + '/' + rel)


def main():
    os.makedirs(OUT, exist_ok=True)
    with zipfile.ZipFile(os.path.join(OUT, 'home-care-physio-theme.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        add_tree(z, os.path.join(ROOT, 'wp-content', 'themes', 'home-care-physio'), 'home-care-physio')
    with zipfile.ZipFile(os.path.join(OUT, 'hcp-page-sync.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(ROOT, 'tools', 'deploy', 'hcp-page-sync', 'hcp-page-sync.php'), 'hcp-page-sync/hcp-page-sync.php')
        z.write(os.path.join(ROOT, 'home-care-physio-import.xml'), 'hcp-page-sync/home-care-physio-import.xml')
    with zipfile.ZipFile(os.path.join(OUT, 'hcp-ops.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(ROOT, 'tools', 'deploy', 'hcp-ops', 'hcp-ops.php'), 'hcp-ops/hcp-ops.php')
    print('Zips written to', OUT)


if __name__ == '__main__':
    main()
