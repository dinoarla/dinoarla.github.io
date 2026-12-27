#!/usr/bin/env python3
"""Build the Open Graph share cards in assets/img/og/ (1200x630 JPEG).

Usage (from the repo root):
    python3 scripts/og/build_og.py                 # every card
    python3 scripts/og/build_og.py activity certifications

Needs Google Chrome (headless) and macOS `sips`. The activity and
certifications cards print live counts from _news/ and
_data/certificates.yml, so rebuild them after adding entries.
"""
import sys, os, html, collections, subprocess, tempfile, re
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
OG = os.path.join(HERE, "assets")
OUT = os.path.join(R, "assets", "img", "og")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
A = lambda p: "file://" + R + "/" + p
books=["4dx","psychology-of-money","building-a-second-brain","fourth-industrial-revolution","charisma-myth"]
pub=lambda f: A("assets/img/publication_preview/"+f)
# cert years
cy=collections.Counter(re.findall(r'date: (\d{4})', open(R+"/_data/certificates.yml").read()))
ny=collections.Counter(f[:4] for f in os.listdir(R+"/_news") if f[:4].isdigit())
def bars(c, color):
    ks=sorted(c); m=max(c.values())
    return '<div class="bars">'+"".join(f'<div class="bar"><i style="height:{c[k]/m*100:.0f}%;background:{color}"></i><span>{"’"+k[2:]}</span></div>' for k in ks)+'</div>'
CARDS={
 "about":dict(eye="Engineer · Researcher",title="Dino Arla",desc="Machine learning for electricity utilities: theft detection, forecasting and smart grid analytics at PLN.",url="dinoarla.com",
   vis=f'<img class="full" src="file://{OG}/team.jpg">'),
 "publications":dict(eye="Research",title="Publications",desc="Peer-reviewed research in machine learning and smart grid analytics.",url="dinoarla.com/publications",
   vis='<div class="stack">'+"".join(f'<img class="paper p{i}" src="{pub(f)}">' for i,f in enumerate(["dino-arla-solar.png","dino-arla-ml-theft-1.png","dino-arla-telemetry.png"]))+'</div>'),
 "innovation":dict(eye="Research",title="Innovation",desc="Applied innovations and internal tools developed at PT PLN (Persero), with measurable real-world impact.",url="dinoarla.com/innovation",
   vis='<div class="stack">'+"".join(f'<img class="paper p{i}" src="{pub(f)}">' for i,f in enumerate(["dino-arla-copilot.png","dino-arla-hypersonic.png","dino-arla-envisor.png"]))+'</div>'),
 "projects":dict(eye="Work",title="Projects",desc="Deployed systems and prototypes in energy analytics, automation and data intelligence.",url="dinoarla.com/projects",
   vis='<div class="grid4">'+"".join(f'<img src="{A("assets/img/project_preview/"+f)}">' for f in ["dino-arla-ai-magneto.png","dino-arla-automation-aqorta.png","dino-arla-web-bannana.png","dino-arla-automation-simantap.jpg"])+'</div>'),
 "activity":dict(eye="Recent updates",title="Activity",desc="Announcements, talks and milestones.",url="dinoarla.com/news",
   vis=f'<div class="big"><b>{sum(ny.values())}</b><span>updates since {min(ny)}</span>{bars(ny,"#0076df")}</div>'),
 "notes":dict(eye="Writing",title="Notes",desc="Stories from the field, the classroom and the stage.",url="dinoarla.com/blog",
   vis='<div class="grid4">'+"".join(f'<img src="{A(p)}">' for p in ["assets/img/blog/18-guest_lecture_its/guest-lecture-its.jpg"])+'</div>'),
 "talks":dict(eye="Media",title="Talks & Presentations",desc="Recordings of talks, presentations and other appearances.",url="dinoarla.com/videos",
   vis=f'<div class="tv"><img class="t2" src="file://{OG}/yt_cUI3pClBhdE.jpg"><img class="t1" src="file://{OG}/yt_uQE3je97rEQ.jpg"><div class="t0"><img src="file://{OG}/yt_QLDBPihK8CI.jpg"><i class="play"></i></div></div>'),
 "books":dict(eye="Library",title="Bookshelf",desc="Books I have read, each with a short summary.",url="dinoarla.com/books",
   vis='<div class="fan">'+"".join(f'<img class="b{i}" src="{A("assets/img/books/"+b+".jpg")}">' for i,b in enumerate(books))+'</div>'),
 "certifications":dict(eye="Training & Certification",title="Certifications",desc="Credentials from PT PLN (Persero), professional certification bodies and online courses.",url="dinoarla.com/certifications",
   vis=f'<div class="big"><b>{sum(cy.values())}</b><span>credentials since {min(cy)}</span>{bars(cy,"#0f9960")}</div>'),
 "contact":dict(eye="Get in touch",title="Contact",desc="Book a time to meet, send an email, or find me across the other things I run.",url="dinoarla.com/contact",
   vis=f'<div class="hello"><img src="file://{OG}/prof.jpg"><div class="bubble">Let’s talk 👋</div><div class="chips"><span>Email</span><span>Book a call</span><span>LinkedIn</span></div></div>'),
}
CSS = open(os.path.join(HERE, "card.css")).read()
only = set(sys.argv[1:])
unknown = only - set(CARDS)
if unknown:
    sys.exit("unknown card(s): " + ", ".join(sorted(unknown)) + "; choose from " + ", ".join(CARDS))
tmp = tempfile.mkdtemp()
for k, c in CARDS.items():
    if only and k not in only:
        continue
    doc = f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700;900&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><div class="card">
<div class="left"><div class="mark"><b>Dino</b> Arla</div><div class="mid"><p class="eye">{html.escape(c["eye"])}</p><h1>{html.escape(c["title"])}</h1><p class="desc">{html.escape(c["desc"])}</p></div><div class="url">{c["url"]}</div></div>
<div class="right">{c["vis"]}</div></div></body></html>'''
    page, png = os.path.join(tmp, k + ".html"), os.path.join(tmp, k + ".png")
    open(page, "w").write(doc)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=6000",
                    "--screenshot=" + png, "file://" + page], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, check=True)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "85", png, "--out", os.path.join(OUT, k + ".jpg")],
                   stdout=subprocess.DEVNULL, check=True)
    print("built", os.path.relpath(os.path.join(OUT, k + ".jpg"), R))
