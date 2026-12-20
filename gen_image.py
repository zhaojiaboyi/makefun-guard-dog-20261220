"""Build-time only: draw the wordless guard-dog snack-heist cartoon.

Run locally to produce entry.png (1024x1024). The graded entrypoint
(main.py) never imports this file or Pillow.
"""
import math
from PIL import Image, ImageDraw

W = H = 1024
INK = (43, 30, 24)
img = Image.new("RGB", (W, H), (24, 52, 66))
d = ImageDraw.Draw(img, "RGBA")


def ell(box, fill, outline=INK, width=7):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rrect(box, radius, fill, outline=INK, width=7):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def poly(points, fill, outline=INK, width=7):
    d.polygon(points, fill=fill)
    if outline:
        d.line(points + [points[0]], fill=outline, width=width, joint="curve")


def line(points, fill=INK, width=9):
    d.line(points, fill=fill, width=width, joint="curve")


def star(cx, cy, r, fill=(255, 201, 60)):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    poly(pts, fill, INK, 5)


def heart(cx, cy, s, fill=(244, 96, 120)):
    ell([cx - s, cy - s * 0.75, cx, cy + s * 0.35], fill, INK, 5)
    ell([cx, cy - s * 0.75, cx + s, cy + s * 0.35], fill, INK, 5)
    poly([(cx - s * 0.92, cy), (cx + s * 0.92, cy), (cx, cy + s * 1.05)], fill, None)
    line([(cx - s * 0.92, cy), (cx, cy + s * 1.05), (cx + s * 0.92, cy)], INK, 5)


def sparkle(cx, cy, s, fill=(255, 224, 130)):
    poly([(cx, cy - s), (cx + s * 0.28, cy - s * 0.28), (cx + s, cy),
          (cx + s * 0.28, cy + s * 0.28), (cx, cy + s),
          (cx - s * 0.28, cy + s * 0.28), (cx - s, cy),
          (cx - s * 0.28, cy - s * 0.28)], fill, INK, 4)


# --- room: night kitchen wall, floor, rug ---
for i in range(16):
    shade = (24 + i * 2, 52 + i * 3, 66 + i * 3)
    d.rectangle([0, i * 44, W, i * 44 + 44], fill=shade)
d.rectangle([0, 800, W, H], fill=(112, 74, 52))
for x in range(-200, W + 200, 150):
    line([(x, 800), (x - 90, H)], (88, 56, 40), 6)
line([(0, 800), (W, 800)], INK, 8)
ell([90, 852, 760, 1006], (176, 62, 74), INK, 7)
ell([150, 878, 700, 982], (214, 96, 96), (140, 44, 56), 6)

# window with moon and stars (top left)
rrect([52, 56, 330, 372], 26, (16, 32, 66), (240, 220, 180), 14)
ell([196, 92, 292, 188], (252, 236, 170), INK, 6)
ell([232, 84, 314, 172], (16, 32, 66), None)
for sx, sy, ss in [(96, 110, 13), (140, 196, 10), (104, 292, 12), (262, 268, 11), (168, 322, 9)]:
    sparkle(sx, sy, ss, (255, 240, 190))
line([(191, 56), (191, 372)], (240, 220, 180), 12)
line([(52, 214), (330, 214)], (240, 220, 180), 12)
# curtains
poly([(52, 56), (128, 56), (104, 372), (52, 372)], (198, 74, 84))
poly([(330, 56), (256, 56), (280, 372), (330, 372)], (198, 74, 84))

# wall clock, tick marks only, hands near midnight
ell([408, 66, 540, 198], (250, 244, 222), INK, 8)
for i in range(12):
    a = i * math.pi / 6
    line([(474 + 50 * math.cos(a), 132 + 50 * math.sin(a)),
          (474 + 60 * math.cos(a), 132 + 60 * math.sin(a))], INK, 5)
line([(474, 132), (474, 92)], INK, 9)
line([(474, 132), (500, 146)], INK, 9)
ell([466, 124, 482, 140], (220, 70, 70), INK, 4)

