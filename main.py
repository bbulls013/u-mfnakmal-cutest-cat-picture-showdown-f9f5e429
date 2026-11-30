#!/usr/bin/env python3
"""Procedural cute-cat picture for the Cutest Cat Picture Showdown.

Draws a kitten curled inside an oversized teacup, going cross-eyed at a
butterfly perched on its nose, and writes the result to /output/entry.png.
Fully deterministic: fixed geometry, no randomness, no clock.
"""
import math
import os

from PIL import Image, ImageDraw

OUT = "/output/entry.png"
SIZE = 1024
SS = 3  # supersampling factor for smooth edges
W = SIZE * SS


def s(v):
    return int(round(v * SS))


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def heart(d, cx, cy, r, fill, outline=None, width=1):
    pts = []
    for i in range(41):
        t = math.pi * 2 * i / 40
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((s(cx + x * r / 16), s(cy - y * r / 16)))
    d.polygon(pts, fill=fill, outline=outline, width=width)


def sparkle(d, cx, cy, r, fill):
    pts = [(s(cx), s(cy - r)), (s(cx + r * 0.28), s(cy - r * 0.28)),
           (s(cx + r), s(cy)), (s(cx + r * 0.28), s(cy + r * 0.28)),
           (s(cx), s(cy + r)), (s(cx - r * 0.28), s(cy + r * 0.28)),
           (s(cx - r), s(cy)), (s(cx - r * 0.28), s(cy - r * 0.28))]
    d.polygon(pts, fill=fill)


