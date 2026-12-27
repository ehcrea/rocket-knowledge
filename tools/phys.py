"""Put tools/phys.js into the page's script, without its comments:  python3 tools/phys.py"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'drawings'))
from kit import ROOT, install  # noqa: E402

s = open(os.path.join(ROOT, 'tools', 'phys.js'), encoding='utf-8').read()
install('PHYS', re.sub(r' *//.*', '', s).strip())
