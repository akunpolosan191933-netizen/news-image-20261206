#!/usr/bin/env python3
import binascii
import math
import os
import struct
import zlib

# 5x7 Bitmap Font Table for A-Z, 0-9, space, '.', ',', '\'', '-', ':', '%'
GLYPHS = {
    'A': [
        " ### ",
        "#   #",
        "#   #",
        "#####",
        "#   #",
        "#   #",
        "#   #"
    ],
    'B': [
        "#### ",
        "#   #",
        "#### ",
        "#   #",
        "#   #",
        "#   #",
        "#### "
    ],
    'C': [
        " ####",
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        " ####"
    ],
    'D': [
        "#### ",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#### "
    ],
    'E': [
        "#####",
        "#    ",
        "#    ",
        "#### ",
        "#    ",
        "#    ",
        "#####"
    ],
    'F': [
        "#####",
        "#    ",
        "#    ",
        "#### ",
        "#    ",
        "#    ",
        "#    "
    ],
    'G': [
        " ####",
        "#    ",
        "#    ",
        "# ###",
        "#   #",
        "#   #",
        " ####"
    ],
    'H': [
        "#   #",
        "#   #",
        "#   #",
        "#####",
        "#   #",
        "#   #",
        "#   #"
    ],
    'I': [
        "#####",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "#####"
    ],
    'J': [
        "  ###",
        "   # ",
        "   # ",
        "   # ",
        "   # ",
        "#  # ",
        " ##  "
    ],
    'K': [
        "#   #",
        "#  # ",
        "# #  ",
        "##   ",
        "# #  ",
        "#  # ",
        "#   #"
    ],
    'L': [
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#####"
    ],
    'M': [
        "#   #",
        "## ##",
        "# # #",
        "#   #",
        "#   #",
        "#   #",
        "#   #"
    ],
    'N': [
        "#   #",
        "##  #",
        "# # #",
        "#  ##",
        "#   #",
        "#   #",
        "#   #"
    ],
    'O': [
        " ### ",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        " ### "
    ],
    'P': [
        "#### ",
        "#   #",
        "#   #",
        "#### ",
        "#    ",
        "#    ",
        "#    "
    ],
    'Q': [
        " ### ",
        "#   #",
        "#   #",
        "#   #",
        "# # #",
        "#  # ",
        " ## #"
    ],
    'R': [
        "#### ",
        "#   #",
        "#   #",
        "#### ",
        "# #  ",
        "#  # ",
        "#   #"
    ],
    'S': [
        " ####",
        "#    ",
        "#    ",
        " ### ",
        "    #",
        "    #",
        "#### "
    ],
    'T': [
        "#####",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  "
    ],
    'U': [
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        " ### "
    ],
    'V': [
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        " # # ",
        "  #  "
    ],
    'W': [
        "#   #",
        "#   #",
        "#   #",
        "# # #",
        "# # #",
        "## ##",
        "#   #"
    ],
    'X': [
        "#   #",
        "#   #",
        " # # ",
        "  #  ",
        " # # ",
        "#   #",
        "#   #"
    ],
    'Y': [
        "#   #",
        "#   #",
        " # # ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  "
    ],
    'Z': [
        "#####",
        "    #",
        "   # ",
        "  #  ",
        " #   ",
        "#    ",
        "#####"
    ],
    '0': [
        " ### ",
        "#  ##",
        "# # #",
        "# # #",
        "##  #",
        "#   #",
        " ### "
    ],
    '1': [
        "  #  ",
        " ##  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "#####"
    ],
    '2': [
        " ### ",
        "#   #",
        "    #",
        "   # ",
        "  #  ",
        " #   ",
        "#####"
    ],
    '3': [
        " ####",
        "    #",
        "    #",
        "  ## ",
        "    #",
        "    #",
        "#### "
    ],
    '4': [
        "   # ",
        "  ## ",
        " # # ",
        "#  # ",
        "#####",
        "   # ",
        "   # "
    ],
    '5': [
        "#####",
        "#    ",
        "#### ",
        "    #",
        "    #",
        "#   #",
        " ### "
    ],
    '6': [
        " ### ",
        "#    ",
        "#### ",
        "#   #",
        "#   #",
        "#   #",
        " ### "
    ],
    '7': [
        "#####",
        "    #",
        "   # ",
        "  #  ",
        " #   ",
        " #   ",
        " #   "
    ],
    '8': [
        " ### ",
        "#   #",
        "#   #",
        " ### ",
        "#   #",
        "#   #",
        " ### "
    ],
    '9': [
        " ### ",
        "#   #",
        "#   #",
        " ####",
        "    #",
        "   # ",
        " ##  "
    ],
    ' ': [
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        "     "
    ],
    '.': [
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        " ##  ",
        " ##  "
    ],
    ',': [
        "     ",
        "     ",
        "     ",
        "     ",
        " ##  ",
        " ##  ",
        " #   "
    ],
    "'": [
        " ##  ",
        " ##  ",
        " #   ",
        "     ",
        "     ",
        "     ",
        "     "
    ],
    '-': [
        "     ",
        "     ",
        "     ",
        "#####",
        "     ",
        "     ",
        "     "
    ],
    ':': [
        "     ",
        " ##  ",
        " ##  ",
        "     ",
        " ##  ",
        " ##  ",
        "     "
    ],
    '%': [
        "##  #",
        "## # ",
        "  #  ",
        " #   ",
        "#  ##",
        "   ##",
        "     "
    ]
}


