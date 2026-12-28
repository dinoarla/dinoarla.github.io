#!/usr/bin/env python3
"""Build the hand-drawn line-art covers for Lustrous articles.

Usage (from the repo root):
    python3 scripts/og/build_sketch_covers.py            # all covers
    python3 scripts/og/build_sketch_covers.py mudik p2tl # only these keys

Every cover is an inline SVG drawn in one style (navy ink on warm paper,
roughened strokes, handwritten labels, a watercolour wash in the topic colour), rendered with headless Chrome and
saved as assets/img/journal/covers/<key>.jpg (1600x900). Posts point to it
with `thumbnail:`, so the same picture is the card image and the share image.

To add a cover: write a scene function, register it in SCENES, run the script,
then set `thumbnail: assets/img/journal/covers/<key>.jpg` in the post.
Needs Google Chrome and macOS `sips`.
"""
import math, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(R, "assets", "img", "journal", "covers")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
W, H = 1600, 900
INK = "#1d2b45"
SOFT = "#8a8680"


# ---------------------------------------------------------------- helpers
def smooth(pts, closed=True, t=0.5):
    """Catmull-Rom through pts, as a cubic Bezier path."""
    n = len(pts)
    seq = pts + pts[:3] if closed else [pts[0]] + pts + [pts[-1]]
    d = f"M{seq[1][0]:.0f} {seq[1][1]:.0f}" if closed else f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = seq[i], seq[i + 1], seq[i + 2], seq[i + 3]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += f" C{c1[0]:.0f} {c1[1]:.0f} {c2[0]:.0f} {c2[1]:.0f} {p2[0]:.0f} {p2[1]:.0f}"
    return d + (" Z" if closed else "")


def g(x, y, s, inner, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'


def arrow(x1, y1, x2, y2, bend=0.25, w=2.6):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    cx, cy = mx - dy * bend, my + dx * bend
    a = math.atan2(y2 - cy, x2 - cx)
    h = 20
    p1 = (x2 - h * math.cos(a - 0.45), y2 - h * math.sin(a - 0.45))
    p2 = (x2 - h * math.cos(a + 0.45), y2 - h * math.sin(a + 0.45))
    return (f'<path d="M{x1} {y1} Q{cx:.0f} {cy:.0f} {x2} {y2}" stroke-width="{w}"/>'
            f'<path d="M{p1[0]:.0f} {p1[1]:.0f} L{x2} {y2} L{p2[0]:.0f} {p2[1]:.0f}" stroke-width="{w}"/>')


def waves(x, y, n, amp=16, step=50, w=2.6, op=1):
    d = f"M{x} {y}" + "".join(f" q{step/2} {-amp} {step} 0" for _ in range(n))
    return f'<path d="{d}" stroke-width="{w}" opacity="{op}"/>'


def hatch(x, y, w, h, gap=14, sw=1.6):
    """Diagonal hatching inside a box (for shading)."""
    out = []
    k = -h
    while k < w:
        x1, y1 = x + max(k, 0), y + (0 if k >= 0 else -k)
        x2, y2 = x + min(k + h, w), y + min(h, w - k)
        out.append(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}")
        k += gap
    return f'<path class="acc" d="{" ".join(out)}" stroke-width="{sw + 1}"/>'


# ------------------------------------------------------------- primitives
# All drawn around a local origin, roughly 100-300 units tall, ink stroke.
def person(hat=False, arms="down", body="m"):
    torso = "M-26 -62 Q-30 -128 0 -132 Q30 -128 26 -62 Z"
    legs = "M-14 -62 L-18 0 M14 -62 L18 0"
    a = {
        "down": "M-24 -118 Q-40 -95 -36 -70 M24 -118 Q40 -95 36 -70",
        "up": "M-24 -118 Q-48 -140 -52 -175 M24 -118 Q48 -140 52 -175",
        "point": "M-24 -118 Q-40 -95 -36 -70 M24 -118 Q60 -120 90 -138",
        "hold": "M-24 -118 Q-36 -96 -6 -92 M24 -118 Q36 -96 6 -92",
        "wave": "M-24 -118 Q-40 -95 -36 -70 M24 -118 Q46 -132 50 -168",
    }[arms]
    head = '<circle cx="0" cy="-156" r="20"/>'
    cap = ('<path d="M-23 -160 Q-22 -186 0 -187 Q22 -186 23 -160 Z"/><path d="M-31 -160 L31 -160" stroke-width="3.4"/>'
           if hat else "")
    return f'<path d="{torso}"/><path d="{legs}"/><path d="{a}"/>{head}{cap}'


def child():
    return g(0, 0, 0.62, person(arms="up"))


def pole(h=420, wires=True):
    s = (f'<path d="M0 0 L4 {-h}"/>'
         f'<path d="M-62 {-h+40} L66 {-h+36}"/><path d="M-44 {-h+90} L48 {-h+87}"/>'
         f'<circle cx="-50" cy="{-h+30}" r="5"/><circle cx="54" cy="{-h+27}" r="5"/>')
    return s


def transformer():
    return ('<rect x="-34" y="-50" width="68" height="84" rx="9"/>'
            '<path d="M-18 -28 h36 M-18 -8 h36 M-18 12 h36" stroke-width="2"/>'
            '<path d="M-22 -50 v-14 M0 -50 v-14 M22 -50 v-14" stroke-width="2.4"/>')


def house(roof=True):
    return ('<path d="M-90 0 V-110 H90 V0 Z"/>'
            '<path d="M-112 -100 L0 -190 L112 -100"/>'
            '<path d="M-24 0 V-62 H24 V0"/>'
            '<rect x="42" y="-88" width="32" height="30"/><rect x="-74" y="-88" width="32" height="30"/>')


def meter():
    return ('<rect x="-40" y="-56" width="80" height="112" rx="10"/>'
            '<circle cx="0" cy="-16" r="22"/><path d="M0 -16 L12 -28" stroke-width="2.4"/>'
            '<rect x="-24" y="18" width="48" height="16" rx="3" stroke-width="2"/>'
            '<path d="M-14 26 h6 M-2 26 h6 M10 26 h6" stroke-width="1.8"/>')


def car():
    return ('<path d="M-110 0 V-34 Q-108 -46 -90 -48 L-64 -50 L-36 -84 H46 L78 -50 L102 -46 Q112 -42 112 -30 V0 Z"/>'
            '<circle cx="-62" cy="2" r="22" fill="#f6f5f3"/><circle cx="66" cy="2" r="22" fill="#f6f5f3"/>'
            '<path d="M-28 -78 L-50 -52 H2 V-78 Z M12 -78 V-52 H62 L40 -78 Z" stroke-width="2.2"/>')


def sun(r=46, rays=10):
    s = f'<circle cx="0" cy="0" r="{r}"/>'
    for i in range(rays):
        a = i * 2 * math.pi / rays
        s += (f'<path d="M{math.cos(a)*(r+14):.0f} {math.sin(a)*(r+14):.0f} '
              f'L{math.cos(a)*(r+36):.0f} {math.sin(a)*(r+36):.0f}" stroke-width="2.6"/>')
    return s


def cloud():
    return '<path d="M-80 0 Q-90 -36 -54 -40 Q-44 -78 -2 -70 Q30 -96 58 -60 Q96 -60 90 -20 Q100 2 70 4 Z" stroke-width="2.6"/>'


def cup():
    return ('<path d="M-46 -70 L-38 0 H38 L46 -70 Z"/><path d="M46 -56 Q80 -54 74 -28 Q70 -12 42 -14"/>'
            '<path d="M-66 4 Q0 22 66 4" stroke-width="2.6"/>'
            '<path d="M-16 -86 q-14 -22 0 -40 q14 -18 0 -38 M14 -86 q-14 -22 0 -40" stroke-width="2.4"/>')


def plate(food="egg"):
    s = '<ellipse cx="0" cy="0" rx="130" ry="36"/><ellipse cx="0" cy="-4" rx="92" ry="22" stroke-width="2"/>'
    if food == "egg":
        s += '<path d="M-60 -6 Q-70 -40 -30 -34 Q-6 -48 14 -28 Q40 -30 30 -8 Q0 6 -60 -6 Z"/><ellipse cx="-14" cy="-20" rx="16" ry="10"/>'
    elif food == "bowl":
        s += '<path d="M-70 -14 Q-64 40 0 40 Q64 40 70 -14 Z"/><path d="M-40 -22 q10 -20 22 0 q10 -22 24 0 q12 -18 24 0" stroke-width="2.2"/>'
    return s


def laptop(chart="line"):
    s = ('<path d="M-150 0 L-128 -190 H128 L150 0 Z"/><path d="M-190 0 H190 L176 22 H-176 Z"/>')
    if chart == "line":
        s += '<path d="M-100 -50 L-60 -90 L-20 -70 L20 -130 L60 -110 L100 -160" stroke-width="2.6"/>'
    elif chart == "bars":
        s += '<path d="M-90 -40 v-40 M-50 -40 v-80 M-10 -40 v-60 M30 -40 v-110 M70 -40 v-90" stroke-width="12"/>'
    return s


def book(open_=False):
    if open_:
        return ('<path d="M0 -10 Q-80 -50 -190 -30 V120 Q-80 100 0 140 Q80 100 190 120 V-30 Q80 -50 0 -10 Z"/>'
                '<path d="M0 -10 V140"/>'
                '<path d="M-160 10 Q-90 -4 -30 16 M-160 44 Q-90 30 -30 50 M-160 78 Q-90 64 -30 84 '
                'M30 16 Q90 -4 160 10 M30 50 Q90 30 160 44 M30 84 Q90 64 160 78" stroke-width="2"/>')
    return '<rect x="-30" y="-140" width="60" height="140" rx="4"/><path d="M-30 -118 h60 M-30 -24 h60" stroke-width="2"/>'


def folder():
    return '<path d="M-90 0 V-110 H-30 L-14 -92 H90 V0 Z"/><path d="M-90 -80 H90" stroke-width="2"/>'


def doc_sheet(lines=5, sign=False):
    s = '<path d="M-90 -130 H50 L90 -90 V130 H-90 Z"/><path d="M50 -130 V-90 H90" stroke-width="2.4"/>'
    for i in range(lines):
        s += f'<path d="M-62 {-80+i*32} H{60 - (i%2)*30}" stroke-width="2.2"/>'
    if sign:
        s += '<path d="M-60 96 q14 -30 26 0 t26 -6 q12 -24 24 4 t30 -4" stroke-width="2.6"/>'
    return s


def pen():
    return '<path d="M0 0 L22 -22 L190 -190 L168 -212 L0 -44 Z M0 0 L-10 10" /><path d="M150 -172 L172 -194" stroke-width="2"/>'


def magnifier(r=88):
    return f'<circle cx="0" cy="0" r="{r}" stroke-width="3.6"/><path d="M{r*0.71:.0f} {r*0.71:.0f} L{r*1.7:.0f} {r*1.7:.0f}" stroke-width="10"/>'


def screen(content="ml"):
    s = '<rect x="-210" y="-260" width="420" height="250" rx="6"/><path d="M0 -10 V40 M-60 40 H60"/>'
    if content == "ml":
        pts = [(-150, -60), (-120, -90), (-90, -70), (-60, -120), (-30, -100), (10, -150),
               (40, -130), (70, -190), (110, -170), (140, -215)]
        s += "".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x, y in pts)
        s += '<path d="M-170 -40 Q0 -110 170 -230" stroke-width="2.4"/>'
    elif content == "rank":
        for i, w in enumerate([300, 240, 190, 130]):
            y = -220 + i * 52
            s += f'<path d="M-170 {y} h24" stroke-width="2.4"/><text x="-178" y="{y+10}" font-size="30">{i+1}</text>'
            s += f'<path d="M-130 {y} h{w}" stroke-width="14"/>'
    elif content == "paper":
        s += ('<path d="M-170 -220 h180 M-170 -186 h140" stroke-width="5"/>'
              '<path d="M-170 -140 h150 M-170 -116 h150 M-170 -92 h120 M-170 -68 h150 M-170 -44 h100" stroke-width="2"/>'
              '<rect x="30" y="-150" width="150" height="110" stroke-width="2.4"/><path d="M44 -60 L80 -110 L110 -80 L140 -126 L170 -96" stroke-width="2.2"/>')
    return s


