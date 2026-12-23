#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Draws one square cartoon scene with Pillow at 2x and downsamples it:
a large orange tabby sits bolt upright, paws neatly together, eyes
sliding away from the tipped coffee mug beside it. Coffee paw prints
lead straight from the spill to the cat, which insists it saw nothing.
Writes /output/entry.png (1024x1024).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor
W = H = 1024

INK = (58, 38, 28)
WALL_TOP = (250, 226, 188)
WALL_BOT = (244, 199, 148)
TABLE = (166, 106, 62)
TABLE_DARK = (140, 86, 48)
CAT = (242, 150, 66)
CAT_LIGHT = (253, 214, 166)
CAT_DARK = (205, 105, 38)
CREAM = (255, 243, 224)
PINK = (244, 140, 140)
COFFEE = (92, 52, 30)
COFFEE_LIGHT = (128, 78, 44)
MUG = (38, 128, 140)
MUG_DARK = (26, 96, 106)


def sc(points):
    return [(x * S, y * S) for x, y in points]


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def ellipse(d, xy, **kw):
    if "width" in kw:
        kw["width"] *= S
    d.ellipse(box(*xy), **kw)


def line(d, pts, fill, width=5):
    d.line(sc(pts), fill=fill, width=width * S, joint="curve")


def poly(d, pts, **kw):
    if "width" in kw:
        kw["width"] *= S
    d.polygon(sc(pts), **kw)


def arc(d, xy, start, end, fill, width=5):
    d.arc(box(*xy), start, end, fill=fill, width=width * S)


def blob(cx, cy, rx, ry, wobble, phase=0.0, n=48):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1.0 + wobble * math.sin(3 * t + phase) + 0.4 * wobble * math.sin(7 * t)
        pts.append((cx + rx * r * math.cos(t), cy + ry * r * math.sin(t)))
    return pts


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default(size=size * S)


def background(d):
    for y in range(0, 700, 4):
        t = y / 700
        col = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t)
                    for i in range(3))
        d.rectangle(box(0, y, W, y + 4), fill=col)
    # window with morning light, top right
    d.rounded_rectangle(box(742, 66, 958, 330), radius=18 * S,
                        fill=(255, 246, 214), outline=INK, width=7 * S)
    line(d, [(850, 66), (850, 330)], INK, 6)
    line(d, [(742, 198), (958, 198)], INK, 6)
    ellipse(d, (884, 96, 934, 146), fill=(255, 196, 64))
    # picture frame, top left: a very respectable cat portrait
    d.rounded_rectangle(box(64, 70, 252, 258), radius=10 * S,
                        fill=(255, 238, 210), outline=INK, width=7 * S)
    ellipse(d, (118, 128, 198, 208), fill=CAT, outline=INK, width=5)
    poly(d, [(124, 140), (116, 98), (152, 122)], fill=CAT, outline=INK, width=5)
    poly(d, [(192, 140), (200, 98), (164, 122)], fill=CAT, outline=INK, width=5)
    ellipse(d, (138, 158, 150, 172), fill=INK)
    ellipse(d, (166, 158, 178, 172), fill=INK)
    arc(d, (146, 176, 170, 196), 15, 165, INK, 4)
    # table
    d.rectangle(box(0, 700, W, H), fill=TABLE)
    line(d, [(0, 700), (W, 700)], INK, 7)
    for i, y in enumerate((782, 864, 946)):
        line(d, [(0, y), (W, y)], TABLE_DARK, 5)
    for x, y in ((140, 740), (520, 822), (880, 742), (300, 904), (700, 982)):
        arc(d, (x - 42, y - 12, x + 42, y + 12), 0, 180, TABLE_DARK, 4)


