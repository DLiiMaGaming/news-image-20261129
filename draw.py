#!/usr/bin/env python3
"""Draw the v2 front page for make.fun news-image-20261129.

Renders one 1024x1024 PNG newspaper front page summing up the world news
of Sunday 29 November 2026. Run locally only (needs Pillow + DejaVu);
the graded entry point is main.py, which only copies entry.png.

Layout: masthead with the date in large type, a 2x3 grid of story cards
(each with a small flat icon, a headline and a two-to-three-line summary),
a dark ticker strip with six more stories, and a sources footer.
Deterministic: fixed fonts, fixed geometry, no clock, no randomness.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 231)
CARD = (255, 255, 255)
INK = (26, 26, 26)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
GOLD = (176, 141, 45)
GRAY = (107, 114, 128)
LINE = (214, 208, 192)
DARK = (24, 24, 24)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TAG = font("DejaVuSans-Bold.ttf", 15)
F_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans.ttf", 17)
F_TICK = font("DejaVuSans.ttf", 16)
F_FOOT = font("DejaVuSans.ttf", 13)
F_MAST_SMALL = font("DejaVuSans-Bold.ttf", 19)
F_MAST_DATE = font("DejaVuSans-Bold.ttf", 74)
F_MAST_SUB = font("DejaVuSans.ttf", 18)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_ballot(d, x, y, s, accent):
    # Ballot box: body, slot, paper slip with a check, small flag bar.
    d.rounded_rectangle([x, y + s * 0.28, x + s, y + s], radius=6,
                        fill=(255, 255, 255), outline=INK, width=3)
    d.rectangle([x + s * 0.2, y + s * 0.28, x + s * 0.8, y + s * 0.36], fill=INK)
    d.polygon([(x + s * 0.32, y + s * 0.30), (x + s * 0.52, y - s * 0.12),
               (x + s * 0.68, y - s * 0.02), (x + s * 0.48, y + s * 0.30)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + s * 0.50, y + s * 0.02), (x + s * 0.56, y + s * 0.12),
            (x + s * 0.66, y - s * 0.06)], fill=RED, width=4)
    d.rectangle([x, y + s * 0.62, x + s, y + s * 0.78], fill=accent)

def draw_bubbles(d, x, y, s):
    # Two overlapping speech bubbles: a negotiation / talks icon.
    d.rounded_rectangle([x, y, x + s * 0.62, y + s * 0.55], radius=8,
                        fill=BLUE, outline=INK, width=3)
    d.polygon([(x + s * 0.12, y + s * 0.55), (x + s * 0.05, y + s * 0.78),
               (x + s * 0.30, y + s * 0.55)], fill=BLUE, outline=INK)
    d.rounded_rectangle([x + s * 0.38, y + s * 0.30, x + s, y + s * 0.85],
                        radius=8, fill=(255, 255, 255), outline=INK, width=3)
    d.polygon([(x + s * 0.72, y + s * 0.85), (x + s * 0.82, y + s * 1.05),
               (x + s * 0.58, y + s * 0.85)], fill=(255, 255, 255), outline=INK)
    d.line([(x + s * 0.10, y + s * 0.18), (x + s * 0.52, y + s * 0.18)],
           fill=(255, 255, 255), width=3)
    d.line([(x + s * 0.10, y + s * 0.34), (x + s * 0.52, y + s * 0.34)],
           fill=(255, 255, 255), width=3)
    d.line([(x + s * 0.48, y + s * 0.48), (x + s * 0.90, y + s * 0.48)],
           fill=INK, width=3)
    d.line([(x + s * 0.48, y + s * 0.64), (x + s * 0.90, y + s * 0.64)],
           fill=INK, width=3)

def draw_rings(d, x, y, s):
    # Two interlocked wedding rings.
    d.ellipse([x, y + s * 0.10, x + s * 0.58, y + s * 0.68],
              outline=GOLD, width=7)
    d.ellipse([x + s * 0.42, y + s * 0.28, x + s, y + s * 0.86],
              outline=GOLD, width=7)

def draw_bars(d, x, y, s):
    # Rising bars: an election-gains chart.
    d.line([(x, y + s * 0.92), (x + s, y + s * 0.92)], fill=INK, width=3)
    d.line([(x, y + s * 0.92), (x, y)], fill=INK, width=3)
    heights = [0.34, 0.58, 0.86]
    colors = [(150, 150, 150), (29, 78, 216), (185, 28, 28)]
    bw = s * 0.22
    for i, (hh, col) in enumerate(zip(heights, colors)):
        bx = x + s * 0.08 + i * s * 0.30
        d.rectangle([bx, y + s * 0.92 - s * hh, bx + bw, y + s * 0.92],
                    fill=col, outline=INK, width=2)

def draw_quake(d, x, y, s):
    # Seismograph zigzag over a cracked ground line.
    pts = [(x, y + s * 0.45), (x + s * 0.18, y + s * 0.45),
           (x + s * 0.26, y + s * 0.15), (x + s * 0.34, y + s * 0.75),
           (x + s * 0.42, y + s * 0.30), (x + s * 0.50, y + s * 0.60),
           (x + s * 0.58, y + s * 0.20), (x + s * 0.66, y + s * 0.70),
           (x + s * 0.74, y + s * 0.45), (x + s, y + s * 0.45)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.line([(x, y + s * 0.92), (x + s * 0.42, y + s * 0.92),
            (x + s * 0.50, y + s), (x + s * 0.58, y + s * 0.92),
            (x + s, y + s * 0.92)], fill=INK, width=3)

def draw_bag(d, x, y, s):
    # Shopping bag with a dollar sign.
    d.polygon([(x + s * 0.08, y + s * 0.30), (x + s * 0.92, y + s * 0.30),
               (x + s * 0.82, y + s), (x + s * 0.18, y + s)],
              fill=BLUE, outline=INK, width=3)
    d.arc([x + s * 0.28, y - s * 0.05, x + s * 0.72, y + s * 0.55],
          start=180, end=360, fill=INK, width=4)
    d.text((x + s * 0.50, y + s * 0.62), "$", font=font("DejaVuSans-Bold.ttf", int(s * 0.42)),
           fill=(255, 255, 255), anchor="mm")

ICONS = {
    "ballot": lambda d, x, y, s: draw_ballot(d, x, y, s, RED),
    "bubbles": draw_bubbles,
    "rings": draw_rings,
    "bars": draw_bars,
    "quake": draw_quake,
    "bag": draw_bag,
}

STORIES = [
    {"tag": "EUROPE  •  ELECTION",
     "head": "PP WINS SPAIN",
     "sub": "Feijoo's People's Party takes 134 seats; with Vox, the right bloc wins a majority. Sanchez concedes.",
     "icon": "ballot"},
    {"tag": "MIDDLE EAST  •  POLITICS",
     "head": "UNITY TALKS IN ISRAEL",
     "sub": "Netanyahu offers rival Eisenkot the first turn as PM; the two meet for two hours in Tel Aviv. Deadline: 6 Dec.",
     "icon": "bubbles"},
    {"tag": "ASIA  •  CONFLICT",
     "head": "WEDDING HIT BY AIRSTRIKE",
     "sub": "At least 21 killed, five of them children, at a wedding in Moe Bye; strikes across Myanmar kill 30.",
     "icon": "rings"},
    {"tag": "ASIA  •  ELECTION",
     "head": "DPP GAINS IN TAIWAN",
     "sub": "Ruling DPP makes big gains in the local vote; KMT keeps Taipei as Chiang wins a second term.",
     "icon": "bars"},
    {"tag": "AMERICAS  •  DISASTER",
     "head": "M5.0 QUAKE SHAKES L.A.",
     "sub": "Biggest quake off Manhattan Beach since 2014; 100+ aftershocks, glass falls at LAX, no major damage.",
     "icon": "quake"},
    {"tag": "ECONOMY  •  SHOPPING",
     "head": "BLACK FRIDAY: $13.1BN",
     "sub": "Record U.S. online sales, up 11% on last year; shoppers spend $14m a minute at the peak hours.",
     "icon": "bag"},
]

TICKER = ("ALSO TODAY  —  Kunar: 10 killed, 110 hurt  •  "
          "MSF: 2 aid workers killed in Gaza  •  Houthi missile at Riyadh intercepted  •  "
          "France in recession  •  ITLOS rejects Argentina's Falklands bid  •  "
          "Peru crash: 8 dead")

def draw_card(d, x, y, w, h, story):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD,
                        outline=LINE, width=2)
    d.text((x + 14, y + 12), story["tag"], font=F_TAG, fill=RED)
    head_lines = wrap(d, story["head"], F_HEAD, w - 28)
    assert len(head_lines) <= 2, "headline too long: %r" % story["head"]
    hy = y + 36
    for ln in head_lines:
        d.text((x + 14, hy), ln, font=F_HEAD, fill=INK)
        hy += 35
    icon_y = hy + 12
    icon_s = 82
    ICONS[story["icon"]](d, x + 16, icon_y, icon_s)
    sub_lines = wrap(d, story["sub"], F_SUB, w - 28 - icon_s - 18)
    assert len(sub_lines) <= 3, "sub too long: %r" % story["sub"]
    sy = icon_y + 4
    for ln in sub_lines:
        d.text((x + 16 + icon_s + 18, sy), ln, font=F_SUB, fill=INK)
        sy += 22

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Frame.
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)
    # Masthead.
    d.text((W // 2, 34), "THE WORLD IN ONE DAY", font=F_MAST_SMALL,
           fill=INK, anchor="mm")
    d.text((W // 2, 100), "29 NOVEMBER 2026", font=F_MAST_DATE,
           fill=RED, anchor="mm")
    d.text((W // 2, 148), "SUNDAY  •  WORLD NEWS IN ONE PICTURE",
           font=F_MAST_SUB, fill=INK, anchor="mm")
    d.line([(24, 168), (W - 24, 168)], fill=INK, width=4)
    d.line([(24, 174), (W - 24, 174)], fill=INK, width=1)
    # Story grid: 2 columns x 3 rows.
    gx, gy = 24, 190
    cw, ch, gap = 476, 224, 24
    for i, story in enumerate(STORIES):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        draw_card(d, cx, cy, cw, ch, story)
    # Ticker strip.
    ty = gy + 3 * ch + 2 * gap + 16
    th = 64
    d.rectangle([24, ty, W - 24, ty + th], fill=DARK)
    tick_lines = wrap(d, TICKER, F_TICK, W - 24 - 2 * 20)
    assert len(tick_lines) <= 2, "ticker too long: %d lines" % len(tick_lines)
    ly = ty + (th - len(tick_lines) * 20) // 2
    for ln in tick_lines:
        d.text((W // 2, ly + 10), ln, font=F_TICK, fill=(255, 255, 255),
               anchor="ma")
        ly += 20
    # Footer.
    d.text((W // 2, H - 26),
           "All stories as reported on 29 November 2026  •  Sources: wire reports",
           font=F_FOOT, fill=GRAY, anchor="mm")
    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
