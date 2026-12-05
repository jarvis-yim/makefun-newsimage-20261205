#!/usr/bin/env python3
"""Draw the 5 December 2026 front page for make.fun news-image-20261205.

A single 1024x1024 newspaper front page, drawn with Pillow from verified
news reports (WSJ, CNN, AP, Reuters, BBC, The Guardian, Straits Times).
Run:  python3 make_poster.py   (writes entry.png next to this file)
"""

import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
NAVY = (20, 33, 61)
NAVY_LIGHT = (38, 58, 94)
GOLD = (176, 141, 60)
RED = (178, 34, 34)
TEAL = (14, 94, 92)
RULE = (120, 110, 95)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)               # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, color=INK):
    """Draw a wrapped paragraph; return the y just below it."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, xy, text, fnt, max_w, leading, color=INK):
    return para(draw, xy, text, fnt, max_w, leading, color)


def rule(draw, x0, y, x1, width=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- scene art

def draw_strait_scene(draw, box):
    """Stylised Strait of Hormuz: dusk sky, sea, an F-16 and a drone boat."""
    x0, y0, x1, y1 = box
    horizon = y0 + int((y1 - y0) * 0.58)
    # dusk sky bands
    bands = [(226, 132, 90), (232, 164, 110), (238, 196, 138), (244, 222, 172)]
    bh = (horizon - y0) / len(bands)
    for i, col in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh + 1], fill=col)
    # low sun
    cx, cy, r = x0 + int((x1 - x0) * 0.78), horizon - 26, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 214, 130))
    # sea bands
    sea = [(28, 68, 96), (34, 84, 112), (42, 100, 126)]
    sh = (y1 - horizon) / len(sea)
    for i, col in enumerate(sea):
        draw.rectangle([x0, horizon + i * sh, x1, horizon + (i + 1) * sh + 1], fill=col)
    # wave lines
    for k in range(3):
        wy = horizon + 16 + k * 22
        pts = []
        for px in range(x0 + 8, x1 - 8, 14):
            pts.append((px, wy + 4 * math.sin((px + k * 40) / 26.0)))
        draw.line(pts, fill=(150, 190, 205), width=2)
    # F-16 silhouette, nose to the right, banking down
    jx, jy, s = x0 + 330, y0 + 44, 0.72
    body = [
        (jx - 150 * s, jy + 6 * s), (jx - 40 * s, jy - 8 * s),
        (jx + 60 * s, jy - 12 * s), (jx + 150 * s, jy + 2 * s),
        (jx + 60 * s, jy + 10 * s), (jx - 40 * s, jy + 12 * s),
    ]
    draw.polygon(body, fill=(32, 32, 38))
    wing = [(jx - 30 * s, jy + 8 * s), (jx + 30 * s, jy + 6 * s),
            (jx + 96 * s, jy + 52 * s), (jx + 52 * s, jy + 52 * s)]
    draw.polygon(wing, fill=(52, 52, 60))
    tail = [(jx - 118 * s, jy - 4 * s), (jx - 96 * s, jy - 34 * s),
            (jx - 76 * s, jy - 30 * s), (jx - 88 * s, jy - 2 * s)]
    draw.polygon(tail, fill=(52, 52, 60))
    draw.ellipse([jx + 92 * s, jy - 6 * s, jx + 116 * s, jy + 8 * s], fill=(255, 190, 90))
    # smoke trail behind the jet
    for i in range(5):
        px = jx - 118 * s - i * 18
        py = jy + 12 * s + i * 5
        rr = 3 + i * 1.2
        draw.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(150, 148, 142))
    # drone boat on the water
    bx, by = x0 + int((x1 - x0) * 0.62), y1 - 46
    draw.polygon([(bx - 46, by), (bx + 46, by), (bx + 34, by + 16), (bx - 34, by + 16)],
                 fill=(200, 200, 196))
    draw.rectangle([bx - 8, by - 22, bx + 8, by], fill=(90, 90, 88))
    draw.ellipse([bx - 3, by - 28, bx + 3, by - 22], fill=(255, 90, 60))
    draw.line([(bx - 46, by + 16), (bx + 46, by + 16)], fill=(60, 60, 58), width=3)


def coin_icon(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(212, 160, 40),
                 outline=(140, 100, 20), width=3)
    draw.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7],
                 outline=(140, 100, 20), width=2)
    f = SANS_B(int(r * 1.15))
    draw.text((cx, cy), "B", font=f, fill=(90, 60, 10), anchor="mm")


def crown_icon(draw, cx, cy, r):
    pts = [(cx - r, cy + r * 0.55), (cx - r, cy - r * 0.35),
           (cx - r * 0.45, cy + r * 0.1), (cx, cy - r * 0.75),
           (cx + r * 0.45, cy + r * 0.1), (cx + r, cy - r * 0.35),
           (cx + r, cy + r * 0.55)]
    draw.polygon(pts, fill=(196, 158, 60), outline=(120, 88, 20))
    draw.rectangle([cx - r, cy + r * 0.55, cx + r, cy + r * 0.8], fill=(176, 141, 60))


def toll_icon(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 34, 34),
                 outline=(120, 20, 20), width=3)
    f = SANS_B(int(r * 0.85))
    draw.text((cx, cy), "62", font=f, fill=(255, 246, 236), anchor="mm")


def chip_icon(draw, cx, cy, r):
    draw.rectangle([cx - r, cy - r, cx + r, cy + r], fill=(16, 90, 60),
                   outline=(10, 60, 42), width=3)
    for k in (-1, 0, 1):
        draw.line([(cx + k * r * 0.55, cy - r - 10), (cx + k * r * 0.55, cy - r)],
                  fill=(60, 60, 60), width=4)
        draw.line([(cx + k * r * 0.55, cy + r), (cx + k * r * 0.55, cy + r + 10)],
                  fill=(60, 60, 60), width=4)
        draw.line([(cx - r - 10, cy + k * r * 0.55), (cx - r, cy + k * r * 0.55)],
                  fill=(60, 60, 60), width=4)
        draw.line([(cx + r, cy + k * r * 0.55), (cx + r + 10, cy + k * r * 0.55)],
                  fill=(60, 60, 60), width=4)
    draw.rectangle([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42],
                   fill=(212, 220, 205))
    f = SANS_B(int(r * 0.5))
    draw.text((cx, cy), "AI", font=f, fill=(16, 90, 60), anchor="mm")


def chess_icon(draw, cx, cy, r):
    n = 4
    cell = (2 * r) / n
    for i in range(n):
        for j in range(n):
            col = INK if (i + j) % 2 == 0 else PAPER
            draw.rectangle([cx - r + i * cell, cy - r + j * cell,
                            cx - r + (i + 1) * cell, cy - r + (j + 1) * cell],
                           fill=col)
    draw.rectangle([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3)
    f = SANS_B(int(r * 1.1))
    draw.text((cx, cy), "K", font=f, fill=RED, anchor="mm",
              stroke_width=2, stroke_fill=PAPER)


# ---------------------------------------------------------------- page

def story_block(draw, x, y, w, icon, kicker, head, body, head_size=25):
    draw.text((x, y), kicker, font=SANS_B(17), fill=RED)
    y += 26
    y = headline(draw, (x, y), head, SERIF_B(head_size), w - 108, head_size + 5)
    y += 4
    y = para(draw, (x, y), body, SANS(18), w - 108, 23)
    icon(draw, x + w - 52, y - 78, 40)
    return y


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # page margin

    # masthead: 0-116
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((W // 2, 24), "THE WORLD IN ONE PAGE", font=SERIF_B(54),
           fill=(250, 246, 236), anchor="mt")
    d.text((W // 2, 88), "SATURDAY, 5 DECEMBER 2026  ·  THE DAY'S WORLD NEWS IN ONE IMAGE",
           font=SANS_B(18), fill=(214, 178, 96), anchor="mt")
    rule(d, mx, 128, W - mx, 3, NAVY)

    # lead story: headline 140-236, subhead 238-290, scene 300-450
    y = 140
    y = headline(d, (mx, y), "F-16 DOWN OVER STRAIT OF HORMUZ",
                 SERIF_B(44), W - 2 * mx, 48)
    y = para(d, (mx, 240),
             "Pilot rescued by an uncrewed drone boat after the jet went down "
             "near Iran; the cause is unclear.",
             SERIF(22), W - 2 * mx, 27, color=(40, 40, 40))
    draw_strait_scene(d, (mx, 300, W - mx, 450))
    rule(d, mx, 462, W - mx, 2)

    # two-by-two story grid: rows at 476 and 656, each 168 tall
    col_w = (W - 2 * mx - 28) // 2
    story_block(d, mx, 476, col_w, coin_icon, "MARKETS",
                "Bitcoin slides below $50,000",
                "First time since August 2024. An NSA warning that AI threatens "
                "today's encryption rattles crypto.", head_size=24)
    story_block(d, mx + col_w + 28, 476, col_w, crown_icon, "BRITAIN · TECHNOLOGY",
                "King sets out rules for AI",
                "Charles III unveils the Dumfries House principles with Nvidia, "
                "OpenAI, DeepMind and Anthropic.", head_size=24)
    rule(d, mx, 648, W - mx, 1)
    story_block(d, mx, 660, col_w, toll_icon, "INDONESIA",
                "Papua unrest toll rises to 62",
                "Police confirm 62 dead and 69 hurt in rioting after independence "
                "anniversary rallies; 11,000 evacuated.", head_size=24)
    story_block(d, mx + col_w + 28, 660, col_w, chip_icon, "BUSINESS",
                "Nvidia delays quarterly filing",
                "The chipmaker misses its report deadline and discloses material "
                "weaknesses in its financial controls.", head_size=24)
    rule(d, mx, 832, W - mx, 2)

    # chess strip: 844-906
    d.text((mx, 846), "SPORT", font=SANS_B(17), fill=RED)
    chess_icon(d, mx + 30, 888, 24)
    headline(d, (mx + 72, 868),
             "Gukesh, Sindarov draw Game 9; Sindarov keeps the title lead.",
             SERIF_B(23), W - mx - 72, 30)
    rule(d, mx, 916, W - mx, 2)

    # briefs strip: 928-992, footer at 998
    para(d, (mx, 930),
         "ALSO TODAY — India's central bank lifts its key rate to 6%  ·  "
         "Tesla's driver assistance launches in China  ·  Grenade attack wounds "
         "Lebanese soldiers  ·  Winter rains flood Gaza's camps.",
         SANS(18), W - 2 * mx, 23)
    rule(d, mx, 992, W - mx, 3, NAVY)
    d.text((W // 2, 1000), "5 DECEMBER 2026 — one day, one image, the whole world in it.",
           font=SERIF(17), fill=(70, 66, 58), anchor="mt")

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} {W}x{H} {size} bytes")
    return OUT


if __name__ == "__main__":
    build()
