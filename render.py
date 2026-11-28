#!/usr/bin/env python3
"""Render the 28 November 2026 world-news image (1024x1024 PNG).

Original artwork drawn with Pillow primitives: a newspaper front page with
eight verified stories from Saturday 28 November 2026, each with its own
simple drawn scene, plus a footer strip of three more stories.
Run:  python3 render.py   -> writes entry.png next to this file.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 28, 44)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 116, 110)
WHITE = (255, 255, 255)
GREY = (90, 96, 108)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(d, x, y, max_w, lines, fnt, fill, leading=None):
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


# ---------------- scene icons (each drawn in a 150x150 box) ----------------

def icon_taiwan(d, x, y):
    # ballot box with a voting slip
    d.rectangle([x + 25, y + 70, x + 125, y + 135], fill=(30, 58, 95),
                outline=INK, width=3)
    d.polygon([(x + 25, y + 70), (x + 45, y + 48), (x + 145, y + 48),
               (x + 125, y + 70)], fill=(46, 84, 134), outline=INK)
    d.rectangle([x + 62, y + 52, x + 88, y + 62], fill=INK)
    d.polygon([(x + 55, y + 45), (x + 95, y + 30), (x + 105, y + 55),
               (x + 65, y + 68)], fill=WHITE, outline=INK)
    d.line([x + 66, y + 52, x + 76, y + 62, x + 96, y + 38], fill=RED, width=5)
    d.ellipse([x + 118, y + 8, x + 142, y + 32], fill=RED)
    d.text((x + 124, y + 12), "T", font=font(FB, 16), fill=WHITE)


def icon_blast(d, x, y):
    # schoolhouse with an orange blast burst above it
    d.rectangle([x + 30, y + 95, x + 120, y + 135], fill=(196, 120, 60),
                outline=INK, width=3)
    d.polygon([(x + 22, y + 95), (x + 75, y + 62), (x + 128, y + 95)],
              fill=(150, 60, 40), outline=INK)
    d.rectangle([x + 65, y + 112, x + 85, y + 135], fill=INK)
    cx, cy = x + 75, y + 42
    pts = []
    for i in range(16):
        r = 34 if i % 2 == 0 else 16
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 126, 32), outline=(150, 60, 20))
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 214, 64))


def icon_drones(d, x, y):
    # night sky, three small drones and a shield
    d.rectangle([x, y, x + 150, y + 150], fill=(24, 40, 72))
    for sx, sy in [(28, 30), (95, 22), (62, 62)]:
        d.ellipse([x + sx - 4, y + sy - 4, x + sx + 4, y + sy + 4], fill=WHITE)
        d.line([x + sx - 12, y + sy, x + sx + 12, y + sy], fill=WHITE, width=2)
        d.line([x + sx, y + sy - 8, x + sx, y + sy + 8], fill=WHITE, width=2)
    d.line([x + 20, y + 120, x + 130, y + 120], fill=(120, 150, 200), width=3)
    d.polygon([(x + 75, y + 88), (x + 108, y + 100), (x + 108, y + 122),
               (x + 75, y + 138), (x + 42, y + 122), (x + 42, y + 100)],
              fill=(201, 162, 39), outline=INK)
    d.text((x + 54, y + 106), "1,246", font=font(FB, 14), fill=INK)


def icon_ship(d, x, y):
    # tanker on waves with a missile streak overhead
    d.rectangle([x, y, x + 150, y + 150], fill=(176, 216, 230))
    d.polygon([(x + 18, y + 92), (x + 132, y + 92), (x + 118, y + 118),
               (x + 32, y + 118)], fill=(90, 40, 40), outline=INK, width=2)
    d.rectangle([x + 55, y + 68, x + 95, y + 92], fill=(120, 60, 50),
                outline=INK, width=2)
    d.rectangle([x + 68, y + 52, x + 78, y + 68], fill=(120, 60, 50),
                outline=INK, width=2)
    for wy in (126, 138):
        d.arc([x + 5, y + wy - 8, x + 45, y + wy + 8], 0, 180,
              fill=(30, 80, 120), width=3)
        d.arc([x + 55, y + wy - 8, x + 95, y + wy + 8], 0, 180,
              fill=(30, 80, 120), width=3)
        d.arc([x + 105, y + wy - 8, x + 145, y + wy + 8], 0, 180,
              fill=(30, 80, 120), width=3)
    d.line([x + 18, y + 26, x + 132, y + 14], fill=RED, width=4)
    d.polygon([(x + 132, y + 14), (x + 118, y + 8), (x + 118, y + 20)],
              fill=RED)


def icon_parliament(d, x, y):
    # parliament dome with a rising sun
    d.ellipse([x + 100, y + 12, x + 142, y + 54], fill=(255, 190, 60))
    d.rectangle([x + 28, y + 105, x + 122, y + 135], fill=(200, 200, 205),
                outline=INK, width=3)
    d.rectangle([x + 38, y + 82, x + 112, y + 105], fill=(220, 220, 225),
                outline=INK, width=3)
    d.pieslice([x + 55, y + 52, x + 95, y + 92], 180, 360, fill=(70, 110, 150),
               outline=INK, width=3)
    for cx in (48, 70, 92, 112):
        d.rectangle([x + cx - 4, y + 88, x + cx + 4, y + 105], fill=INK)
    d.rectangle([x + 68, y + 118, x + 82, y + 135], fill=INK)


def icon_gavel(d, x, y):
    # scales of justice on the left, gavel on the right
    d.line([x + 30, y + 22, x + 30, y + 108], fill=INK, width=4)
    d.line([x + 12, y + 32, x + 48, y + 32], fill=INK, width=4)
    d.line([x + 12, y + 32, x + 12, y + 52], fill=INK, width=2)
    d.line([x + 48, y + 32, x + 48, y + 52], fill=INK, width=2)
    d.pieslice([x + 2, y + 50, x + 22, y + 64], 0, 180, fill=GOLD, outline=INK)
    d.pieslice([x + 38, y + 50, x + 58, y + 64], 0, 180, fill=GOLD, outline=INK)
    d.rectangle([x + 18, y + 112, x + 42, y + 120], fill=(150, 150, 155),
                outline=INK, width=2)
    d.line([x + 62, y + 118, x + 122, y + 58], fill=(120, 72, 20), width=10)
    d.rectangle([x + 104, y + 30, x + 138, y + 62], fill=(90, 55, 15),
                outline=INK, width=3)
    d.rectangle([x + 84, y + 122, x + 128, y + 132], fill=(150, 150, 155),
                outline=INK, width=2)


def icon_eu(d, x, y):
    # circle of gold stars on blue, with a crack
    d.rectangle([x, y, x + 150, y + 150], fill=(0, 51, 153))
    cx, cy, r = x + 75, y + 78, 48
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        star = []
        for j in range(10):
            rr = 9 if j % 2 == 0 else 4
            aa = -math.pi / 2 + j * math.pi / 5
            star.append((sx + rr * math.cos(aa), sy + rr * math.sin(aa)))
        d.polygon(star, fill=(255, 204, 0))
    d.line([x + 62, y + 18, x + 78, y + 48, x + 66, y + 78, x + 84, y + 108,
            x + 70, y + 140], fill=WHITE, width=4)


def icon_skate(d, x, y):
    # ice skate: boot shaft, foot, blade, with a gold medal
    d.rectangle([x, y, x + 150, y + 150], fill=(210, 232, 245))
    d.polygon([(x + 38, y + 30), (x + 66, y + 30), (x + 66, y + 78),
               (x + 118, y + 78), (x + 118, y + 100), (x + 38, y + 100)],
              fill=(30, 60, 110), outline=INK, width=3)
    d.polygon([(x + 66, y + 30), (x + 82, y + 18), (x + 82, y + 78),
               (x + 66, y + 78)], fill=(46, 84, 134), outline=INK, width=2)
    d.line([x + 30, y + 112, x + 126, y + 112], fill=(180, 190, 200), width=6)
    d.line([x + 30, y + 112, x + 126, y + 112], fill=INK, width=2)
    for lx in (48, 72, 96):
        d.line([x + lx, y + 100, x + lx, y + 112], fill=INK, width=3)
    d.ellipse([x + 108, y + 12, x + 136, y + 40], fill=GOLD, outline=INK)
    d.text((x + 117, y + 18), "1", font=font(FB, 16), fill=INK)
    d.text((x + 8, y + 122), "305.31", font=font(FB, 20), fill=INK)


def icon_thumb(icon, accent_bg=None):
    """Draw one icon into a 150x150 tile, then shrink it to 118x118."""
    tile = Image.new("RGB", (150, 150), WHITE)
    td = ImageDraw.Draw(tile)
    icon(td, 0, 0)
    return tile.resize((118, 118), Image.LANCZOS)


STORIES = [
    ("TAIWAN  •  POLITICS", "Taiwan votes under China's gaze",
     "KMT holds Taipei and New Taipei as China sends 33 warplanes and 8 warships around the island.",
     icon_taiwan, (30, 58, 95)),
    ("AFGHANISTAN  •  DISASTER", "Blast beside Afghan school kills 7",
     "An explosives depot blows up beside a school in Kunar, killing 7 and wounding 90+, most of them students.",
     icon_blast, (178, 34, 34)),
    ("UKRAINE  •  CONFLICT", "Record drone night over Russia",
     "Moscow claims 1,246 Ukrainian drones downed overnight; 9 killed in Ukraine as Russia fires 162.",
     icon_drones, (24, 40, 72)),
    ("THE GULF  •  CONFLICT", "US disables ship at Iran blockade",
     "US forces disable the tanker Pacific Archer in the Gulf of Oman; a Houthi missile aimed at Riyadh is shot down.",
     icon_ship, (14, 116, 110)),
    ("AUSTRALIA  •  POLITICS", "Victoria swings after 12 years",
     "Conservatives win a landslide in Victoria, ending 12 years of Labor; Jess Wilson is set to become premier.",
     icon_parliament, (14, 116, 110)),
    ("KENYA  •  JUSTICE", "Cult leader guilty over 123 deaths",
     "A Mombasa court convicts doomsday pastor Paul Mackenzie over the deaths of 123 followers in Shakahola forest.",
     icon_gavel, (120, 72, 20)),
    ("EUROPE  •  POLITICS", "EU summit ends with no budget deal",
     "EU leaders leave Brussels early with no 2028–2034 budget deal and no €45bn loan for Ukraine.",
     icon_eu, (0, 51, 153)),
    ("SPORT  •  FIGURE SKATING", "Malinin wins NHK Trophy",
     "Ilia Malinin wins the NHK Trophy in Tokyo with 305.31, a day after his world-record short program of 114.81.",
     icon_skate, (30, 60, 110)),
]

FOOTER = ("ALSO ON 28 NOVEMBER:  OpenAI countersues Apple  •  "
          "Myanmar wedding airstrike kills ~20  •  "
          "Peru helicopter crash kills 8")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.line([0, 148, W, 148], fill=GOLD, width=4)
    d.text((24, 14), "THE WORLD IN ONE DAY", font=font(FS, 58), fill=WHITE)
    d.text((24, 84), "SATURDAY  28  NOVEMBER  2026",
           font=font(FB, 34), fill=GOLD)
    d.text((24, 122), "Eight stories from around the globe — as reported on 28 November 2026",
           font=font(FR, 19), fill=(200, 210, 225))

    # grid: 2 cols x 4 rows
    mx, my, gap = 12, 160, 8
    pw = (W - 2 * mx - gap) // 2
    ph = 196
    for i, (kicker, head, cap, icon, accent) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = mx + col * (pw + gap)
        y = my + row * (ph + gap)
        d.rectangle([x, y, x + pw, y + ph], fill=WHITE, outline=(200, 196, 186),
                    width=2)
        d.rectangle([x, y, x + pw, y + 5], fill=accent)
        ix, iy = x + 10, y + 16
        img.paste(icon_thumb(icon), (ix, y + 40))
        tx = x + 140
        tw = pw - 140 - 12
        d.text((tx, y + 14), kicker, font=font(FB, 15), fill=accent)
        hl = wrap(d, head, font(FB, 27), tw)
        yy = draw_text_block(d, tx, y + 38, tw, hl[:2], font(FB, 27), INK, 32)
        cl = wrap(d, cap, font(FR, 17), tw)
        draw_text_block(d, tx, yy + 6, tw, cl[:3], font(FR, 17), (60, 66, 78), 21)

    # footer strip (auto-fit the single line)
    fy = H - 56
    d.rectangle([0, fy, W, H], fill=NAVY)
    fsize = 17
    while fsize > 10 and d.textlength(FOOTER, font=font(FB, fsize)) > W - 48:
        fsize -= 1
    d.text((24, fy + 28 - fsize // 2), FOOTER, font=font(FB, fsize), fill=WHITE)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
