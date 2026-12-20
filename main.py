#!/usr/bin/env python3
"""Wordless comedy picture: the world's worst guard dog helps a raccoon raid snacks.

Draws one original 1024x1024 cartoon PNG (entry.png) into MAKEFUN_OUTPUT_DIR.
No text or lettering anywhere in the image. Deterministic, Pillow only.
"""
import math
import os

from PIL import Image, ImageDraw

W = H = 1024
INK = (74, 44, 32)          # warm dark-brown outline
CREAM = (255, 243, 219)


def ell(d, box, fill, outline=INK, width=7):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rrect(d, box, rad, fill, outline=INK, width=7):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def line(d, pts, fill=INK, width=8):
    d.line(pts, fill=fill, width=width, joint="curve")


def poly(d, pts, fill, outline=INK, width=7):
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def heart(d, cx, cy, s, fill=(244, 96, 120)):
    d.ellipse([cx - s, cy - s * 0.75, cx, cy + s * 0.25], fill=fill)
    d.ellipse([cx, cy - s * 0.75, cx + s, cy + s * 0.25], fill=fill)
    d.polygon([(cx - s * 0.92, cy - s * 0.05), (cx + s * 0.92, cy - s * 0.05),
               (cx, cy + s * 1.05)], fill=fill)


def sparkle(d, cx, cy, s, fill=(255, 205, 66)):
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i
        r = s if i % 2 == 0 else s * 0.36
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=fill)


def cookie(d, cx, cy, r, rot=0.0):
    ell(d, [cx - r, cy - r, cx + r, cy + r], (222, 160, 92), width=6)
    for dx, dy in [(-0.4, -0.25), (0.35, -0.45), (0.05, 0.15), (-0.45, 0.4), (0.5, 0.35)]:
        ca, sa = math.cos(rot), math.sin(rot)
        x = cx + r * (dx * ca - dy * sa)
        y = cy + r * (dx * sa + dy * ca)
        d.ellipse([x - r * 0.16, y - r * 0.16, x + r * 0.16, y + r * 0.16],
                  fill=(96, 54, 32))