def lectern():
    return '<path d="M-60 0 L-44 -150 H44 L60 0 Z"/><path d="M-80 -150 H80 L66 -176 H-66 Z"/>'


def heads(n, gap=78, r=24):
    s = ""
    for i in range(n):
        x = i * gap + (12 if i % 2 else 0)
        s += f'<circle cx="{x}" cy="{-r}" r="{r}"/><path d="M{x-40} {40} Q{x} {-10} {x+40} {40}"/>'
    return s


def flag(num=None):
    s = ('<path d="M0 0 V-520" stroke-width="4"/><circle cx="0" cy="-528" r="9"/>'
         '<path d="M0 -500 Q70 -530 140 -500 T280 -500 V-340 Q210 -370 140 -340 T0 -340 Z"/>'
         '<path d="M0 -420 Q70 -450 140 -420 T280 -420"/>')
    return s + hatch(10, -495, 260, 60, gap=18)


def ketupat():
    return ('<path d="M0 -60 L60 0 L0 60 L-60 0 Z"/>'
            '<path d="M-30 -30 L30 30 M30 -30 L-30 30 M-45 -15 L15 45 M-15 -45 L45 15" stroke-width="2"/>'
            '<path d="M0 -60 Q-10 -110 6 -150 M0 60 Q8 90 -6 120" stroke-width="2.4"/>')


def crescent(r=70):
    return f'<path d="M0 {-r} A{r} {r} 0 1 0 0 {r} A{r*0.8:.0f} {r*0.8:.0f} 0 1 1 0 {-r} Z"/>'


def chimney_plant():
    return ('<path d="M-150 0 V-140 H40 V0 Z"/>'
            '<path d="M60 0 Q74 -120 64 -240 H150 Q140 -120 154 0 Z"/>'
            '<path d="M-110 -140 V-280 H-80 V-140"/>'
            '<path d="M-96 -300 q-30 -30 0 -60 q30 -30 0 -60" stroke-width="2.4"/>'
            '<path d="M100 -260 q-30 -24 4 -50 q34 -26 0 -52" stroke-width="2.4"/>'
            '<rect x="-128" y="-100" width="34" height="34" stroke-width="2.2"/><rect x="-60" y="-100" width="34" height="34" stroke-width="2.2"/>')


def gradcap():
    return ('<path d="M-150 0 L0 -60 L150 0 L0 60 Z"/><path d="M-90 26 V90 Q0 130 90 90 V26"/>'
            '<path d="M120 12 V100" stroke-width="2.6"/><path d="M110 100 L120 130 L130 100 Z"/>')


def building(floors=6, w=200):
    s = f'<path d="M{-w/2} 0 V{-floors*60-20} H{w/2} V0 Z"/>'
    for f in range(floors):
        for c in range(3):
            x = -w / 2 + 24 + c * (w - 48) / 3
            s += f'<rect x="{x:.0f}" y="{-floors*60+f*60}" width="{(w-48)/3-14:.0f}" height="34" stroke-width="2"/>'
    return s


