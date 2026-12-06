#!/usr/bin/env python3
"""Build entry.png for news-image-20261206.

Draws a 1024x1024 newspaper front page for Sunday 6 December 2026 with
Pillow (DejaVu fonts). All headlines are verified from news summaries read
on 2026-12-06 ~01:00 UTC (SimpleLife, WH News, Argus weekly recap, BAHJOM,
Ghost Signal, Finnhub). Text is drawn with real fonts (no AI image
generation), so every word is legible.
"""
import os
import random
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
MONO = lambda s: font("DejaVuSansMono.ttf", s)

BLACK = (15, 15, 15)
RED = (155, 28, 28)
GREY = (90, 90, 90)
RULE = (40, 40, 40)

img = Image.new("RGB", (W, H), (255, 255, 255))
d = ImageDraw.Draw(img)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def center(y, text, f, fill=BLACK):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)

def rule(y, x0=32, x1=992, width=2):
    d.line([(x0, y), (x1, y)], fill=RULE, width=width)

# --- border ---
d.rectangle([16, 16, W - 17, H - 17], outline=BLACK, width=3)

# --- masthead ---
center(30, "THE WORLD", SERIF_B(104))
rule(150)
center(160, "S U N D A Y  6  D E C E M B E R  2 0 2 6", SANS(21))
center(188, "ONE DAY  ·  ONE PICTURE", SANS_B(17), fill=GREY)
rule(216)

# --- lead kicker + headline ---
center(228, "FORT HOOD  ·  TEXAS", SANS_B(19), fill=RED)
center(254, "EXECUTED AT FORT HOOD", SERIF_B(56))
stand = ("Former Army Major Nidal Hasan is executed by firing squad on Saturday "
         "\u2014 the first US military execution in 65 years; he killed "
         "13 people in 2009.")
sy = 318
for line in wrap(stand, SERIF(23), 928):
    center(sy, line, SERIF(23))
    sy += 30

# --- drawn panel: dawn over Fort Hood, flag at half-mast ---
px0, py0, px1, py1 = 32, 384, 992, 554
panel = Image.new("RGB", (px1 - px0, py1 - py0))
pd = ImageDraw.Draw(panel)
pw, ph = panel.size
for yy in range(ph):
    t = yy / ph
    r = int(24 + (232 - 24) * t)
    g = int(32 + (150 - 32) * t)
    b = int(64 + (92 - 64) * t)
    pd.line([(0, yy), (pw, yy)], fill=(r, g, b))
# low sun glow on the horizon
glow = Image.new("RGB", (pw, ph), (0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([pw * 0.68 - 70, ph - 95, pw * 0.68 + 70, ph + 45], fill=(255, 170, 70))
panel = Image.blend(panel, Image.composite(glow, panel, glow.convert("L").point(lambda v: v // 2)), 0.0)
pd = ImageDraw.Draw(panel)
# distant base buildings silhouette
random.seed(6)
x = 0
while x < pw:
    bw = random.randint(40, 80)
    bh = random.randint(30, 70)
    pd.rectangle([x, ph - bh - 18, x + bw, ph - 18], fill=(16, 16, 24))
    for wy in range(ph - bh - 10, ph - 26, 12):
        for wx in range(x + 6, x + bw - 6, 12):
            if random.random() < 0.25:
                pd.rectangle([wx, wy, wx + 5, wy + 6], fill=(255, 215, 106))
    x += bw + random.randint(4, 12)
# ground
pd.rectangle([0, ph - 18, pw, ph], fill=(12, 12, 18))
# flagpole with flag at half-mast
pole_x = int(pw * 0.30)
pd.rectangle([pole_x - 2, 18, pole_x + 2, ph - 18], fill=(210, 210, 210))
pd.ellipse([pole_x - 5, 12, pole_x + 5, 22], fill=(230, 200, 90))
fx0, fy0 = pole_x + 3, 52
fw, fh = 150, 84
for i in range(7):
    col = (178, 34, 52) if i % 2 == 0 else (240, 240, 240)
    pd.rectangle([fx0, fy0 + i * (fh // 7), fx0 + fw, fy0 + (i + 1) * (fh // 7)], fill=col)
pd.rectangle([fx0, fy0, fx0 + 60, fy0 + 40], fill=(30, 50, 110))
for sy2 in range(fy0 + 6, fy0 + 38, 8):
    for sx2 in range(fx0 + 6, fx0 + 54, 9):
        pd.point((sx2, sy2), fill=(240, 240, 240))
img.paste(panel, (px0, py0))
d.rectangle([px0, py0, px1, py1], outline=BLACK, width=2)
center(560, "The flag at half-mast over Fort Hood, Texas, at dawn on Saturday.  Illustration.",
       SERIF(16), fill=GREY)
rule(586)

# --- story grid: 2 columns x 4 rows ---
stories = [
    ("MARKETS", "Bitcoin breaks",
     "Bitcoin crashes below $42,000 overnight, down about 17% in a day; gold climbs toward $3,800."),
    ("CHINA", "26 die in tunnel fire",
     "A truck fire traps vehicles in an expressway tunnel in eastern China; 26 people are killed."),
    ("PAKISTAN", "Mine siege in Balochistan",
     "Militants storm the Reko Diq copper mine; five killed and hostages seized, gunmen later killed."),
    ("STRAIT OF HORMUZ", "F-16 goes down",
     "A US F-16 goes down near the Strait of Hormuz on Friday; the pilot is rescued."),
    ("YEMEN", "Riyadh under threat",
     "Houthis threaten Riyadh as the Saudi-led coalition answers with strikes."),
    ("UKRAINE", "600,000 dead",
     "Britain's spy chief says more than 600,000 Russian troops have been killed in Ukraine."),
    ("BEIJING", "Kim visits China",
     "North Korea's Kim Jong Un makes his first state visit to China and holds talks with Xi."),
    ("JERUSALEM", "Netanyahu on the edge",
     "Eisenkot closes in on ousting Netanyahu after clinching a key coalition deal."),
]
col_w = 464
col_x = [32, 528]
row_y = 598
row_h = 88
for i, (kicker, head, body) in enumerate(stories):
    cx = col_x[i % 2]
    cy = row_y + (i // 2) * row_h
    d.text((cx, cy), kicker, font=SANS_B(15), fill=RED)
    d.text((cx, cy + 20), head, font=SERIF_B(25), fill=BLACK)
    by = cy + 50
    for line in wrap(body, SANS(16), col_w)[:2]:
        d.text((cx, by), line, font=SANS(16), fill=BLACK)
        by += 20

# --- markets strip + footer ---
fy = row_y + 4 * row_h + 6
rule(fy)
center(fy + 10, "MARKETS  ·  24H     BTC ~$43,200  -17%      GOLD ~$3,797  +1.6%      NASDAQ  -2.4%      S&P 500  -1.5%",
       MONO(15))
center(fy + 34, "THE WORLD IN ONE PICTURE  ·  6 DECEMBER 2026  ·  SOURCES: SIMPLELIFE, WH NEWS, ARGUS, GHOST SIGNAL, FINNHUB",
       SANS(13), fill=GREY)

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes", img.size)
