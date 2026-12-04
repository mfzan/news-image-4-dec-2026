#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024, deterministic).

Pure Pillow, no network, no clock, no randomness: the same input always
produces the same bytes. Run:  python3 build_image.py
Writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

W, H = 1024, 1024
PAPER = (250, 244, 230)      # warm newsprint
INK = (18, 18, 18)
RED = (158, 24, 24)
NAVY = (24, 44, 84)
GREY = (96, 90, 82)
LAND = (216, 203, 178)
LAND_EDGE = (120, 108, 88)
RULE = (60, 55, 48)

# ---------------------------------------------------------------- stories
# 36 real stories reported on Friday 4 December 2026 (or the days just
# before it, as carried in that day's papers), six per continent.
# Sources: Reuters, BBC, AP, AFP, CoinDesk, ABC, RNZ.
STORIES = {
    "AFRICA": [
        "UAE quits Sudan peace Quad",
        "19m Sudanese face hunger, UN warns",
        "UN condemns drone hit on Sudan aid house",
        "DR Congo Ebola toll passes 6,000",
        "Hakimi is African Player of Year again",
        "100+ feared dead off Mauritania coast",
    ],
    "ASIA": [
        "Kim ends first state visit to China",
        "India passes women's quota bills",
        "Five tankers hit mines at Hormuz",
        "Rain floods Gaza displacement camps",
        "Nepal flood toll rises to 5,366",
        "Gukesh draws Game 7 of chess final",
    ],
    "EUROPE": [
        "Russia hits Kyiv for third day running",
        "Opera house scarred; 10 killed in Kyiv",
        "Magnitude 5.5 quake shakes Turkey",
        "German EV sales outpace hybrids",
        "S\u00e1nchez faces first graft probe",
        "Norway to axe Nobel committee chief",
    ],
    "N. AMERICA": [
        "Bitcoin crashes below $53,000",
        "Epstein files bill lands on Trump's desk",
        "Nvidia chief grilled over China chips",
        "Trump issues 63 pardons",
        "Jobs report due as Fed hike looms",
        "Qu\u00e9bec tables eviction-protection bill",
    ],
    "S. AMERICA": [
        "Lula re-elected; Bolsonaro flees to US",
        "Machado returns to Venezuela",
        "Milei takes Mercosur chair",
        "Paraguay ex-first lady charged",
        "Brazil, Venezuela talk $2bn debt",
        "Court backs Falklands oil drilling",
    ],
    "OCEANIA": [
        "Australia bakes: 40C in every state",
        "El Nino drought grips Pacific islands",
        "PNG votes down Bougainville bid",
        "Fiji, Australia seal Vuvale pact",
        "Samoa rugby leaps past England",
        "Japan meets Pacific ministers in Suva",
    ],
}
ORDER = ["AFRICA", "ASIA", "EUROPE", "N. AMERICA", "S. AMERICA", "OCEANIA"]