class Canvas:
    def __init__(self, width=1024, height=1024, bg_color=(15, 30, 58)):
        self.width = width
        self.height = height
        self.buffer = bytearray(width * height * 3)
        self.fill_rect(0, 0, width, height, bg_color)

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, min(self.width, x))
        x1 = max(0, min(self.width, x + w))
        y0 = max(0, min(self.height, y))
        y1 = max(0, min(self.height, y + h))
        if x0 >= x1 or y0 >= y1:
            return

        r, g, b = color
        row_bytes = bytes([r, g, b]) * (x1 - x0)
        for row in range(y0, y1):
            idx = (row * self.width + x0) * 3
            self.buffer[idx : idx + len(row_bytes)] = row_bytes

    def draw_rect_outline(self, x, y, w, h, thickness, color):
        self.fill_rect(x, y, w, thickness, color)                # top
        self.fill_rect(x, y + h - thickness, w, thickness, color) # bottom
        self.fill_rect(x, y, thickness, h, color)                # left
        self.fill_rect(x + w - thickness, y, thickness, h, color) # right

    def draw_line(self, x0, y0, x1, y1, color, thickness=1):
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy

        curr_x, curr_y = x0, y0
        half_t = thickness // 2
        while True:
            if thickness == 1:
                if 0 <= curr_x < self.width and 0 <= curr_y < self.height:
                    idx = (curr_y * self.width + curr_x) * 3
                    self.buffer[idx : idx + 3] = bytes(color)
            else:
                self.fill_rect(curr_x - half_t, curr_y - half_t, thickness, thickness, color)

            if curr_x == x1 and curr_y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                curr_x += sx
            if e2 < dx:
                err += dx
                curr_y += sy

    def draw_circle(self, cx, cy, radius, color, thickness=1):
        x = radius
        y = 0
        err = 0
        while x >= y:
            points = [
                (cx + x, cy + y), (cx + y, cy + x),
                (cx - y, cy + x), (cx - x, cy + y),
                (cx - x, cy - y), (cx - y, cy - x),
                (cx + y, cy - x), (cx + x, cy - y)
            ]
            for px, py in points:
                if thickness == 1:
                    if 0 <= px < self.width and 0 <= py < self.height:
                        idx = (py * self.width + px) * 3
                        self.buffer[idx : idx + 3] = bytes(color)
                else:
                    self.fill_rect(px - thickness // 2, py - thickness // 2, thickness, thickness, color)

            y += 1
            err += 1 + 2 * y
            if 2 * (err - x) + 1 > 0:
                x -= 1
                err += 1 - 2 * x

    def fill_circle(self, cx, cy, radius, color):
        for dy in range(-radius, radius + 1):
            dx = int(math.sqrt(max(0, radius * radius - dy * dy)))
            self.fill_rect(cx - dx, cy + dy, 2 * dx + 1, 1, color)

    def draw_glyph(self, x, y, char, scale, color):
        glyph = GLYPHS.get(char, GLYPHS[' '])
        for row_idx, row_str in enumerate(glyph):
            for col_idx, ch in enumerate(row_str):
                if ch == '#':
                    self.fill_rect(x + col_idx * scale, y + row_idx * scale, scale, scale, color)

    def draw_text(self, x, y, text, scale, color):
        curr_x = x
        for char in text.upper():
            if char not in GLYPHS:
                char = ' '
            self.draw_glyph(curr_x, y, char, scale, color)
            curr_x += (5 + 1) * scale
        return curr_x


def text_width(s, scale):
    if not s:
        return 0
    return (len(s) * 5 + (len(s) - 1) * 1) * scale


def wrap_text(s, max_w, scale):
    words = s.split(' ')
    lines = []
    current_line = []
    for word in words:
        test_line = ' '.join(current_line + [word])
        if text_width(test_line, scale) <= max_w:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
                current_line = [word]
            else:
                lines.append(word)
    if current_line:
        lines.append(' '.join(current_line))
    return lines


def draw_wrapped_text(canvas, x, y, text, max_w, scale, color, line_spacing=4, max_lines=4):
    curr_scale = scale
    lines = wrap_text(text, max_w, curr_scale)
    while len(lines) > max_lines and curr_scale > 1:
        curr_scale -= 1
        lines = wrap_text(text, max_w, curr_scale)

    line_h = 7 * curr_scale
    curr_y = y
    for line in lines:
        canvas.draw_text(x, curr_y, line, curr_scale, color)
        curr_y += line_h + line_spacing
    return curr_y - y - line_spacing  # total height drawn


def draw_lead_graphic(canvas, x, y, w, h):
    # Card background and border for lead graphic
    canvas.fill_rect(x, y, w, h, (22, 40, 74))
    canvas.draw_rect_outline(x, y, w, h, 2, (59, 130, 246))

    cx, cy = x + w // 2, y + h // 2 - 10

    # Target / radar graphics
    canvas.draw_circle(cx, cy, 80, (225, 29, 72), thickness=2)
    canvas.draw_circle(cx, cy, 55, (244, 63, 94), thickness=1)
    canvas.draw_circle(cx, cy, 30, (251, 113, 133), thickness=1)
    canvas.fill_circle(cx, cy, 6, (239, 68, 68))

    # Crosshair lines
    canvas.draw_line(cx - 95, cy, cx + 95, cy, (244, 63, 94), thickness=2)
    canvas.draw_line(cx, cy - 95, cx, cy + 95, (244, 63, 94), thickness=2)

    # Panel corner accents
    pad = 12
    blen = 20
    canvas.draw_line(x + pad, y + pad, x + pad + blen, y + pad, (56, 189, 248), 2)
    canvas.draw_line(x + pad, y + pad, x + pad, y + pad + blen, (56, 189, 248), 2)
    canvas.draw_line(x + w - pad, y + pad, x + w - pad - blen, y + pad, (56, 189, 248), 2)
    canvas.draw_line(x + w - pad, y + pad, x + w - pad, y + pad + blen, (56, 189, 248), 2)
    canvas.draw_line(x + pad, y + h - pad, x + pad + blen, y + h - pad, (56, 189, 248), 2)
    canvas.draw_line(x + pad, y + h - pad, x + pad, y + h - pad - blen, (56, 189, 248), 2)
    canvas.draw_line(x + w - pad, y + h - pad, x + w - pad - blen, y + h - pad, (56, 189, 248), 2)
    canvas.draw_line(x + w - pad, y + h - pad, x + w - pad, y + h - pad - blen, (56, 189, 248), 2)

    # Graphic status badge
    lbl_w = 120
    lbl_x = cx - lbl_w // 2
    lbl_y = y + h - 35
    canvas.fill_rect(lbl_x, lbl_y, lbl_w, 22, (185, 28, 28))
    tw = text_width("STRIKE ZONE", 1)
    tx = lbl_x + (lbl_w - tw) // 2
    canvas.draw_text(tx, lbl_y + 7, "STRIKE ZONE", 1, (255, 255, 255))


def render_news_image():
    canvas = Canvas(1024, 1024, bg_color=(15, 30, 58))

    # 1. Masthead y 0-110
    canvas.fill_rect(0, 0, 1024, 110, (185, 28, 28))
    canvas.fill_rect(0, 110, 1024, 4, (239, 68, 68))
    masthead_str = "WORLD NEWS - SUNDAY 6 DECEMBER 2026"
    m_w = text_width(masthead_str, 4)
    m_x = (1024 - m_w) // 2
    canvas.draw_text(m_x, 41, masthead_str, 4, (255, 255, 255))

    # 2. Lead Block y 130-430
    canvas.fill_rect(30, 130, 964, 300, (22, 40, 74))
    canvas.draw_rect_outline(30, 130, 964, 300, 2, (37, 99, 235))

    # Lead badge
    canvas.fill_rect(50, 145, 140, 26, (185, 28, 28))
    canvas.draw_text(60, 150, "LEAD STORY", 2, (255, 255, 255))

    # Lead headline scale 5 (or wrapped)
    lead_hl = "ISRAEL KILLS HAMAS MILITARY CHIEF"
    hl_h = draw_wrapped_text(
        canvas, 50, 185, lead_hl, max_w=620, scale=5, color=(255, 255, 255), line_spacing=8, max_lines=3
    )

    # Lead summary scale 3 (or wrapped)
    lead_sum = "GAZA OFFICIALS SAY 6 DEAD IN STRIKE"
    sum_y = 185 + hl_h + 15
    draw_wrapped_text(
        canvas, 50, sum_y, lead_sum, max_w=620, scale=3, color=(203, 213, 225), line_spacing=6, max_lines=3
    )

    # Lead graphic
    draw_lead_graphic(canvas, 700, 145, 270, 270)

    # 3. Story Grid y 450-950
    stories = [
        {
            "x": 40, "y": 450, "w": 452, "h": 150,
            "color": (232, 168, 56),  # #e8a838
            "headline": "RUSSIA HITS ZAPORIZHZHIA, 24 HURT",
            "summary": "OFFICIALS SAY 4 CHILDREN AMONG THE WOUNDED"
        },
        {
            "x": 532, "y": 450, "w": 452, "h": 150,
            "color": (122, 156, 198),  # #7a9cc6
            "headline": "BARRICK HALTS PAKISTAN MINE AFTER SIEGE",
            "summary": "COMPANY SAYS 8 HOSTAGES KILLED IN ATTACK"
        },
        {
            "x": 40, "y": 620, "w": 452, "h": 150,
            "color": (201, 111, 74),  # #c96f4a
            "headline": "VERSTAPPEN WINS ABU DHABI FINALE",
            "summary": "PASSES PIASTRI ON PENULTIMATE LAP"
        },
        {
            "x": 532, "y": 620, "w": 452, "h": 150,
            "color": (46, 139, 106),  # #2e8b6a
            "headline": "SCHUMER WONT SEEK REELECTION IN 2028",
            "summary": "DEMOCRAT LEADER ENDS 50 YEAR CAREER"
        },
        {
            "x": 40, "y": 790, "w": 944, "h": 160,
            "color": (142, 107, 191),  # #8e6bbf
            "headline": "EISENKOT SAYS NEW GOVERNMENT FORMED",
            "summary": "BEATS MIDNIGHT DEADLINE TO OUST NETANYAHU"
        }
    ]

    for st in stories:
        bx, by, bw, bh = st["x"], st["y"], st["w"], st["h"]
        canvas.fill_rect(bx, by, bw, bh, (22, 40, 74))
        canvas.draw_rect_outline(bx, by, bw, bh, 1, (51, 65, 85))

        # Marker square 24x24 at left
        canvas.fill_rect(bx + 8, by + 16, 24, 24, st["color"])

        # Headline scale 3 and summary scale 2 starting at block_x + 36
        text_x = bx + 36
        max_w = (bx + bw - 10) - text_x

        hl_h = draw_wrapped_text(
            canvas, text_x, by + 14, st["headline"], max_w=max_w, scale=3, color=(255, 255, 255), line_spacing=4, max_lines=3
        )

        sum_y = by + 14 + hl_h + 8
        draw_wrapped_text(
            canvas, text_x, sum_y, st["summary"], max_w=max_w, scale=2, color=(148, 163, 184), line_spacing=4, max_lines=3
        )

    # 4. Footer strip y 960-1000
    canvas.draw_line(40, 955, 984, 955, (255, 255, 255), thickness=1)
    footer_str = "SUNDAY 6 DECEMBER 2026 - WORLD NEWS IN ONE IMAGE"
    f_w = text_width(footer_str, 2)
    f_x = (1024 - f_w) // 2
    canvas.draw_text(f_x, 968, footer_str, 2, (255, 255, 255))

    return encode_png(1024, 1024, canvas.buffer)


def encode_png(width, height, rgb_buffer):
    raw_data = bytearray()
    row_stride = width * 3
    for y in range(height):
        raw_data.append(0)  # Filter type 0 (None)
        offset = y * row_stride
        raw_data.extend(rgb_buffer[offset : offset + row_stride])

    compressed = zlib.compress(bytes(raw_data), level=9)

    def chunk(chunk_type, data):
        length = len(data)
        crc = binascii.crc32(chunk_type + data) & 0xFFFFFFFF
        return struct.pack('>I', length) + chunk_type + data + struct.pack('>I', crc)

    png_data = bytearray(b'\x89PNG\r\n\x1a\n')
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    png_data.extend(chunk(b'IHDR', ihdr_data))
    png_data.extend(chunk(b'IDAT', compressed))
    png_data.extend(chunk(b'IEND', b''))
    return bytes(png_data)


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    png_bytes = render_news_image()
    filepath = os.path.join(outdir, "entry.png")
    with open(filepath, "wb") as f:
        f.write(png_bytes)


if __name__ == "__main__":
    main()
