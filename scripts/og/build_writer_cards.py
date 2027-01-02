#!/usr/bin/env python3
"""Build one share card (OG image) per Lustrous writer.

Usage (from the repo root):
    python3 scripts/og/build_writer_cards.py                    # all writers
    python3 scripts/og/build_writer_cards.py reza-wahyu-firdaus # only these

Reads _authors/<slug>.md (name, role, organization, location, photo,
expertise) and writes assets/img/og/writers/<slug>.jpg (1200x630).
The author layout picks the card up automatically as og:image.
Needs Google Chrome and macOS `sips`.
"""
import html, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(R, "_authors")
OUT = os.path.join(R, "assets", "img", "og", "writers")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")


def front_matter(path):
    data, key = {}, None
    with open(path) as f:
        lines = f.read().split("\n")
    if lines[0].strip() != "---":
        return data
    for ln in lines[1:]:
        if ln.strip() == "---":
            break
        if ln.startswith("  - ") and key:
            data.setdefault(key, []).append(ln[4:].strip().strip('"'))
        elif ":" in ln and not ln.startswith(" "):
            key, val = ln.split(":", 1)
            key, val = key.strip(), val.strip().strip('"')
            if val:
                data[key] = val
    return data


def card(a):
    e = lambda s: html.escape(s or "")
    photo = "file://" + os.path.join(R, a.get("photo", "").lstrip("/"))
    org = " · ".join(x for x in (a.get("organization"), a.get("location")) if x)
    tags = "".join(f"<span>{e(t)}</span>" for t in a.get("expertise", [])[:4])
    return f"""<!doctype html><html><head><meta charset="utf-8"><link href='https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;800;900&display=swap' rel='stylesheet'><style>
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;font-family:Roboto,Helvetica,Arial,sans-serif;color:#1d2b45;
background:#faf7f1;display:flex;align-items:center;justify-content:center}}
.c{{width:1104px;height:534px;background:#fff;border:1px solid #ece4d6;border-radius:28px;
padding:64px 72px;display:flex;gap:64px;align-items:center;position:relative}}
.p{{width:250px;height:250px;border-radius:50%;object-fit:cover;flex:none;border:6px solid #fbf3e3}}
.lx{{font-family:Caveat,cursive;font-size:52px;font-weight:700;letter-spacing:0;text-transform:none;color:#d08a00;vertical-align:-7px;margin-right:4px}}
@font-face{{font-family:Caveat;font-weight:700;src:url('file://{R}/assets/fonts/caveat-700-latin.woff2')}}
.by{{font-size:22px;font-weight:400;letter-spacing:0;text-transform:none;color:#7a8294;margin:0 6px 0 4px}}
.k{{font-size:20px;font-weight:700;letter-spacing:.18em;color:#a66800;text-transform:uppercase}}
h1{{font-size:58px;line-height:1.05;font-weight:800;margin:14px 0 16px;letter-spacing:-.02em}}
.r{{font-size:26px;font-weight:500;color:#33415c;line-height:1.3}}
.o{{font-size:22px;color:#6b7690;margin-top:8px}}
.t{{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}}
.t span{{font-size:18px;color:#1d2b45;background:#f8f3ea;border-radius:999px;padding:8px 16px}}
.u{{position:absolute;left:72px;bottom:40px;font-size:20px;color:#8a94a6}}
</style></head><body><div class="c"><img class="p" src="{photo}"><div>
<p class="k"><span class="lx">lustrous</span><span class='by'>by Dino</span> · Writer</p><h1>{e(a.get("name"))}</h1>
<p class="r">{e(a.get("role"))}</p><p class="o">{e(org)}</p><div class="t">{tags}</div></div>
<p class="u">dinoarla.com/journal/authors</p></div></body></html>"""


def main():
    os.makedirs(OUT, exist_ok=True)
    want = sys.argv[1:]
    with tempfile.TemporaryDirectory() as tmp:
        for fn in sorted(os.listdir(SRC)):
            slug = fn[:-3]
            if not fn.endswith(".md") or (want and slug not in want):
                continue
            a = front_matter(os.path.join(SRC, fn))
            page, png = os.path.join(tmp, slug + ".html"), os.path.join(tmp, slug + ".png")
            with open(page, "w") as f:
                f.write(card(a))
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=5000",
                            f"--screenshot={png}", "file://" + page],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            out = os.path.join(OUT, slug + ".jpg")
            subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "85", png, "--out", out],
                           check=True, stdout=subprocess.DEVNULL)
            print(out)


if __name__ == "__main__":
    main()
