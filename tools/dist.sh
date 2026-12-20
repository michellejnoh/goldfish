#!/bin/sh
# Cloudflare Pages build step: copy only what the site needs into dist/ (no src/, tools/, rules or notes), so the readable source stays private.
set -e
rm -rf dist && mkdir dist
cp index.html ko.js sw.js version.json manifest.webmanifest bootfish.webp *.png dist/
cp -r vendor fonts dist/
echo "dist ready: $(find dist -type f | wc -l) files"
