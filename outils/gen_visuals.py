#!/usr/bin/env python3
"""Génère l'identité visuelle LSMC (SVG -> PNG) pour le GitBook.

Univers : la nuit Stryde (ciel étoilé, skyline) + les couleurs du logo LSMC
(croix bleue, orbites vertes, ombre citron) et un tracé ECG en signature.

Usage : python3 outils/gen_visuals.py docs/.gitbook/assets
Le logo détouré doit se trouver dans ce dossier : lsmc-logo-transparent.png
"""
import base64
import io
import math
import os
import random
import subprocess
import sys
import tempfile

from PIL import Image, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SVG_DIR = os.path.join(tempfile.gettempdir(), "lsmc_svg")
os.makedirs(OUT, exist_ok=True)
os.makedirs(SVG_DIR, exist_ok=True)
LOGO_PATH = os.path.join(OUT, "lsmc-logo-transparent.png")

FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_XBOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_FAMILY = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"

# Couleurs relevées sur le logo
CYAN = "#3dbdf0"
BLUE = "#4f7fff"
GREEN = "#2cc36b"
LIME = "#c2ff6e"
LABEL = "#9ff0bd"
SUB = "#b1bdd8"


def text_width(text, size, font=FONT_XBOLD, spacing=0):
    f = ImageFont.truetype(font, size)
    return f.getlength(text) + spacing * max(len(text) - 1, 0)


_logo_cache = {}