def solar_carport():
    s = '<path d="M-330 -230 L330 -300 L340 -270 L-320 -200 Z"/>'
    for i in range(1, 8):
        x1, y1 = -330 + i * 82, -230 - i * 8.7
        s += f'<path d="M{x1:.0f} {y1:.0f} L{x1+10:.0f} {y1+30:.0f}" stroke-width="2"/>'
    s += '<path d="M-325 -215 L335 -285" stroke-width="2"/>'
    s += '<path d="M-260 0 V-212 M260 0 V-268" stroke-width="4"/><path d="M-360 0 H380" stroke-width="2.6"/>'
    return s


def rice():
    s = ""
    for i in range(5):
        x = i * 38
        s += f'<path d="M{x} 0 Q{x+6} -120 {x+40} -200"/>'
        for j in range(5):
            yy = -120 - j * 18
            xx = x + 6 + j * 7
            s += f'<ellipse cx="{xx+12}" cy="{yy}" rx="9" ry="5" transform="rotate(-35 {xx+12} {yy})" stroke-width="2"/>'
    return s


def mill():
    return ('<path d="M-120 0 V-150 H40 V0 Z"/><path d="M-90 -150 L-60 -250 H10 L30 -150"/>'
            '<circle cx="110" cy="-60" r="56"/><circle cx="110" cy="-60" r="14"/>'
            '<path d="M40 -100 L70 -96 M40 -24 L70 -28" stroke-width="2.6"/>'
            '<path d="M-90 -110 h90 M-90 -70 h90" stroke-width="2"/>')


def coin_no():
    return ('<circle cx="0" cy="0" r="64"/><circle cx="0" cy="0" r="48" stroke-width="2"/>'
            '<path d="M-10 -24 Q14 -30 14 -12 Q14 4 -10 4 Q14 6 14 22 Q14 30 -10 28 M-10 -32 V36" stroke-width="2.6"/>'
            '<circle cx="0" cy="0" r="92" stroke-width="4"/><path d="M-65 -65 L65 65" stroke-width="5"/>')


def handshake():
    return ('<path d="M-200 -20 L-90 -40 Q-60 -44 -40 -26 L0 4 Q16 18 0 30 Q-14 40 -30 28" />'
            '<path d="M200 -20 L90 -40 Q60 -44 30 -30 L-30 10" />'
            '<path d="M-10 40 Q10 56 26 40 M14 26 Q34 40 48 22 M36 8 Q54 20 64 2"/>'
            '<path d="M-200 -50 V20 M200 -50 V20" stroke-width="2.6"/>')


def table_top(w=520):
    return f'<path d="M{-w/2} 0 H{w/2}"/><path d="M{-w/2+30} 0 L{-w/2+50} 140 M{w/2-30} 0 L{w/2-50} 140"/>'


def stack(n=6, w=150):
    s = ""
    for i in range(n):
        y = -i * 22
        s += f'<path d="M{-w/2+(i%2)*6} {y} H{w/2+(i%2)*6} V{y-18} H{-w/2+(i%2)*6} Z" stroke-width="2.4"/>'
    return s


def funnel():
    return '<path d="M-180 -120 H180 L40 40 V140 L-40 170 V40 Z"/><path d="M-150 -90 H150" stroke-width="2"/>'


def grid2(labels=None):
    return ('<rect x="-160" y="-160" width="320" height="320"/><path d="M0 -160 V160 M-160 0 H160"/>')


def wire(x1, y1, x2, y2, sag=40, w=2.2):
    return f'<path d="M{x1} {y1} Q{(x1+x2)/2} {max(y1,y2)+sag} {x2} {y2}" stroke-width="{w}"/>'


def pin():
    return '<path d="M0 0 Q-40 -50 -40 -80 A40 40 0 1 1 40 -80 Q40 -50 0 0 Z"/><circle cx="0" cy="-80" r="14"/>'


def clipboard():
    return ('<rect x="-70" y="-100" width="140" height="190" rx="10"/><rect x="-30" y="-112" width="60" height="26" rx="6"/>'
            '<path d="M-44 -50 l10 12 l18 -22 M-6 -42 H48 M-44 0 l10 12 l18 -22 M-6 8 H48 M-44 50 l10 12 l18 -22 M-6 58 H48" stroke-width="2.4"/>')


def mic():
    return ('<rect x="-16" y="-70" width="32" height="56" rx="16"/><path d="M-28 -36 Q-28 0 0 0 Q28 0 28 -36" stroke-width="2.4"/>'
            '<path d="M0 0 V170 M-40 170 H40" stroke-width="2.6"/>')


def light_rays(n=9, r1=130, r2=200, a0=-160, a1=-20):
    s = ""
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        s += (f'<path d="M{math.cos(a)*r1:.0f} {math.sin(a)*r1:.0f} '
              f'L{math.cos(a)*r2:.0f} {math.sin(a)*r2:.0f}" stroke-width="2.6"/>')
    return s


def pylon(h=520):
    """Lattice transmission tower, base at (0,0)."""
    s = f'<path d="M-90 0 L-26 {-h+70} M90 0 L26 {-h+70}"/>'
    n = 6
    for i in range(n):
        y0, y1 = -i * (h - 70) / n, -(i + 1) * (h - 70) / n
        x0 = 90 - 64 * i / n
        x1 = 90 - 64 * (i + 1) / n
        s += f'<path d="M{-x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f} M{x0:.0f} {y0:.0f} L{-x1:.0f} {y1:.0f}" stroke-width="1.8"/>'
    s += (f'<path d="M-26 {-h+70} L0 {-h} L26 {-h+70}"/>'
          f'<path d="M-190 {-h+110} L190 {-h+110} M-190 {-h+110} L-26 {-h+150} M190 {-h+110} L26 {-h+150}" stroke-width="2.6"/>')
    return s


def insulator(n=6, gap=16):
    s = f'<path d="M0 0 V{n*gap+10}" stroke-width="2"/>'
    for i in range(n):
        s += f'<ellipse cx="0" cy="{8+i*gap}" rx="20" ry="6" stroke-width="2.2"/>'
    return s


def arrester_unit(n=7):
    s = f'<rect x="-11" y="0" width="22" height="{n*18+16}" rx="6" stroke-width="2.4"/>'
    for i in range(n):
        s += f'<path d="M-24 {12+i*18} H24" stroke-width="2.2"/>'
    s += f'<path d="M0 {n*18+16} V{n*18+60}" stroke-width="2.6"/>'
    return s


def bolt(s=1):
    return (f'<path d="M0 0 L-38 92 L-6 92 L-44 196 L44 70 L8 70 L40 0 Z" stroke-width="2.8" '
            f'transform="scale({s})"/>')


def lognorm_curve(x0, y0, w, h, med=0.33):
    pts = []
    for i in range(61):
        t = i / 60
        x = x0 + t * w
        z = (math.log(max(t, 1e-3)) - math.log(med)) / 0.6
        pts.append((x, y0 - h * math.exp(-z * z / 2)))
    return '<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + '" stroke-width="3.4"/>'


def waterwheel(r=150, n=10):
    s = f'<circle cx="0" cy="0" r="{r}"/><circle cx="0" cy="0" r="18"/>'
    for i in range(n):
        a = i * 2 * math.pi / n
        x1, y1 = math.cos(a) * 18, math.sin(a) * 18
        x2, y2 = math.cos(a) * (r + 40), math.sin(a) * (r + 40)
        s += f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke-width="2.4"/>'
        bx, by = math.cos(a) * (r + 40), math.sin(a) * (r + 40)
        px, py = -math.sin(a) * 22, math.cos(a) * 22
        s += f'<path d="M{bx-px:.0f} {by-py:.0f} L{bx+px:.0f} {by+py:.0f}" stroke-width="5"/>'
    return s


def pulley(r):
    return f'<circle cx="0" cy="0" r="{r}"/><circle cx="0" cy="0" r="{max(4, r*0.18):.0f}"/>'


