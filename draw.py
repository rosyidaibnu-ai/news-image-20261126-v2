#!/usr/bin/env python3
"""Draw 'The World in One Day - 26 November 2026' as a 1024x1024 PNG.

Deterministic: no randomness, no timestamps, fixed layout. Run:
    python3 draw.py   -> writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

PAPER = (250, 246, 238)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY2 = (28, 46, 84)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
GREY = (90, 90, 90)
LIGHT = (232, 226, 214)
SKY = (214, 228, 238)
ORANGE = (232, 120, 30)
FLAME = (240, 90, 20)

def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines

def para(draw, xy, text, fnt, max_w, fill=INK, leading=1.28):
    x, y = xy
    lh = int(fnt.size * leading)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y

def flame(draw, cx, base_y, s):
    """Simple flame shape centred at cx, base at base_y, height s."""
    pts = [
        (cx, base_y - s),
        (cx + 0.28 * s, base_y - 0.45 * s),
        (cx + 0.42 * s, base_y - 0.62 * s),
        (cx + 0.30 * s, base_y - 0.25 * s),
        (cx + 0.45 * s, base_y),
        (cx - 0.45 * s, base_y),
        (cx - 0.30 * s, base_y - 0.25 * s),
        (cx - 0.42 * s, base_y - 0.62 * s),
        (cx - 0.28 * s, base_y - 0.45 * s),
    ]
    draw.polygon(pts, fill=FLAME)
    draw.polygon([
        (cx, base_y - 0.55 * s),
        (cx + 0.16 * s, base_y - 0.25 * s),
        (cx + 0.22 * s, base_y),
        (cx - 0.22 * s, base_y),
        (cx - 0.16 * s, base_y - 0.25 * s),
    ], fill=(255, 190, 60))

def refinery(draw, x, y, w, h):
    """Small refinery silhouette: tanks + towers + flame, inside box."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    ground = y + h - 18
    draw.rectangle([x, ground, x + w, y + h], fill=(120, 128, 130))
    # storage tanks
    draw.rounded_rectangle([x + 12, ground - 34, x + 52, ground], radius=8,
                           fill=(240, 240, 240), outline=INK, width=2)
    draw.rounded_rectangle([x + 60, ground - 28, x + 94, ground], radius=8,
                           fill=(225, 225, 225), outline=INK, width=2)
    # distillation tower
    draw.rectangle([x + w - 52, ground - 78, x + w - 30, ground], fill=(200, 205, 210), outline=INK, width=2)
    draw.polygon([(x + w - 52, ground - 78), (x + w - 30, ground - 78),
                  (x + w - 41, ground - 96)], fill=(200, 205, 210), outline=INK)
    # stack with smoke drifting left, clear of the tower flame
    draw.rectangle([x + w - 78, ground - 66, x + w - 66, ground], fill=(160, 165, 170), outline=INK, width=2)
    for i, r in enumerate((8, 11, 14)):
        cx = x + w - 96 - i * 14
        cy = ground - 92 - i * 12
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 150))
    flame(draw, x + w - 41, ground - 96, 34)

def bars_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(233, 236, 240))
    vals = [0.35, 0.55, 0.75, 1.0]
    bw = w // 6
    for i, v in enumerate(vals):
        bx = x + 14 + i * (bw + 8)
        bh = int((h - 34) * v)
        draw.rectangle([bx, y + h - 16 - bh, bx + bw, y + h - 16], fill=NAVY2)
    draw.line([x + 8, y + h - 16, x + w - 8, y + h - 16], fill=INK, width=3)
    draw.text((x + 12, y + 6), "%", font=SANS_B(26), fill=RED)

def tanker_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(246, 224, 200))
    # road
    draw.rectangle([x, y + h - 26, x + w, y + h - 14], fill=(90, 90, 90))
    # tank body
    draw.rounded_rectangle([x + 18, y + 42, x + w - 48, y + h - 30], radius=16,
                           fill=(230, 230, 230), outline=INK, width=3)
    # cab
    draw.rectangle([x + w - 46, y + 52, x + w - 14, y + h - 30], fill=RED, outline=INK, width=2)
    draw.rectangle([x + w - 42, y + 58, x + w - 20, y + 74], fill=SKY, outline=INK, width=2)
    # wheels
    for wx in (x + 40, x + 78, x + w - 34):
        draw.ellipse([wx - 11, y + h - 30, wx + 11, y + h - 8], fill=INK)
    flame(draw, x + 62, y + 40, 30)

def drone_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    cx, cy = x + w // 2, y + h // 2 + 6
    # rotors
    for dx, dy in ((-52, -26), (52, -26), (-52, 26), (52, 26)):
        draw.ellipse([cx + dx - 22, cy + dy - 6, cx + dx + 22, cy + dy + 6],
                     outline=INK, width=3)
    # arms + body
    draw.line([cx - 52, cy - 26, cx + 52, cy + 26], fill=INK, width=4)
    draw.line([cx + 52, cy - 26, cx - 52, cy + 26], fill=INK, width=4)
    draw.ellipse([cx - 26, cy - 16, cx + 26, cy + 16], fill=NAVY2, outline=INK, width=2)
    draw.ellipse([cx - 8, cy - 6, cx + 8, cy + 6], fill=RED)
    flame(draw, cx, y + h - 12, 26)

