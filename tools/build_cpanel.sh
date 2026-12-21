#!/bin/sh
# Builds cpanel-upload/public_html and cpanel-upload/datazync-public_html.zip from the project files.
# Run from anywhere:  sh tools/build_cpanel.sh
set -e
cd "$(dirname "$0")/.."
python3 tools/seo/build_pages.py >/dev/null
OUT=cpanel-upload/public_html
mkdir -p cpanel-upload
rm -rf cpanel-upload/public_html cpanel-upload/datazync-public_html.zip
mkdir -p "$OUT/public/css" "$OUT/public/js" "$OUT/public/images/clients"
cp ./*.html apple-theme.css robots.txt sitemap.xml "$OUT/"
cp tools/cpanel/.htaccess "$OUT/.htaccess"
cp public/css/text-motion.css public/css/pages.css "$OUT/public/css/"
cp public/js/text-motion.js public/js/input-guard.js "$OUT/public/js/"
cp public/images/datazync-logo-round.png public/images/datazync-favicon.png public/images/datazync-apple-touch.png public/images/datazync-logo-full.jpg "$OUT/public/images/"
cp public/images/clients/* "$OUT/public/images/clients/"
chmod -R u+rwX,go+rX "$OUT"
# fail if any page references a local file that is missing from the package
python3 - "$OUT" <<'PY'
import re, os, sys, glob
out = sys.argv[1]; missing = set()
for f in glob.glob(os.path.join(out, '*.html')):
    for ref in re.findall(r'(?:src|href)="((?:public/|[\w-]+\.(?:html|css))[^"#?]*)', open(f, encoding='utf-8').read()):
        if not os.path.exists(os.path.join(out, ref)): missing.add((os.path.basename(f), ref))
if missing: print('MISSING:', sorted(missing)); sys.exit(1)
PY
(cd "$OUT" && zip -qrX ../datazync-public_html.zip . -x '*.DS_Store')
echo "Built cpanel-upload/datazync-public_html.zip ($(du -h cpanel-upload/datazync-public_html.zip | cut -f1))"
