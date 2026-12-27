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
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;overflow:hidden;font-family:Roboto,system-ui,sans-serif;color:#e8eef7;
 background:radial-gradient(70% 90% at 100% 0%,rgba(0,118,223,.65),transparent 60%),
 radial-gradient(55% 70% at 0% 100%,rgba(245,159,0,.22),transparent 60%),#0b1f3a}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),
 linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:40px 40px}
.wrap{position:relative;display:flex;height:100%;padding:56px 60px}
.left{flex:0 0 600px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:14px;font-size:20px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#8cc4ff}
.logo{width:46px;height:46px;border-radius:12px;background:#0076df;color:#fff;display:flex;align-items:center;justify-content:center;
 font-weight:900;font-size:20px;letter-spacing:0}
h1{margin-top:34px;font-size:60px;line-height:1.08;font-weight:900;color:#fff;letter-spacing:-.01em}
h1 em{font-style:normal;background:linear-gradient(90deg,#4fb0ff,#ffc04d);-webkit-background-clip:text;color:transparent}
.desc{margin-top:20px;font-size:25px;line-height:1.45;color:#c4d1e3;max-width:560px}
.foot{margin-top:auto;display:flex;align-items:center;gap:14px}
.pill{padding:9px 18px;border-radius:999px;background:rgba(245,159,0,.2);color:#ffd27a;font-size:19px;font-weight:700}
.url{font-size:21px;color:#9fb3cc;font-weight:500}
.right{flex:1;position:relative}
/* journal: tilted stack of article cards */
.card{position:absolute;width:330px;border-radius:18px;overflow:hidden;background:#fff;color:#0b1f3a;
 box-shadow:0 24px 50px rgba(0,0,0,.35)}
.card img{display:block;width:100%;height:170px;object-fit:cover}
.card div{padding:14px 18px 18px}
.card small{display:block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#0076df}
.card b{display:block;margin-top:6px;font-size:20px;line-height:1.25}
.card .tag{position:absolute;left:14px;top:14px;padding:6px 12px;border-radius:999px;background:#fff;
 font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#0076df}
.c1{width:300px;right:-20px;top:-6px;transform:rotate(6deg)}
.c2{width:300px;right:190px;top:40px;transform:rotate(-7deg)}
.c3{width:360px;right:50px;top:225px;transform:rotate(1.5deg)}
.c3 img{height:190px}
/* write: writing desk mock */
.desk{position:absolute;right:0;top:20px;width:470px;border-radius:20px;background:#fff;color:#1f2937;
 box-shadow:0 24px 60px rgba(0,0,0,.4);overflow:hidden}
.bar{display:flex;gap:8px;padding:14px 18px;background:#eef2f7}
.bar i{width:12px;height:12px;border-radius:50%;background:#cbd5e1}
.desk .in{padding:22px 26px 26px}
.lab{font-size:13px;font-weight:700;letter-spacing:.1em;color:#64748b;text-transform:uppercase}
.fld{margin:8px 0 18px;padding:12px 14px;border:2px solid #dbe3ee;border-radius:10px;font-size:21px;font-weight:700}
.fld.cur::after{content:"";display:inline-block;width:3px;height:22px;margin-left:3px;background:#0076df;vertical-align:-3px}
.lines span{display:block;height:11px;border-radius:6px;background:#e5eaf1;margin:10px 0}
.row{display:flex;align-items:center;justify-content:space-between;margin-top:22px}
.who{display:flex;align-items:center;gap:10px;font-size:17px;font-weight:700}
.av{width:38px;height:38px;border-radius:50%;background:#0076df;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900}
.btn{padding:11px 18px;border-radius:999px;background:#0076df;color:#fff;font-size:17px;font-weight:700}
.badge{position:absolute;right:250px;top:395px;white-space:nowrap;padding:12px 18px;border-radius:14px;background:#10b981;color:#fff;
 font-size:18px;font-weight:700;box-shadow:0 14px 30px rgba(0,0,0,.3);transform:rotate(-4deg)}
/* writers: avatar wall */
.wall{position:absolute;right:0;top:40px;display:grid;grid-template-columns:repeat(3,130px);gap:22px}
.wall span{width:130px;height:130px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:300;
 color:#8cc4ff;border:3px dashed rgba(140,196,255,.45);background:rgba(255,255,255,.04)}
.wall span.me{border:4px solid #fff;overflow:hidden;background:#fff}
.wall span.me img{width:100%;height:100%;object-fit:cover}
.wall span.q{border-style:solid;border-color:rgba(255,192,77,.6);color:#ffc04d}
"""

def card(c, img, t, h=None):
    if h is None:
        return f'<div class="card {c}"><img src="{A(img)}"><span class="tag">{html.escape(t)}</span></div>'
    return f'<div class="card {c}"><img src="{A(img)}"><div><small>{html.escape(t)}</small><b>{html.escape(h)}</b></div></div>'


stack_en = (card("c1", "assets/img/blog/12-solar-power/dino-arla-solar-01.jpg", "Energy transition")
            + card("c2", "assets/img/blog/21-instructor-magneto/photo-session.jpeg", "Data & AI")
            + card("c3", "assets/img/blog/07-ckd-p2tl/dino-arla-ckd-p2tl-08.jpg", "Electricity & grids", "On patrol with the P2TL team"))
stack_id = (card("c1", "assets/img/blog/12-solar-power/dino-arla-solar-01.jpg", "Transisi energi")
            + card("c2", "assets/img/blog/21-instructor-magneto/photo-session.jpeg", "Data & AI")
            + card("c3", "assets/img/blog/07-ckd-p2tl/dino-arla-ckd-p2tl-08.jpg", "Kelistrikan", "Patroli bersama tim P2TL"))


def desk(title, author, button, badge):
    return (
        f'<div class="desk"><div class="bar"><i></i><i></i><i></i></div><div class="in">'
        f'<p class="lab">Title</p><p class="fld cur">{html.escape(title)}</p>'
        f'<p class="lab">Body</p><div class="lines"><span style="width:96%"></span><span style="width:88%"></span>'
        f'<span style="width:92%"></span><span style="width:60%"></span></div>'
        f'<div class="row"><span class="who"><span class="av">+</span>{html.escape(author)}</span>'
        f'<span class="btn">{html.escape(button)}</span></div></div></div><div class="badge">{html.escape(badge)}</div>'
    )


wall = (
    '<div class="wall">'
    f'<span class="me"><img src="{A("assets/img/prof_pic.jpg")}"></span>'
    f'<span class="me"><img src="{A("assets/img/authors/reza-wahyu-firdaus.jpg")}"></span>'
    '<span>+</span><span class="q">?</span><span>+</span><span>+</span></div>'
)

CARDS = {
    "journal": dict(
        h1="Practical knowledge on <em>energy</em>, shared openly.",
        desc="Electricity, statistics, data and the energy transition, written by engineers and friends from the field.",
        pill="Open to everyone", url="dinoarla.com/journal", vis=stack_en),
    "journal-id": dict(
        h1="Ilmu praktis tentang <em>energi</em>, dibagikan terbuka.",
        desc="Kelistrikan, statistik, data, dan transisi energi, ditulis para insinyur dan sahabat dari lapangan.",
        pill="Terbuka untuk publik", url="dinoarla.com/id/journal", vis=stack_id),
    "journal-write": dict(
        h1="Know something about energy? <em>Write with us.</em>",
        desc="Write for Lustrous from your phone or laptop. Every article is reviewed, with your name on it.",
        pill="Open for collaboration", url="dinoarla.com/journal/write",
        vis=desk("What I learned fixing losses", "Your name", "Send for review", "✓ Reviewed, then live")),
    "journal-write-id": dict(
        h1="Punya ilmu energi? <em>Tulis bersama kami.</em>",
        desc="Menulis untuk Lustrous dari HP atau laptop. Setiap artikel ditinjau, lengkap dengan nama Anda.",
        pill="Terbuka untuk kolaborasi", url="dinoarla.com/id/journal/write",
        vis=desk("Belajar dari susut jaringan", "Nama Anda", "Kirim untuk review", "✓ Ditinjau, lalu tayang")),
    "journal-writers": dict(
        h1="The people behind the <em>journal</em>.",
        desc="Engineers, researchers and friends, each from a different corner of the energy field. There is a seat for you.",
        pill="Join the writers", url="dinoarla.com/journal/authors", vis=wall),
}

tmp = tempfile.mkdtemp()
for k, c in CARDS.items():
    doc = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="grid"></div><div class="wrap">
<div class="left"><div class="brand"><span class="logo">DA</span>Lustrous</div>
<h1>{c["h1"]}</h1><p class="desc">{html.escape(c["desc"])}</p>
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