def logo_uri(px):
    """Logo détouré, redimensionné, en data URI (rsvg ne lit pas toujours les fichiers externes)."""
    if px not in _logo_cache:
        im = Image.open(LOGO_PATH).convert("RGBA")
        im = im.resize((px, px), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        _logo_cache[px] = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    return _logo_cache[px]


def logo(x, y, size, opacity=1.0, px=None):
    px = px or min(864, int(size * 2))
    return (f'<image x="{x:.0f}" y="{y:.0f}" width="{size:.0f}" height="{size:.0f}" opacity="{opacity}" '
            f'href="{logo_uri(px)}" xlink:href="{logo_uri(px)}"/>')


# ---------------------------------------------------------------- defs

def defs(uid):
    return f"""
<defs>
  <linearGradient id="sky{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#03060b"/>
    <stop offset=".55" stop-color="#050912"/>
    <stop offset="1" stop-color="#04110f"/>
  </linearGradient>
  <linearGradient id="ink{uid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff"/>
    <stop offset=".55" stop-color="#eaf8ff"/>
    <stop offset="1" stop-color="#dcfbe8"/>
  </linearGradient>
  <linearGradient id="neon{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{CYAN}"/>
    <stop offset=".5" stop-color="{BLUE}"/>
    <stop offset="1" stop-color="{GREEN}"/>
  </linearGradient>
  <linearGradient id="rule{uid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}" stop-opacity="0"/>
    <stop offset=".18" stop-color="{CYAN}" stop-opacity=".95"/>
    <stop offset=".6" stop-color="{GREEN}" stop-opacity=".95"/>
    <stop offset="1" stop-color="{LIME}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="base{uid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}"/>
    <stop offset=".5" stop-color="{BLUE}"/>
    <stop offset="1" stop-color="{GREEN}"/>
  </linearGradient>
  <radialGradient id="gB{uid}"><stop offset="0" stop-color="{BLUE}" stop-opacity=".30"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gG{uid}"><stop offset="0" stop-color="{GREEN}" stop-opacity=".22"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gC{uid}"><stop offset="0" stop-color="{CYAN}" stop-opacity=".20"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gW{uid}"><stop offset="0" stop-color="#b9e7ff" stop-opacity=".9"/><stop offset="1" stop-color="#b9e7ff" stop-opacity="0"/></radialGradient>
  <filter id="glow{uid}" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="7" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="soft{uid}" x="-30%" y="-60%" width="160%" height="220%">
    <feGaussianBlur stdDeviation="2.2" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="halo{uid}" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="14" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>"""


def svg_open(w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}">')


def stars(w, h, n, seed, uid, max_y=None):
    rnd = random.Random(seed)
    max_y = max_y or h
    out = []
    for _ in range(n):
        x, y = rnd.uniform(0, w), rnd.uniform(0, max_y)
        r = rnd.choice([0.5, 0.6, 0.7, 0.8, 1.0, 1.2, 1.5])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#eef4ff" opacity="{rnd.uniform(0.25, 0.9):.2f}"/>')
    for _ in range(max(3, n // 60)):
        x, y = rnd.uniform(0, w), rnd.uniform(0, max_y * 0.8)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="url(#gW{uid})" opacity=".7"/>'
                   f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.3" fill="#fff"/>')
    return "\n".join(out)


def streaks(h, x0):
    return "\n".join(
        f'<line x1="{x0 + dx}" y1="{h + 20}" x2="{x0 + dx + h * 0.45}" y2="-20" '
        f'stroke="#a8c8ff" stroke-opacity="{0.07 - i * 0.015:.3f}" stroke-width="1.4"/>'
        for i, dx in enumerate([0, 70, 150]))


def skyline(w, h, seed, top, uid, hospital_x=None, scale=1.0):
    """Silhouette de ville ; l'hôpital porte le logo LSMC et un héliport."""
    rnd = random.Random(seed)
    svg, win = [], []
    x, base = -10, h
    while x < w + 20:
        bw = rnd.randint(int(38 * scale), int(95 * scale))
        bh = rnd.randint(int(top * 0.25), int(top * 0.75))
        y = base - bh
        svg.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh + 2}" fill="#060a10"/>')
        svg.append(f'<path d="M{x} {y} H{x + bw}" stroke="#18243a" stroke-width="1"/>')
        if rnd.random() < 0.18:
            ax = x + bw * rnd.uniform(0.3, 0.7)
            svg.append(f'<path d="M{ax:.0f} {y} V{y - 14 * scale:.0f}" stroke="#131c2c" stroke-width="2"/>')
            svg.append(f'<circle cx="{ax:.0f}" cy="{y - 14 * scale:.0f}" r="1.6" fill="#ff6060" opacity=".7"/>')
        for wy in range(int(y + 10 * scale), base - 6, int(14 * scale)):
            for wx in range(int(x + 7 * scale), int(x + bw - 8 * scale), int(13 * scale)):
                if rnd.random() < 0.10:
                    col = rnd.choice(["#ffe0b0", "#a9e6ff", "#b9f5cf"])
                    win.append(f'<rect x="{wx}" y="{wy}" width="{4 * scale:.1f}" height="{5 * scale:.1f}" fill="{col}" opacity="{rnd.uniform(.25, .6):.2f}"/>')
        x += bw + rnd.randint(0, int(6 * scale))
    svg.extend(win)
    if hospital_x is not None:
        hw, hh = int(150 * scale), int(top * 0.95)
        hx, hy = hospital_x, base - hh
        svg.append(f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh + 2}" fill="#070c14"/>')
        svg.append(f'<path d="M{hx} {hy} H{hx + hw}" stroke="#26385a" stroke-width="1.2"/>')
        px, py = hx + hw * 0.74, hy - 3 * scale
        svg.append(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{24 * scale:.0f}" ry="{5 * scale:.0f}" fill="none" stroke="{LIME}" stroke-opacity=".45" stroke-width="1.5"/>')
        ls = 46 * scale
        lx, ly = hx + hw * 0.27 - ls / 2, hy + 10 * scale
        svg.append(f'<circle cx="{lx + ls / 2:.0f}" cy="{ly + ls / 2:.0f}" r="{ls * 0.9:.0f}" fill="url(#gB{uid})"/>')
        svg.append(logo(lx, ly, ls))
        for wy in range(int(hy + 66 * scale), base - 8, int(16 * scale)):
            for wx in range(int(hx + 12 * scale), int(hx + hw - 14 * scale), int(18 * scale)):
                op = 0.55 if (wx + wy) % 3 else 0.22
                svg.append(f'<rect x="{wx}" y="{wy}" width="{8 * scale:.1f}" height="{6 * scale:.1f}" fill="#c4ecff" opacity="{op}"/>')
    return "\n".join(svg)


# ---------------------------------------------------------------- icônes (200 x 200, traits)

def ecg_points(x0, x1, y, amp, spikes=1):
    """Tracé ECG (P, QRS, T) répété `spikes` fois entre x0 et x1."""
    seg = (x1 - x0) / spikes
    pts = []
    for s in range(spikes):
        a = x0 + s * seg
        u = seg / 100.0
        pts += [(a, y), (a + 30 * u, y), (a + 35 * u, y - amp * 0.18), (a + 40 * u, y),
                (a + 45 * u, y), (a + 48 * u, y + amp * 0.22), (a + 53 * u, y - amp),
                (a + 58 * u, y + amp * 0.55), (a + 62 * u, y), (a + 70 * u, y),
                (a + 77 * u, y - amp * 0.28), (a + 84 * u, y), (a + seg, y)]
    return "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts)


def arc(cx, cy, r, a0, a1):
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}"


ICONS = {
    "regles": [  # presse-papiers + coches
        "M56 44 H144 Q154 44 154 54 V168 Q154 178 144 178 H56 Q46 178 46 168 V54 Q46 44 56 44 Z",
        "M80 30 H120 Q126 30 126 36 V52 H74 V36 Q74 30 80 30 Z",
        "M66 84 L74 92 L88 76", "M100 84 H134",
        "M66 116 L74 124 L88 108", "M100 116 H134",
        "M66 148 L74 156 L88 140", "M100 148 H134",
    ],
    "hierarchie": [
        "M78 26 H122 Q128 26 128 32 V58 Q128 64 122 64 H78 Q72 64 72 58 V32 Q72 26 78 26 Z",
        "M100 64 V92", "M40 92 H160", "M40 92 V116", "M100 92 V116", "M160 92 V116",
        "M24 116 H56 Q62 116 62 122 V146 Q62 152 56 152 H24 Q18 152 18 146 V122 Q18 116 24 116 Z",
        "M84 116 H116 Q122 116 122 122 V146 Q122 152 116 152 H84 Q78 152 78 146 V122 Q78 116 84 116 Z",
        "M144 116 H176 Q182 116 182 122 V146 Q182 152 176 152 H144 Q138 152 138 146 V122 Q138 116 144 116 Z",
        "M100 152 V170", "M86 176 H114",
    ],
    "badge": [
        "M58 46 H142 Q154 46 154 58 V164 Q154 176 142 176 H58 Q46 176 46 164 V58 Q46 46 58 46 Z",
        "M86 24 H114 V58 H86 Z",
        "M100 106 m-19 0 a19 19 0 1 0 38 0 a19 19 0 1 0 -38 0",
        "M70 152 C70 128 130 128 130 152",
    ],
    "horloge": [
        "M100 100 m-74 0 a74 74 0 1 0 148 0 a74 74 0 1 0 -148 0",
        "M100 100 V56", "M100 100 L132 118",
        "M100 34 V42", "M166 100 H158", "M100 166 V158", "M34 100 H42",
    ],
    "ambulance": [
        "M30 70 H132 V142 H30 Q24 142 24 136 V76 Q24 70 30 70 Z",
        "M132 88 H156 L178 114 V142 H132 Z",
        "M140 96 H154 L168 112 H140 Z",
        "M78 88 V124", "M60 106 H96",
        "M66 58 H94 V70 H66 Z",
        "M60 50 L54 42", "M100 50 L106 42", "M80 46 V36",
        "F:M58 146 m-14 0 a14 14 0 1 0 28 0 a14 14 0 1 0 -28 0",
        "F:M150 146 m-14 0 a14 14 0 1 0 28 0 a14 14 0 1 0 -28 0",
    ],
    "trousse": [
        "M78 62 V48 Q78 38 88 38 H112 Q122 38 122 48 V62",
        "M46 62 H154 Q168 62 168 76 V150 Q168 164 154 164 H46 Q32 164 32 150 V76 Q32 62 46 62 Z",
        "M100 88 V138", "M75 113 H125",
    ],
    "radio": [
        "M80 60 V20",
        "M74 60 H126 Q140 60 140 74 V166 Q140 180 126 180 H74 Q60 180 60 166 V74 Q60 60 74 60 Z",
        "M82 78 H118 Q124 78 124 84 V100 Q124 106 118 106 H82 Q76 106 76 100 V84 Q76 78 82 78 Z",
        "M80 128 H120", "M80 144 H120", "M80 160 H120",
        "M140 88 H148 V118 H140",
    ],
    "bouclier": [
        "M100 24 L162 46 V96 C162 138 136 164 100 178 C64 164 38 138 38 96 V46 Z",
        "M100 88 m-15 0 a15 15 0 1 0 30 0 a15 15 0 1 0 -30 0",
        "M94 102 L88 132 H112 L106 102",
    ],
    "marteau": [
        "M97.5 24.7 L165.3 92.5 Q168 95 165.5 97.5 L141 122 Q138.5 124.5 136 122 L68.2 54.2 Q65.7 51.7 68.2 49.2 L92.5 24.9 Q95 22.4 97.5 24.7 Z",
        "M110.2 37.4 L83.4 64.2", "M152.6 79.8 L125.8 106.6",
        "M104.6 85.4 L50 140",
        "M108 150 H172 Q178 150 178 156 V164 Q178 170 172 170 H108 Q102 170 102 164 V156 Q102 150 108 150 Z",
        "M92 182 H188",
    ],
    "livre": [
        "M100 54 C82 40 56 38 30 44 V158 C56 152 82 154 100 166 Z",
        "M100 54 C118 40 144 38 170 44 V158 C144 152 118 154 100 166 Z",
        "M48 72 C62 70 76 72 86 78", "M48 96 C62 94 76 96 86 102",
        "M114 78 C124 72 138 70 152 72", "M114 102 C124 96 138 94 152 96",
    ],
    "document": [
        "M60 26 H124 L154 56 V164 Q154 176 142 176 H60 Q48 176 48 164 V38 Q48 26 60 26 Z",
        "M124 26 V56 H154",
        "M70 84 H132", "M70 106 H132", "M70 128 H108",
        "M126 140 V164", "M114 152 H138",
    ],
    "historique": [
        arc(100, 100, 70, -150, 150),
        "M28 52 L39 66 L56 58",
        "M100 62 V100 L126 116",
    ],
}


def icon_group(name, uid, x, y, size, width=9.0):
    s = size / 200.0
    stroke = f"url(#neon{uid})"
    paths = ICONS[name]
    d = " ".join(p for p in paths if not p.startswith("F:"))
    filled = " ".join(p[2:] for p in paths if p.startswith("F:"))
    inner = (f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    if filled:
        inner += (f'<path d="{filled}" fill="#0a0e18" stroke="{stroke}" stroke-width="{width}" '
                  f'stroke-linecap="round" stroke-linejoin="round"/>')
    return f'<g transform="translate({x} {y}) scale({s:.4f})" filter="url(#glow{uid})">{inner}</g>'


def render(svg, name, width_px):
    svg_path = os.path.join(SVG_DIR, name + ".svg")
    png_path = os.path.join(OUT, name + ".png")
    with open(svg_path, "w") as f:
        f.write(svg)
    subprocess.run(["rsvg-convert", "-w", str(width_px), svg_path, "-o", png_path], check=True)
    subprocess.run(["convert", png_path, "-strip", "-define", "png:compression-level=9", png_path], check=True)
    return png_path


# ---------------------------------------------------------------- compositions

def banner(slug, icon, label, title, subtitle, seed):
    W, H, uid = 1280, 300, slug.replace("-", "")
    size = 64
    while text_width(title, size, FONT_XBOLD, 2) > 900 and size > 40:
        size -= 2
    tw = text_width(title, size, FONT_XBOLD, 2)
    rule_w = max(260, min(tw, 520))
    hosp = [1060, 905, 1135][(seed // 2) % 3]
    svg = f"""{svg_open(W, H)}
{defs(uid)}
<rect width="{W}" height="{H}" fill="url(#sky{uid})"/>
<circle cx="150" cy="140" r="300" fill="url(#gB{uid})"/>
<circle cx="1160" cy="40" r="330" fill="url(#gG{uid})"/>
{stars(W, H, 170, seed, uid, max_y=230)}
{streaks(H, 1010)}
{skyline(W, H, seed + 7, 84, uid, hospital_x=hosp, scale=0.62)}
<rect x="0" y="{H - 3}" width="{W}" height="3" fill="url(#base{uid})"/>
{icon_group(icon, uid, 66, 62, 150, width=9)}
<text x="270" y="96" font-family="{FONT_FAMILY}" font-size="17" font-weight="700" letter-spacing="4.5" fill="{LABEL}">{label}</text>
<text x="268" y="{96 + 16 + size * 0.86:.0f}" font-family="{FONT_FAMILY}" font-size="{size}" font-weight="800" letter-spacing="2" fill="url(#ink{uid})" filter="url(#soft{uid})">{title}</text>
<path d="{ecg_points(270, 270 + rule_w, 196, 16, spikes=1)}" fill="none" stroke="url(#rule{uid})" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" filter="url(#soft{uid})"/>
<text x="270" y="240" font-family="{FONT_FAMILY}" font-size="24" font-weight="500" fill="{SUB}">{subtitle}</text>
</svg>"""
    return render(svg, f"banner-{slug}", 1920)


def card(slug, icon, seed):
    W, H, uid = 1024, 576, "c" + slug.replace("-", "")
    gx = random.Random(seed).choice([170, 220, 820])
    svg = f"""{svg_open(W, H)}
{defs(uid)}
<rect width="{W}" height="{H}" fill="url(#sky{uid})"/>
<circle cx="{gx}" cy="150" r="380" fill="url(#gC{uid})"/>
<circle cx="{W - gx}" cy="470" r="420" fill="url(#gG{uid})"/>
{stars(W, H, 150, seed, uid)}
{streaks(H, 700)}
<circle cx="512" cy="288" r="190" fill="url(#gB{uid})" opacity=".7"/>
{icon_group(icon, uid, 372, 148, 280, width=8.5)}
{logo(856, 410, 126, opacity=0.30)}
<rect x="0" y="{H - 5}" width="{W}" height="5" fill="url(#base{uid})"/>
</svg>"""
    return render(svg, f"card-{slug}", 1024)


def hero():
    W, H, uid = 1990, 480, "hero"
    title, tsize = "LSMC", 150
    tw = text_width(title, tsize, FONT_BLACK, 8)
    emb, gap = 270, 44
    group_w = emb + gap + max(tw, 760)
    x0 = (W - group_w) / 2
    tx = x0 + emb + gap
    svg = f"""{svg_open(W, H)}
{defs(uid)}
<rect width="{W}" height="{H}" fill="url(#sky{uid})"/>
<circle cx="{x0 + emb / 2:.0f}" cy="210" r="440" fill="url(#gB{uid})"/>
<circle cx="1760" cy="40" r="520" fill="url(#gG{uid})"/>
{stars(W, H, 380, 11, uid, max_y=380)}
{streaks(H, 1560)}
<path d="{ecg_points(-20, W + 20, 392, 30, spikes=5)}" fill="none" stroke="url(#rule{uid})" stroke-opacity=".35" stroke-width="2.5" stroke-linejoin="round"/>
{skyline(W, H, 5, 120, uid, hospital_x=1480, scale=0.9)}
<rect x="0" y="{H - 4}" width="{W}" height="4" fill="url(#base{uid})"/>
<circle cx="{x0 + emb / 2:.0f}" cy="{80 + emb / 2:.0f}" r="{emb * 0.62:.0f}" fill="url(#gC{uid})"/>
<g filter="url(#halo{uid})">{logo(x0, 80, emb, px=864)}</g>
<text x="{tx + 4:.0f}" y="118" font-family="{FONT_FAMILY}" font-size="22" font-weight="700" letter-spacing="7" fill="{LABEL}">STRYDE RP · SERVICE DE SANTÉ</text>
<text x="{tx:.0f}" y="252" font-family="{FONT_FAMILY}" font-size="{tsize}" font-weight="900" letter-spacing="8" fill="url(#ink{uid})" filter="url(#soft{uid})">{title}</text>
<path d="{ecg_points(tx + 4, tx + 640, 288, 22, spikes=1)}" fill="none" stroke="url(#rule{uid})" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" filter="url(#soft{uid})"/>
<text x="{tx + 4:.0f}" y="340" font-family="{FONT_FAMILY}" font-size="31" font-weight="500" fill="#c6d0e6">Règlement intérieur du Los Santos Medical Center</text>
</svg>"""
    return render(svg, "lsmc-cover", 1990)


def logo_square():
    W = H = 512
    uid = "logo"
    svg = f"""{svg_open(W, H)}
{defs(uid)}
<clipPath id="clip"><rect width="{W}" height="{H}" rx="112"/></clipPath>
<g clip-path="url(#clip)">
<rect width="{W}" height="{H}" fill="url(#sky{uid})"/>
<circle cx="256" cy="256" r="300" fill="url(#gB{uid})"/>
<circle cx="430" cy="60" r="260" fill="url(#gG{uid})"/>
{stars(W, H, 50, 3, uid)}
</g>
{logo(78, 78, 356, px=864)}
</svg>"""
    return render(svg, "lsmc-logo", 512)


def wordmark(dark_text=False):
    W, H = 1100, 260
    uid = "wm" + ("d" if dark_text else "l")
    fill = "#0b1220" if dark_text else f"url(#ink{uid})"
    sub = "#4a5670" if dark_text else SUB
    svg = f"""{svg_open(W, H)}
{defs(uid)}
{logo(14, 14, 232, px=600)}
<text x="272" y="150" font-family="{FONT_FAMILY}" font-size="128" font-weight="900" letter-spacing="6" fill="{fill}">LSMC</text>
<text x="278" y="204" font-family="{FONT_FAMILY}" font-size="30" font-weight="600" letter-spacing="6.5" fill="{sub}">LOS SANTOS MEDICAL CENTER</text>
</svg>"""
    return render(svg, "lsmc-wordmark-" + ("dark" if dark_text else "light"), 1100)


PAGES = [
    # slug, icône, libellé, titre de bannière, sous-titre
    ("essentiel", "regles", "L'ESSENTIEL", "LES 10 RÈGLES D'OR", "Tout le règlement sur une page."),
    ("hierarchie", "hierarchie", "CHAPITRE 1 · LE SERVICE", "HIÉRARCHIE ET GRADES", "Qui fait quoi. Qui décide quoi."),
    ("recrutement", "badge", "CHAPITRE 2 · LE SERVICE", "RECRUTEMENT ET FORMATION", "Entrer, apprendre, monter."),
    ("quotidien", "horloge", "CHAPITRE 3 · LE SERVICE", "LE SERVICE AU QUOTIDIEN", "Prendre son service, le tenir, le rendre."),
    ("intervention", "ambulance", "CHAPITRE 4 · SUR LE TERRAIN", "PROTOCOLE S.A.U.V.E.R.", "Six lettres pour ne rien oublier."),
    ("soins", "trousse", "CHAPITRE 5 · SUR LE TERRAIN", "SOINS ET RP MÉDICAL", "Un soin se joue. Il ne se clique pas."),
    ("radio", "radio", "CHAPITRE 6 · SUR LE TERRAIN", "RADIO ET CODES", "Court. Clair. Utile."),
    ("deontologie", "bouclier", "CHAPITRE 7 · DISCIPLINE", "DÉONTOLOGIE", "Ce qui fait de toi un soignant."),
    ("sanctions", "marteau", "CHAPITRE 8 · DISCIPLINE", "SANCTIONS", "Une échelle claire. Aucun passe-droit."),
    ("lexique", "livre", "RESSOURCES", "LEXIQUE", "Les mots du service, en une ligne."),
    ("modeles", "document", "RESSOURCES", "MODÈLES DE DOCUMENTS", "Copie, remplis, envoie."),
    ("versions", "historique", "RESSOURCES", "HISTORIQUE DES VERSIONS", "Ce qui a changé, et quand."),
]

if __name__ == "__main__":
    if not os.path.exists(LOGO_PATH):
        sys.exit(f"Logo introuvable : {LOGO_PATH} (lance d'abord outils/detourer_logo.py)")
    only = os.environ.get("ONLY")
    if not only or only == "brand":
        hero(); logo_square(); wordmark(False); wordmark(True)
    for i, (slug, icon, label, title, sub) in enumerate(PAGES):
        if only and only not in (slug, "pages"):
            continue
        banner(slug, icon, label, title, sub, seed=100 + i * 2)
        card(slug, icon, seed=300 + i)
    print("ok")