def main():
    img = Image.new("RGB", (W, W), (255, 244, 226))
    d = ImageDraw.Draw(img)

    # ---- warm backdrop: soft radial glow + floor ----
    for i in range(28, 0, -1):
        t = i / 28
        r = int(460 * t)
        col = (255, int(244 - 16 * (1 - t)), int(226 - 34 * (1 - t)))
        d.ellipse(box(512 - r, 480 - r, 512 + r, 480 + r), fill=col)
    d.ellipse(box(130, 845, 894, 945), fill=(247, 221, 192))

    cream = (255, 215, 152)
    cream_dark = (238, 176, 102)
    cream_shade = (246, 196, 128)
    outline = (141, 89, 48)
    pink = (255, 158, 174)
    pink_deep = (240, 110, 135)
    white = (255, 255, 255)
    lw = s(5)

    # ---- teacup: straight sides, rounded bottom, handle, saucer ----
    # handle first (behind body edge): outlined thick arc on the right
    d.arc(box(745, 645, 925, 845), start=270, end=90, fill=outline, width=s(30))
    d.arc(box(745, 645, 925, 845), start=270, end=90, fill=white, width=s(18))
    # body: rectangle + bottom half-ellipse sharing the same width
    d.rectangle(box(195, 620, 829, 800), fill=white)
    d.pieslice(box(195, 640, 829, 920), start=0, end=180, fill=white)
    # body outline: sides + bottom curve
    d.line([(s(195), s(620)), (s(195), s(780))], fill=outline, width=lw)
    d.line([(s(829), s(620)), (s(829), s(780))], fill=outline, width=lw)
    d.arc(box(195, 640, 829, 920), start=0, end=180, fill=outline, width=lw)
    # polka-dot + heart pattern on the cup front
    for cx in (300, 410, 614, 724):
        d.ellipse(box(cx - 13, 752, cx + 13, 778), fill=(255, 205, 210))
    heart(d, 512, 772, 30, pink, outline=outline, width=s(3))
    # rim + tea surface
    d.ellipse(box(195, 548, 829, 692), fill=white, outline=outline, width=lw)
    d.ellipse(box(232, 568, 792, 675), fill=(250, 226, 182))
    # saucer under the cup
    d.ellipse(box(165, 862, 859, 952), fill=white, outline=outline, width=lw)
    d.ellipse(box(300, 880, 724, 935), outline=(240, 220, 195), width=s(4))

    # ---- kitten ----
    # ears with rounded feel (polygon + inner pink)
    d.polygon([(s(298), s(340)), (s(338), s(178)), (s(472), s(268))], fill=cream, outline=outline, width=lw)
    d.polygon([(s(726), s(340)), (s(686), s(178)), (s(552), s(268))], fill=cream, outline=outline, width=lw)
    d.polygon([(s(330), s(305)), (s(356), s(222)), (s(430), s(272))], fill=pink)
    d.polygon([(s(694), s(305)), (s(668), s(222)), (s(594), s(272))], fill=pink)
    # head
    d.ellipse(box(262, 238, 762, 662), fill=cream, outline=outline, width=lw)
    # gentle side shading crescent
    d.pieslice(box(262, 238, 762, 662), start=300, end=60, fill=cream_shade)
    d.ellipse(box(262, 238, 762, 662), outline=outline, width=lw)
    d.ellipse(box(300, 262, 700, 640), fill=cream)
    # forehead + cheek stripes
    for x in (452, 512, 572):
        d.line([(s(x), s(256)), (s(x), s(308))], fill=cream_dark, width=s(11))
    d.line([(s(282), s(420)), (s(322), s(428))], fill=cream_dark, width=s(9))
    d.line([(s(742), s(420)), (s(702), s(428))], fill=cream_dark, width=s(9))
    # muzzle
    d.ellipse(box(398, 468, 626, 622), fill=(255, 239, 206))
    # big eyes, pupils tipped inward/down toward the butterfly on the nose
    for cx, inward in ((408, 14), (616, -14)):
        d.ellipse(box(cx - 54, 368, cx + 54, 492), fill=white, outline=outline, width=s(4))
        px = cx + inward
        d.ellipse(box(px - 33, 398, px + 33, 482), fill=(74, 47, 30))
        d.ellipse(box(px - 15, 404, px + 9, 434), fill=white)
        d.ellipse(box(px + 6, 452, px + 20, 468), fill=white)
        # lashes
        sx = cx - 54 if inward > 0 else cx + 54
        ex = sx - 16 if inward > 0 else sx + 16
        d.line([(s(sx), s(392)), (s(ex), s(378))], fill=outline, width=s(5))
        d.line([(s(sx), s(414)), (s(ex), s(408))], fill=outline, width=s(5))
    # nose, mouth, tiny tongue blep
    d.polygon([(s(491), s(502)), (s(533), s(502)), (s(512), s(527))], fill=pink_deep, outline=outline, width=s(3))
    d.arc(box(460, 502, 512, 554), start=20, end=160, fill=outline, width=s(5))
    d.arc(box(512, 502, 564, 554), start=20, end=160, fill=outline, width=s(5))
    d.ellipse(box(496, 532, 528, 560), fill=pink, outline=outline, width=s(3))
    # whiskers
    for y, dy in ((492, -16), (518, 0), (544, 16)):
        d.line([(s(392), s(y)), (s(278), s(y + dy))], fill=outline, width=s(4))
        d.line([(s(632), s(y)), (s(746), s(y + dy))], fill=outline, width=s(4))
    # blush with little shine lines
    d.ellipse(box(314, 498, 402, 546), fill=(255, 186, 180))
    d.ellipse(box(622, 498, 710, 546), fill=(255, 186, 180))
    # paws draped over the rim
    for cx in (356, 668):
        d.ellipse(box(cx - 57, 606, cx + 57, 702), fill=cream, outline=outline, width=lw)
        d.ellipse(box(cx - 57, 606, cx + 57, 652), fill=cream)
        d.arc(box(cx - 57, 606, cx + 57, 702), start=0, end=180, fill=outline, width=lw)
        for dx in (-29, 0, 29):
            d.line([(s(cx + dx), s(650)), (s(cx + dx), s(676))], fill=outline, width=s(4))

    # ---- pink bow on the right ear ----
    bx, by = 668, 232
    d.polygon([(s(bx), s(by)), (s(bx - 62), s(by - 34)), (s(bx - 62), s(by + 34))], fill=pink_deep, outline=outline, width=s(4))
    d.polygon([(s(bx), s(by)), (s(bx + 62), s(by - 34)), (s(bx + 62), s(by + 34))], fill=pink_deep, outline=outline, width=s(4))
    d.ellipse(box(bx - 17, by - 17, bx + 17, by + 17), fill=pink, outline=outline, width=s(4))

    # ---- butterfly perched on the nose ----
    fx, fy = 512, 478
    d.ellipse(box(fx - 54, fy - 40, fx - 3, fy + 4), fill=(148, 188, 255), outline=outline, width=s(4))
    d.ellipse(box(fx + 3, fy - 40, fx + 54, fy + 4), fill=(148, 188, 255), outline=outline, width=s(4))
    d.ellipse(box(fx - 42, fy, fx - 3, fy + 34), fill=(190, 218, 255), outline=outline, width=s(4))
    d.ellipse(box(fx + 3, fy, fx + 42, fy + 34), fill=(190, 218, 255), outline=outline, width=s(4))
    for dx, dy in ((-30, -20), (30, -20), (-24, 14), (24, 14)):
        d.ellipse(box(fx + dx - 6, fy + dy - 6, fx + dx + 6, fy + dy + 6), fill=white)
    d.ellipse(box(fx - 8, fy - 26, fx + 8, fy + 36), fill=(72, 62, 92))
    d.ellipse(box(fx - 9, fy - 38, fx + 9, fy - 22), fill=(72, 62, 92))
    d.line([(s(fx - 4), s(fy - 34)), (s(fx - 24), s(fy - 56))], fill=(72, 62, 92), width=s(4))
    d.line([(s(fx + 4), s(fy - 34)), (s(fx + 24), s(fy - 56))], fill=(72, 62, 92), width=s(4))
    d.ellipse(box(fx - 29, fy - 61, fx - 19, fy - 51), fill=(72, 62, 92))
    d.ellipse(box(fx + 19, fy - 61, fx + 29, fy - 51), fill=(72, 62, 92))

    # ---- steam hearts + sparkles (kept sparse) ----
    heart(d, 238, 470, 17, (255, 190, 195))
    heart(d, 792, 440, 21, (255, 190, 195))
    heart(d, 820, 520, 13, (255, 205, 210))
    sparkle(d, 180, 300, 20, (255, 205, 120))
    sparkle(d, 850, 280, 16, (255, 205, 120))
    sparkle(d, 160, 620, 13, (255, 215, 140))

    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