# --- counter (right) with cabinets ---
rrect([596, 548, 1006, 812], 18, (84, 116, 128))
for cx0 in (622, 758, 884):
    rrect([cx0, 600, cx0 + 104, 782], 14, (66, 96, 110), INK, 6)
    ell([cx0 + 44, 676, cx0 + 62, 694], (255, 201, 60), INK, 4)
rrect([578, 516, 1020, 566], 16, (238, 214, 170))
# backsplash tiles
for tx in range(600, 1000, 64):
    for ty in (428, 472):
        rrect([tx, ty, tx + 56, ty + 38], 6, (120, 170, 178), (70, 110, 120), 3)

# snacks on the counter: chip bag, cheese, donuts, apple
poly([(612, 516), (626, 424), (694, 424), (708, 516)], (244, 140, 48))
poly([(626, 424), (646, 404), (664, 424), (682, 404), (694, 424)], (244, 140, 48))
ell([640, 448, 682, 490], (255, 226, 150), INK, 5)
poly([(716, 516), (790, 516), (716, 462)], (255, 198, 64))
for hx, hy, hr in [(736, 494, 9), (758, 504, 7), (730, 478, 6)]:
    ell([hx - hr, hy - hr, hx + hr, hy + hr], (232, 164, 40), INK, 3)
for i, col in enumerate([(240, 150, 190), (140, 96, 58), (250, 220, 160)]):
    yy = 492 - i * 26
    ell([918, yy, 992, yy + 34], col, INK, 6)
    ell([944, yy + 9, 966, yy + 25], (238, 214, 170), INK, 4)
ell([852, 470, 904, 522], (214, 48, 56), INK, 6)
line([(878, 472), (886, 450)], (90, 60, 34), 7)
ell([886, 438, 922, 462], (84, 168, 84), INK, 5)

# cookie jar, lid flying off, cookies escaping
rrect([796, 348, 946, 520], 34, (196, 228, 236, 210))
ell([796, 322, 946, 392], (226, 244, 248, 220), INK, 7)
for cx, cy in [(842, 452), (898, 474), (866, 412), (916, 428)]:
    ell([cx - 30, cy - 30, cx + 30, cy + 30], (196, 132, 70), INK, 5)
    for dx, dy in [(-12, -8), (10, -14), (2, 10), (14, 8)]:
        ell([cx + dx - 5, cy + dy - 5, cx + dx + 5, cy + dy + 5], (84, 50, 30), None)
# flying lid + motion arcs
d.arc([918, 238, 1010, 330], 300, 130, fill=INK, width=6)
d.arc([946, 206, 1024, 284], 300, 130, fill=INK, width=6)
ell([884, 252, 990, 306], (214, 48, 56), INK, 7)
ell([922, 232, 952, 262], (255, 201, 60), INK, 5)
# escaped cookies mid-air
for cx, cy, r in [(770, 300, 26), (716, 352, 22), (806, 238, 20)]:
    ell([cx - r, cy - r, cx + r, cy + r], (196, 132, 70), INK, 5)
    for dx, dy in [(-8, -6), (8, 2), (-2, 10)]:
        ell([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4], (84, 50, 30), None)

# (flashlight beam is drawn later, over the dog, under the raccoon)

# --- the dog: huge, friendly, standing guard over the heist ---
DOG = (232, 168, 102)
DOG_D = (196, 128, 70)
CREAM = (252, 234, 200)
# wagging tail with motion arcs
d.arc([84, 620, 286, 812], 90, 300, fill=INK, width=7)
d.arc([54, 592, 306, 842], 90, 300, fill=INK, width=7)
line([(286, 726), (196, 772), (152, 712)], INK, 58)
line([(286, 726), (196, 772), (152, 712)], DOG, 44)
ell([124, 684, 180, 740], CREAM, INK, 6)
# hind legs and big feet
poly([(330, 720), (420, 720), (428, 880), (338, 880)], DOG)
poly([(500, 720), (590, 720), (606, 880), (512, 880)], DOG)
ell([296, 858, 452, 922], CREAM, INK, 7)
ell([486, 858, 652, 922], CREAM, INK, 7)
for fx in (340, 386, 532, 580):
    line([(fx, 884), (fx, 908)], INK, 6)