def bulb():
    return ('<path d="M-34 0 Q-34 -40 0 -44 Q34 -40 34 0 Q34 22 18 36 V52 H-18 V36 Q-34 22 -34 0 Z"/>'
            '<path d="M-16 62 H16 M-12 72 H12" stroke-width="2.4"/>')


def chip():
    s = '<rect x="-70" y="-70" width="140" height="140" rx="8"/><rect x="-40" y="-40" width="80" height="80" rx="4" stroke-width="2"/>'
    for i in range(5):
        o = -48 + i * 24
        s += (f'<path d="M{o} -70 v-22 M{o} 70 v22 M-70 {o} h-22 M70 {o} h22" stroke-width="2.4"/>')
    return s


def antenna():
    return ('<path d="M0 0 V-120"/><path d="M-30 -150 Q0 -180 30 -150 M-50 -170 Q0 -215 50 -170" stroke-width="2.4"/>'
            '<circle cx="0" cy="-126" r="6"/>')


def scale_balance():
    return ('<path d="M0 0 V-260 M-220 -230 L220 -250"/><path d="M-60 0 H60" stroke-width="4"/>'
            '<path d="M-220 -230 L-280 -130 M-220 -230 L-160 -130 M-290 -130 Q-220 -90 -150 -130 Z" stroke-width="2.4"/>'
            '<path d="M220 -250 L160 -150 M220 -250 L280 -150 M150 -150 Q220 -110 290 -150 Z" stroke-width="2.4"/>')


WEST_JAVA = [(330, 330), (400, 305), (470, 292), (540, 304), (610, 286), (680, 276), (750, 282),
             (820, 268), (885, 246), (930, 238), (958, 262), (985, 296), (1045, 304), (1088, 330),
             (1096, 390), (1076, 448), (1104, 506), (1080, 560), (1000, 598), (900, 612), (800, 630),
             (700, 640), (600, 626), (505, 602), (430, 574), (382, 540), (342, 490), (318, 420)]


# ---------------------------------------------------------------- scenes
# Each returns (ink_svg, labels). labels: list of (x, y, text, size).
def sc_mudik():
    road = (f'<path d="{smooth([(140,860),(420,740),(520,640),(760,600),(980,520),(1180,470)],False)}"/>'
            f'<path d="{smooth([(420,880),(640,760),(760,680),(960,630),(1120,560),(1260,500)],False)}"/>')
    ink = road + g(560, 700, 0.95, car(), -12) + g(1330, 470, 0.7, house()) + g(1480, 480, 0.5, house())
    ink += g(1260, 180, 1, sun()) + g(380, 210, 1, cloud()) + g(720, 160, 0.7, cloud())
    ink += arrow(900, 760, 1200, 560, -0.2)
    return ink, [(1000, 820, "the long way home", 46), (1300, 560, "home", 40), (120, 140, "mudik 1444 H", 52)]


def sc_happy_eid():
    ink = g(520, 400, 1.4, ketupat()) + g(820, 320, 1, ketupat()) + g(1110, 430, 1.25, ketupat())
    ink += g(1300, 180, 1, crescent())
    ink += '<path d="M300 210 Q800 120 1300 260" stroke-width="2.4"/>'
    ink += waves(300, 760, 20, amp=12, step=52, w=2.2, op=.6)
    return ink, [(220, 700, "a fresh start", 56), (980, 740, "Eid al-Fitr", 46)]


def sc_reuniting():
    ink = "".join(g(470 + i * 170, 760, 1.2 - (i % 2) * 0.08, person(arms="wave" if i in (0, 4) else "down")) for i in range(5))
    ink += '<path d="M380 230 H620 Q650 230 650 260 V330 Q650 360 620 360 H500 L470 400 L470 360 H410 Q380 360 380 330 Z" stroke-width="2.6"/>'
    ink += '<path d="M960 190 H1210 Q1240 190 1240 220 V290 Q1240 320 1210 320 H1090 L1070 360 L1060 320 H990 Q960 320 960 290 Z" stroke-width="2.6"/>'
    return ink, [(415, 310, "remember when...", 38), (990, 268, "10 years!", 40),
                 (1200, 640, "Batch 7 · 2013", 42), (130, 140, "old friends", 52)]


def sc_cikedung_squad():
    ink = g(1330, 780, 1, pole(520)) + g(1336, 500, 1, transformer())
    ink += wire(1388, 296, 1600, 270) + wire(1270, 300, 1100, 250)
    ink += "".join(g(330 + i * 150, 780, 1.15, person(hat=True, arms="wave" if i == 2 else "down")) for i in range(6))
    ink += '<path d="M220 790 H1180" stroke-width="2.4"/>'
    return ink, [(220, 300, "PLN Cikedung squad", 56), (240, 860, "serving 70,000+ customers", 40)]


def sc_pln_scholar():
    ink = g(470, 720, 1.4, folder()) + g(520, 600, 1.4, folder()) + g(570, 480, 1.4, folder())
    ink += g(1060, 740, 1.15, laptop("bars")) + g(1260, 430, 0.8, magnifier())
    ink += arrow(760, 430, 900, 500, 0.2)
    return ink, [(300, 260, "research archive", 50), (880, 830, "strategic R&D, findable", 40), (1140, 240, "PLN Scholar", 46)]


def sc_new_manager():
    ink = g(800, 520, 1.3, handshake())
    ink += g(420, 800, 1.2, person(hat=True)) + g(1180, 800, 1.2, person(hat=True))
    ink += g(1360, 210, 0.8, sun())
    ink += '<path d="M220 810 H1380" stroke-width="2.4"/>'
    return ink, [(560, 280, "a new chapter", 58), (600, 360, "teamwork · sustainability · innovation", 36)]


def sc_yanbung():
    ink = g(1100, 760, 1.4, house()) + g(980, 640, 0.6, meter()) + g(360, 780, 1, pole(500))
    ink += wire(414, 304, 980, 600, -20, 2.6) + g(680, 780, 1.15, person(hat=True, arms="hold"))
    ink += g(560, 690, 0.45, clipboard())
    return ink, [(260, 190, "new connection", 54), (1220, 400, "customer", 42), (820, 860, "faster, friendlier service", 36)]


def sc_p2tl():
    ink = g(720, 470, 2.2, meter()) + g(840, 420, 1.1, magnifier(110))
    ink += g(330, 790, 1.25, person(hat=True, arms="point")) + g(1240, 620, 1.1, clipboard())
    return ink, [(170, 300, "P2TL", 64), (1150, 400, "checked", 40), (520, 860, "fair use for everyone", 42)]


def sc_companion():
    ink = g(1180, 780, 1.1, chimney_plant())
    ink += g(380, 790, 1.1, person(hat=True)) + g(470, 790, 1, child())
    ink += g(640, 790, 1.1, person(hat=True, arms="wave")) + g(730, 790, 1, child())
    ink += '<path d="M260 800 H1400" stroke-width="2.4"/>'
    return ink, [(240, 300, "from fresh graduates", 46), (300, 370, "to proud fathers", 46), (1030, 860, "power generation", 38)]


def sc_breakfast():
    ink = g(600, 700, 1.6, plate("egg")) + g(1060, 690, 1.6, cup()) + g(1320, 220, 1, sun())
    ink += '<path d="M260 760 H1400" stroke-width="2.4"/>'
    return ink, [(220, 240, "breakfast first", 60), (260, 320, "energy for the whole day", 40)]


def sc_mmt_start():
    ink = g(1080, 780, 1, building(6, 300)) + g(520, 520, 1.3, gradcap())
    ink += g(340, 790, 0.9, book()) + g(400, 790, 0.9, book()) + g(460, 790, 0.9, book(), 8)
    ink += '<path d="M260 800 H1360" stroke-width="2.4"/>'
    return ink, [(330, 260, "a new chapter", 56), (920, 300, "MMT ITS", 46), (380, 870, "Vivat!", 40)]


