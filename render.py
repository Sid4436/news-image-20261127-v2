"""Draws entry.png: one 1024x1024 front page of the world's news of Friday 27 November 2026.

Every story below was reported on 27 Nov 2026 and checked in at least two outlets.
Run: python3 render.py  (needs Pillow and the Noto fonts)
"""
from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
INK = (24, 24, 28)
PAPER = (246, 241, 230)
RULE = (60, 56, 50)
MUTED = (96, 90, 82)
FONT_DIR = "/usr/share/fonts/truetype/noto/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_BLACK = lambda s: font("NotoSerif-Black.ttf", s)
SANS_BOLD = lambda s: font("NotoSans-Bold.ttf", s)
SANS = lambda s: font("NotoSans-Regular.ttf", s)

# (region tag, accent colour, headline lines, deck lines, icon name)
STORIES = [
    ("CANADA", (178, 34, 34), ["Top court largely", "upholds Quebec's", "religious-symbol ban"],
     ["Bill 21 stands for teachers,", "police, judges; MNA face-", "covering rule struck down"], "gavel"),
    ("FRANCE", (30, 70, 150), ["France slips into", "technical recession"],
     ["INSEE revises Q3 GDP to", "-0.2%; Q2 now slightly", "negative too"], "chart"),
    ("NEW ZEALAND", (20, 110, 90), ["Final count: Luxon's", "coalition one seat", "short of majority"],
     ["65 of 130 seats; centrist", "Opportunity Party (7)", "now holds the balance"], "seats"),
    ("UNITED STATES", (70, 70, 80), ["Hackers breach Air", "Force's Cloud One", "platform"],
     ["Reuters: intrusion found", "during an upgrade; data", "loss not yet known"], "lock"),
    ("UKRAINE", (200, 150, 20), ["Zelensky: Putin", "\"can't be a friend\""],
     ["Tells BBC Trump's embrace", "of Putin is \"strange\";", "asks for air defence"], "quote"),
    ("UNITED NATIONS", (0, 120, 170), ["Hunger to worsen", "in 16 hotspots"],
     ["FAO-WFP: famine risk in", "Sudan and South Sudan;", "El Nino adds new areas"], "bowl"),
    ("PHILIPPINES", (120, 40, 120), ["VP Sara Duterte:", "resigning \"out of", "the question\""],
     ["Braces for Senate verdict", "on unexplained-wealth", "impeachment charge"], "podium"),
    ("MEXICO", (0, 104, 71), ["Mexico lodges formal", "complaint over DEA", "tip line"],
     ["Sheinbaum: line seeking", "tips on Sinaloa officials", "breaches sovereignty"], "phone"),
]


