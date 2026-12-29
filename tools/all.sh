#!/bin/sh
# Regenerate everything from the sources and build the pages.
set -e
cd "$(dirname "$0")/.."
python3 tools/phys.py
for f in tools/drawings/reusable.py tools/drawings/v2.py tools/drawings/saturn.py tools/drawings/soyuz.py tools/drawings/falcon.py tools/drawings/heavy.py tools/drawings/starship.py tools/drawings/world.py tools/drawings/capsule.py tools/drawings/station.py tools/drawings/lander.py tools/drawings/motor.py tools/drawings/history.py tools/drawings/agencies.py tools/drawings/lesson_*.py; do python3 "$f"; done
python3 tools/m3d/model3d.py
python3 tools/game/launch.py
python3 tools/i18n/extract.py
python3 tools/i18n/embed.py
python3 tools/build.py