# ---------------------------------------------------------------- fonts
def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- map
# Rough continent outlines in (lon, lat); projected equirectangular into
# the map box. Schematic on purpose: a newspaper atlas, not a survey map.
CONTINENTS = {
    "N. AMERICA": [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 80),
                    (-85, 70), (-75, 62), (-60, 47), (-70, 42), (-75, 35),
                    (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
                    (-125, 40), (-140, 60), (-165, 60)],
    "S. AMERICA": [(-80, 10), (-75, 5), (-60, 5), (-50, 0), (-35, -8),
                    (-40, -20), (-48, -28), (-58, -35), (-65, -45), (-70, -55),
                    (-73, -40), (-73, -20), (-80, -5)],
    "EUROPE": [(-10, 36), (-5, 44), (0, 50), (5, 58), (10, 57), (18, 56),
               (20, 60), (28, 71), (40, 68), (45, 60), (30, 55), (25, 45),
               (20, 40), (12, 44), (3, 43), (-2, 37), (-9, 38)],
    "AFRICA": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
               (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
               (32, -29), (25, -34), (18, -35), (15, -27), (12, -18),
               (9, -1), (9, 4), (-8, 5), (-15, 11)],
    "ASIA": [(40, 68), (55, 72), (70, 72), (90, 75), (110, 77), (130, 72),
             (160, 70), (178, 66), (170, 60), (160, 55), (142, 50),
             (140, 40), (130, 33), (122, 30), (110, 20), (105, 8),
             (100, 8), (95, 15), (90, 22), (80, 15), (77, 8), (72, 20),
             (65, 25), (58, 26), (52, 28), (48, 30), (43, 35), (40, 40)],
    "OCEANIA": [(113, -22), (114, -30), (115, -35), (124, -33), (129, -32),
                (132, -32), (137, -35), (140, -38), (145, -38), (150, -37),
                (153, -32), (153, -27), (146, -19), (142, -11), (137, -12),
                (132, -12), (126, -14), (122, -17), (114, -20)],
}
# label anchor (lon, lat) per continent, for the name + count text
LABELS = {
    "N. AMERICA": (-100, 52),
    "S. AMERICA": (-60, -18),
    "EUROPE": (12, 58),
    "AFRICA": (20, 2),
    "ASIA": (100, 54),
    "OCEANIA": (135, -26),
}
# one red marker dot per story, at its approximate (lon, lat)
MARKERS = {
    "AFRICA": [(-8, 20), (32, 15), (30, 12), (25, -2), (-8, 32), (-17, 19)],
    "ASIA": [(127, 40), (77, 21), (57, 26), (34, 31), (85, 28), (77, 13)],
    "EUROPE": [(30, 50), (30, 50), (33, 40), (10, 51), (-4, 40), (11, 60)],
    "N. AMERICA": [(-74, 41), (-77, 39), (-122, 37), (-77, 39), (-77, 39), (-73, 46)],
    "S. AMERICA": [(-47, -16), (-67, 10), (-58, -35), (-57, -25), (-47, -16), (-59, -52)],
    "OCEANIA": [(151, -34), (178, -18), (147, -6), (178, -18), (172, -15), (178, -18)],
}


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 170) / 360.0 * (x1 - x0)
    y = y0 + (78 - lat) / 135.0 * (y1 - y0)
    return (x, y)