def draw_icon(d, kind, cx, cy, r, col):
    """Small flat pictogram for each story, drawn from shapes."""
    if kind == "gavel":
        d.rounded_rectangle([cx - r, cy - r * 0.35, cx + r * 0.2, cy + r * 0.1], 3, fill=col)
        d.line([cx - r * 0.4, cy, cx + r * 0.9, cy + r * 0.9], fill=col, width=int(r * 0.22))
        d.rectangle([cx - r, cy + r * 0.7, cx + r * 0.2, cy + r * 0.95], fill=col)
    elif kind == "chart":
        pts = [(cx - r, cy - r * 0.5), (cx - r * 0.3, cy - r * 0.1), (cx + r * 0.2, cy + r * 0.2), (cx + r, cy + r * 0.8)]
        d.line(pts, fill=col, width=int(r * 0.2), joint="curve")
        d.polygon([(cx + r, cy + r * 0.8), (cx + r * 0.45, cy + r * 0.75), (cx + r * 0.9, cy + r * 0.3)], fill=col)
        d.line([cx - r, cy + r, cx + r, cy + r], fill=MUTED, width=3)
    elif kind == "seats":
        for i in range(13):
            a = math.pi * (1 - i / 12)
            x, y = cx + r * math.cos(a), cy + r * 0.6 - r * math.sin(a)
            fill = col if i < 6 else (MUTED if i > 6 else (210, 200, 180))
            d.ellipse([x - r * 0.13, y - r * 0.13, x + r * 0.13, y + r * 0.13], fill=fill)
    elif kind == "lock":
        d.arc([cx - r * 0.5, cy - r, cx + r * 0.5, cy], 180, 360, fill=col, width=int(r * 0.2))
        d.rounded_rectangle([cx - r * 0.75, cy - r * 0.35, cx + r * 0.75, cy + r * 0.9], 8, fill=col)
        d.line([cx - r * 0.3, cy + r * 0.05, cx + r * 0.3, cy + r * 0.6], fill=PAPER, width=5)
        d.line([cx + r * 0.3, cy + r * 0.05, cx - r * 0.3, cy + r * 0.6], fill=PAPER, width=5)
    elif kind == "quote":
        d.rounded_rectangle([cx - r, cy - r * 0.8, cx + r, cy + r * 0.5], 14, fill=col)
        d.polygon([(cx - r * 0.4, cy + r * 0.45), (cx - r * 0.7, cy + r), (cx, cy + r * 0.45)], fill=col)
        d.text((cx, cy - r * 0.15), "\u201c \u201d", font=SERIF_BLACK(int(r * 0.9)), fill=PAPER, anchor="mm")
    elif kind == "bowl":
        d.chord([cx - r, cy - r * 0.6, cx + r, cy + r * 0.9], 0, 180, fill=col)
        d.line([cx - r * 1.05, cy + r * 0.15, cx + r * 1.05, cy + r * 0.15], fill=col, width=5)
        d.line([cx + r * 0.2, cy - r * 0.9, cx + r * 0.7, cy + r * 0.05], fill=MUTED, width=5)
    elif kind == "podium":
        d.ellipse([cx - r * 0.25, cy - r, cx + r * 0.25, cy - r * 0.5], fill=col)
        d.polygon([(cx - r * 0.7, cy - r * 0.2), (cx + r * 0.7, cy - r * 0.2), (cx + r * 0.5, cy + r), (cx - r * 0.5, cy + r)], fill=col)
        d.line([cx, cy - r * 0.5, cx, cy - r * 0.2], fill=MUTED, width=4)
    elif kind == "phone":
        d.rounded_rectangle([cx - r * 0.5, cy - r, cx + r * 0.5, cy + r], 10, fill=col)
        d.rectangle([cx - r * 0.38, cy - r * 0.78, cx + r * 0.38, cy + r * 0.6], fill=PAPER)
        d.text((cx, cy - r * 0.1), "DEA", font=SANS_BOLD(int(r * 0.32)), fill=col, anchor="mm")


def draw_masthead(d):
    d.rectangle([0, 0, W, H], fill=PAPER)
    d.text((W // 2, 46), "THE WORLD IN ONE DAY", font=SERIF_BLACK(54), fill=INK, anchor="mm")
    d.line([28, 84, W - 28, 84], fill=RULE, width=3)
    d.text((W // 2, 104), "FRIDAY 27 NOVEMBER 2026", font=SANS_BOLD(26), fill=(178, 34, 34), anchor="mm")
    d.line([28, 124, W - 28, 124], fill=RULE, width=1)


def draw_story(d, x0, y0, w, h, story):
    region, col, head, deck, icon = story
    d.rectangle([x0, y0, x0 + w, y0 + 6], fill=col)
    d.text((x0 + 12, y0 + 22), region, font=SANS_BOLD(17), fill=col, anchor="lm")
    draw_icon(d, icon, x0 + w - 48, y0 + 62, 30, col)
    y = y0 + 44
    for line in head:
        d.text((x0 + 12, y), line, font=SERIF_BLACK(24), fill=INK)
        y += 29
    y += 4
    for line in deck:
        d.text((x0 + 12, y), line, font=SANS(16), fill=MUTED)
        y += 20


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    cols, rows = 2, 4
    top, bottom, margin, gap = 138, H - 44, 28, 20
    cw = (W - 2 * margin - gap) // cols
    rh = (bottom - top) // rows
    for i, story in enumerate(STORIES):
        c, r = i % cols, i // cols
        draw_story(d, margin + c * (cw + gap), top + r * rh, cw, rh - 12, story)
    d.line([W // 2, top, W // 2, bottom - 12], fill=(200, 192, 178), width=1)
    d.line([28, H - 36, W - 28, H - 36], fill=RULE, width=1)
    d.text((W // 2, H - 18), "Events reported on 27 Nov 2026 \u00b7 each checked in two or more outlets",
           font=SANS(16), fill=MUTED, anchor="mm")
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
