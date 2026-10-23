#!/bin/zsh
# Build the redesign for production, copy into public/, deploy to Vercel, notify search engines.
set -e
cd "$(dirname "$0")/redesign"
CLEAN=1 python3 _build.py
cd ../public
rm -rf ru uz en assets img index.html favicon.svg robots.txt sitemap.xml ./*([0-9a-f]).txt(N)
cd ../redesign
cp -R index.html favicon.svg robots.txt sitemap.xml assets img ru uz en ../public/
cp ./*.txt(N) ../public/ 2>/dev/null || true
rm -f ../public/indexnow-key.txt
cd ..
npx vercel --prod --yes
python3 redesign/_indexnow.py
cd redesign && python3 _build.py > /dev/null   # back to the local (file://) version