def sc_shared_meals():
    ink = g(800, 640, 1, table_top(700))
    ink += g(640, 630, 0.9, plate("bowl")) + g(960, 630, 0.9, plate("bowl"))
    ink += "".join(g(x, 600, 1.05, person(arms="hold")) for x in (380, 1220))
    ink += g(800, 560, 0.9, person(arms="hold"))
    return ink, [(500, 250, "eat together", 60), (520, 330, "harmony at work starts at the table", 36)]


def sc_solar():
    ink = g(800, 760, 1.25, solar_carport()) + g(640, 760, 1, car()) + g(980, 760, 1, car())
    ink += g(1360, 170, 1, sun()) + arrow(1290, 230, 1150, 330, 0.2)
    return ink, [(200, 200, "rooftop solar", 56), (200, 270, "over the parking lot", 40), (980, 860, "Kubu Raya, West Kalimantan", 34)]


def sc_independence():
    ink = g(560, 800, 1.2, flag()) + '<path d="M380 810 H1300" stroke-width="2.4"/>'
    ink += g(1120, 200, 0.7, sun())
    return ink, [(1000, 480, "78", 180), (980, 580, "Terus Melaju", 46), (980, 640, "untuk Indonesia Maju", 40)]


def sc_pln_scholar_2():
    ink = g(1150, 800, 1.15, building(8, 260)) + g(600, 800, 1.2, person(arms="hold")) + g(600, 700, 0.55, folder())
    ink += arrow(700, 560, 980, 420, -0.25) + '<path d="M250 810 H1400" stroke-width="2.4"/>'
    return ink, [(220, 240, "back to HQ", 56), (240, 310, "PLN Scholar, part 2", 40), (1060, 860, "South Jakarta", 34)]


def sc_pare_hade():
    ink = g(260, 800, 1.15, rice()) + g(900, 800, 1.3, mill()) + g(1380, 800, 0.9, pole(460))
    ink += wire(1340, 400, 1080, 680, -40, 2.6) + '<path d="M200 810 H1500" stroke-width="2.4"/>'
    return ink, [(520, 250, "same-day connection", 52), (560, 320, "for a rice mill in Cikedung", 38)]


def sc_abms():
    ink = g(640, 480, 1.7, doc_sheet(6, sign=True)) + g(780, 760, 0.9, pen(), -10) + g(1170, 440, 1.1, coin_no())
    return ink, [(220, 220, "commitment", 56), (1060, 650, "no bribes", 42), (220, 860, "Anti-Bribery Management System", 34)]


def sc_magneto():
    ink = g(980, 640, 1.25, screen("rank")) + g(470, 790, 1.2, person(hat=True, arms="point"))
    return ink, [(200, 230, "MAGNETO", 60), (200, 300, "ranking P2TL targets with ML", 38), (900, 830, "West Java instructors' class", 34)]


def sc_instructor_np():
    ink = g(860, 640, 1.2, screen("paper")) + g(380, 790, 1.2, person(arms="point")) + g(1360, 800, 0.6, chimney_plant())
    return ink, [(200, 230, "writing innovation papers", 50), (1200, 860, "Kapuas", 36)]


def sc_pandaan():
    ink = g(800, 590, 1.2, person(arms="wave")) + g(870, 470, 0.7, mic())
    ink += g(420, 850, 1, heads(10, 82)) + '<path d="M440 590 H1160 L1200 640 H400 Z" stroke-width="2.6"/>'
    return ink, [(200, 200, "knowledge to impact", 54), (1080, 300, "Pandaan", 42)]


def sc_guest_its():
    ink = g(960, 600, 1.25, screen("ml")) + g(400, 760, 1.2, person(arms="point")) + g(600, 870, 0.8, heads(9, 90))
    return ink, [(160, 220, "applied ML", 58), (160, 290, "from data to strategy", 40), (1130, 260, "ITS", 46)]


def sc_welcome():
    ink = g(800, 560, 1.4, book(open_=True)) + g(800, 560, 1.4, light_rays(11, 70, 140, -170, -10))
    ink += g(1260, 780, 0.6, pen(), -20)
    return ink, [(160, 210, "written together", 54), (1150, 300, "Lustrous", 52), (400, 860, "practical knowledge on energy", 38)]


def sc_td1():
    ink = g(900, 780, 1.4, house()) + g(310, 790, 1, pole(520))
    ink += wire(364, 302, 1600, 360, 30, 2.6)
    ink += '<path d="M760 340 Q790 420 820 560" stroke-width="2.6" stroke-dasharray="10 10"/>'
    ink += '<path d="M748 330 q12 -20 26 0" stroke-width="3"/>'
    ink += g(1060, 650, 0.6, meter())
    ink += '<path d="M1180 520 Q1180 470 1220 470 Q1260 470 1260 510 Q1260 540 1222 560 V600 M1222 630 v4" stroke-width="5"/>'
    return ink, [(420, 200, "no smart meter", 52), (430, 260, "only an inspector's visit", 38), (560, 470, "illegal tap", 36)]


def sc_td2():
    ink = g(470, 620, 1.2, stack(8, 230)) + g(900, 470, 1, funnel()) + g(1300, 640, 1.2, stack(5, 160))
    ink += arrow(620, 450, 720, 380, 0.2) + arrow(960, 650, 1180, 660, -0.2)
    return ink, [(300, 230, "6.7M records", 52), (1180, 760, "clean, anonymized", 38), (790, 830, "a third had to go", 36)]


def sc_td3():
    ink = f'<path d="{smooth(WEST_JAVA)}"/>'
    ink += waves(440, 690, 10) + waves(500, 726, 8, w=2, op=.7)
    ink += g(760, 440, 1, magnifier()) + g(1300, 760, 1, pole(460)) + g(1306, 470, 1, transformer())
    ink += '<path d="M180 520 v-40 M210 520 v-70 M240 520 v-55 M270 520 v-95" stroke-width="10"/><path d="M160 522 h130" stroke-width="2.4"/>'
    ink += arrow(1140, 220, 840, 360, 0.25) + arrow(250, 760, 430, 690, -0.25) + arrow(1440, 600, 1350, 500, -0.2)
    ink += '<path d="M1330 600 L1430 600 L1450 625 L1430 650 L1330 650 Z" stroke-width="2.6" transform="translate(40 0)"/>'
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}" stroke="none"/>' for x, y in
                   [(470, 410), (560, 360), (620, 500), (900, 380), (960, 520), (1010, 420), (520, 520), (880, 560), (420, 470)])
    dots += "".join(f'<circle cx="{x}" cy="{y}" r="7"/>' for x, y in
                    [(730, 410), (770, 450), (800, 420), (740, 470), (790, 485), (710, 440)])
    return ink + dots, [(640, 200, "WEST JAVA", 54), (1150, 232, "fraud hotspot", 40), (1376, 636, "TFR %", 34),
                        (150, 570, "poverty rate", 38), (120, 800, "south coast", 40), (1150, 830, "transformer", 38)]


def sc_td4():
    ink = '<path d="M300 220 H1300 V780 H300 Z"/>'
    rows = 9
    for i in range(1, rows):
        y = 220 + i * 62
        ink += f'<path d="M300 {y} H1300" stroke-width="1.8"/>'
    ink += '<path d="M640 220 V780 M900 220 V780 M1100 220 V780" stroke-width="1.8"/>'
    for i in range(rows):
        y = 255 + i * 62
        w = [210, 200, 196, 190, 180, 170, 150, 120, 220][i]
        ink += f'<path d="M920 {y} h{w*0.8:.0f}" stroke-width="10" opacity="{0.9 if i < 8 else 0.4}"/>'
        ink += f'<path d="M330 {y} h{180 - (i*13)%90}" stroke-width="2.4"/>'
    ink += '<path d="M280 726 H1320 V786 H280 Z" stroke-width="3.2"/>'
    ink += arrow(1480, 600, 1330, 740, 0.25)
    return ink, [(300, 170, "15 models, one fair test", 52), (1380, 580, "always says", 34), (1380, 620, "\u201cnormal\u201d", 34),
                 (310, 850, "same data, same folds, same metric for all", 34)]