# body, proud chest, belly
ell([268, 500, 640, 800], DOG, INK, 8)
ell([360, 580, 560, 792], CREAM, INK, 6)
# guard vest (open) with star badge
poly([(292, 540), (392, 560), (372, 770), (300, 740)], (44, 74, 120))
poly([(616, 540), (520, 560), (544, 770), (612, 740)], (44, 74, 120))
star(338, 620, 30)
star(576, 620, 30)
# collar + tag
d.arc([330, 470, 590, 610], 20, 160, fill=(214, 48, 56), width=26)
ell([442, 566, 482, 606], (255, 201, 60), INK, 5)
star(462, 586, 13, (255, 240, 190))
# left arm: holding the flashlight up at the jar
poly([(330, 600), (262, 700), (312, 736), (386, 650)], DOG)
ell([244, 676, 330, 752], CREAM, INK, 7)
poly([(268, 668), (330, 624), (356, 660), (296, 706)], (70, 80, 96))
ell([322, 616, 368, 662], (255, 240, 170), INK, 6)
# right arm: boosting the raccoon's foot, thumb up
poly([(560, 590), (676, 500), (716, 548), (612, 652)], DOG)
ell([664, 478, 756, 562], CREAM, INK, 7)
for fx, fy in [(688, 492), (716, 486), (740, 500)]:
    ell([fx - 15, fy - 15, fx + 15, fy + 15], CREAM, INK, 5)
# floppy ears
ell([286, 330, 392, 560], DOG_D, INK, 7)
ell([540, 330, 646, 560], DOG_D, INK, 7)
ell([312, 380, 372, 520], (240, 180, 170), None)
ell([560, 380, 620, 520], (240, 180, 170), None)
# head
ell([322, 296, 612, 580], DOG, INK, 8)
ell([386, 430, 552, 576], CREAM, INK, 6)          # muzzle
ell([330, 380, 420, 470], (246, 196, 140), None)  # cheek blush base
ell([516, 380, 606, 470], (246, 196, 140), None)
ell([352, 452, 404, 488], (244, 150, 140), None)  # blush
ell([532, 452, 584, 488], (244, 150, 140), None)
# nose, huge dopey grin, tongue
ell([428, 438, 508, 500], (52, 40, 44), INK, 6)
ell([446, 448, 478, 470], (255, 255, 255), None)
d.arc([396, 452, 544, 580], 15, 165, fill=INK, width=10)
poly([(440, 528), (502, 528), (496, 606), (448, 606)], (244, 120, 140))
line([(472, 540), (472, 596)], (196, 80, 104), 6)
# happy squeezed-shut eyes looking up, raised brows
d.arc([368, 376, 436, 436], 200, 340, fill=INK, width=11)
d.arc([500, 376, 568, 436], 200, 340, fill=INK, width=11)
line([(372, 366), (428, 350)], INK, 9)
line([(508, 350), (564, 366)], INK, 9)
# guard cap, tilted, gold star
poly([(340, 330), (368, 238), (566, 238), (594, 330)], (44, 74, 120))
ell([318, 312, 616, 362], (34, 58, 96), INK, 7)
star(467, 282, 34)
ell([446, 224, 488, 252], (255, 201, 60), INK, 5)

# flashlight beam: the guard dog is literally lighting the heist
d.polygon([(344, 638), (788, 314), (894, 490)], fill=(255, 238, 160, 118))
d.polygon([(344, 638), (822, 354), (874, 454)], fill=(255, 248, 205, 110))

# --- raccoon on the dog's raised paw, reaching into the jar ---
RAC = (150, 156, 168)
RAC_D = (96, 102, 116)
# striped tail curling behind
poly([(616, 476), (524, 544), (552, 600), (646, 536)], RAC)
for tx, ty in [(592, 512), (562, 536)]:
    line([(tx, ty - 18), (tx + 14, ty + 22)], RAC_D, 16)
