#!/usr/bin/env python3
"""Draw the news-image-20261129 entry as a newspaper front page for
Sunday 29 November 2026. The picture is 1024x1024 and under 1 MiB.

Layout, top to bottom: a navy masthead naming the day; a lead card for the
Spain snap election with a ballot-box icon; a 2x2 grid of cards (Taiwan,
Myanmar, tech, tennis); a navy footer with two smaller stories. Every fact
was verified on 29 Nov 2026 against Reuters, AP, AFP, BBC and others —
see SOURCES.md for the reporting behind each headline.

Run: python3 draw.py  (writes entry.png next to this file, deterministically)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (11, 31, 58)
GOLD = (232, 184, 75)
RED = (178, 34, 34)
INK = (20, 20, 20)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (200, 192, 175)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap_text(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(x, y, lines, fnt, color, leading=None):
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y

# ---------- masthead: title block ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 14), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 76), "SUNDAY  29  NOVEMBER  2026", font=SANS_B(28), fill=GOLD, anchor="ma")
d.rectangle([0, 118, W, 124], fill=GOLD)

# ---------- lead story: Spain goes to the polls ----------
d.rectangle([24, 140, W - 24, 428], fill=CARD, outline=LINE, width=2)
# ballot-box icon at the right of the lead card
bx, by = 806, 168
d.rectangle([bx, by + 40, bx + 140, by + 140], fill=(235, 230, 218), outline=NAVY, width=3)
d.rectangle([bx + 18, by + 40, bx + 122, by + 58], fill=NAVY)
d.rectangle([bx + 52, by + 86, bx + 88, by + 118], fill=RED)
d.line([bx + 30, by + 20, bx + 62, by + 62], fill=RED, width=6)
d.line([bx + 62, by + 62, bx + 96, by + 8], fill=RED, width=6)
# '350 seats' caption, set 12px under the icon's bottom edge
d.text((bx + 70, by + 152), "350 seats", font=SANS_B(24), fill=NAVY, anchor="ma")

x = 48
y = 158
d.text((x, y), "SPAIN  ·  SNAP ELECTION", font=SANS_B(22), fill=RED)
y = 192
y = draw_lines(x, y, wrap_text("Spain votes — far right eyes first place in government since Franco", SERIF_B(38), 720), SERIF_B(38), INK)
y += 8
draw_lines(x, y, wrap_text("Polls point to a conservative win, but the People's Party would need Vox to govern; 176 of 350 seats for a majority.", SANS(23), 720), SANS(23), GREY)

# ---------- 2x2 grid of story cards ----------
story_cards = [
    ("TAIWAN", "Ruling DPP doubles its local seats to 10 of 22",
     "KMT keeps Taipei; Taichung flips to the DPP.", "bars"),
    ("MYANMAR", "Airstrikes kill at least 30 at a wedding and a market",
     "Witnesses blame the military; toll follows a school bombing.", "flame"),
    ("TECH", "OpenAI countersues Apple over hardware secrets",
     "Accuses Apple of stealing files and pressuring suppliers.", "scales"),
    ("SPORT  ·  TENNIS", "Davis Cup final tonight: Italy v Spain",
     "Spain beat Britain 2-0; Alcaraz stars in the semi-final.", "ball"),
]
ox, oy, cw, ch, gap = 24, 446, 478, 238, 20
for i, (kick, head, sub, icon) in enumerate(story_cards):
    cx = ox + (i % 2) * (cw + gap)
    cy = oy + (i // 2) * (ch + gap)
    d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=LINE, width=2)
    # icon square at the card's top-left corner
    ix, iy, iw, ih = cx + 14, cy + 14, 92, 92
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(235, 230, 218), outline=LINE, width=1)
    if icon == "flame":
        d.polygon([(ix + 46, iy + 12), (ix + 78, iy + 52), (ix + 66, iy + 80), (ix + 26, iy + 80), (ix + 14, iy + 52)], fill=(230, 90, 20))
        d.polygon([(ix + 46, iy + 40), (ix + 62, iy + 62), (ix + 56, iy + 80), (ix + 36, iy + 80), (ix + 30, iy + 62)], fill=(245, 200, 40))
    elif icon == "bars":
        d.rectangle([ix + 16, iy + 52, ix + 34, iy + 80], fill=NAVY)
        d.rectangle([ix + 40, iy + 38, ix + 58, iy + 80], fill=NAVY)
        d.rectangle([ix + 64, iy + 22, ix + 82, iy + 80], fill=GOLD)
        d.text((ix + 46, iy + 2), "10/22", font=SANS_B(18), fill=RED, anchor="ma")
    elif icon == "scales":
        d.line([ix + 46, iy + 14, ix + 46, iy + 78], fill=NAVY, width=4)
        d.line([ix + 16, iy + 22, ix + 76, iy + 22], fill=NAVY, width=4)
        d.polygon([(ix + 16, iy + 22), (ix + 6, iy + 46), (ix + 26, iy + 46)], fill=RED)
        d.polygon([(ix + 76, iy + 22), (ix + 66, iy + 46), (ix + 86, iy + 46)], fill=RED)
        d.rectangle([ix + 30, iy + 78, ix + 62, iy + 84], fill=NAVY)
    elif icon == "ball":
        d.ellipse([ix + 10, iy + 10, ix + 82, iy + 82], fill=(190, 220, 60), outline=(120, 150, 30), width=3)
        d.arc([ix + 22, iy + 6, ix + 58, iy + 86], 300, 60, fill=(255, 255, 255), width=4)
        d.arc([ix + 34, iy + 6, ix + 70, iy + 86], 120, 240, fill=(255, 255, 255), width=4)
    tx = cx + 120
    d.text((tx, cy + 16), kick, font=SANS_B(19), fill=RED)
    draw_lines(tx, cy + 44, wrap_text(head, SERIF_B(27), cw - 134), SERIF_B(27), INK)
    # deck line, pinned near the card's foot
    draw_lines(tx, cy + 168, wrap_text(sub, SANS(19), cw - 134), SANS(19), GREY)

# ---------- footer: smaller stories + sources ----------
d.rectangle([0, 950, W, H], fill=NAVY)
d.text((W // 2, 962), "Beach Boys co-founder Mike Love dies at 85  ·  Chess: Gukesh–Sindarov 2–2, Game 5 today",
       font=SANS(19), fill=(220, 220, 220), anchor="ma")
d.text((W // 2, 990), "Sources: Reuters · AP · AFP · BBC  —  make.fun, one day's news in one image",
       font=SANS(17), fill=GOLD, anchor="ma")

img.save("entry.png", "PNG", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