# ---------------------------------------------------------------- draw
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin
    right = W - mx

    # ---- masthead ------------------------------------------------------
    d.text((mx, 14), "THE WORLD", font=SERIF_B(78), fill=INK)
    # date line under the nameplate
    d.line([(mx, 108), (right, 108)], fill=RULE, width=3)
    d.line([(mx, 112), (right, 112)], fill=RULE, width=1)
    small = SANS_B(15)
    d.text((mx, 118), "FRIDAY 4 DECEMBER 2026", font=small, fill=INK)
    mid = "ONE FRONT PAGE  \u00b7  36 STORIES  \u00b7  6 CONTINENTS"
    draw_center(d, W // 2, 118, mid, small, fill=RED)
    d.text((right - d.textlength("PRICE: ONE DAY", font=small), 118),
           "PRICE: ONE DAY", font=small, fill=INK)

    # ---- banner lead ---------------------------------------------------
    d.line([(mx, 144), (right, 144)], fill=RULE, width=1)
    draw_center(d, W // 2, 152, "THE DAY'S LEAD", SANS_B(14), fill=RED)
    draw_center(d, W // 2, 172, "BITCOIN CRASHES BELOW $53,000",
                SANS_B(46), fill=INK)
    deck = ("Lowest in two years \u2014 down 11% in a day as an NSA quantum warning "
            "rattles crypto; $1.4bn of bets wiped out")
    draw_center(d, W // 2, 224, deck, SANS(16), fill=GREY)

    # plunge chart: hourly BTC from $58,857 open to $52,033 low on 3 Dec
    cx0, cy0, cx1, cy1 = 300, 246, 724, 302
    d.rectangle([cx0 - 8, cy0 - 6, cx1 + 8, cy1 + 6], outline=RULE, width=1)
    pts = [(300, 248), (360, 253), (420, 262), (480, 257), (540, 274),
           (600, 290), (660, 285), (724, 300)]
    d.line(pts, fill=RED, width=3)
    d.ellipse([718, 294, 730, 306], fill=RED)
    d.text((cx0 - 8, cy1 + 10), "$58,857 open", font=SANS(11), fill=GREY)
    label = "$52,033 low"
    d.text((cx1 + 8 - d.textlength(label, font=SANS(11)), cy1 + 10),
           label, font=SANS(11), fill=RED)

    # ---- world map -----------------------------------------------------
    map_y0, map_y1 = 342, 512
    d.line([(mx, map_y0 - 14), (right, map_y0 - 14)], fill=RULE, width=1)
    draw_center(d, W // 2, map_y0 - 10,
                "THE WORLD AT A GLANCE \u2014 EVERY STORY MARKED BY CONTINENT",
                SANS_B(13), fill=INK)
    box = (mx, map_y0 + 8, right, map_y1)
    # graticule
    for lon in range(-150, 181, 30):
        x = box[0] + (lon + 170) / 360.0 * (box[2] - box[0])
        d.line([(x, box[1]), (x, box[3])], fill=(228, 220, 202), width=1)
    for lat in (60, 30, 0, -30):
        y = box[1] + (78 - lat) / 135.0 * (box[3] - box[1])
        d.line([(box[0], y), (box[2], y)], fill=(228, 220, 202), width=1)
    for name, poly in CONTINENTS.items():
        pts = [project(lon, lat, box) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
        # New Zealand as a small filled sliver, too narrow for a label
        if name == "OCEANIA":
            nz = [project(lon, lat, box) for lon, lat in
                  [(167, -35), (174, -37), (178, -38), (175, -41),
                   (168, -46), (167, -45)]]
            d.polygon(nz, fill=LAND, outline=LAND_EDGE)
        for lon, lat in MARKERS[name]:
            x, y = project(lon, lat, box)
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=RED)
        lx, ly = project(*LABELS[name], box)
        label = name
        lw = d.textlength(label, font=SANS_B(13))
        d.text((lx - lw / 2, ly - 20), label, font=SANS_B(13), fill=INK)
        count = "6 STORIES"
        cw = d.textlength(count, font=SANS_B(11))
        d.text((lx - cw / 2, ly - 5), count, font=SANS_B(11), fill=RED)

    # ---- six continent columns ----------------------------------------
    col_y0 = 530
    col_gap = 12
    col_w = (right - mx - 5 * col_gap) // 6
    head_f = SANS_B(15)
    body_f = SANS(14)
    num_f = SANS_B(14)
    for i, name in enumerate(ORDER):
        x0 = mx + i * (col_w + col_gap)
        x1 = x0 + col_w
        # navy header bar
        d.rectangle([x0, col_y0, x1, col_y0 + 30], fill=NAVY)
        draw_center(d, (x0 + x1) // 2, col_y0 + 7, name, head_f, fill=(255, 255, 255))
        y = col_y0 + 42
        for n, story in enumerate(STORIES[name], 1):
            num = f"{n}."
            d.text((x0, y), num, font=num_f, fill=RED)
            tx = x0 + 20
            lines = wrap(d, story, body_f, x1 - tx - 2)
            for line in lines:
                d.text((tx, y), line, font=body_f, fill=INK)
                y += 19
            y += 11  # gap between stories
        # column rule
        if i < 5:
            d.line([(x1 + col_gap // 2, col_y0), (x1 + col_gap // 2, y)],
                   fill=(200, 190, 170), width=1)

    # ---- footer ---------------------------------------------------------
    fy = 936
    d.line([(mx, fy), (right, fy)], fill=RULE, width=2)
    draw_center(d, W // 2, fy + 8,
                "36 STORIES \u00b7 6 CONTINENTS \u00b7 ONE FRONT PAGE",
                SANS_B(14), fill=INK)
    draw_center(d, W // 2, fy + 28,
                "All 36 stories reported on Friday 4 December 2026  \u00b7  "
                "Sources: BBC, Reuters, AP, AFP, CoinDesk",
                SANS(12), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