def sc_td5():
    ink = g(760, 470, 1.15, grid2())
    ink += '<circle cx="852" cy="562" r="64" stroke-width="3.2"/>' + arrow(1080, 700, 910, 600, -0.25)
    ink += '<path d="M1120 260 L1300 260 M1120 300 L1250 300" stroke-width="2"/>'
    return ink, [(1120, 230, "F1 = 0.92", 56), (1100, 760, "1 in 5 thefts found", 40), (1100, 810, "2 in 3 flags are real", 40),
                 (600, 270, "normal", 38), (800, 270, "theft", 38), (230, 870, "weighted average vs. theft class", 34)]


def sc_td6():
    ink = g(420, 560, 1.2, clipboard()) + arrow(560, 500, 760, 520, -0.2)
    ink += g(900, 780, 1.2, person(hat=True, arms="point")) + g(1260, 780, 1.1, house()) + g(1160, 690, 0.45, meter())
    ink += g(1260, 470, 0.8, pin()) + '<path d="M260 790 H1450" stroke-width="2.4"/>'
    return ink, [(220, 260, "ranked list", 50), (300, 860, "from model to field", 44), (1300, 330, "check first", 36)]


def sc_egla1():
    ink = g(820, 830, 1, pylon(560))
    ink += g(640, 384, 1, insulator()) + g(1000, 384, 1, insulator())
    ink += g(690, 384, 0.75, arrester_unit(5)) + wire(120, 500, 640, 494, 30) + wire(1000, 494, 1500, 500, 30)
    ink += g(760, 60, 1.2, cloud()) + g(860, 70, 0.95, bolt()) + waves(80, 840, 31, amp=10, step=50, w=2.2, op=.6)
    ink += arrow(1220, 260, 1030, 400, -0.25) + arrow(420, 360, 670, 430, -0.2)
    return ink, [(160, 200, "why lightning trips 70 kV lines", 54), (1150, 230, "backflashover", 38),
                 (1150, 650, "Parakan\u2013Kadipaten", 36), (130, 350, "arrester + air gap", 36)]


def sc_egla2():
    ink = '<path d="M250 760 H1350 M250 760 V260" stroke-width="2.6"/>'
    ink += lognorm_curve(260, 758, 1080, 440, 0.24) + lognorm_curve(260, 758, 1080, 300, 0.45).replace('stroke-width="3.4"', 'stroke-width="2.4" stroke-dasharray="14 12"')
    ink += g(1260, 160, 0.9, cloud()) + g(1230, 175, 0.55, bolt()) + g(1320, 170, 0.45, bolt())
    for i, hgt in enumerate([40, 90, 150, 200, 170, 120, 80, 50, 30, 18]):
        ink += f'<rect x="{300+i*34}" y="{760-hgt}" width="26" height="{hgt}" stroke-width="1.6" opacity=".55"/>'
    return ink, [(260, 200, "17,506 strokes", 56), (560, 300, "this corridor: median 17.1 kA", 36), (1000, 520, "IEEE: 31.1 kA", 34),
                 (700, 840, "peak current, six years of LLS data", 36)]


def sc_egla3():
    ink = '<path d="M300 220 H900" stroke-width="3"/>' + g(560, 220, 1.5, arrester_unit())
    ink += '<path d="M560 490 V520" stroke-width="2"/><path d="M300 640 H900" stroke-width="5"/>'
    ink += '<path d="M640 530 V630 M626 544 L640 530 L654 544 M626 616 L640 630 L654 616" stroke-width="2.4"/>'
    import random
    rnd = random.Random(7)
    for _ in range(30):
        x, y = 1210 + rnd.gauss(0, 150), 470 + rnd.gauss(0, 150)
        ink += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6"/>'
        ink += arrow(x, y, x + (1210 - x) * 0.35, y + (470 - y) * 0.35, 0.1, w=1.6)
    ink += '<circle cx="1210" cy="470" r="14" stroke-width="3.2"/>'
    return ink, [(300, 180, "how big should the gap be?", 50), (680, 600, "d", 46), (1080, 800, "30 particles", 36),
                 (1040, 175, "d* = 299.2 mm", 44), (300, 720, "conductor", 34)]


def sc_egla4():
    ink = g(800, 760, 1.6, screen("none"))
    ink += ('<path d="M500 520 H580 L600 260 L620 520 H1100" stroke-width="3.4"/>'
            '<path d="M500 570 H600 L612 660 Q760 610 1100 585" stroke-width="2.4" stroke-dasharray="12 10"/>')
    ink += '<path d="M480 430 H1120" stroke-width="1.8" stroke-dasharray="4 10"/>'
    ink += arrow(380, 270, 585, 285, -0.2) + g(1330, 250, 0.7, bolt())
    return ink, [(250, 180, "the first microsecond", 54), (180, 260, "819 kV surge", 36), (1150, 440, "610 kV", 32),
                 (1150, 535, "\u2248 210 kV", 36), (560, 880, "EMTP, leader progression model", 34)]


def sc_egla5():
    ink = g(560, 820, 0.9, pylon(520)) + g(400, 395, 0.9, insulator()) + g(720, 395, 0.9, insulator())
    ink += g(1120, 520, 1.5, clipboard())
    ink += '<path d="M1300 300 l40 48 l90 -110" stroke-width="7"/>'
    return ink, [(900, 200, "verification, not change", 54), (1010, 800, "2.91\u00d7 margin", 42),
                 (150, 870, "340 mm and 299.2 mm: same within model resolution", 32)]


def sc_eco1():
    ink = '<path d="M120 520 H560 V600 H120" stroke-width="3"/><path d="M120 520 V600" stroke-width="3"/>'
    ink += waves(560, 640, 18, amp=12, step=50) + waves(600, 690, 17, amp=10, step=50, w=2, op=.7) + waves(640, 735, 16, amp=8, step=50, w=1.8, op=.5)
    ink += arrow(700, 600, 1000, 600, 0.0) + g(1260, 500, 0.85, chimney_plant())
    ink += '<path d="M300 520 V420 H420 V520" stroke-width="2.4"/>'
    return ink, [(140, 200, "the water a plant throws away", 52), (1020, 560, "0.81 m/s", 40), (1020, 610, "0.1246 m\u00b3/s", 36),
                 (140, 660, "coolant out", 34)]


def sc_eco2():
    ink = g(470, 520, 1, waterwheel(140)) + waves(220, 720, 10, amp=10, step=50)
    ink += g(470, 520, 1, pulley(60)) + g(800, 380, 1, pulley(14)) + g(800, 380, 1, pulley(60))
    ink += g(1060, 300, 1, pulley(10)) + g(1060, 300, 1, pulley(40)) + g(1260, 260, 1, pulley(6))
    ink += ('<path d="M470 460 L800 366 M470 580 L800 394" stroke-width="1.8"/><path d="M800 320 L1060 290 M800 440 L1060 310" stroke-width="1.8"/>'
            '<path d="M1060 260 L1260 254 M1060 340 L1260 266" stroke-width="1.8"/>')
    ink += '<rect x="1290" y="210" width="150" height="100" rx="14"/><path d="M1260 260 H1290" stroke-width="2.6"/>'
    return ink, [(140, 180, "12 rpm \u2192 2,000 rpm", 54), (1250, 380, "generator", 36), (330, 820, "undershot wheel, 10 blades", 36),
                 (760, 520, "4 pulley stages", 36)]


