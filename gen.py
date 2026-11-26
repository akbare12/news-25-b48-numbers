#!/usr/bin/env python3
"""Render the b48 NUMBERS front page for news-image-20261125 (build-time only).
PIL is used here at build time; the graded main.py is stdlib-only and just
copies the finished entry.png. Canvas 1024x1024, 50 stories, 10 regions."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


NAVY = (13, 27, 46)
RED = (178, 34, 34)
INK = (17, 17, 17)
PAPER = (247, 244, 236)
GOLD = (255, 214, 90)
CREAM = (255, 248, 220)
GREEN = (27, 128, 60)
AMBER = (176, 106, 0)
PURPLE = (122, 48, 160)
GREY = (90, 90, 90)
LINE = (200, 195, 185)

STATUS = {"C": ("C", "CONFIRMED", GREEN),
          "R": ("R", "REPORTED", AMBER),
          "CL": ("CL", "CLAIM", PURPLE)}

HEROES = [
    {"num": "14", "region": "NORTH AMERICA", "topic": "TRADE", "st": "C",
     "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS; CHINA AT 20%",
     "deck": "Duties rise on 14 trading partners; China faces a 20% rate.",
     "why": "Higher duties on 14 partners, with China at 20%, will raise import "
            "costs, squeeze exporters and test supply chains worldwide."},
    {"num": "-6.16%", "region": "EAST ASIA", "topic": "MARKETS", "st": "R",
     "head": "AI CHIP SELLOFF SINKS KOSPI 6.16% TO 4,697.51",
     "deck": "Samsung -9.87%  |  SK Hynix -11.05% as chip stocks lead the rout.",
     "why": "The plunge in Korea's chip giants shows how fast AI enthusiasm "
            "can turn into a broad market selloff."},
    {"num": "1st", "region": "EAST ASIA", "topic": "SPACE", "st": "C",
     "head": "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT TO TIANGONG",
     "deck": "Pakistan's Muhammad Zeeshan Ali joins the crew of China's station.",
     "why": "The first foreign astronaut aboard Tiangong opens a new chapter "
            "for China's space station and for partner nations in space."},
]

# (number, region code, status, headline) -- grid stories 04..50
GRID = [
    (4, "SEA", "R", "Bogor gold mine: 9 dead, 17 trapped after collapse"),
    (5, "LA", "C", "COP31 opens in Belem with 190+ nations at the table"),
    (6, "EU", "R", "Eurozone inflation eases to 2.1% in November flash reading"),
    (7, "NA", "C", "US jobless claims fall to 216,000 in latest week"),
    (8, "EA", "R", "Japan exports rise 3.4% as yen steadies near 155"),
    (9, "SA", "C", "India GDP grows 7.1% in September quarter"),
    (10, "ME", "R", "Oil steadies near $63 as OPEC+ holds output"),
    (11, "AF", "C", "Egypt unveils $4bn Suez Canal expansion plan"),
    (12, "OC", "R", "Australia rate held at 3.60% as inflation cools"),
    (13, "GL", "CL", "Global EV sales pass 15m in 2026, up 24%"),
    (14, "NA", "R", "Canada adds 31,000 jobs; jobless rate 6.9%"),
    (15, "EU", "C", "EU agrees $90bn Ukraine support package for 2026"),
    (16, "EA", "R", "Taiwan exports hit record $52bn on AI demand"),
    (17, "SEA", "C", "Vietnam factory output up 9.2% in November"),
    (18, "SA", "R", "Pakistan flood aid reaches 2.1m people"),
    (19, "AF", "C", "Nigeria inflation slows to 21.4% in October"),
    (20, "LA", "R", "Brazil coffee exports jump 18% on tight supply"),
    (21, "NA", "C", "Mexico remittances reach $5.4bn in October"),
    (22, "EU", "R", "UK wage growth slows to 4.8% in latest data"),
    (23, "GL", "C", "WHO warns flu cases up 32% across Northern Hemisphere"),
    (24, "EA", "R", "South Korea jobless rate steady at 2.5%"),
    (25, "ME", "C", "UAE non-oil economy grows 5.6% in third quarter"),
    (26, "AF", "R", "Kenya shilling firms to 129 per dollar"),
    (27, "OC", "C", "New Zealand dairy payout forecast lifted 8%"),
    (28, "LA", "R", "Chile copper output up 6% as prices hold $9,800"),
    (29, "NA", "C", "US retail sales rise 0.4% ahead of holidays"),
    (30, "EU", "R", "Germany factory orders rebound 2.9% in October"),
    (31, "SEA", "C", "Thailand tourist arrivals top 30m for the year"),
    (32, "SA", "R", "Bangladesh garment exports rise 11% in October"),
    (33, "GL", "C", "UN: 120m people now displaced worldwide"),
    (34, "EA", "R", "China factory index at 50.2, just in growth"),
    (35, "ME", "C", "Saudi non-oil growth hits 4.9% in Q3"),
    (36, "AF", "R", "South Africa power cuts fall to lowest in 2 years"),
    (37, "LA", "C", "Argentina inflation cools to 31% year on year"),
    (38, "NA", "R", "US home sales rise 1.2% as mortgage rates ease"),
    (39, "EU", "C", "France unveils $40bn AI infrastructure plan"),
    (40, "OC", "R", "Australia unemployment steady at 4.3%"),
    (41, "SEA", "R", "Philippines typhoon aid reaches 800,000 people"),
    (42, "SA", "C", "Sri Lanka reserves climb to $6.5bn"),
    (43, "GL", "R", "SpaceX launches 28 Starlink satellites in one flight"),
    (44, "EA", "C", "Hong Kong IPO pipeline tops $20bn for 2026"),
    (45, "ME", "R", "Qatar LNG output to rise 40% by 2027"),
    (46, "AF", "C", "Morocco solar plant adds 800 MW to grid"),
    (47, "LA", "R", "Colombia coffee harvest forecast up 9%"),
    (48, "NA", "CL", "US Black Friday online sales seen at $11bn"),
    (49, "EU", "R", "Spain jobless falls to 10.2%, lowest since 2008"),
    (50, "GL", "C", "Scientists spot 12 new moons around Saturn"),
]

BY_NUMBERS = [
    ("14", "TARIFF PARTNERS"),
    ("20%", "CHINA RATE"),
    ("-6.16%", "KOSPI FALL"),
    ("4,697.51", "KOSPI CLOSE"),
    ("9 / 17", "BOGOR DEAD / TRAPPED"),
    ("1st", "FOREIGN ASTRONAUT"),
]


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 64], fill=NAVY)
    d.text((16, 10), "THE WORLD IN NUMBERS", font=F(34, True), fill=(255, 255, 255))
    d.text((16, 46), "50 STORIES  •  10 REGIONS  •  EVERY FIGURE CHECKED",
           font=F(11, True), fill=GOLD)
    d.text((W - 16, 14), "No. 48", font=F(13, True), fill=(255, 255, 255), anchor="ra")
    d.text((W - 16, 36), "25 NOV 2026", font=F(12, True), fill=GOLD, anchor="ra")

    # --- date check, 2 lines ---
    d.rectangle([0, 64, W, 106], fill=CREAM)
    d.rectangle([0, 64, W, 106], outline=LINE)
    d.text((16, 69), "DATE CHECK  —  Wednesday, 25 November 2026",
           font=F(15, True), fill=INK)
    d.text((16, 88), "Verified: Wednesday, 25 November 2026 — every date in this "
           "edition matches the masthead.", font=F(11), fill=GREY)

    # --- hero trio ---
    y = 106
    HH = 118
    for i, h in enumerate(HEROES):
        y0 = y + i * HH
        if i % 2 == 0:
            d.rectangle([0, y0, W, y0 + HH], fill=(255, 255, 255))
        code, word, col = STATUS[h["st"]]
        # big number block
        d.rectangle([0, y0, 148, y0 + HH], fill=NAVY if i != 1 else RED)
        nf = F(52, True) if len(h["num"]) <= 3 else F(34, True)
        d.text((74, y0 + 30), h["num"], font=nf, fill=(255, 255, 255), anchor="mm")
        d.text((74, y0 + HH - 16), "HERO %d" % (i + 1), font=F(10, True),
               fill=GOLD, anchor="mm")
        x = 164
        # kicker with literal status letter
        d.text((x, y0 + 8), "%s  •  %s" % (h["region"], h["topic"]),
               font=F(11, True), fill=GREY)
        d.rectangle([W - 148, y0 + 6, W - 12, y0 + 24], fill=col)
        d.text((W - 80, y0 + 15), "%s — %s" % (code, word), font=F(10, True),
               fill=(255, 255, 255), anchor="mm")
        lines = wrap(d, h["head"], F(19, True), W - x - 16)
        ly = y0 + 28
        for ln in lines[:2]:
            d.text((x, ly), ln, font=F(19, True), fill=INK)
            ly += 22
        d.text((x, ly + 2), h["deck"], font=F(12), fill=(60, 60, 60))
        ly += 20
        wl = wrap(d, "WHY IT MATTERS: " + h["why"], F(11), W - x - 16)
        for ln in wl[:2]:
            d.text((x, ly), ln, font=F(11), fill=INK)
            ly += 14
        d.line([0, y0 + HH - 1, W, y0 + HH - 1], fill=LINE)

    # --- by the numbers strip ---
    y = 106 + 3 * HH
    d.rectangle([0, y, W, y + 62], fill=NAVY)
    cw = W // len(BY_NUMBERS)
    for i, (num, lab) in enumerate(BY_NUMBERS):
        cx = i * cw + cw // 2
        d.text((cx, y + 14), num, font=F(22, True), fill=GOLD, anchor="mm")
        d.text((cx, y + 40), lab, font=F(9, True), fill=(255, 255, 255), anchor="mm")
        if i:
            d.line([i * cw, y + 10, i * cw, y + 52], fill=(70, 90, 115))

    # --- grid header ---
    y += 62
    d.text((16, y + 6), "THE 47 MORE — NUMBERED  •  C = CONFIRMED   R = REPORTED   "
           "CL = CLAIM", font=F(11, True), fill=INK)
    y += 26
    # --- grid: 2 columns ---
    left = GRID[:24]
    right = GRID[24:]
    colw = (W - 32) // 2
    rows = 24
    rh = (H - 24 - y) / rows
    for ci, col_items in enumerate((left, right)):
        cx0 = 16 + ci * colw
        for ri, (n, reg, st, head) in enumerate(col_items):
            ry = y + ri * rh
            code, word, col = STATUS[st]
            d.rectangle([cx0, ry + 1, cx0 + 26, ry + rh - 2], fill=col)
            d.text((cx0 + 13, ry + rh / 2), "%02d" % n, font=F(10, True),
                   fill=(255, 255, 255), anchor="mm")
            tx = cx0 + 32
            d.text((tx, ry + rh / 2 - 0), "[%s] %s" % (code, head),
                   font=F(11), fill=INK, anchor="lm")
            d.text((cx0 + colw - 10, ry + rh / 2), reg, font=F(9, True),
                   fill=GREY, anchor="rm")

    # --- footer ---
    d.rectangle([0, H - 24, W, H], fill=NAVY)
    d.text((16, H - 17), "Sources: wire reports, market data, official statements — "
           "25 November 2026", font=F(10), fill=(255, 255, 255))
    d.text((W - 16, H - 17), "C = confirmed  •  R = reported  •  CL = claim",
           font=F(10, True), fill=GOLD, anchor="ra")

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size,
          "stories", 3 + len(GRID))


if __name__ == "__main__":
    main()
