#!/usr/bin/env python3
"""
Generate a bootanimation.zip for RafiOS (Vivo Y66 PD1621AM).
Resolution: 720x1280
Background: black
Center: Apple logo (simple, monochrome)
Below: "RafiOS" text

Output: device/vivo/pd1621am/prebuilt/bootanimation.zip

This script uses only the Python standard library. It draws a simple
vector-style Apple logo and block text into raw RGB frames, then encodes
them as PNG images. No external dependencies.
"""

import os
import struct
import zlib
import math
import zipfile

WIDTH = 720
HEIGHT = 1280
FPS = 30
BG = (0, 0, 0)
FG = (235, 235, 235)
ACCENT = (255, 255, 255)

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "prebuilt")
OUT_PATH = os.path.join(OUT_DIR, "bootanimation.zip")


def make_canvas(w, h, color):
    r, g, b = color
    return bytearray([r, g, b] * (w * h))


def set_px(buf, w, h, x, y, color):
    if x < 0 or y < 0 or x >= w or y >= h:
        return
    i = (y * w + x) * 3
    buf[i:i + 3] = bytes(color)


def blend_px(buf, w, h, x, y, color, alpha):
    if x < 0 or y < 0 or x >= w or y >= h:
        return
    i = (y * w + x) * 3
    r, g, b = buf[i:i + 3]
    nr = int(r * (1 - alpha) + color[0] * alpha)
    ng = int(g * (1 - alpha) + color[1] * alpha)
    nb = int(b * (1 - alpha) + color[2] * alpha)
    buf[i:i + 3] = bytes((nr, ng, nb))


def fill_circle(buf, w, h, cx, cy, radius, color):
    r2 = radius * radius
    x0 = int(cx - radius - 1)
    x1 = int(cx + radius + 1)
    y0 = int(cy - radius - 1)
    y1 = int(cy + radius + 1)
    for y in range(y0, y1 + 1):
        dy = y - cy
        for x in range(x0, x1 + 1):
            dx = x - cx
            d2 = dx * dx + dy * dy
            if d2 <= r2:
                d = math.sqrt(d2)
                if d > radius - 1.0:
                    a = max(0.0, min(1.0, radius - d))
                    blend_px(buf, w, h, x, y, color, a)
                else:
                    set_px(buf, w, h, x, y, color)


def fill_ellipse(buf, w, h, cx, cy, rx, ry, color):
    x0 = int(cx - rx - 2)
    x1 = int(cx + rx + 2)
    y0 = int(cy - ry - 2)
    y1 = int(cy + ry + 2)
    for y in range(y0, y1 + 1):
        dy = (y - cy) / float(ry)
        for x in range(x0, x1 + 1):
            dx = (x - cx) / float(rx)
            d2 = dx * dx + dy * dy
            if d2 <= 1.0:
                d = math.sqrt(d2)
                edge = 1.0 / max(rx, ry)
                if d > 1.0 - edge:
                    a = max(0.0, min(1.0, (1.0 - d) / edge))
                    blend_px(buf, w, h, x, y, color, a)
                else:
                    set_px(buf, w, h, x, y, color)


def draw_apple_logo(buf, w, h, cx, cy, size, color):
    """Draw a stylized Apple-like logo using geometric primitives."""
    r = size * 0.42
    offset = r * 0.55
    # Body
    fill_circle(buf, w, h, cx - offset * 0.45, cy + r * 0.05, r, color)
    fill_circle(buf, w, h, cx + offset * 0.45, cy + r * 0.05, r, color)
    fill_ellipse(buf, w, h, cx, cy + r * 0.15, r * 0.55, r * 0.92, color)
    # Top indent
    fill_ellipse(buf, w, h, cx, cy - r * 0.75, r * 0.22, r * 0.20, BG)
    # Bottom smoothing
    fill_ellipse(buf, w, h, cx, cy + r * 0.95, r * 0.18, r * 0.12, BG)
    # Bite (right)
    bite_r = r * 0.52
    bite_cx = cx + r * 0.95
    bite_cy = cy - r * 0.05
    fill_circle(buf, w, h, bite_cx, bite_cy, bite_r, BG)
    # Leaf
    leaf_cx = cx + r * 0.18
    leaf_cy = cy - r * 0.95
    leaf_rx = r * 0.38
    leaf_ry = r * 0.18
    angle = -0.6
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    x0 = int(leaf_cx - leaf_rx - 4)
    x1 = int(leaf_cx + leaf_rx + 4)
    y0 = int(leaf_cy - leaf_rx - 4)
    y1 = int(leaf_cy + leaf_rx + 4)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            dx = x - leaf_cx
            dy = y - leaf_cy
            lx = dx * cos_a + dy * sin_a
            ly = -dx * sin_a + dy * cos_a
            v = (lx / leaf_rx) ** 2 + (ly / leaf_ry) ** 2
            if v <= 1.0:
                d = math.sqrt(v)
                edge = 1.0 / max(leaf_rx, leaf_ry)
                if d > 1.0 - edge:
                    a = max(0.0, min(1.0, (1.0 - d) / edge))
                    blend_px(buf, w, h, x, y, color, a)
                else:
                    set_px(buf, w, h, x, y, color)