def sc_eco3():
    ink = g(420, 560, 0.85, waterwheel(140)) + waves(200, 740, 9, amp=10, step=50)
    for i, x in enumerate(range(820, 1460, 120)):
        ink += g(x, 400, 0.9, bulb())
    ink += '<path d="M780 330 H1480" stroke-width="2.2"/>'
    return ink, [(140, 200, "enough to light 70 lamps", 52), (900, 600, "361 W average", 44), (900, 660, "2.03 kWh in 5 hours", 40)]


def sc_meter1():
    ink = g(420, 780, 1, pole(440)) + g(424, 420, 1, transformer()) + wire(470, 380, 1100, 470, 50) + g(1180, 780, 1.1, house())
    ink += g(1100, 600, 0.5, meter()) + '<path d="M700 470 Q760 560 840 520" stroke-width="2.6" stroke-dasharray="10 8"/>'
    ink += g(880, 560, 0.7, magnifier(70))
    return ink, [(140, 200, "a meter only sees itself", 54), (580, 640, "bypass", 38), (1260, 560, "meter", 34), (300, 860, "no kWh meter at the substation", 34)]


def sc_meter2():
    ink = g(420, 500, 1.2, chip()) + g(800, 640, 1, antenna()) + g(1200, 780, 0.9, pole(400)) + g(1203, 450, 0.9, transformer())
    ink += '<rect x="1300" y="560" width="140" height="180" rx="10"/><path d="M1320 600 H1420 M1320 640 H1420 M1320 680 H1420" stroke-width="2"/>'
    ink += waves(880, 460, 6, amp=12, step=50, w=2, op=.8) + arrow(560, 500, 760, 560, -0.2)
    return ink, [(140, 180, "check the network against itself", 50), (300, 720, "STM32 + STPM10", 36), (700, 380, "GPRS + GPS", 36),
                 (1240, 800, "local server", 34)]


def sc_mdp1():
    ink = g(800, 800, 1.5, scale_balance())
    ink += g(470, 600, 0.6, building(4, 150)) + g(1130, 560, 0.9, stack(6, 130))
    return ink, [(140, 180, "who holds the lever?", 56), (260, 720, "the planner builds", 36), (1000, 700, "the planner incentivises", 36)]


def sc_mdp2():
    ink = ""
    nodes = [(800, 260), (560, 420), (1040, 420), (440, 600), (680, 600), (920, 600), (1160, 600)]
    for (x1, y1), (x2, y2) in [(nodes[0], nodes[1]), (nodes[0], nodes[2]), (nodes[1], nodes[3]), (nodes[1], nodes[4]), (nodes[2], nodes[5]), (nodes[2], nodes[6])]:
        ink += f'<path d="M{x1} {y1} L{x2} {y2}" stroke-width="2.4"/>'
    for x, y in nodes:
        ink += f'<circle cx="{x}" cy="{y}" r="34"/>'
    ink += '<circle cx="800" cy="260" r="44" stroke-width="3.4"/>'
    return ink, [(140, 180, "plan ahead, then act", 54), (300, 780, "value iteration \u00b7 MCTS \u00b7 greedy", 38), (1120, 300, "8 US cities", 36)]


def sc_mdp3():
    ink = f'<path d="{smooth(WEST_JAVA)}"/>' + waves(440, 690, 10)
    ink += g(1320, 560, 0.8, stack(6, 120)) + arrow(1220, 500, 1010, 420, 0.2) + arrow(1220, 560, 820, 560, -0.15)
    ink += '<path d="M780 540 l24 24 M804 540 l-24 24" stroke-width="5"/>'
    ink += g(460, 470, 0.6, pin()) + g(560, 540, 0.6, pin())
    return ink, [(140, 180, "when chasing the market fails", 52), (1190, 640, "private capital", 36), (330, 820, "Sukabumi \u00b7 Garut \u00b7 Tasikmalaya", 36)]


def station():
    # pole with a 45 degree solar panel on top and a sensor box halfway up (origin at pole foot)
    return ('<path d="M0 0 V-420 M-60 0 H60" stroke-width="3"/>'
            '<path d="M-130 -430 L130 -430 L80 -530 L-180 -530 Z"/><path d="M-43 -430 L-93 -530 M43 -430 L-7 -530 M-155 -480 H105" stroke-width="1.6"/>'
            '<path d="M0 -258 H14"/><rect x="14" y="-300" width="112" height="84" rx="8"/><circle cx="44" cy="-258" r="10"/><circle cx="76" cy="-258" r="10"/>'
            '<path d="M102 -270 v24" stroke-width="2"/>')


def phone():
    return ('<rect x="-70" y="-130" width="140" height="260" rx="20"/><path d="M-50 -100 H50 V90 H-50 Z" stroke-width="1.8"/>'
            '<path d="M-38 60 L-14 20 L8 40 L36 -20" stroke-width="2.2"/><path d="M-38 -70 H20 M-38 -50 H0" stroke-width="2"/>')


def sc_aqorta1():
    ink = g(560, 800, 1.1, building(5, 170)) + g(780, 800, 0.8, building(3, 150)) + g(1220, 820, 1, station())
    ink += g(300, 780, 1, car()) + '<path d="M240 700 q30 -40 70 -10 q40 -40 80 0" stroke-width="2" stroke-dasharray="8 8"/>'
    ink += '<path d="M150 820 H1450" stroke-width="2.4"/>'
    return ink, [(140, 200, "air you can't see, noise you stop hearing", 46), (860, 470, "one station, live data", 36), (180, 880, "CO \u00b7 ozone \u00b7 noise \u00b7 heat", 34)]


def sc_aqorta2():
    ink = g(620, 840, 1.15, station()) + g(1180, 230, 0.9, sun()) + arrow(1100, 290, 800, 260, 0.2)
    ink += g(1100, 620, 1.1, chip()) + arrow(780, 560, 1000, 620, -0.2)
    return ink, [(140, 180, "inside the station", 56), (1000, 760, "ATmega328P \u00b7 ENC28J60", 34), (760, 880, "12 V solar + battery \u00b7 78.49 Wh/day", 34)]


def sc_aqorta3():
    ink = g(420, 820, 1, station()) + g(800, 500, 0.9, antenna()) + g(1220, 560, 1.3, phone())
    ink += waves(880, 450, 3, amp=12, step=50, w=2, op=.8) + arrow(520, 520, 740, 500, -0.2) + arrow(900, 560, 1110, 580, 0.2)
    return ink, [(140, 180, "from sensor to smartphone", 54), (330, 870, "station", 34), (720, 640, "Ethernet \u2192 server", 34), (1120, 820, "live dashboard", 34)]


