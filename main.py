#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

Draws one square 1024x1024 PNG to /output/entry.png (or
$OUTPUT_DIR/entry.png) using only the Python standard library.
Deterministic: identical bytes on every run. No text in the picture;
the joke is a tired cat cashier in a tiny uniform, one paw on the
barcode scanner, shelves of snacks behind it at 3 a.m.
"""
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                put(x, y, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def triangle(ax, ay, bx, by, cx, cy, rgb):
    minx, maxx = min(ax, bx, cx), max(ax, bx, cx)
    miny, maxy = min(ay, by, cy), max(ay, by, cy)
    d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if d == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            w1 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / d
            w2 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / d
            if w1 >= 0 and w2 >= 0 and w1 + w2 <= 1:
                put(x, y, rgb)


def thick_line(x0, y0, x1, y1, width, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        circle(x, y, width, rgb)


INK = (38, 34, 48)
WALL = (24, 58, 74)
WALL2 = (31, 74, 92)
FLOOR = (52, 48, 66)
SHELF = (214, 220, 224)
CAT = (240, 166, 84)
CAT_DARK = (205, 118, 52)
CREAM = (252, 238, 214)
PINK = (244, 150, 160)
VEST = (34, 120, 130)
VEST_DARK = (24, 92, 102)
COUNTER = (236, 228, 210)
COUNTER_D = (188, 172, 146)
RED = (226, 66, 66)
SNACKS = [(226, 66, 66), (245, 180, 60), (90, 180, 110), (80, 140, 220),
          (180, 100, 200), (240, 120, 160)]


def draw():
    # Night store: wall, floor, glowing window with moon and stars.
    rect(0, 0, W, 800, WALL)
    rect(0, 800, W, H, FLOOR)
    rect(56, 56, 330, 330, INK)
    rect(70, 70, 316, 316, (16, 28, 64))
    circle(248, 138, 42, (246, 232, 170))
    circle(230, 126, 38, (16, 28, 64))
    for sx, sy in [(110, 110), (160, 190), (120, 262), (268, 240), (200, 96)]:
        circle(sx, sy, 5, (240, 240, 210))
    rect(186, 70, 200, 316, INK)
    rect(70, 186, 316, 200, INK)

    # Snack shelves on the right and left background.
    for shelf_y in (150, 300, 450):
        rect(690, shelf_y + 96, 986, shelf_y + 112, SHELF)
        for i in range(6):
            x = 700 + i * 47
            c = SNACKS[(i + shelf_y // 150) % len(SNACKS)]
            rect(x, shelf_y, x + 38, shelf_y + 96, c)
            rect(x + 6, shelf_y + 18, x + 32, shelf_y + 44, CREAM)
            circle(x + 19, shelf_y + 70, 10, CREAM)
    for shelf_y in (420, 560):
        rect(40, shelf_y + 84, 300, shelf_y + 98, SHELF)
        for i in range(5):
            x = 52 + i * 50
            c = SNACKS[(i + 2 + shelf_y // 140) % len(SNACKS)]
            rect(x, shelf_y, x + 40, shelf_y + 84, c)
            rect(x + 7, shelf_y + 16, x + 33, shelf_y + 40, CREAM)

    # Hanging lamp glow over the till.
    thick_line(512, 0, 512, 84, 5, INK)
    triangle(462, 148, 562, 148, 512, 80, (245, 180, 60))
    ellipse(512, 152, 52, 12, (250, 214, 120))

    # Cat body behind the counter, wearing a tiny uniform vest.
    ellipse(512, 700, 215, 205, INK)
    ellipse(512, 694, 202, 192, CAT)
    ellipse(512, 730, 150, 150, VEST)
    triangle(512, 600, 430, 880, 594, 880, CREAM)      # shirt V
    rect(392, 612, 470, 880, VEST)
    rect(554, 612, 632, 880, VEST)
    rect(392, 612, 470, 640, VEST_DARK)
    rect(554, 612, 632, 640, VEST_DARK)
    rect(566, 668, 624, 700, (250, 214, 90))           # blank name tag
    circle(595, 684, 8, RED)

    # Head: ears, face, stripes, sleepy professional expression.
    triangle(360, 360, 400, 196, 492, 300, INK)
    triangle(664, 360, 624, 196, 532, 300, INK)
    triangle(382, 338, 408, 238, 466, 300, PINK)
    triangle(642, 338, 616, 238, 558, 300, PINK)
    circle(512, 440, 178, INK)
    circle(512, 434, 166, CAT)
    ellipse(512, 512, 104, 74, CREAM)                  # muzzle
    for dx in (-52, 0, 52):                            # forehead stripes
        thick_line(512 + dx, 292, 512 + dx, 338, 9, CAT_DARK)
    for side in (-1, 1):                               # cheek stripes
        thick_line(512 + side * 150, 452, 512 + side * 104, 466, 8, CAT_DARK)
        thick_line(512 + side * 148, 500, 512 + side * 106, 502, 8, CAT_DARK)
    # Half-closed eyes with heavy lids: done this job for years.
    for ex in (440, 584):
        ellipse(ex, 438, 34, 30, (255, 252, 244))
        circle(ex, 446, 15, INK)
        circle(ex + 5, 440, 5, (255, 255, 255))
        rect(ex - 38, 402, ex + 38, 436, CAT)
        thick_line(ex - 36, 436, ex + 36, 436, 6, INK)
        thick_line(ex - 40, 392, ex + 34, 404, 7, CAT_DARK)  # flat brow
    triangle(496, 492, 528, 492, 512, 512, PINK)       # nose
    thick_line(512, 512, 512, 528, 5, INK)
    thick_line(512, 528, 486, 542, 5, INK)             # flat unimpressed mouth
    thick_line(512, 528, 538, 542, 5, INK)
    for side in (-1, 1):                               # whiskers
        for dy in (-14, 6, 26):
            thick_line(512 + side * 78, 500 + dy,
                       512 + side * 196, 488 + dy * 2, 4, (250, 246, 238))
    ellipse(392, 512, 30, 18, (246, 170, 150))         # blush
    ellipse(632, 512, 30, 18, (246, 170, 150))
    # Tiny staff cap.
    ellipse(512, 300, 118, 44, VEST)
    rect(394, 292, 630, 316, VEST_DARK)
    circle(512, 282, 20, (250, 214, 90))

    # Counter across the bottom.
    rect(70, 806, 954, 1024, COUNTER)
    rect(70, 806, 954, 838, COUNTER_D)
    rect(70, 806, 954, 818, INK)
    for x in range(120, 940, 110):
        rect(x, 880, x + 70, 892, COUNTER_D)

    # Till with a glowing screen on the left of the counter.
    rect(128, 660, 330, 812, INK)
    rect(142, 674, 316, 812, (58, 64, 84))
    rect(160, 690, 298, 770, (150, 230, 190))
    rect(176, 706, 252, 722, (40, 110, 80))
    rect(176, 734, 282, 748, (40, 110, 80))
    for i in range(4):
        rect(162 + i * 40, 782, 192 + i * 40, 800, SHELF)
    rect(196, 612, 262, 664, INK)                      # receipt curling out
    rect(204, 584, 254, 664, (255, 252, 244))
    for yy in range(598, 650, 14):
        rect(212, yy, 246, yy + 5, (170, 170, 180))

    # Barcode scanner on the right, red light on, paw resting on it.
    rect(700, 742, 880, 812, INK)
    rect(712, 752, 868, 806, (58, 64, 84))
    ellipse(790, 778, 58, 20, RED)
    ellipse(790, 778, 34, 11, (255, 170, 160))
    # A snack packet waiting to be scanned, barcode side up.
    rect(856, 700, 946, 806, (90, 180, 110))
    rect(868, 716, 934, 776, CREAM)
    for i in range(7):
        rect(876 + i * 8, 724, 880 + i * 8, 768, INK)
    # The paw: arm from the vest down onto the scanner.
    thick_line(624, 712, 730, 742, 34, CAT)
    ellipse(742, 746, 52, 34, CAT)
    for dx in (-28, 0, 28):
        thick_line(742 + dx, 722, 742 + dx, 744, 5, CAT_DARK)
    # Other paw propping up the chin would be too much; rest it on counter.
    thick_line(400, 720, 352, 800, 32, CAT)
    ellipse(348, 806, 48, 30, CAT)



def write_png(path):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw.extend(px[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)


def main() -> None:
    draw()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
