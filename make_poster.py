#!/usr/bin/env python3
"""Build poster.png for the Doppio make.fun bounty entry.

Everything is drawn in-session with PIL: the illustration, the text, and the
official Doppio logo reproduced from the brief's SVG geometry
(circles + Outfit 700 wordmark, #3B2C56 -> #F3EEE9 on the dark background).
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
PLUM = (59, 44, 86)        # #3B2C56
PLUM_DARK = (38, 27, 58)
PLUM_LIGHT = (84, 62, 118)
CORAL = (240, 102, 74)     # #F0664A
PEACH = (244, 164, 126)    # #F4A47E
CREAM = (243, 238, 233)    # #F3EEE9
MUTED = (214, 203, 224)

OUTFIT = os.path.join(HERE, "Outfit-Bold.ttf")
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# ---------- background: vertical gradient + soft decorative circles ----------
img = Image.new("RGB", (W, H), PLUM_DARK)
d = ImageDraw.Draw(img, "RGBA")
for y in range(H):
    t = y / H
    r = int(PLUM_DARK[0] + (PLUM[0] - PLUM_DARK[0]) * t)
    g = int(PLUM_DARK[1] + (PLUM[1] - PLUM_DARK[1]) * t)
    b = int(PLUM_DARK[2] + (PLUM[2] - PLUM_DARK[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# soft glow blobs
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-260, 950, 420, 1630], fill=CORAL + (26,))
gd.ellipse([760, -160, 1340, 420], fill=PEACH + (30,))
gd.ellipse([820, 1080, 1240, 1500], fill=PLUM_LIGHT + (60,))
img = Image.alpha_composite(img.convert("RGBA"), glow)
d = ImageDraw.Draw(img)

# ---------- official Doppio logo, exact SVG geometry, dark-bg colours ----------
# SVG viewBox 0 0 330 100; scale 2.4 -> 792 x 240, centred at top.
def draw_logo(draw, ox, oy, s):
    # first circle (dark-bg variant: #F3EEE9)
    draw.ellipse([ox + (42 - 26) * s, oy + (46 - 26) * s,
                  ox + (42 + 26) * s, oy + (46 + 26) * s], fill=CREAM)
    # coral circle
    draw.ellipse([ox + (62 - 22) * s, oy + (58 - 22) * s,
                  ox + (62 + 22) * s, oy + (58 + 22) * s], fill=CORAL)
    # peach overlap clipped to the first circle: paste the peach circle
    # through a mask shaped as circle 1, so only the intersection shows.
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([ox + (62 - 22) * s, oy + (58 - 22) * s,
                ox + (62 + 22) * s, oy + (58 + 22) * s], fill=PEACH + (255,))
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([ox + (42 - 26) * s, oy + (46 - 26) * s,
                ox + (42 + 26) * s, oy + (46 + 26) * s], fill=255)
    base = img.convert("RGBA")
    blank = Image.new("RGBA", img.size, (0, 0, 0, 0))
    base = Image.alpha_composite(base, Image.composite(layer, blank, mask))
    return base

S = 2.4
LOGO_W, LOGO_H = int(330 * S), int(100 * S)
LX, LY = (W - LOGO_W) // 2, 78
img = draw_logo(d, LX, LY, S)
d = ImageDraw.Draw(img)
# wordmark: "Dop" + "p" (coral) + "io", Outfit 700, size 50*s, baseline y=68*s
fs = int(50 * S)
f_logo = font(OUTFIT, fs)
tx, ty = LX + int(100 * S), LY + int(68 * S)
d.text((tx, ty), "Dop", font=f_logo, fill=CREAM, anchor="ls")
w_dop = d.textlength("Dop", font=f_logo)
d.text((tx + w_dop, ty), "p", font=f_logo, fill=CORAL, anchor="ls")
w_p = d.textlength("p", font=f_logo)
d.text((tx + w_dop + w_p, ty), "io", font=f_logo, fill=CREAM, anchor="ls")

# ---------- headline ----------
f_head = font(OUTFIT, 92)
f_head2 = font(OUTFIT, 92)
y = 400
d.text((W // 2, y), "Every word.", font=f_head, fill=CREAM, anchor="ma")
d.text((W // 2, y + 100), "Noted.", font=f_head2, fill=PEACH, anchor="ma")

f_sub = font(DEJAVU, 40)
d.text((W // 2, y + 225), "AI note taker for meetings, classes & calls",
       font=f_sub, fill=MUTED, anchor="ma")

# ---------- illustration: meeting window with sound waves -> notes card ----------
# Meeting window card
cx0, cy0, cx1, cy1 = 140, 690, 940, 890
d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=36, fill=(255, 255, 255, 14),
                    outline=PEACH, width=3)
# three speaker dots
for i, col in enumerate([CORAL, PEACH, CREAM]):
    x = cx0 + 60 + i * 64
    d.ellipse([x, cy0 + 28, x + 34, cy0 + 62], fill=col)
# sound-wave bars
bars = [26, 48, 70, 92, 70, 48, 26, 58, 84, 60, 38, 66]
bx = cx0 + 60
for i, bh in enumerate(bars):
    x0 = bx + i * 58
    d.rounded_rectangle([x0, cy0 + 100 - bh // 2, x0 + 30, cy0 + 100 + bh // 2],
                        radius=15, fill=CORAL if i % 3 == 0 else PEACH)
# language chips inside the window
f_chip = font(DEJAVU_B, 28)
d.rounded_rectangle([cx0 + 55, cy0 + 152, cx0 + 345, cy0 + 192], radius=20, fill=PEACH)
d.text((cx0 + 200, cy0 + 172), "Bangla + English", font=f_chip, fill=PLUM_DARK, anchor="mm")
d.rounded_rectangle([cx0 + 365, cy0 + 152, cx0 + 615, cy0 + 192], radius=20,
                    fill=PLUM_DARK)
d.text((cx0 + 490, cy0 + 172), "60+ languages", font=f_chip, fill=CREAM, anchor="mm")

# notes card to the right, below the window
nx0, ny0, nx1, ny1 = 600, 930, 960, 1150
d.rounded_rectangle([nx0, ny0, nx1, ny1], radius=28, fill=CREAM)
f_note = font(DEJAVU_B, 30)
d.text((nx0 + 28, ny0 + 30), "Summary", font=f_note, fill=PLUM)
f_line = font(DEJAVU, 26)
for j, txt in enumerate(["Action items", "Speaker labels", "Ask Doppio"]):
    yy = ny0 + 88 + j * 48
    d.ellipse([nx0 + 30, yy, nx0 + 54, yy + 24], outline=CORAL, width=4)
    d.line([nx0 + 34, yy + 12, nx0 + 40, yy + 20, nx0 + 52, yy + 4], fill=CORAL, width=4)
    d.text((nx0 + 70, yy + 12), txt, font=f_line, fill=PLUM, anchor="lm")

# ---------- fact bullets, left column ----------
f_b = font(DEJAVU_B, 32)
f_b2 = font(DEJAVU, 32)
facts = [
    ("No bot joins", "your meeting"),
    ("Audio never stored", ""),
    ("Summary right after", "the meeting"),
]
yy = 940
for title, rest in facts:
    d.ellipse([140, yy + 6, 168, yy + 34], fill=CORAL)
    d.text((190, yy + 20), title, font=f_b, fill=CREAM, anchor="lm")
    if rest:
        d.text((190, yy + 62), rest, font=f_b2, fill=MUTED, anchor="lm")
        yy += 95
    else:
        yy += 95

# ---------- CTA footer ----------
d.rounded_rectangle([140, 1215, 940, 1305], radius=45, fill=CORAL)
f_cta = font(OUTFIT, 44)
d.text((540, 1260), "Try free: heydoppio.com", font=f_cta, fill=(255, 255, 255), anchor="mm")

img.convert("RGB").save(os.path.join(HERE, "poster.png"))
print("saved poster.png", img.size)
