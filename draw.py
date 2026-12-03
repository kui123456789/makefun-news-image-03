#!/usr/bin/env python3
"""Render entry.png for news-image-20261203: The World Today, 3 December 2026.

Layout (1024x1024, newsprint style): a navy masthead with the title and date,
then six story cards in a 2x3 grid, each with a flat hand-drawn icon, a kicker,
a headline and one line of summary. Footer names the sources and dates.
Only Pillow + the standard library; run: python3 draw.py  (writes entry.png).
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# ---- palette ----
PAPER = (247, 244, 236)
NAVY = (20, 33, 61)
NAVY_LT = (38, 54, 88)
GOLD = (198, 148, 32)
INK = (26, 26, 26)
GREY = (96, 96, 96)
CARD = (255, 255, 255)
BORDER = (214, 208, 192)

ACCENTS = [
    (178, 34, 34),    # Kim / China: red
    (18, 92, 140),    # Mauritania boat: sea blue
    (196, 96, 16),    # Kyiv strikes: ember orange
    (44, 62, 80),     # Epstein bill: slate
    (0, 122, 110),    # shadow-fleet tanker: teal
    (90, 60, 130),    # Supreme Court: violet
]

# ---- fonts ----
def font(name, size):
    for path in (
        f"/usr/share/fonts/truetype/liberation/{name}.ttf",
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

F_TITLE = font("LiberationSans-Bold", 66)
F_DATE = font("LiberationSans-Bold", 30)
F_KICK = font("LiberationSans-Bold", 21)
F_HEAD = font("LiberationSans-Bold", 29)
F_BODY = font("LiberationSans-Regular", 22)
F_FOOT = font("LiberationSans-Regular", 19)
F_NUM = font("LiberationSans-Bold", 26)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def burst_points(cx, cy, r_out, r_in, spikes=9):
    pts = []
    for i in range(spikes * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(i * 180 / spikes)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


# ---- icon painters: each draws inside a 96x96 box at (x, y) ----
def icon_kim(d, x, y):
    d.ellipse([x, y, x + 96, y + 96], fill=ACCENTS[0])
    d.polygon(star_points(x + 48, y + 34, 24, 10), fill=(255, 222, 89))
    # gate: roof slab, pillars and base (white)
    d.rectangle([x + 22, y + 58, x + 74, y + 64], fill=(255, 255, 255))
    for px in (26, 44, 62):
        d.rectangle([x + px, y + 64, x + px + 8, y + 84], fill=(255, 255, 255))
    d.rectangle([x + 22, y + 84, x + 74, y + 89], fill=(255, 255, 255))


def icon_boat(d, x, y):
    d.ellipse([x, y, x + 96, y + 96], fill=ACCENTS[1])
    # hull
    d.polygon([(x + 16, y + 56), (x + 80, y + 56), (x + 70, y + 70), (x + 26, y + 70)],
              fill=(255, 255, 255))
    # mast + sail
    d.line([x + 48, y + 56, x + 48, y + 24], fill=(255, 255, 255), width=4)
    d.polygon([(x + 50, y + 26), (x + 50, y + 54), (x + 72, y + 54)], fill=(255, 222, 89))
    # waves
    for wy in (78, 87):
        d.arc([x + 8, wy - 6, x + 40, wy + 8], 0, 180, fill=(255, 255, 255), width=5)
        d.arc([x + 52, wy - 6, x + 88, wy + 8], 0, 180, fill=(255, 255, 255), width=5)


def icon_kyiv(d, x, y):
    d.ellipse([x, y, x + 96, y + 96], fill=ACCENTS[2])
    # skyline
    for bx, bw, bh in ((14, 16, 34), (34, 14, 48), (52, 18, 30), (74, 12, 40)):
        d.rectangle([x + bx, y + 88 - bh, x + bx + bw, y + 88], fill=(60, 40, 30))
    # blast burst over the skyline
    d.polygon(burst_points(x + 62, y + 30, 24, 10), fill=(255, 214, 64))
    d.ellipse([x + 54, y + 22, x + 70, y + 38], fill=(255, 255, 255))


def icon_bill(d, x, y):
    d.ellipse([x, y, x + 96, y + 96], fill=ACCENTS[3])
    # document
    d.rectangle([x + 26, y + 18, x + 70, y + 80], fill=(255, 255, 255))
    for i, ly in enumerate((30, 40, 50, 60)):
        d.line([x + 33, y + ly, x + 63, y + ly], fill=NAVY, width=3)
    # red seal
    d.ellipse([x + 58, y + 64, x + 76, y + 82], fill=(178, 34, 34))
    d.ellipse([x + 63, y + 69, x + 71, y + 77], fill=(255, 255, 255))


def icon_tanker(d, x, y):
    d.ellipse([x, y, x + 96, y + 96], fill=ACCENTS[4])
    # hull + containers
    d.polygon([(x + 12, y + 56), (x + 84, y + 56), (x + 74, y + 72), (x + 22, y + 72)],
              fill=(255, 255, 255))
    d.rectangle([x + 24, y + 40, x + 38, y + 56], fill=(255, 222, 89))
    d.rectangle([x + 42, y + 40, x + 56, y + 56], fill=(255, 255, 255))
    d.rectangle([x + 60, y + 40, x + 72, y + 56], fill=(255, 150, 60))
    # funnel
    d.rectangle([x + 70, y + 28, x + 78, y + 42], fill=(255, 255, 255))
    # wake
    d.arc([x + 10, y + 78, x + 42, y + 90], 0, 180, fill=(255, 255, 255), width=4)
    d.arc([x + 54, y + 78, x + 86, y + 90], 0, 180, fill=(255, 255, 255), width=4)


def icon_court(d, x, y):
    d.ellipse([x, y, x + 96, y + 96], fill=ACCENTS[5])
    # pediment
    d.polygon([(x + 16, y + 44), (x + 80, y + 44), (x + 48, y + 26)], fill=(255, 255, 255))
    # columns
    for cx in (24, 42, 60):
        d.rectangle([x + cx, y + 48, x + cx + 8, y + 74], fill=(255, 255, 255))
    # base
    d.rectangle([x + 16, y + 76, x + 80, y + 82], fill=(255, 255, 255))


ICONS = [icon_kim, icon_boat, icon_kyiv, icon_bill, icon_tanker, icon_court]

STORIES = [
    ("CHINA  ·  DIPLOMACY", "Kim Jong Un visits China",
     "Xi welcomes the North Korean leader in Beijing; Kim tours Tianjin, pledging closer ties."),
    ("AFRICA  ·  MIGRATION", "Boat disaster off Mauritania",
     "A migrant boat from Senegal sinks; hundreds are feared dead in the Atlantic."),
    ("EUROPE  ·  WAR IN UKRAINE", "Kyiv hit in daylight strikes",
     "Russian missiles kill at least eight and damage Germany's embassy in the capital."),
    ("UNITED STATES  ·  POLITICS", "Epstein files bill passes",
     "The Senate votes unanimously; the bill now goes to President Trump to sign."),
    ("MIDDLE EAST  ·  SANCTIONS", "Shadow-fleet tanker boarded",
     "EU naval force stops a suspected Russian sanctions-busting tanker in the Arabian Sea."),
    ("UNITED STATES  ·  LAW", "Gun-ban case at top court",
     "The Supreme Court hears a challenge to state bans on assault-style rifles."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    # small globe mark
    gx, gy = 44, 34
    d.ellipse([gx, gy, gx + 80, gy + 80], outline=GOLD, width=4)
    d.ellipse([gx + 26, gy + 8, gx + 54, gy + 72], outline=GOLD, width=3)
    d.line([gx, gy + 40, gx + 80, gy + 40], fill=GOLD, width=3)
    d.arc([gx + 6, gy + 16, gx + 74, gy + 64], 200, 340, fill=GOLD, width=3)
    d.text((148, 30), "THE WORLD TODAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((150, 102), "WEDNESDAY  ·  3 DECEMBER 2026", font=F_DATE, fill=GOLD)

    # ---- story grid: 2 cols x 3 rows ----
    margin, gap = 20, 16
    cw = (W - 2 * margin - gap) // 2
    ch = 246
    top0 = 172
    for i, (kick, head, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (cw + gap)
        y0 = top0 + row * (ch + gap)
        accent = ACCENTS[i]
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10,
                            fill=CARD, outline=BORDER, width=2)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + 8], radius=4, fill=accent)
        # story number
        d.text((x0 + 18, y0 + 22), f"{i + 1}", font=F_NUM, fill=accent)
        # icon
        ICONS[i](d, x0 + 52, y0 + 18)
        # kicker + headline + body, right of icon
        tx = x0 + 164
        tw = x0 + cw - 18 - tx
        d.text((tx, y0 + 22), kick, font=F_KICK, fill=accent)
        lines = wrap(d, head, F_HEAD, tw)
        ly = y0 + 52
        for ln in lines[:2]:
            d.text((tx, ly), ln, font=F_HEAD, fill=INK)
            ly += 34
        blines = wrap(d, body, F_BODY, tw)
        ly += 6
        for ln in blines[:4]:
            d.text((tx, ly), ln, font=F_BODY, fill=(64, 64, 64))
            ly += 27

    # ---- footer ----
    fy = 172 + 3 * ch + 2 * gap + 14
    d.line([margin, fy, W - margin, fy], fill=BORDER, width=2)
    d.text((margin, fy + 12),
           "All six stories first reported 2 December 2026. Sources: Reuters, BBC, AP, NPR.",
           font=F_FOOT, fill=GREY)
    d.text((margin, fy + 38),
           "One day's world news, in one image  ·  make.fun",
           font=F_FOOT, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
