#!/usr/bin/env python3
"""Build the share card for The Odyssey (the 3D island at /island/).

Usage (from the repo root):
    python3 scripts/og/build_og_odyssey.py

Writes assets/img/og/odyssey.jpg (1200x630) over the island screenshot
assets/img/energy-atlas.jpg. Needs Google Chrome (headless) and macOS `sips`.
"""
import os, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(R, "assets", "img", "og", "odyssey.jpg")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
BG = "file://" + R + "/assets/img/energy-atlas.jpg"

DOC = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;overflow:hidden;font-family:Roboto,system-ui,sans-serif;color:#fff;
 background:url('{BG}') center/cover no-repeat}}
.shade{{position:absolute;inset:0;background:
 linear-gradient(90deg,rgba(7,22,44,.92) 0%,rgba(7,22,44,.78) 34%,rgba(7,22,44,.25) 62%,rgba(7,22,44,0) 80%),
 linear-gradient(0deg,rgba(7,22,44,.55),transparent 40%)}}
.wrap{{position:relative;height:100%;padding:58px 62px;display:flex;flex-direction:column;width:640px}}
.brand{{display:flex;align-items:center;gap:14px;font-size:19px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#8cc4ff}}
.logo{{width:46px;height:46px;border-radius:12px;background:#0076df;color:#fff;display:flex;align-items:center;justify-content:center;
 font-weight:900;font-size:20px;letter-spacing:0}}
h1{{margin-top:40px;font-size:96px;line-height:1;font-weight:900;letter-spacing:-.02em}}
h1 em{{font-style:normal;background:linear-gradient(90deg,#4fb0ff,#ffc04d);-webkit-background-clip:text;color:transparent}}
.desc{{margin-top:24px;font-size:27px;line-height:1.42;color:#d6e2f0}}
.foot{{margin-top:auto;display:flex;align-items:center;gap:14px}}
.pill{{padding:9px 18px;border-radius:999px;background:rgba(245,159,0,.25);color:#ffd27a;font-size:19px;font-weight:700}}
.url{{font-size:21px;color:#c4d1e3;font-weight:500}}
</style></head><body><div class="shade"></div><div class="wrap">
<div class="brand"><span class="logo">DA</span>Dino Arla</div>
<h1>The <em>Odyssey</em></h1>
<p class="desc">A 3D island of my journey in energy, from a diesel plant in Siantan to a PhD offer in Glasgow.</p>
<div class="foot"><span class="pill">Interactive 3D</span><span class="url">dinoarla.com/island</span></div>
</div></body></html>"""

tmp = tempfile.mkdtemp()
page, png = os.path.join(tmp, "odyssey.html"), os.path.join(tmp, "odyssey.png")
open(page, "w").write(DOC)
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=6000",
                "--screenshot=" + png, "file://" + page], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, check=True)
subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "85", png, "--out", OUT],
               stdout=subprocess.DEVNULL, check=True)
print("built", os.path.relpath(OUT, R))