def paw_print(d, cx, cy, scale=1.0, angle=0.0):
    def rot(x, y):
        ca, sa = math.cos(angle), math.sin(angle)
        return (cx + (x * ca - y * sa) * scale,
                cy + (x * sa + y * ca) * scale)
    pad = [rot(16 * math.cos(t), 12 * math.sin(t))
           for t in [2 * math.pi * i / 24 for i in range(24)]]
    poly(d, pad, fill=COFFEE)
    for dx, dy in ((-20, -16), (-7, -24), (7, -24), (20, -16)):
        toe = [rot(dx + 6 * math.cos(t), dy + 8 * math.sin(t))
               for t in [2 * math.pi * i / 16 for i in range(16)]]
        poly(d, toe, fill=COFFEE)


def spill_and_mug(d):
    # coffee puddle spreading from the mug toward the viewer
    poly(d, blob(772, 842, 208, 76, 0.16, phase=1.2), fill=COFFEE)
    poly(d, blob(748, 830, 150, 50, 0.14, phase=3.0), fill=COFFEE_LIGHT)
    poly(d, blob(700, 818, 96, 30, 0.12, phase=0.4), fill=COFFEE)
    for x, y, r in ((512, 876, 13), (486, 902, 8), (952, 900, 11),
                    (972, 862, 7), (560, 922, 7)):
        ellipse(d, (x - r, y - r * 0.6, x + r, y + r * 0.6), fill=COFFEE)
    # evidence: coffee paw prints walking away from the spill to the cat
    paw_print(d, 664, 938, 0.95, angle=0.4)
    paw_print(d, 578, 962, 1.0, angle=0.25)
    paw_print(d, 498, 930, 0.9, angle=0.45)
    # tipped mug lying on its side, mouth facing the viewer-left
    body = [(648, 618), (858, 586), (884, 742), (668, 782)]
    poly(d, body, fill=MUG, outline=INK, width=8)
    # handle poking up behind the mug
    arc(d, (752, 560, 932, 740), -80, 80, MUG_DARK, 30)
    # stripe and heart on the mug body
    line(d, [(700, 612), (722, 772)], CREAM, 16)
    hx, hy = 792, 672
    ellipse(d, (hx - 30, hy - 26, hx - 2, hy + 6), fill=(238, 96, 96))
    ellipse(d, (hx + 2, hy - 26, hx + 30, hy + 6), fill=(238, 96, 96))
    poly(d, [(hx - 29, hy - 6), (hx + 29, hy - 6), (hx, hy + 34)],
         fill=(238, 96, 96))
    # open mouth of the mug: dark coffee still inside the rim
    ellipse(d, (596, 606, 716, 796), fill=CREAM, outline=INK, width=8)
    ellipse(d, (616, 626, 696, 776), fill=COFFEE)
    ellipse(d, (630, 648, 664, 706), fill=COFFEE_LIGHT)
    # last drips escaping the rim into the puddle
    line(d, [(640, 788), (636, 824)], COFFEE, 9)
    ellipse(d, (628, 820, 646, 840), fill=COFFEE)
    # steam curls: it happened seconds ago
    for x0 in (700, 790):
        pts = [(x0 + 20 * math.sin(t / 26.0), 560 - t) for t in range(0, 120, 8)]
        line(d, pts, (255, 252, 244), 9)