ell([502, 532, 560, 606], RAC_D, INK, 6)
# sack of loot on its back
poly([(560, 380), (640, 348), (676, 440), (600, 492), (548, 452)], (150, 108, 66))
line([(586, 372), (640, 356)], INK, 8)
ell([596, 330, 636, 370], (196, 132, 70), INK, 5)   # cookie poking out
ell([628, 344, 662, 378], (240, 150, 190), INK, 5)  # donut poking out
# body leaning toward the jar
ell([584, 356, 756, 540], RAC, INK, 8)
ell([626, 420, 724, 532], (226, 230, 238), INK, 5)
# little legs: one planted on the dog's paw, one kicking with joy
poly([(636, 516), (690, 516), (700, 566), (648, 566)], RAC)
ell([632, 552, 712, 592], RAC_D, INK, 6)
poly([(716, 500), (786, 470), (806, 512), (736, 546)], RAC)
ell([782, 456, 852, 500], RAC_D, INK, 6)
# arm deep in the jar, other arm thumbs-up
poly([(716, 404), (828, 356), (848, 398), (740, 452)], RAC)
ell([820, 344, 878, 402], RAC_D, INK, 6)
poly([(628, 412), (574, 318), (528, 342), (588, 448)], RAC)
ell([506, 288, 572, 358], RAC_D, INK, 6)
ell([532, 256, 564, 308], RAC_D, INK, 6)  # thumb
# head: mask, ears, smug grin
poly([(632, 300), (606, 238), (668, 262)], RAC)
poly([(736, 292), (756, 228), (700, 258)], RAC)
poly([(634, 292), (622, 256), (654, 272)], (240, 180, 190), None)
poly([(732, 284), (742, 250), (712, 268)], (240, 180, 190), None)
ell([610, 262, 770, 428], RAC, INK, 8)
poly([(614, 330), (766, 330), (742, 384), (690, 362), (640, 384)], RAC_D, None)
ell([650, 330, 686, 366], (255, 255, 255), INK, 5)
ell([696, 330, 732, 366], (255, 255, 255), INK, 5)
ell([660, 340, 678, 358], INK, None)
ell([706, 340, 724, 358], INK, None)
ell([640, 322, 656, 338], (255, 255, 255), None)
ell([686, 322, 702, 338], (255, 255, 255), None)
ell([652, 376, 730, 428], (226, 230, 238), INK, 5)
ell([676, 382, 708, 406], (52, 40, 44), INK, 5)
d.arc([656, 384, 730, 438], 20, 150, fill=INK, width=8)  # smug grin
ell([628, 386, 664, 410], (244, 150, 140), None)
ell([722, 386, 758, 410], (244, 150, 140), None)

# crumbs, paw prints, hearts, sparkles: the cheerful evidence
for cx, cy, r in [(700, 700, 10), (748, 760, 8), (664, 812, 9), (820, 640, 8),
                  (560, 880, 8), (884, 724, 9), (726, 640, 7)]:
    ell([cx - r, cy - r, cx + r, cy + r], (196, 132, 70), INK, 4)
for px, py, s in [(180, 880, 1.0), (262, 930, 0.85), (128, 962, 0.75)]:
    ell([px - 22 * s, py - 16 * s, px + 22 * s, py + 20 * s], (70, 44, 34), None)
    for dx in (-26, -9, 9, 26):
        ell([px + dx * s - 8 * s, py - 34 * s, px + dx * s + 8 * s, py - 16 * s],
            (70, 44, 34), None)
heart(210, 470, 30)
heart(880, 150, 26)
heart(660, 160, 20)
for sx, sy, ss in [(150, 640, 20), (940, 420, 18), (580, 240, 16), (356, 180, 15)]:
    sparkle(sx, sy, ss)
# dropped cookie at the dog's feet, untouched: he is helping, not eating
ell([664, 884, 736, 940], (196, 132, 70), INK, 6)
for dx, dy in [(688, 902), (712, 916), (696, 922)]:
    ell([dx - 6, dy - 6, dx + 6, dy + 6], (84, 50, 30), None)

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