def draw():
    img = Image.new("RGB", (W, H), (255, 232, 194))
    d = ImageDraw.Draw(img, "RGBA")

    # ---------- kitchen backdrop ----------
    d.rectangle([0, 0, W, 760], fill=(255, 232, 194))          # warm wall
    for x in range(0, W, 128):                                   # faint wall stripes
        d.rectangle([x, 0, x + 58, 760], fill=(255, 224, 176))
    d.rectangle([0, 742, W, 768], fill=(214, 154, 102))          # skirting
    d.rectangle([0, 768, W, H], fill=(196, 128, 84))             # floor
    for i in range(9):                                           # floor boards
        y = 768 + i * 32
        line(d, [(0, y), (W, y)], fill=(168, 104, 66), width=4)
    for i in range(7):
        x = i * 170 + 40
        line(d, [(x, 768), (x - 70, H)], fill=(168, 104, 66), width=4)
    ell(d, [60, 880, 620, 1010], (226, 110, 96), width=6)        # rug
    ell(d, [120, 905, 560, 985], (244, 160, 110), outline=(226, 110, 96), width=5)

    # night window, top left
    rrect(d, [56, 56, 330, 330], 22, (43, 58, 110), width=10)
    line(d, [(193, 60), (193, 326)], width=9)
    line(d, [(60, 193), (326, 193)], width=9)
    ell(d, [228, 84, 304, 160], (255, 240, 180), outline=None, width=1)   # moon
    ell(d, [206, 76, 272, 142], (43, 58, 110), outline=None, width=1)
    for sx, sy in [(100, 110), (150, 250), (90, 290), (270, 260), (120, 160)]:
        sparkle(d, sx, sy, 13, (255, 244, 190))
    rrect(d, [40, 326, 346, 356], 10, (160, 102, 66), width=7)  # sill

    # wall clock (no numerals), clear of the dog's cap
    ell(d, [566, 66, 680, 180], CREAM, width=9)
    line(d, [(623, 123), (623, 88)], width=8)
    line(d, [(623, 123), (654, 138)], width=8)
    ell(d, [615, 115, 631, 131], INK, outline=None, width=1)

    # ---------- counter on the right ----------
    # upper cabinets with snack jars silhouetted
    rrect(d, [716, 60, 1000, 252], 16, (122, 178, 168), width=9)
    line(d, [(858, 64), (858, 248)], width=7)
    for jx, jc in [(752, (244, 150, 90)), (792, (240, 200, 90)), (900, (226, 110, 120))]:
        rrect(d, [jx, 150, jx + 34, 222], 9, jc, width=5)
        d.rectangle([jx - 3, 138, jx + 37, 154], fill=(150, 96, 60))
    ell(d, [828, 168, 846, 186], (255, 205, 66), width=4)        # knobs
    ell(d, [870, 168, 888, 186], (255, 205, 66), width=4)

    # counter body + top
    d.rectangle([588, 520, W, 930], fill=(122, 178, 168))
    d.rectangle([588, 520, W, 930], outline=INK, width=9)
    for cx0 in (620, 790):
        rrect(d, [cx0, 580, cx0 + 140, 860], 14, (108, 162, 152), width=6)
        ell(d, [cx0 + 108, 700, cx0 + 128, 720], (255, 205, 66), width=4)
    rrect(d, [566, 486, W + 20, 534], 14, (250, 226, 182), width=9)   # worktop

    # snacks already looted on the worktop: cheese wedge + a fallen cookie
    poly(d, [(592, 490), (676, 490), (676, 430)], (255, 205, 66))      # cheese wedge
    for hx, hy, hr in [(650, 468, 11), (622, 480, 8), (664, 446, 7)]:
        ell(d, [hx - hr, hy - hr, hx + hr, hy + hr], (232, 172, 44), width=3)
    cookie(d, 716, 466, 24, rot=0.5)

    # crumb trail + paw prints across the floor
    for px, py in [(640, 950), (716, 972), (792, 946), (862, 968)]:
        ell(d, [px - 15, py - 11, px + 15, py + 11], (150, 94, 58), outline=None, width=1)
        for tx in (-16, 0, 16):
            ell(d, [px + tx - 7, py - 26, px + tx + 7, py - 12],
                (150, 94, 58), outline=None, width=1)
    for cx, cy in [(560, 900), (600, 930), (540, 950), (880, 900)]:
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(222, 160, 92))

    # ---------- THE DOG: huge, dopey, delighted to help ----------
    fur, fur_dark, belly = (240, 190, 120), (206, 142, 84), (255, 238, 208)
    # wagging tail with motion arcs (behind body, left)
    for r_off, a0, a1 in [(0, 150, 235), (34, 155, 230), (68, 160, 225)]:
        d.arc([30 - r_off, 560 - r_off, 300 + r_off, 830 + r_off],
              start=a0, end=a1, fill=(180, 120, 80), width=9)
    line(d, [(205, 760), (110, 690), (78, 600)], fill=fur, width=52)
    line(d, [(205, 760), (110, 690), (78, 600)], fill=INK, width=58)
    line(d, [(205, 760), (110, 690), (78, 600)], fill=fur, width=44)
    ell(d, [48, 556, 112, 624], fur_dark, width=7)               # tail tip

    # hind legs + big feet
    rrect(d, [238, 780, 322, 930], 40, fur, width=8)
    rrect(d, [392, 780, 476, 930], 40, fur, width=8)
    ell(d, [196, 908, 356, 968], fur, width=8)
    ell(d, [372, 908, 532, 968], fur, width=8)
    for tx in (258, 298, 434, 474):                              # toe lines
        line(d, [(tx, 920), (tx, 950)], width=6)

    # round body + belly
    ell(d, [190, 470, 540, 880], fur, width=9)
    ell(d, [262, 560, 470, 850], belly, outline=None, width=1)
    ell(d, [216, 520, 300, 610], fur_dark, outline=None, width=1)  # spot

    # far front leg waving cheerfully (left)
    line(d, [(238, 580), (140, 500), (104, 408)], fill=INK, width=66)
    line(d, [(238, 580), (140, 500), (104, 408)], fill=fur, width=52)
    ell(d, [66, 356, 146, 440], fur, width=8)                    # waving paw
    for tx, ty in [(84, 366), (108, 358), (130, 368)]:
        line(d, [(tx, ty), (tx, ty + 26)], width=6)

    # head
    ell(d, [196, 196, 548, 540], fur, width=9)
    # floppy ears
    ell(d, [168, 250, 262, 500], fur_dark, width=8)
    ell(d, [486, 238, 576, 478], fur_dark, width=8)
    ell(d, [196, 300, 240, 440], (226, 168, 104), outline=None, width=1)
    # muzzle
    ell(d, [300, 372, 520, 528], belly, width=7)
    ell(d, [428, 380, 516, 446], (70, 48, 52), width=6)          # big nose
    ell(d, [446, 392, 480, 412], (255, 255, 255), outline=None, width=1)
    # enormous open grin + rounded lolling tongue
    d.pieslice([330, 408, 508, 548], start=15, end=165, fill=(120, 52, 58),
               outline=INK, width=8)
    ell(d, [386, 470, 462, 576], (244, 120, 140), width=7)      # tongue
    d.rectangle([390, 470, 458, 512], fill=(244, 120, 140))
    line(d, [(424, 506), (424, 556)], fill=(214, 88, 112), width=6)
    # eyes: squeezed shut with pride, brows high
    d.arc([272, 300, 352, 372], start=195, end=345, fill=INK, width=13)
    d.arc([396, 292, 476, 364], start=195, end=345, fill=INK, width=13)
    d.arc([276, 262, 348, 312], start=200, end=340, fill=INK, width=10)
    d.arc([400, 254, 472, 304], start=200, end=340, fill=INK, width=10)
    ell(d, [246, 392, 310, 440], (250, 168, 150), outline=None, width=1)  # blush

    # too-small guard cap perched on top + shiny badge (wordless)
    d.pieslice([268, 118, 512, 330], start=180, end=360, fill=(64, 96, 168),
               outline=INK, width=8)
    rrect(d, [330, 196, 560, 240], 20, (48, 74, 140), width=7)   # cap brim
    ell(d, [356, 138, 424, 206], (255, 205, 66), width=6)        # badge
    sparkle(d, 390, 172, 20, (255, 240, 180))
    ell(d, [374, 104, 406, 136], (255, 205, 66), width=5)        # cap button
    # collar with bell
    d.arc([268, 452, 512, 620], start=25, end=155, fill=(226, 84, 96), width=30)
    ell(d, [472, 528, 522, 578], (255, 205, 66), width=6)        # bell, off to the side
    line(d, [(480, 562), (514, 562)], width=6)

    # near front leg reaching right, holding the cookie jar out to the thief
    line(d, [(478, 610), (566, 548), (618, 478)], fill=INK, width=68)
    line(d, [(478, 610), (566, 548), (618, 478)], fill=fur, width=54)

    # ---------- cookie jar, tipped toward the raccoon, lid flipped open ----------
    jar = Image.new("RGBA", (240, 300), (0, 0, 0, 0))
    jd = ImageDraw.Draw(jar)
    jd.rounded_rectangle([34, 78, 206, 282], radius=36,
                         fill=(196, 232, 240, 150), outline=INK, width=9)
    for cx, cy, r in [(88, 226, 38), (158, 234, 40), (122, 172, 36),
                      (176, 160, 30), (72, 152, 28)]:
        cookie(jd, cx, cy, r, rot=cx)
    jd.rounded_rectangle([-6, 30, 168, 76], radius=18,
                         fill=(226, 84, 96), outline=INK, width=8)   # lid slid ajar
    jd.ellipse([66, 10, 96, 40], fill=(255, 205, 66), outline=INK, width=6)
    jd.line([(62, 118), (62, 240)], fill=(255, 255, 255, 190), width=14)  # glass shine
    jar = jar.rotate(-34, resample=Image.BICUBIC, expand=True)   # mouth tips right
    img.paste(jar, (520, 168), jar)
    d = ImageDraw.Draw(img, "RGBA")
    ell(d, [580, 436, 662, 518], fur, width=8)                   # paw under the jar
    for tx, ty in [(602, 454), (626, 448)]:
        line(d, [(tx, ty), (tx + 6, ty + 28)], width=6)

    # cookie cascade arcing from the jar mouth down into the open sack
    for cx, cy, r, rot in [(776, 262, 27, 0.4), (812, 318, 25, 1.2),
                           (822, 378, 26, 2.1)]:
        cookie(d, cx, cy, r, rot=rot)
    for sx, sy in [(742, 318), (856, 282)]:
        sparkle(d, sx, sy, 15)

    # ---------- THE RACCOON: tiny, smug, cheeks stuffed ----------
    grey, grey_dark, mask = (168, 172, 186), (110, 114, 132), (70, 72, 92)
    # striped tail curling up behind
    line(d, [(958, 470), (1004, 400), (996, 316)], fill=INK, width=56)
    line(d, [(958, 470), (1004, 400), (996, 316)], fill=grey, width=44)
    for tx, ty in [(986, 414), (1000, 362)]:
        line(d, [(tx - 22, ty + 10), (tx + 20, ty - 12)], fill=grey_dark, width=20)
    # body standing on the worktop
    ell(d, [806, 356, 972, 512], grey, width=8)
    ell(d, [844, 404, 934, 500], CREAM, outline=None, width=1)
    ell(d, [820, 478, 884, 516], grey_dark, width=6)             # feet
    ell(d, [906, 478, 970, 516], grey_dark, width=6)
    # loot sack held open in front, bulging with snacks
    ell(d, [736, 402, 876, 520], (196, 152, 96), width=8)        # round burlap sack
    ell(d, [752, 384, 860, 436], (120, 86, 54), width=7)         # open sack mouth
    cookie(d, 786, 404, 24, rot=0.7)
    poly(d, [(814, 418), (842, 372), (868, 418)], (255, 205, 66))  # cheese poking out
    d.arc([748, 420, 864, 500], start=20, end=160, fill=(150, 110, 66), width=7)
    # arm holding sack + arm giving a thumbs-up to the dog
    line(d, [(838, 430), (796, 452)], fill=INK, width=40)
    line(d, [(838, 430), (796, 452)], fill=grey, width=30)
    ell(d, [766, 430, 814, 478], grey_dark, width=6)
    line(d, [(946, 420), (1000, 372)], fill=INK, width=40)
    line(d, [(946, 420), (1000, 372)], fill=grey, width=30)
    ell(d, [976, 330, 1024, 384], grey_dark, width=6)            # thumbs-up paw
    rrect(d, [992, 292, 1020, 348], 13, grey_dark, width=6)      # thumb

    # head with bandit mask and stuffed cheeks
    ell(d, [792, 196, 976, 392], grey, width=8)
    poly(d, [(812, 210), (838, 150), (872, 198)], grey)          # ears
    poly(d, [(900, 196), (936, 146), (958, 208)], grey)
    poly(d, [(828, 200), (842, 172), (858, 196)], (250, 190, 190), width=4)
    poly(d, [(918, 192), (934, 168), (946, 198)], (250, 190, 190), width=4)
    ell(d, [796, 252, 972, 336], mask, outline=None, width=1)    # mask band
    ell(d, [830, 314, 938, 398], CREAM, width=6)                 # muzzle
    ell(d, [806, 322, 866, 378], CREAM, width=5)                 # stuffed cheek L
    ell(d, [902, 322, 962, 378], CREAM, width=5)                 # stuffed cheek R
    # delighted open eyes inside the mask, glancing at the dog
    for ex in (850, 920):
        ell(d, [ex - 24, 266, ex + 24, 318], (255, 255, 255), width=5)
        ell(d, [ex - 16, 280, ex + 8, 310], INK, outline=None, width=1)
        ell(d, [ex - 12, 284, ex - 2, 294], (255, 255, 255), outline=None, width=1)
    ell(d, [866, 320, 902, 350], (70, 48, 52), width=5)          # nose
    d.arc([842, 332, 926, 394], start=25, end=155, fill=INK, width=8)  # smug grin
    cookie(d, 892, 382, 23, rot=1.9)                             # cookie in mouth

    # ---------- love hearts + sparkles: best friends now ----------
    heart(d, 520, 96, 26)
    heart(d, 700, 120, 20, (244, 130, 150))
    heart(d, 140, 470, 20, (244, 130, 150))
    for sx, sy, ss in [(96, 250, 16), (700, 210, 14)]:
        sparkle(d, sx, sy, ss)

    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = draw()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    # read back and verify
    with open(path, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    check = Image.open(path)
    check.load()
    assert check.size == (W, H), check.size
    assert len(data) <= 1024 * 1024, len(data)
    print(f"wrote {path}: {check.size[0]}x{check.size[1]}, {len(data)} bytes")


if __name__ == "__main__":
    main()
