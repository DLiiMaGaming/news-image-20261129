"""news-image-20261129 — drawing source, dijalankan lokal saja.

This file is the drawing source for the entry image: it renders the
newspaper front page with PIL (Pillow, no network, no randomness) and
is run LOCALLY ONLY, never on the grader — the grader has no Pillow
installed. The rendered entry.png is committed to the repo, and
main.py (stdlib-only) copies it to the output directory at run time.

Draws a newspaper front page: masthead with the date, six verified
stories of Sunday 29 November 2026 in a 2x3 grid with flat pictograms,
and a ticker of further stories. Writes $MAKEFUN_OUTPUT_DIR/entry.png
(1024x1024 PNG). Deterministic: two runs, same bytes.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 230)
CARD = (255, 253, 246)
INK = (25, 25, 25)
GREY = (90, 86, 76)
NAVY = (31, 58, 95)
RED = (160, 31, 38)
GOLD = (178, 134, 42)
GREEN = (46, 107, 52)
MAROON = (96, 42, 42)
AMBER = (138, 90, 24)
TEAL = (24, 96, 96)

DJVU_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
DJVU_SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
DJVU_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DJVU_SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt_path, sizes, max_w, max_lines):
    for size in sizes:
        fnt = font(fnt_path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
    fnt = font(fnt_path, sizes[-1])
    return fnt, wrap(draw, text, fnt, max_w)[:max_lines]


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def pict_ballot(d, x, y, s):
    # Ballot box with a checked slip and red-yellow stripes.
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=(232, 222, 196))
    bx, by, bw, bh = x + 26, y + 52, 68, 48
    d.rectangle([bx, by, bx + bw, by + bh], fill=NAVY)
    d.rectangle([bx, by, bx + bw, by + 10], fill=RED)
    d.rectangle([bx, by + 10, bx + bw, by + 18], fill=(232, 178, 44))
    d.rectangle([bx + 8, by + 22, bx + bw - 8, by + 26], fill=(255, 255, 255))
    # slip sticking out of the slot
    d.polygon([(bx + 14, by - 26), (bx + 52, by - 26), (bx + 52, by + 4),
               (bx + 14, by + 4)], fill=(255, 255, 255),
              outline=(120, 120, 120))
    d.line([(bx + 20, by - 12), (bx + 28, by - 4), (bx + 44, by - 20)],
           fill=RED, width=5)


def pict_kremlin(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=(220, 228, 238))
    # tower
    d.rectangle([x + 38, y + 48, x + 82, y + 100], fill=RED)
    for i in range(4):
        d.rectangle([x + 38 + i * 12, y + 40, x + 46 + i * 12, y + 48],
                    fill=RED)
    # onion dome
    d.ellipse([x + 44, y + 14, x + 76, y + 46], fill=GOLD)
    d.polygon([(x + 60, y + 2), (x + 66, y + 16), (x + 54, y + 16)],
              fill=GOLD)
    d.line([x + 60, y + 2, x + 60, y - 4], fill=INK, width=2)
    # wall
    d.rectangle([x + 14, y + 78, x + 38, y + 100], fill=(120, 60, 55))
    d.rectangle([x + 82, y + 78, x + 106, y + 100], fill=(120, 60, 55))
    # small US flag
    d.rectangle([x + 14, y + 16, x + 34, y + 30], fill=(255, 255, 255),
                outline=NAVY)
    d.rectangle([x + 14, y + 16, x + 34, y + 21], fill=RED)
    d.rectangle([x + 14, y + 24, x + 34, y + 26], fill=RED)
    d.rectangle([x + 14, y + 16, x + 22, y + 23], fill=NAVY)


def pict_rings(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=(238, 226, 222))
    d.ellipse([x + 24, y + 44, x + 68, y + 88], outline=GOLD, width=8)
    d.ellipse([x + 52, y + 44, x + 96, y + 88], outline=(150, 108, 32),
              width=8)
    # small dark burst above the rings
    starburst(d, x + 60, y + 26, 12, 5, 8, MAROON)


def pict_school(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=(238, 230, 210))
    # schoolhouse
    d.rectangle([x + 22, y + 52, x + 82, y + 96], fill=(210, 190, 150))
    d.polygon([(x + 16, y + 52), (x + 52, y + 28), (x + 88, y + 52)],
              fill=AMBER)
    d.rectangle([x + 46, y + 74, x + 58, y + 96], fill=(90, 60, 30))
    d.rectangle([x + 28, y + 60, x + 38, y + 70], fill=(255, 255, 255))
    d.rectangle([x + 66, y + 60, x + 76, y + 70], fill=(255, 255, 255))
    # blast starburst
    starburst(d, x + 92, y + 26, 16, 7, 10, (220, 120, 30))


def pict_bag(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=(224, 238, 226))
    # shopping bag
    d.polygon([(x + 34, y + 44), (x + 86, y + 44), (x + 92, y + 98),
               (x + 28, y + 98)], fill=GREEN)
    d.arc([x + 44, y + 26, x + 76, y + 56], start=180, end=360,
          fill=INK, width=5)
    d.text((x + 60, y + 66), "$", font=font(DJVU_SANS_BOLD, 34),
           fill=(255, 255, 255), anchor="mm")


def pict_cross(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=(228, 236, 238))
    d.rectangle([x + 50, y + 26, x + 70, y + 94], fill=RED)
    d.rectangle([x + 28, y + 48, x + 92, y + 72], fill=RED)
    d.ellipse([x + 16, y + 16, x + 104, y + 104], outline=TEAL, width=3)


STORIES = [
    ("SPAIN", "Spain's snap vote", RED, pict_ballot,
     "Polls put the right ahead: PP ~32%, PSOE ~31%, Vox ~17%. "
     "A PP-Vox majority would end Sanchez's eight years in office."),
    ("UKRAINE", "US envoys meet Putin", NAVY, pict_kremlin,
     "Kushner and Witkoff hold Ukraine peace talks in Moscow; "
     "Europeans will join the next round, with a big prisoner swap planned."),
    ("MYANMAR", "Airstrike hits a wedding", MAROON, pict_rings,
     "At least 21 killed, five of them children, as the military "
     "bombs a wedding reception in Moe Bye, Shan state."),
    ("AFGHANISTAN", "Blast near Afghan school", AMBER, pict_school,
     "At least 10 killed and more than 110 wounded in an explosion "
     "near a school in Kunar province."),
    ("ECONOMY", "Record $13.1bn Black Friday", GREEN, pict_bag,
     "US online sales hit a record, up 11% on last year, "
     "as shoppers hunt deals; France slips into technical recession."),
    ("GAZA", "MSF staff killed", TEAL, pict_cross,
     "Israeli strikes in Gaza kill two Doctors Without Borders staff; "
     "the UN aid chief condemns the attack."),
]

TICKER = ("ALSO:  Taiwan local elections  •  Houthi missile over Riyadh "
          "intercepted  •  Macy's 100th parade  •  Peru military plane "
          "crash kills 8")


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28

    # --- masthead ---
    d.text((W // 2, 30), "THE WORLD IN ONE DAY",
           font=font(DJVU_SANS_BOLD, 21), fill=GREY, anchor="mt")
    d.text((W // 2, 62), "29 NOVEMBER 2026",
           font=font(DJVU_SERIF, 60), fill=INK, anchor="mt")
    d.text((W // 2, 122), "SUNDAY  —  SIX STORIES FROM AROUND THE GLOBE",
           font=font(DJVU_SANS, 18), fill=GREY, anchor="mt")
    d.line([(mx, 146), (W - mx, 146)], fill=INK, width=3)
    d.line([(mx, 152), (W - mx, 152)], fill=INK, width=1)

    # --- story grid: 2 cols x 3 rows ---
    gw, gh, gap = 478, 258, 14
    y0 = 166
    for i, (tag, head, color, pic, sub) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = mx + col * (gw + gap)
        y = y0 + row * (gh + gap)
        d.rounded_rectangle([x, y, x + gw, y + gh], radius=6,
                            fill=CARD, outline=(200, 192, 172), width=2)
        d.rectangle([x + 6, y + 6, x + gw - 6, y + 12], fill=color)
        pic(d, x + 14, y + 26, 120)
        # tag + headline
        tx = x + 148
        d.text((tx, y + 30), tag, font=font(DJVU_SANS_BOLD, 16),
               fill=color)
        hf, hlines = fit_lines(d, head, DJVU_SERIF, [28, 26, 24],
                               gw - 162, 2)
        hy = y + 52
        for ln in hlines:
            d.text((tx, hy), ln, font=hf, fill=INK)
            hy += hf.size + 2
        # sub text, full width under the icon
        sf, slines = fit_lines(d, sub, DJVU_SANS, [19, 18, 17],
                               gw - 28, 4)
        sy = y + 158
        for ln in slines:
            d.text((x + 14, sy), ln, font=sf, fill=(45, 45, 45))
            sy += sf.size + 5

    # --- ticker ---
    ty = 962
    d.rectangle([mx, ty, W - mx, ty + 44], fill=NAVY)
    tf = font(DJVU_SANS, 17)
    tlines = wrap(d, TICKER, tf, W - 2 * mx - 24)
    tyy = ty + 22 - (len(tlines) * 20) // 2
    for ln in tlines:
        d.text((W // 2, tyy), ln, font=tf, fill=(255, 255, 255),
               anchor="ma")
        tyy += 20
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = draw_page()
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
