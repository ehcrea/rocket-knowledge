"""Put tools/phys.js and the flight, tools/game/ascent.js, into the page's script, without their comments:  python3 tools/phys.py"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'drawings'))
from kit import ROOT, install  # noqa: E402

for name, path in (('PHYS', 'phys.js'), ('ASCENT', 'game/ascent.js')):
    s = open(os.path.join(ROOT, 'tools', path), encoding='utf-8').read()
    install(name, re.sub(r' *(?<!:)//.*', '', s).strip())
