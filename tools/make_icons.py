#!/usr/bin/env python3
"""Render the app icons from icons/icon.svg and the link preview icons/og-image.png:  python3 tools/make_icons.py
Needs Google Chrome and macOS (sips). Run it after a change of the icon or of the rocket's drawing."""
import pathlib
import struct
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons"
sys.path.insert(0, str(ROOT / "tools" / "drawings"))
import reusable  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def shot(html, w, h, out):
    with tempfile.TemporaryDirectory() as d:
        page = pathlib.Path(d) / "p.html"
        page.write_text(f'<meta charset="utf-8"><style>*{{margin:0}}body{{width:{w}px;height:{h}px;overflow:hidden}}</style>' + html, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}", "--virtual-time-budget=3000", f"--screenshot={out}", page.as_uri()], check=True, capture_output=True)


icon = (ICONS / "icon.svg").read_text(encoding="utf-8")
shot(icon, 512, 512, ICONS / "icon-512.png")
small = {}
for name, size in (("apple-touch-icon.png", 180), ("icon-192.png", 192), ("48.png", 48), ("32.png", 32), ("16.png", 16)):
    subprocess.run(["sips", "-z", str(size), str(size), str(ICONS / "icon-512.png"), "--out", str(ICONS / name)], check=True, capture_output=True)
    if size < 100:
        small[size] = (ICONS / name).read_bytes()
        (ICONS / name).unlink()
head, data = struct.pack("<HHH", 0, 1, len(small)), b""   # an .ico file is a short list followed by the PNG pictures
for size, png in small.items():
    head += struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(png), 6 + 16 * len(small) + len(data))
    data += png
(ICONS / "favicon.ico").write_bytes(head + data)
fonts = (ROOT / "fonts" / "fonts.css").read_text(encoding="utf-8").replace("url(", "url(" + (ROOT / "fonts").as_uri() + "/")
shot(f'<style>{fonts} body{{background:#0A1322;color:#F3F0E8;font-family:Inter}}h1{{font:800 84px/1 Archivo;padding:62px 64px 0}}p{{font-size:33px;padding:18px 66px 34px;color:#B9C6D4}}svg{{width:1200px;display:block}}.lead{{display:none}}</style>'
     f'<h1>Rocket Knowledge</h1><p>How rockets work, drawn part by part</p>{reusable.VIEWS["out"]["svg"]}', 1200, 630, ICONS / "og-image.png")
print("wrote icons/")