SCENES = {
    "mudik": ("2023-04-15-mudik", sc_mudik),
    "happy-eid": ("2023-04-22-happy-eid-al-fitr", sc_happy_eid),
    "reuniting-old-friends": ("2023-04-27-reuniting-with-old-friends", sc_reuniting),
    "cikedung-squad": ("2023-05-10-cikedung-squad", sc_cikedung_squad),
    "pln-scholar": ("2023-05-29-pln-scholar", sc_pln_scholar),
    "cikedung-new-manager": ("2023-06-10-cikedung-new-manager", sc_new_manager),
    "cikedung-yanbung": ("2023-06-14-cikedung-yanbung", sc_yanbung),
    "cikedung-p2tl": ("2023-06-15-cikedung-p2tl", sc_p2tl),
    "companion-pln": ("2023-07-22-companion-pln", sc_companion),
    "breakfast": ("2023-07-27-breakfast", sc_breakfast),
    "mmt-start": ("2023-07-30-mmt-start", sc_mmt_start),
    "shared-meals": ("2023-08-07-shared-meals", sc_shared_meals),
    "solar-power": ("2023-08-13-solar-power", sc_solar),
    "independence-day": ("2023-08-17-independence-day", sc_independence),
    "pln-scholar-2": ("2023-09-21-pln-scholar-2", sc_pln_scholar_2),
    "pare-hade": ("2023-10-12-pare-hade", sc_pare_hade),
    "abms": ("2023-10-19-abms", sc_abms),
    "instructor-magneto": ("2024-06-20-instructor-magneto", sc_magneto),
    "instructor-np": ("2025-02-20-instructor-np", sc_instructor_np),
    "speaker-pandaan": ("2025-06-25-speaker-pandaan", sc_pandaan),
    "guest-lecture-its": ("2025-11-05-guest-lecture-its", sc_guest_its),
    "welcome-to-lustrous": ("2026-12-27-welcome-to-lustrous", sc_welcome),
    "theft-detection-1": ("2026-12-28-theft-detection-1-why-it-matters", sc_td1),
    "theft-detection-2": ("2026-12-28-theft-detection-2-the-data", sc_td2),
    "theft-detection-3": ("2026-12-28-theft-detection-3-location", sc_td3),
    "theft-detection-4": ("2026-12-28-theft-detection-4-fifteen-models", sc_td4),
    "theft-detection-5": ("2026-12-28-theft-detection-5-reading-the-scorecard", sc_td5),
    "theft-detection-6": ("2026-12-28-theft-detection-6-from-model-to-field", sc_td6),
    "egla-gap-1": ("2026-12-28-egla-gap-1-lightning-and-70kv", sc_egla1),
    "egla-gap-2": ("2026-12-28-egla-gap-2-six-years-of-lightning", sc_egla2),
    "egla-gap-3": ("2026-12-28-egla-gap-3-setting-the-gap", sc_egla3),
    "egla-gap-4": ("2026-12-28-egla-gap-4-inside-the-transient-model", sc_egla4),
    "egla-gap-5": ("2026-12-28-egla-gap-5-verification-not-change", sc_egla5),
    "eco-en-liza-1": ("2026-12-28-eco-en-liza-1-wasted-flow", sc_eco1),
    "eco-en-liza-2": ("2026-12-28-eco-en-liza-2-slow-wheel-fast-generator", sc_eco2),
    "eco-en-liza-3": ("2026-12-28-eco-en-liza-3-what-it-produced", sc_eco3),
    "smart-meter-1": ("2026-12-28-smart-meter-1-why-meters-miss-theft", sc_meter1),
    "smart-meter-2": ("2026-12-28-smart-meter-2-the-design", sc_meter2),
    "mdp-equity-1": ("2026-12-28-mdp-equity-1-who-holds-the-lever", sc_mdp1),
    "mdp-equity-2": ("2026-12-28-mdp-equity-2-eight-us-cities", sc_mdp2),
    "mdp-equity-3": ("2026-12-28-mdp-equity-3-west-java", sc_mdp3),
    "aqorta-1": ("2026-12-28-aqorta-1-why-real-time-air-data", sc_aqorta1),
    "aqorta-2": ("2026-12-28-aqorta-2-inside-the-station", sc_aqorta2),
    "aqorta-3": ("2026-12-28-aqorta-3-sensor-to-smartphone", sc_aqorta3),
}


# Colour grading: navy ink on warm paper, one watercolour wash per topic
# (the same topics as _data/topics.yml), plus a soft amber "lustrous" glow.
TOPIC_ACCENT = {
    "data-ai": "#0076df",            # site theme blue
    "statistics": "#5b5bd6",
    "grid-distribution": "#f08c00",
    "energy-transition": "#2f9e66",
    "power-generation": "#e8590c",
    "career-leadership": "#0c8599",
    "field-stories": "#e8833a",
}
ACCENT_OVERRIDE = {"independence-day": "#e03131", "happy-eid": "#2f9e66"}
GLOW = "#ffc04d"


def accent_for(key, post):
    if key in ACCENT_OVERRIDE:
        return ACCENT_OVERRIDE[key]
    with open(os.path.join(R, "_posts", "journal", post + ".md")) as f:
        for line in f:
            if line.startswith("categories:"):
                return TOPIC_ACCENT.get(line.split(":", 1)[1].strip().split()[0], "#0076df")
    return "#0076df"


def page(ink, labels, seed, acc="#0076df"):
    big = max(labels, key=lambda l: l[3])
    txt = "".join(
        f'<text{" class=ttl" if l is big else ""} x="{x}" y="{y}" font-size="{round(s * (1.12 if s >= 50 else 1.22))}" '
        f'font-weight="{700 if s >= 50 else 500}">{t}</text>'
        for l in labels for x, y, t, s in [l])
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&display=swap" rel="stylesheet">
<style>html,body{{margin:0;background:#f8f5ef}}svg{{display:block}}
text{{font-family:Caveat,cursive;fill:{INK}}}.ink *{{vector-effect:non-scaling-stroke}}.ink .acc{{stroke:{acc};opacity:.8}}</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<defs><filter id="rough" x="-5%" y="-5%" width="110%" height="110%">
<feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="{seed}" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>
<filter id="wc" x="-30%" y="-30%" width="160%" height="160%">
<feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="{seed+7}" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="90" result="d"/><feGaussianBlur in="d" stdDeviation="14"/></filter>
<filter id="mk"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="{seed}" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="10"/></filter>
<radialGradient id="glow" cx="88%" cy="8%" r="55%"><stop offset="0" stop-color="{GLOW}" stop-opacity=".22"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/></radialGradient>
<radialGradient id="cool" cx="6%" cy="100%" r="60%"><stop offset="0" stop-color="{acc}" stop-opacity=".09"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="#f8f5ef"/><rect width="{W}" height="{H}" fill="url(#glow)"/><rect width="{W}" height="{H}" fill="url(#cool)"/>
<g id="wash"></g>
<g id="ink" class="ink" filter="url(#rough)" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{ink}</g>
<g id="mark"></g>
{txt}
<text x="{W-60}" y="{H-36}" font-size="30" font-weight="700" text-anchor="end" style="fill:#d08a00">lustrous</text>
</svg>
<script>
const NS="http://www.w3.org/2000/svg";
function el(t,a){{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);return e}}
document.fonts.ready.then(()=>{{
 const b=document.getElementById('ink').getBBox();
 const w=document.getElementById('wash');
 w.appendChild(el('ellipse',{{cx:b.x+b.width*.56,cy:b.y+b.height*.55,rx:b.width*.40,ry:b.height*.38,fill:'{acc}',opacity:.17,filter:'url(#wc)'}}));
 w.appendChild(el('ellipse',{{cx:b.x+b.width*.30,cy:b.y+b.height*.70,rx:b.width*.20,ry:b.height*.22,fill:'{GLOW}',opacity:.22,filter:'url(#wc)'}}));
 const t=document.querySelector('.ttl').getBBox();
 document.getElementById('mark').appendChild(el('rect',{{x:t.x-10,y:t.y+t.height*.52,width:t.width+20,height:t.height*.36,rx:8,
   fill:'{acc}',opacity:.28,filter:'url(#mk)',transform:'rotate(-1.2 '+(t.x+t.width/2)+' '+(t.y+t.height/2)+')'}}));
 document.body.setAttribute('data-ready','1');
}});
</script></body></html>"""


def render(key, post, fn, seed, tmp):
    ink, labels = fn()
    html = os.path.join(tmp, key + ".html")
    png = os.path.join(tmp, key + ".png")
    with open(html, "w") as f:
        f.write(page(ink, labels, seed, accent_for(key, post)))
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={W},{H}", "--virtual-time-budget=6000", f"--screenshot={png}", "file://" + html],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = os.path.join(OUT, key + ".jpg")
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "78", png, "--out", out],
                   check=True, stdout=subprocess.DEVNULL)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    keys = sys.argv[1:] or list(SCENES)
    with tempfile.TemporaryDirectory() as tmp:
        for i, k in enumerate(SCENES):
            if k in keys:
                print(render(k, SCENES[k][0], SCENES[k][1], 3 + i, tmp))


if __name__ == "__main__":
    main()
