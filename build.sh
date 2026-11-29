#!/bin/zsh
# Rebuild every page of the Cozy Critters site. Pages whose product isn't built yet are skipped.
cd /Users/hoangtrinh/Desktop/APP/SINHTON/pod/site || exit 1
set -a; source ../links.env; set +a
python3 make_site.py || exit 1
[ -n "$BUY2" ] && [ -f ../color/build/preview/all.jpg ] && [ "$(ls ../color/build/png | wc -l)" -ge 16 ] && python3 make_coloring.py
python3 make_tags_page.py || exit 1
[ -n "$BUY4" ] && [ -f ../games/build/free-christmas-bingo-cards.pdf ] && python3 make_games_page.py
python3 make_tool.py
python3 make_hub.py
python3 make_sitemap.py