def gavel_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(236, 230, 220))
    # sound block
    draw.rectangle([x + 22, y + h - 34, x + w - 22, y + h - 20], fill=(120, 80, 40))
    # handle
    draw.line([x + 34, y + h - 40, x + w - 60, y + 34], fill=(120, 80, 40), width=10)
    # head
    draw.rectangle([x + w - 78, y + 18, x + w - 22, y + 52], fill=(90, 60, 30), outline=INK, width=2)

def panel(draw, x, y, w, h, kicker, headline, body, icon=None):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=(255, 255, 255))
    pad = 18
    tx = x + pad
    ty = y + 14
    draw.text((tx, ty), kicker, font=SANS_B(17), fill=RED)
    ty += 26
    ty = para(draw, (tx, ty), headline, SANS_B(27), w - 2 * pad, leading=1.12)
    ty += 6
    if icon is not None:
        iw, ih = 150, 118
        ix = x + w - iw - pad
        iy = y + h - ih - 14
        icon(draw, ix, iy, iw, ih)
        body_w = w - 2 * pad - iw - 16
    else:
        body_w = w - 2 * pad
    para(draw, (tx, ty), body, SANS(18), body_w, leading=1.32)

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=GOLD)
    d.text((32, 16), "THE WORLD IN ONE DAY", font=SERIF_B(58), fill=(255, 255, 255))
    d.text((32, 96), "THURSDAY  •  26 NOVEMBER 2026", font=SANS_B(26), fill=GOLD)
    d.text((W - 32, 96), "ONE DAY — ONE WORLD", font=SANS_B(20), fill=(200, 210, 225),
           anchor="ra")

    # ---- Lead story: Gulf / oil ----
    lx, ly, lw, lh = 24, 168, 976, 252
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2, fill=(255, 255, 255))
    d.text((lx + 18, ly + 12), "MIDDLE EAST  •  ENERGY  —  LEAD STORY",
           font=SANS_B(17), fill=RED)
    ty = para(d, (lx + 18, ly + 42), "GULF ON EDGE AS OIL JUMPS",
              SANS_B(40), 600, leading=1.05)
    body = ("Yemen's Houthis claim a strike on Ras Tanura, Saudi Arabia's "
            "biggest refinery, and tankers are hit by mines in the Strait of "
            "Hormuz. Brent crude surges past $94 a barrel as shipping "
            "through the world's oil chokepoint stalls.")
    para(d, (lx + 18, ty + 10), body, SANS(20), 600, leading=1.35)
    refinery(d, lx + 640, ly + 46, 312, 186)

    # ---- Row 1: tariffs + Cairo ----
    panel(d, 24, 436, 480, 216, "TRADE  •  WASHINGTON",
          "TRUMP'S NEW TARIFFS HIT 14 NATIONS",
          "Proposed duties target China, the EU, India, Japan and 10 more "
          "partners — a sweeping new round in the trade war.",
          icon=bars_icon)
    panel(d, 520, 436, 480, 216, "EGYPT  •  CAIRO",
          "TANKER FIRE KILLS 31 IN CAIRO",
          "A fuel tanker overturns and explodes on the Warraq ring road; "
          "21 more are hurt in one of the city's deadliest crashes.",
          icon=tanker_icon)

    # ---- Row 2: Ukraine + Netanyahu ----
    panel(d, 24, 668, 480, 216, "UKRAINE  •  RUSSIA",
          "UKRAINE'S DRONES BURN REFINERIES",
          "Strikes hit Kuibyshev and Syzran plants; over half of Russia's "
          "refining is now out. Kyiv rescue ends: 10 dead.",
          icon=drone_icon)
    panel(d, 520, 668, 480, 216, "ISRAEL  •  JERUSALEM",
          "NETANYAHU BRIBERY CASE TO BE DROPPED",
          "Judges tell prosecutors to drop the Case 4000 bribery charge "
          "against the caretaker PM.",
          icon=gavel_icon)

    # ---- Ticker: also today ----
    ty = 908
    d.rectangle([24, ty, 1000, ty + 74], fill=NAVY)
    d.text((40, ty + 8), "ALSO TODAY", font=SANS_B(18), fill=GOLD)
    ticker = ("Poland sets a no-fly zone near Ukraine  •  N. Korea expels Swiss envoy  •  "
              "Colombia frees 76 hostages  •  Nigeria seizes $227m meth lab  •  "
              "FCC clears SpaceX plan for 1m satellites  •  Thanksgiving in America")
    para(d, (40, ty + 30), ticker, SANS(16), 936, fill=(235, 238, 242), leading=1.15)

    # ---- Footer ----
    d.text((512, 994), "The World in One Day  •  26 November 2026  •  One image, one day's news",
           font=SERIF(18), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png")

if __name__ == "__main__":
    main()