def cat(d):
    # tail curled around the base, tip twitching up
    tail = [(250, 862), (168, 872), (112, 838), (94, 772), (104, 716)]
    line(d, tail, CAT, 44)
    for x, y in ((112, 806), (100, 752)):
        line(d, [(x - 18, y + 10), (x + 20, y - 8)], CAT_DARK, 12)
    ellipse(d, (80, 684, 132, 736), fill=CAT_LIGHT, outline=INK, width=6)
    # haunches and upright torso: sitting like a statue of innocence
    ellipse(d, (196, 560, 540, 900), fill=CAT, outline=INK, width=8)
    ellipse(d, (258, 612, 478, 884), fill=CAT_LIGHT)
    # side stripes
    for y in (620, 676, 732):
        line(d, [(214, y), (268, y + 16)], CAT_DARK, 13)
        line(d, [(522, y), (468, y + 16)], CAT_DARK, 13)
    # front legs straight down, paws pressed neatly together
    for x0 in (292, 388):
        d.rounded_rectangle(box(x0, 668, x0 + 58, 884), radius=28 * S,
                            fill=CAT, outline=INK, width=7 * S)
    for x0 in (282, 380):
        ellipse(d, (x0, 848, x0 + 84, 902), fill=CAT_LIGHT,
                outline=INK, width=7)
        for dx in (28, 52):
            line(d, [(x0 + dx, 866), (x0 + dx, 890)], INK, 5)
    # one paw is suspiciously wet with coffee
    ellipse(d, (392, 858, 452, 894), fill=COFFEE)
    # ears, tall and alert
    poly(d, [(238, 330), (222, 168), (356, 252)], fill=CAT,
         outline=INK, width=8)
    poly(d, [(498, 330), (514, 168), (380, 252)], fill=CAT,
         outline=INK, width=8)
    poly(d, [(256, 300), (248, 210), (322, 258)], fill=PINK)
    poly(d, [(480, 300), (488, 210), (414, 258)], fill=PINK)
    # head
    ellipse(d, (206, 238, 530, 566), fill=CAT, outline=INK, width=8)
    # forehead stripes
    for x in (322, 368, 414):
        line(d, [(x, 262), (x, 316)], CAT_DARK, 13)
    # muzzle
    ellipse(d, (296, 440, 440, 548), fill=CREAM)
    # huge innocent eyes, pupils slid hard away from the mug (to the left)
    for cx in (300, 436):
        ellipse(d, (cx - 52, 348, cx + 52, 452), fill=(255, 255, 255),
                outline=INK, width=7)
        ellipse(d, (cx - 46, 368, cx + 2, 432), fill=(70, 140, 84))
        ellipse(d, (cx - 38, 382, cx - 8, 420), fill=INK)
        ellipse(d, (cx - 34, 384, cx - 20, 400), fill=(255, 255, 255))
    # raised brows: who, me?
    arc(d, (244, 306, 356, 362), 200, 330, INK, 9)
    arc(d, (380, 306, 492, 362), 210, 340, INK, 9)
    # nose and a tiny flat mouth
    poly(d, [(348, 468), (388, 468), (368, 492)], fill=(232, 110, 120),
         outline=INK, width=5)
    line(d, [(368, 492), (368, 506)], INK, 6)
    arc(d, (330, 492, 368, 522), 20, 120, INK, 6)
    arc(d, (368, 492, 406, 522), 60, 160, INK, 6)
    # whiskers, perfectly still
    for y0, y1 in ((462, 446), (482, 482), (502, 518)):
        line(d, [(300, y0), (196, y1)], INK, 5)
        line(d, [(436, y0), (540, y1)], INK, 5)
    # blush of a cat with nothing to hide
    ellipse(d, (232, 452, 292, 486), fill=(248, 170, 140))
    ellipse(d, (444, 452, 504, 486), fill=(248, 170, 140))


def caption(d):
    # one speech bubble: the official statement
    d.rounded_rectangle(box(524, 116, 732, 220), radius=34 * S,
                        fill=(255, 255, 255), outline=INK, width=7 * S)
    poly(d, [(580, 210), (540, 268), (624, 214)], fill=(255, 255, 255))
    line(d, [(580, 210), (540, 268)], INK, 7)
    line(d, [(540, 268), (624, 214)], INK, 7)
    f = font(37)
    d.text((628 * S, 168 * S), "I saw\nnothing.", font=f, fill=INK,
           anchor="mm", align="center", spacing=2 * S)


def main():
    img = Image.new("RGB", (W * S, H * S), WALL_TOP)
    d = ImageDraw.Draw(img)
    background(d)
    spill_and_mug(d)
    cat(d)
    caption(d)
    img = img.resize((W, H), Image.LANCZOS)
    assert img.size == (1024, 1024), f"unexpected size {img.size}"
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)
    size = os.path.getsize("/output/entry.png")
    assert size <= 1024 * 1024, f"entry.png is {size} bytes, over 1 MiB"
    print("wrote /output/entry.png", img.size, f"{size} bytes")


if __name__ == "__main__":
    main()
