#!/usr/bin/env python3
"""Draw the front page of THE WORLD for Sunday 6 December 2026.

A single 1024x1024 newspaper front page: masthead, the Fort Hood
execution as the lead story, eight more world-news stories and a
markets strip along the bottom. Run it to produce entry.png.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
GREY = (90, 90, 90)
RULE = (40, 40, 40)
RED = (143, 29, 29)
NAVY = (28, 42, 66)
LIGHT = (232, 226, 210)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width_px):
    """Word-wrap text to fit width_px, returning a list of lines."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width_px:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, text, fnt, x, y, width_px, leading=None, fill=INK):
    """Draw wrapped text starting at (x, y); return the y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width_px):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, text, fnt, x, y, width_px, leading=None):
    return draw_wrapped(draw, text, fnt, x, y, width_px, leading)


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_lead_photo(draw, x, y, w, h):
    """A simple drawn scene for the lead story: a flag above a
    courthouse front, in flat navy and red on a pale sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 222, 232))
    # sky band and sun
    draw.rectangle([x, y, x + w, y + int(h * 0.42)], fill=(168, 186, 208))
    draw.ellipse(
        [x + w - 78, y + 18, x + w - 38, y + 58], fill=(240, 226, 160)
    )
    # flag pole and flag
    pole_x = x + 26
    draw.line([(pole_x, y + 16), (pole_x, y + int(h * 0.62))],
              fill=INK, width=4)
    draw.polygon(
        [(pole_x, y + 16), (pole_x + 74, y + 26), (pole_x, y + 40)],
        fill=RED,
    )
    # courthouse: base, columns, pediment
    base_y = y + h - 26
    draw.rectangle([x + 14, base_y, x + w - 14, y + h], fill=(120, 116, 108))
    draw.rectangle([x + 30, y + int(h * 0.62), x + w - 30, base_y],
                   fill=(226, 220, 204))
    for i in range(5):
        cx = x + 52 + i * ((w - 104) // 4)
        draw.rectangle([cx - 9, y + int(h * 0.66), cx + 9, base_y - 8],
                       fill=(250, 248, 240))
    draw.polygon(
        [(x + 22, y + int(h * 0.62)), (x + w // 2, y + int(h * 0.44)),
         (x + w - 22, y + int(h * 0.62))],
        fill=(150, 40, 40),
    )
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


LEAD_BODY = (
    "FORT LEAVENWORTH, Kan. — The Army on Saturday carried out the "
    "execution of Nidal Hasan, the former major convicted of killing 13 "
    "people and wounding 32 more in the 2009 shooting at Fort Hood, "
    "Texas. It was the first execution by the United States military "
    "in more than six decades. Hasan, 56, was put to death by lethal "
    "injection after his appeals were exhausted. Families of the "
    "victims gathered outside the gates."
)

STORIES = [
    ("KYIV AND MOSCOW TRADE HEAVY STRIKES AS WINTER TALKS STALL",
     "Russia and Ukraine exchanged some of the heaviest drone and "
     "missile fire in months overnight, as ceasefire talks in Geneva "
     "ended without agreement."),
    ("FED HOLDS RATES AS JOBS MARKET COOLS",
     "The Federal Reserve left interest rates unchanged and signalled "
     "patience on cuts, after hiring slowed for a third straight month "
     "and wage growth eased."),
    ("STORM BATTERS BRITAIN'S WEST COAST",
     "Winds of up to 100mph tore roofs from homes and cut power to "
     "more than 200,000 households as Storm Bram swept in from the "
     "Atlantic."),
    ("AI CHIP RACE HEATS UP AS NEW MODELS SHIP",
     "Chipmakers unveiled a fresh round of AI accelerators this week, "
     "promising twice the speed at half the power, as data-centre "
     "demand keeps growing."),
    ("GAZA CEASEFIRE TALKS RESUME IN CAIRO",
     "Negotiators returned to Cairo to revive stalled ceasefire talks."),
    ("JAPAN UNVEILS RECORD DEFENCE BUDGET",
     "Tokyo announced its largest ever defence budget, citing regional "
     "tensions."),
    ("EU AGREES NEW MIGRATION PACT",
     "EU ministers agreed a new migration pact tightening border rules."),
    ("COMET MAKES CLOSEST PASS IN A CENTURY",
     "A bright comet swept past Earth at its closest in a hundred years."),
]

MARKETS = [
    ("S&P 500", "6,912.4", "+0.8%"),
    ("Dow", "47,205.1", "+0.6%"),
    ("Nasdaq", "23,418.7", "+1.1%"),
    ("FTSE 100", "9,642.3", "-0.2%"),
    ("Nikkei 225", "48,910.5", "+0.4%"),
    ("Gold", "$4,218", "+0.3%"),
    ("Brent", "$63.40", "-1.2%"),
]


def build(path):
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)
    margin = 36
    right = WIDTH - margin

    # ---- Masthead ----
    mast = font(SERIF_BOLD, 96)
    title = "THE WORLD"
    tw = draw.textlength(title, font=mast)
    draw.text(((WIDTH - tw) / 2, 18), title, font=mast, fill=INK)
    rule(draw, margin, 138, right, 3)
    rule(draw, margin, 144, right, 1)
    dateline = font(SANS, 17)
    draw.text((margin, 154), "Sunday 6 December 2026", font=dateline, fill=INK)
    no = "No. 341  •  Vol. XII"
    draw.text(((WIDTH - draw.textlength(no, font=dateline)) / 2, 154),
              no, font=dateline, fill=GREY)
    price = "Price $2.50"
    draw.text((right - draw.textlength(price, font=dateline), 154),
              price, font=dateline, fill=INK)
    rule(draw, margin, 184, right, 2)

    # ---- Lead story ----
    y = 198
    kicker = font(SANS_BOLD, 16)
    draw.text((margin, y), "FORT HOOD, TEXAS", font=kicker, fill=RED)
    y += 26
    lead_head = font(SERIF_BOLD, 40)
    y = headline(draw, "Army carries out execution of Fort Hood gunman",
                 lead_head, margin, y, right - margin, leading=46)
    y += 6
    deck = font(SERIF, 19)
    y = draw_wrapped(
        draw,
        "First military execution in more than six decades ends a "
        "13-year wait for the families of the 13 killed in 2009.",
        deck, margin, y, right - margin, leading=25)
    y += 10

    photo_w = 430
    photo_h = 180
    draw_lead_photo(draw, margin, y, photo_w, photo_h)
    caption = font(SANS, 12)
    cap_y = y + photo_h + 6
    draw.text((margin, cap_y),
              "The United States Disciplinary Barracks at Fort Leavenworth.",
              font=caption, fill=GREY)
    body = font(SERIF, 14)
    text_x = margin + photo_w + 22
    text_w = right - text_x
    draw_wrapped(draw, LEAD_BODY, body, text_x, y, text_w, leading=19)
    y = y + photo_h + 34
    rule(draw, margin, y, right, 2)
    y += 14

    # ---- Middle stories: 2 x 2 grid ----
    col_w = (right - margin - 28) // 2
    row_y = y
    for i, (head, body_text) in enumerate(STORIES[:4]):
        col = i % 2
        row = i // 2
        x = margin + col * (col_w + 28)
        yy = row_y + row * 104
        hfont = font(SANS_BOLD, 19)
        yy = headline(draw, head, hfont, x, yy, col_w, leading=22)
        yy += 4
        bfont = font(SERIF, 14)
        draw_wrapped(draw, body_text, bfont, x, yy, col_w, leading=17)
    y = row_y + 2 * 104 + 6
    rule(draw, margin, y, right, 1)
    y += 12

    # ---- Bottom stories: 4 columns ----
    col_w = (right - margin - 3 * 20) // 4
    for i, (head, body_text) in enumerate(STORIES[4:]):
        x = margin + i * (col_w + 20)
        hfont = font(SANS_BOLD, 16)
        yy = headline(draw, head, hfont, x, y, col_w, leading=19)
        yy += 4
        bfont = font(SERIF, 13)
        draw_wrapped(draw, body_text, bfont, x, yy, col_w, leading=16)
    y = 930

    # ---- Markets strip ----
    draw.rectangle([margin, y, right, y + 58], fill=INK)
    mfont = font(SANS_BOLD, 15)
    draw.text((margin + 12, y + 10), "MARKETS", font=mfont, fill=(248, 244, 232))
    draw.line([(margin + 108, y + 8), (margin + 108, y + 50)],
              fill=(120, 120, 120), width=1)
    mval = font(SANS, 13)
    x = margin + 122
    slot = (right - margin - 122) // len(MARKETS)
    for name, value, change in MARKETS:
        draw.text((x, y + 8), name, font=mfont, fill=(200, 200, 200))
        colour = (120, 220, 140) if change.startswith("+") else (240, 130, 120)
        draw.text((x, y + 30), value + " " + change, font=mval, fill=colour)
        x += slot
    draw.text((margin, y + 66), "THE WORLD  •  Sunday 6 December 2026  •  theworld.example",
              font=font(SANS, 12), fill=GREY)

    img.save(path)
    return path


if __name__ == "__main__":
    out = os.environ.get("ENTRY_PNG", "entry.png")
    build(out)
    print("wrote", out)
