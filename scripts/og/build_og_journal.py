#!/usr/bin/env python3
"""Build the Lustrous share cards in assets/img/og/ (1200x630 JPEG).

Usage (from the repo root):
    python3 scripts/og/build_og_journal.py

Cards: journal, journal-write, journal-writers, each with an Indonesian
variant (suffix -id). Needs Google Chrome (headless) and macOS `sips`.
"""
import os, subprocess, tempfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(R, "assets", "img", "og")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
A = lambda p: "file://" + R + "/" + p

CSS = """
@font-face{font-family:Caveat;font-weight:700;src:url('file://%s/assets/fonts/caveat-700-latin.woff2')}
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;overflow:hidden;font-family:Roboto,system-ui,sans-serif;color:#1d2b45;background:#faf7f1;
 display:flex;align-items:center;justify-content:center}
.box{position:relative;width:1104px;height:534px;padding:48px 56px;display:flex;background:#fff;border:1px solid #ece4d6;border-radius:28px;overflow:hidden}
.left{flex:0 0 500px;display:flex;flex-direction:column}
.brand{display:flex;align-items:baseline;gap:12px;white-space:nowrap}
.brand b{font-family:Caveat,cursive;font-size:78px;line-height:1;color:#d08a00}
.brand span{font-size:24px;color:#7a8294}
h1{margin-top:22px;font-size:50px;line-height:1.12;font-weight:800;letter-spacing:-.02em}
.desc{margin-top:18px;font-size:23px;line-height:1.45;color:#4a5670}
.foot{margin-top:auto;display:flex;align-items:center;gap:16px}
.pill{padding:10px 20px;border-radius:999px;background:#a66800;color:#fff;font-size:19px;font-weight:700;white-space:nowrap}
.url{font-size:19px;color:#7a8294;white-space:nowrap}
.right{flex:1;position:relative}
/* journal: sketch covers */
.cov{position:absolute;width:350px;height:197px;object-fit:cover;border-radius:16px;border:1px solid #e6dfd2;box-shadow:0 14px 34px rgba(70,45,0,.13)}
.v1{right:-8px;top:-8px;transform:rotate(3deg)}
.v2{right:112px;top:128px;transform:rotate(-4deg)}
.v3{right:-4px;top:258px;transform:rotate(1.5deg)}
/* write: writing desk */
.desk{position:absolute;right:0;top:12px;width:430px;border-radius:18px;background:#fff;border:1px solid #e6dfd2;box-shadow:0 14px 34px rgba(70,45,0,.13);padding:28px}
.lab{font-size:14px;font-weight:700;color:#7a8294}
.fld{margin:8px 0 20px;padding:13px 15px;border:2px solid #e6c88f;border-radius:10px;font-size:21px;font-weight:700}
.fld::after{content:"";display:inline-block;width:3px;height:22px;margin-left:3px;background:#a66800;vertical-align:-3px}
.lines span{display:block;height:11px;border-radius:6px;background:#efe9de;margin:12px 0}
.row{display:flex;align-items:center;justify-content:space-between;margin-top:28px}
.who{font-size:18px;font-weight:700}
.btn{padding:11px 20px;border-radius:999px;background:#a66800;color:#fff;font-size:17px;font-weight:700}
/* writers */
.wall{position:absolute;right:20px;top:42px;display:grid;grid-template-columns:repeat(2,170px);gap:26px}
.wall span,.wall img{width:170px;height:170px;border-radius:50%%;object-fit:cover}
.wall span{display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:300;color:#a66800;border:3px dashed #dcc597;background:#fdf9f1}
""" % R

covers = "".join(f'<img class="cov v{i}" src="{A("assets/img/journal/covers/" + c + ".jpg")}">'
                 for i, c in enumerate(["aqorta-1", "theft-detection-1", "smart-meter-1"], 1))


def desk(lab_title, lab_body, title, author, button):
    return (
        f'<div class="desk"><p class="lab">{html.escape(lab_title)}</p><p class="fld">{html.escape(title)}</p>'
        f'<p class="lab">{html.escape(lab_body)}</p><div class="lines"><span style="width:96%"></span><span style="width:88%"></span>'
        f'<span style="width:92%"></span><span style="width:60%"></span></div>'
        f'<div class="row"><span class="who">{html.escape(author)}</span><span class="btn">{html.escape(button)}</span></div></div>'
    )


wall = (f'<div class="wall"><img src="{A("assets/img/prof_pic.jpg")}"><img src="{A("assets/img/authors/reza-wahyu-firdaus.jpg")}">'
        '<span>+</span><span>+</span></div>')

CARDS = {
    "journal": dict(
        h1="Practical knowledge on energy, written together.",
        desc="Electricity, statistics, data and the energy transition, explained simply.",
        pill="Open to everyone", url="dinoarla.com/journal", vis=covers),
    "journal-id": dict(
        h1="Ilmu praktis tentang energi, ditulis bersama.",
        desc="Kelistrikan, statistik, data, dan transisi energi, dijelaskan dengan sederhana.",
        pill="Terbuka untuk semua", url="dinoarla.com/id/journal", vis=covers),
    "journal-write": dict(
        h1="Know something about energy? Write with us.",
        desc="Write from your phone or laptop. Every article is reviewed and published under your name.",
        pill="Start writing", url="dinoarla.com/journal/write",
        vis=desk("Title", "Text", "What I learned fixing losses", "Your name", "Send to the editor")),
    "journal-write-id": dict(
        h1="Punya ilmu tentang energi? Menulis bersama kami.",
        desc="Tulis dari HP atau laptop. Setiap artikel ditinjau dan terbit atas nama Anda.",
        pill="Mulai menulis", url="dinoarla.com/id/journal/write",
        vis=desk("Judul", "Isi", "Belajar dari susut jaringan", "Nama Anda", "Kirim ke editor")),
    "journal-writers": dict(
        h1="The people behind the journal.",
        desc="Engineers and researchers, each from a different corner of the energy field. There is a seat for you.",
        pill="Meet the writers", url="dinoarla.com/journal/authors", vis=wall),
}

tmp = tempfile.mkdtemp()
for k, c in CARDS.items():
    doc = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="box">
<div class="left"><div class="brand"><b>lustrous</b><span>by Dino</span></div>
<h1>{html.escape(c["h1"])}</h1><p class="desc">{html.escape(c["desc"])}</p>
<div class="foot"><span class="pill">{html.escape(c["pill"])}</span><span class="url">{c["url"]}</span></div></div>
<div class="right">{c["vis"]}</div></div></body></html>"""
    page, png = os.path.join(tmp, k + ".html"), os.path.join(tmp, k + ".png")
    open(page, "w").write(doc)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=6000",
                    "--screenshot=" + png, "file://" + page], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, check=True)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "85", png, "--out", os.path.join(OUT, k + ".jpg")],
                   stdout=subprocess.DEVNULL, check=True)
    print("built", os.path.relpath(os.path.join(OUT, k + ".jpg"), R))
