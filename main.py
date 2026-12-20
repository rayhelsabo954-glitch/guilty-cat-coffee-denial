"""Caught Red-Handed: The Guilty Cat.

Draws one 1024x1024 wordless picture with only the standard library:
a dramatically guilty orange cat on a kitchen table beside a freshly
knocked-over coffee mug, one paw raised in sworn denial, coffee pooling
across the table and a trail of paw prints leading straight to him.
Writes PNG bytes to /output/entry.png.
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def tri(ax, ay, bx, by, cx, cy, color):
    minx, maxx = min(ax, bx, cx), max(ax, bx, cx)
    miny, maxy = min(ay, by, cy), max(ay, by, cy)
    d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if d == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / d
            b = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, color)


def line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = int(x0 + (x1 - x0) * s / steps)
        y = int(y0 + (y1 - y0) * s / steps)
        circle(x, y, width, color)


def ring(cx, cy, r, width, color):
    for y in range(cy - r - width, cy + r + width + 1):
        for x in range(cx - r - width, cx + r + width + 1):
            if abs(math.hypot(x - cx, y - cy) - r) <= width:
                put(x, y, color)


WALL = (250, 226, 190)
WALL2 = (244, 205, 160)
TABLE = (166, 106, 62)
TABLE_D = (128, 76, 42)
ORANGE = (242, 140, 40)
ORANGE_D = (205, 102, 24)
CREAM = (255, 238, 214)
PINK = (250, 160, 170)
DARK = (45, 32, 28)
COFFEE = (92, 52, 28)
COFFEE_L = (130, 82, 44)
MUG = (64, 150, 190)
MUG_D = (42, 108, 142)
WHITE = (255, 255, 255)


def background():
    rect(0, 0, W, 640, WALL)
    for i in range(0, W, 128):
        rect(i, 0, i + 4, 640, WALL2)
    rect(0, 640, W, H, TABLE)
    for i in range(660, H, 72):
        rect(0, i, W, i + 5, TABLE_D)
    rect(70, 70, 330, 360, (190, 224, 240))
    rect(70, 70, 330, 86, WHITE)
    rect(70, 344, 330, 360, WHITE)
    rect(70, 70, 86, 360, WHITE)
    rect(314, 70, 330, 360, WHITE)
    rect(192, 70, 208, 360, WHITE)
    circle(140, 140, 34, (255, 214, 90))
    ellipse(250, 150, 52, 20, WHITE)
    ellipse(150, 260, 60, 22, WHITE)
    line(820, 0, 820, 90, 4, DARK)
    circle(820, 150, 58, (90, 90, 100))
    circle(820, 150, 44, (120, 120, 132))
    line(940, 0, 940, 70, 4, DARK)
    circle(940, 120, 46, (90, 90, 100))
    circle(940, 120, 34, (120, 120, 132))


def spill():
    ellipse(700, 820, 260, 62, COFFEE)
    ellipse(640, 800, 170, 42, COFFEE_L)
    ellipse(830, 860, 120, 34, COFFEE)
    ellipse(520, 860, 90, 26, COFFEE)
    rect(880, 880, 896, 990, COFFEE)
    circle(888, 995, 12, COFFEE)
    rect(760, 885, 772, 950, COFFEE)
    circle(766, 958, 9, COFFEE)
    for (x, y, s) in [(620, 930, 1.0), (545, 955, 0.9), (475, 935, 0.8)]:
        ellipse(x, y, int(26 * s), int(20 * s), COFFEE)
        for dx in (-24, -8, 8, 24):
            circle(x + int(dx * s), y - int(26 * s), int(8 * s), COFFEE)
    ellipse(700, 825, 300, 70, COFFEE)
    ellipse(660, 805, 190, 44, COFFEE_L)


def mug():
    ring(800, 690, 42, 10, MUG_D)
    rect(700, 700, 860, 800, MUG)
    rect(700, 700, 860, 716, MUG_D)
    ellipse(700, 750, 26, 50, MUG_D)
    ellipse(700, 750, 16, 38, COFFEE)
    ellipse(860, 750, 20, 50, MUG_D)
    tri(690, 730, 690, 775, 600, 815, COFFEE)
    for x in (760, 810):
        for t in range(70):
            y = 660 - t
            xx = x + int(14 * math.sin(t / 12))
            circle(xx, y, 5, (210, 210, 210))


def cat():
    for t in range(101):
        a = math.pi * (0.15 + 0.95 * t / 100)
        x = int(300 + 210 * math.cos(a))
        y = int(800 + 95 * math.sin(a))
        circle(x, y, 30, ORANGE)
    circle(120, 720, 34, ORANGE_D)
    ellipse(390, 690, 185, 215, ORANGE)
    ellipse(390, 740, 118, 155, CREAM)
    for y in (600, 650, 700):
        line(235, y, 290, y + 18, 9, ORANGE_D)
        line(545, y, 490, y + 18, 9, ORANGE_D)
    ellipse(265, 895, 78, 36, ORANGE)
    ellipse(515, 895, 78, 36, ORANGE)
    for x in (235, 265, 295, 485, 515, 545):
        line(x, 878, x, 905, 4, ORANGE_D)
    line(540, 640, 640, 470, 34, ORANGE)
    circle(648, 452, 46, ORANGE)
    ellipse(648, 458, 26, 30, PINK)
    for dx in (-30, -10, 10, 30):
        circle(648 + dx, 414, 13, ORANGE)
        circle(648 + dx, 414, 7, PINK)
    line(500, 720, 620, 760, 32, ORANGE)
    circle(632, 764, 40, ORANGE)
    ellipse(632, 770, 22, 24, PINK)
    circle(390, 400, 175, ORANGE)
    tri(255, 330, 285, 165, 390, 275, ORANGE)
    tri(525, 330, 495, 165, 390, 275, ORANGE)
    tri(282, 310, 300, 210, 360, 280, PINK)
    tri(498, 310, 480, 210, 420, 280, PINK)
    for x in (340, 390, 440):
        line(x, 245, x, 300, 10, ORANGE_D)
    ellipse(390, 485, 105, 72, CREAM)
    ellipse(320, 405, 46, 54, WHITE)
    ellipse(462, 405, 46, 54, WHITE)
    circle(342, 412, 22, DARK)
    circle(484, 412, 22, DARK)
    circle(350, 402, 8, WHITE)
    circle(492, 402, 8, WHITE)
    line(272, 335, 360, 318, 9, DARK)
    line(508, 335, 420, 318, 9, DARK)
    tri(372, 462, 408, 462, 390, 484, PINK)
    ring(390, 518, 17, 6, DARK)
    for dy in (-14, 0, 14):
        line(300, 480 + dy, 180, 465 + dy * 2, 4, DARK)
        line(480, 480 + dy, 600, 465 + dy * 2, 4, DARK)
    ellipse(268, 478, 34, 20, (250, 150, 130))
    ellipse(512, 478, 34, 20, (250, 150, 130))
    tri(575, 300, 600, 355, 550, 355, (120, 200, 240))
    circle(575, 362, 26, (120, 200, 240))
    circle(566, 352, 8, WHITE)


def write_png(path):
    raw = b"".join(
        b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 6))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    background()
    spill()
    cat()
    mug()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.png")
    size = write_png(path)
    print("Wasn't Me (The Paw Prints Say Otherwise)")
    print(path, size)


if __name__ == "__main__":
    main()
