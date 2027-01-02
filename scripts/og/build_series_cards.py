#!/usr/bin/env python3
"""Build share cards (OG images) for Lustrous series pages.

Usage (from the repo root):
    python3 scripts/og/build_series_cards.py              # every series + the index card
    python3 scripts/og/build_series_cards.py egla-gap     # only these keys ("index" for the index)

Reads _data/series.yml and the posts in _posts/journal that set `series:`,
and writes assets/img/og/series/<key>.jpg (1200x630): series title, writer,
number of parts, the part titles and the cover of Part 1.
Needs Google Chrome and macOS `sips`.
"""
import glob, html, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(R, "assets", "img", "og", "series")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
e = lambda s: html.escape(s or "")


def front(path):
    txt = open(path).read()
    m = re.match(r"---\n(.*?)\n---", txt, re.S)
    d = {}
    for ln in (m.group(1).split("\n") if m else []):
        if ":" in ln and not ln.startswith(" "):
            k, v = ln.split(":", 1)
            d[k.strip()] = v.strip().strip('"')
    return d


def series_data():
    data, key = {}, None
    for ln in open(os.path.join(R, "_data", "series.yml")):
        if ln.startswith("#") or not ln.strip():
            continue
        if not ln.startswith(" "):
            key = ln.split(":")[0].strip()
            data[key] = {}
        elif key:
            k, v = ln.strip().split(":", 1)
            data[key][k] = v.strip().strip('"')
    return data


def posts_by_series():
    out = {}
    for p in glob.glob(os.path.join(R, "_posts", "journal", "*.md")):
        d = front(p)
        if d.get("series"):
            out.setdefault(d["series"], []).append(d)
    for v in out.values():
        v.sort(key=lambda d: int(d.get("part", 0)))
    return out


def writer_name(aid):
    p = os.path.join(R, "_authors", f"{aid}.md")
    return front(p).get("name", "") if os.path.exists(p) else ""


CSS_FONT = "@font-face{font-family:Caveat;font-weight:700;src:url('file://" + R + "/assets/fonts/caveat-700-latin.woff2')}"
CSS = """*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;font-family:Roboto,Helvetica,Arial,sans-serif;color:#1d2b45;
background:#faf7f1;display:flex;align-items:center;justify-content:center}
.c{width:1104px;height:534px;background:#fff;border:1px solid #ece4d6;border-radius:28px;padding:52px 56px;display:flex;gap:44px;position:relative}
.lx{font-family:Caveat,cursive;font-size:46px;font-weight:700;letter-spacing:0;text-transform:none;color:#d08a00;vertical-align:-6px;margin-right:4px}
.by{font-size:20px;font-weight:400;letter-spacing:0;text-transform:none;color:#7a8294;margin:0 6px 0 4px}
.k{font-size:18px;font-weight:700;letter-spacing:.18em;color:#a66800;text-transform:uppercase}
h1{font-size:44px;line-height:1.1;font-weight:800;margin:4px 0 12px;letter-spacing:-.02em}
.m{font-size:21px;color:#4a5670;font-weight:500}
ol{margin:22px 0 0;padding:0;list-style:none;counter-reset:n}
li{counter-increment:n;font-size:18px;line-height:1.3;color:#33415c;margin:0 0 9px;display:flex;gap:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
li:before{content:counter(n);flex:none;width:26px;height:26px;border-radius:50%;background:#fbf3e3;color:#a66800;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center}
li span{overflow:hidden;text-overflow:ellipsis}
.u{position:absolute;left:56px;bottom:34px;font-size:18px;color:#8a94a6}
.img{flex:none;width:400px;display:flex;flex-direction:column;gap:14px;justify-content:center}
.img img{width:400px;height:225px;object-fit:cover;border-radius:16px;border:1px solid #ece4d6}
.img img+img{width:300px;height:169px;align-self:flex-end;opacity:.95}
.t{min-width:0;flex:1}
.g{display:grid;grid-template-columns:repeat(3,190px);gap:12px;flex:none}.g img{width:190px;height:107px;object-fit:cover;border-radius:10px;border:1px solid #ece4d6}"""


def card_series(key, sr, parts):
    names = []
    for p in parts:
        n = writer_name(p.get("author_id", ""))
        if n and n not in names:
            names.append(n)
    imgs = "".join(f'<img src="file://{os.path.join(R, p["thumbnail"])}">' for p in parts[:2] if p.get("thumbnail"))
    items = "".join(f"<li><span>{e(p.get('title'))}</span></li>" for p in parts[:5])
    return (f"<!doctype html><html><head><meta charset='utf-8'><link href='https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;800;900&display=swap' rel='stylesheet'><style>{CSS_FONT}{CSS}</style></head><body><div class='c'>"
            f"<div class='t'><p class='k'><span class='lx'>lustrous</span><span class='by'>by Dino</span> · Series</p><h1>{e(sr.get('title'))}</h1>"
            f"<p class='m'>{len(parts)} parts · by {e(' & '.join(names))}</p><ol>{items}</ol></div>"
            f"<div class='img'>{imgs}</div><p class='u'>dinoarla.com/journal/series/{key}</p></div></body></html>")


def card_index(allparts):
    firsts = [v[0] for v in allparts.values() if v and v[0].get("thumbnail")][:6]
    imgs = "".join(f'<img src="file://{os.path.join(R, p["thumbnail"])}">' for p in firsts)
    n = sum(len(v) for v in allparts.values())
    return (f"<!doctype html><html><head><meta charset='utf-8'><link href='https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;800;900&display=swap' rel='stylesheet'><style>{CSS_FONT}{CSS}</style></head><body><div class='c' style='align-items:center'>"
            f"<div class='t'><p class='k'><span class='lx'>lustrous</span><span class='by'>by Dino</span> · Series</p><h1>Each paper, explained in a few short reads.</h1>"
            f"<p class='m'>{len(allparts)} series · {n} articles</p></div><div class='g'>{imgs}</div>"
            f"<p class='u'>dinoarla.com/journal/series</p></div></body></html>")


def shoot(page_html, out, tmp, name):
    page, png = os.path.join(tmp, name + ".html"), os.path.join(tmp, name + ".png")
    with open(page, "w") as f:
        f.write(page_html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=5000",
                    f"--screenshot={png}", "file://" + page], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "85", png, "--out", out],
                   check=True, stdout=subprocess.DEVNULL)
    print(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    want = sys.argv[1:]
    data, parts = series_data(), posts_by_series()
    with tempfile.TemporaryDirectory() as tmp:
        for key, sr in data.items():
            if parts.get(key) and (not want or key in want):
                shoot(card_series(key, sr, parts[key]), os.path.join(OUT, key + ".jpg"), tmp, key)
        if not want or "index" in want:
            shoot(card_index({k: v for k, v in parts.items() if k in data}), os.path.join(OUT, "index.jpg"), tmp, "index")


if __name__ == "__main__":
    main()