# Simple 5x7 bitmap font for needed characters
FONT_5X7 = {
    'R': ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    'a': ["00000", "00000", "01110", "00001", "01111", "10001", "01111"],
    'f': ["00110", "01000", "01000", "11100", "01000", "01000", "01000"],
    'i': ["00100", "00000", "01100", "00100", "00100", "00100", "01110"],
    'O': ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    'S': ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    ' ': ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
}


def draw_text(buf, w, h, text, cx, cy, scale, color, spacing=1):
    char_w = 5 * scale
    char_h = 7 * scale
    total_w = len(text) * char_w + (len(text) - 1) * spacing * scale
    x_start = int(cx - total_w / 2)
    y_start = int(cy - char_h / 2)
    for idx, ch in enumerate(text):
        glyph = FONT_5X7.get(ch, FONT_5X7[' '])
        ox = x_start + idx * (char_w + spacing * scale)
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == '1':
                    for sy in range(scale):
                        for sx in range(scale):
                            set_px(buf, w, h, ox + gx * scale + sx, y_start + gy * scale + sy, color)


def encode_png_rgb(buf, w, h):
    """Encode raw RGB buffer as a PNG."""
    def chunk(chunk_type, data):
        c = chunk_type + data
        crc = zlib.crc32(c) & 0xffffffff
        return struct.pack(">I", len(data)) + c + struct.pack(">I", crc)

    raw = bytearray()
    row_bytes = w * 3
    for y in range(h):
        raw.append(0)  # filter type 0
        start = y * row_bytes
        raw.extend(buf[start:start + row_bytes])

    compressed = zlib.compress(bytes(raw), 9)
    out = bytearray()
    out.extend(b"\x89PNG\r\n\x1a\n")
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)  # 8-bit RGB
    out.extend(chunk(b"IHDR", ihdr))
    out.extend(chunk(b"IDAT", compressed))
    out.extend(chunk(b"IEND", b""))
    return bytes(out)


def make_frame(fade=1.0):
    buf = make_canvas(WIDTH, HEIGHT, BG)
    logo_cx = WIDTH // 2
    logo_cy = int(HEIGHT * 0.42)
    logo_size = 260

    fg = tuple(int(BG[i] + (FG[i] - BG[i]) * fade) for i in range(3))
    accent = tuple(int(BG[i] + (ACCENT[i] - BG[i]) * fade) for i in range(3))

    draw_apple_logo(buf, WIDTH, HEIGHT, logo_cx, logo_cy, logo_size, fg)

    text = "RafiOS"
    text_cx = WIDTH // 2
    text_cy = logo_cy + int(logo_size * 0.75) + 70
    draw_text(buf, WIDTH, HEIGHT, text, text_cx, text_cy, scale=6, color=accent, spacing=1)
    return buf


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    part1_frames = 20
    part2_frames = 30

    desc = f"{WIDTH} {HEIGHT} {FPS}\n"
    desc += "p 1 0 part0\n"
    desc += "p 0 0 part1\n"

    with zipfile.ZipFile(OUT_PATH, "w", compression=zipfile.ZIP_STORED) as z:
        z.writestr("desc.txt", desc)

        # Part 0: fade in
        for i in range(part1_frames):
            fade = (i + 1) / float(part1_frames)
            fade = 1 - (1 - fade) * (1 - fade)  # ease-out
            frame = make_frame(fade=fade)
            png = encode_png_rgb(frame, WIDTH, HEIGHT)
            name = f"part0/{i:03d}.png"
            z.writestr(name, png)
            print(f"added {name}")

        # Part 1: hold (looped)
        hold = make_frame(fade=1.0)
        hold_png = encode_png_rgb(hold, WIDTH, HEIGHT)
        for i in range(part2_frames):
            name = f"part1/{i:03d}.png"
            z.writestr(name, hold_png)
            print(f"added {name}")

    print(f"\nBootanimation created: {OUT_PATH}")
    size = os.path.getsize(OUT_PATH)
    print(f"Size: {size} bytes ({size/1024/1024:.2f} MB)")


if __name__ == "__main__":
    main()
