"""Draw the front page of Sunday 6 December 2026 as one 1024x1024 PNG.

Everything on the page is fixed text and fixed geometry: no network,
no randomness, no clock. Running the script twice produces the same
bytes every time.

    python3 render_frontpage.py   # writes entry.png next to this file

The six stories were verified against live reporting before the page
was drawn (see README.md for the source of each story). Every story
names its source and the date 6 December 2026 on the page itself.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024


def rgb(code):
    code = code.lstrip("#")
    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4))


INK = rgb("#1A1A1A")
PAPER = rgb("#F7F2E6")
NAVY = rgb("#14264A")
RED = rgb("#B02A30")
GOLD = rgb("#C9971F")
GOLD_LT = rgb("#E8B84B")
GREY = rgb("#5A5A5A")
CARD = rgb("#FFFFFF")
RULE = rgb("#B4AC96")
GREEN = rgb("#2E6E3C")
TEAL = rgb("#145A64")
SKY = rgb("#2864A0")
SMOKE = rgb("#BCBCBC")
PURPLE = rgb("#5B3A8C")
SAND = rgb("#C9A86A")
ROCK = rgb("#8A7A5F")
BROWN = rgb("#6E5138")
ORANGE = rgb("#D96C1E")

FONTS = "/usr/share/fonts/truetype/dejavu"
FACES = {
    "serif_bold": os.path.join(FONTS, "DejaVuSerif-Bold.ttf"),
    "serif": os.path.join(FONTS, "DejaVuSerif.ttf"),
    "sans_bold": os.path.join(FONTS, "DejaVuSans-Bold.ttf"),
    "sans": os.path.join(FONTS, "DejaVuSans.ttf"),
}


def font(kind, size):
    return ImageFont.truetype(FACES[kind], size)


def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, size, width, colour=INK, gap=5):
    fnt = font("sans", size)
    for line in wrap(text, fnt, width):
        d.text((x, y), line, font=fnt, fill=colour)
        y += size + gap
    return y


def kicker(d, x, y, text, colour):
    fnt = font("sans_bold", 18)
    d.text((x, y), text, font=fnt, fill=colour)
    return y + 26


def headline(d, x, y, text, size, width, colour=INK):
    fnt = font("serif_bold", size)
    for line in wrap(text, fnt, width):
        d.text((x, y), line, font=fnt, fill=colour)
        y += size + 6
    return y


def source_line(d, x, y, text):
    fnt = font("sans_bold", 14)
    d.text((x, y), text, font=fnt, fill=GREY)
    return y + 20


def card(d, x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=CARD, outline=RULE, width=2)
    d.rectangle([x, y + 10, x + 6, y + h - 10], fill=accent)


def masthead(d):
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=GOLD)
    fnt = font("serif_bold", 58)
    name = "THE WORLD IN ONE DAY"
    d.text(((W - fnt.getlength(name)) / 2, 20), name, font=fnt, fill=CARD)
    fnt2 = font("sans_bold", 29)
    date = "SUNDAY, 6 DECEMBER 2026"
    d.text(((W - fnt2.getlength(date)) / 2, 96), date, font=fnt2,
           fill=GOLD_LT)


# ---------------------------------------------------------------- art

def lead_art(d):
    """Balochistan desert: mountains, a mine headframe, a helicopter."""
    # Sun.
    d.ellipse([868, 178, 916, 226], fill=GOLD_LT, outline=GOLD, width=2)
    # Mountain ridges.
    d.polygon([(600, 430), (700, 300), (800, 430)], fill=ROCK)
    d.polygon([(740, 430), (850, 320), (960, 430)], fill=BROWN)
    d.polygon([(700, 300), (672, 340), (728, 340)], fill=PAPER)
    d.polygon([(850, 320), (826, 356), (874, 356)], fill=PAPER)
    # Ground.
    d.rectangle([600, 430, 976, 448], fill=SAND)
    # Mine headframe: two slanted legs, cross braces, top wheel.
    d.line([(640, 430), (668, 330)], fill=INK, width=6)
    d.line([(700, 430), (672, 330)], fill=INK, width=6)
    d.line([(648, 400), (692, 400)], fill=INK, width=4)
    d.line([(654, 368), (686, 368)], fill=INK, width=4)
    d.line([(640, 430), (700, 430)], fill=INK, width=6)
    d.ellipse([656, 312, 684, 340], fill=CARD, outline=INK, width=4)
    # Helicopter above the ridge.
    d.ellipse([800, 236, 856, 262], fill=NAVY)
    d.polygon([(856, 244), (912, 238), (912, 252), (856, 254)], fill=NAVY)
    d.line([(788, 232), (868, 232)], fill=INK, width=4)
    d.line([(828, 232), (828, 222)], fill=INK, width=3)
    d.line([(806, 262), (800, 278)], fill=INK, width=4)
    d.line([(850, 262), (856, 278)], fill=INK, width=4)


def f1_art(d, x0):
    """Compact race scene in the card's right-hand art zone."""
    # Chequered flag, top of the zone.
    d.line([(x0 + 118, 566), (x0 + 118, 612)], fill=INK, width=3)
    for r in range(3):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x0 + 118 + c * 9, 566 + r * 9,
                             x0 + 127 + c * 9, 575 + r * 9], fill=INK)
    # Floodlight glow.
    d.ellipse([x0 + 8, 566, x0 + 34, 592], fill=GOLD_LT,
              outline=GOLD, width=2)
    d.line([(x0 + 21, 592), (x0 + 21, 612)], fill=GREY, width=3)
    # Track.
    d.rectangle([x0, 652, x0 + 150, 658], fill=GREY)
    # Compact race car: body, cockpit, wing, wheels.
    d.polygon([(x0 + 6, 644), (x0 + 60, 634), (x0 + 120, 634),
               (x0 + 140, 644), (x0 + 140, 650), (x0 + 6, 650)],
              fill=RED)
    d.polygon([(x0 + 58, 634), (x0 + 72, 622), (x0 + 92, 622),
               (x0 + 98, 634)], fill=NAVY)
    d.polygon([(x0 + 128, 634), (x0 + 140, 624), (x0 + 146, 634)],
              fill=INK)
    for cx in (x0 + 34, x0 + 112):
        d.ellipse([cx - 13, 638, cx + 13, 664], fill=INK)
        d.ellipse([cx - 5, 646, cx + 5, 656], fill=SMOKE)
    # Speed lines.
    for yy in (626, 638):
        d.line([(x0 + 148, yy), (x0 + 160, yy)], fill=SKY, width=2)


def market_art(d, x0):
    """A clock striking 9 p.m. above a rising market line."""
    # Clock face.
    d.ellipse([x0 + 40, 566, x0 + 108, 634], fill=CARD,
              outline=NAVY, width=4)
    d.line([(x0 + 74, 600), (x0 + 74, 578)], fill=NAVY, width=4)
    d.line([(x0 + 74, 600), (x0 + 94, 600)], fill=NAVY, width=4)
    d.ellipse([x0 + 70, 596, x0 + 78, 604], fill=RED)
    # Rising line with arrowhead.
    d.line([(x0 + 8, 664), (x0 + 60, 640), (x0 + 104, 648),
            (x0 + 148, 612)], fill=GREEN, width=4)
    d.polygon([(x0 + 148, 612), (x0 + 134, 614), (x0 + 142, 626)],
              fill=GREEN)


def marble_icon(d, x, y):
    """A voting drum with a marble: the Gambia's ballot."""
    d.rounded_rectangle([x, y, x + 28, y + 22], radius=4,
                        fill=NAVY, outline=INK, width=2)
    d.ellipse([x + 9, y - 10, x + 19, y], fill=RED, outline=INK, width=1)


def gavel_icon(d, x, y):
    """A courthouse pediment on columns."""
    d.polygon([(x, y + 10), (x + 14, y), (x + 28, y + 10)], fill=NAVY)
    for cx in (x + 3, x + 12, x + 21):
        d.rectangle([cx, y + 12, cx + 4, y + 24], fill=NAVY)


def atom_icon(d, x, y):
    """An atom: nucleus with two orbits."""
    d.ellipse([x + 10, y + 7, x + 18, y + 15], fill=PURPLE)
    d.ellipse([x, y, x + 28, y + 22], outline=PURPLE, width=2)
    d.ellipse([x + 3, y + 3, x + 25, y + 19], outline=PURPLE, width=2)


# ---------------------------------------------------------------- page

def lead_story(d):
    card(d, 24, 168, 976, 280, RED)
    lead_art(d)
    y = kicker(d, 48, 186, "PAKISTAN  \u2022  SIEGE OVER", RED)
    y = headline(d, 48, y, "SIEGE ENDS AT PAKISTAN MINE", 38, 540)
    para(d, 48, y + 6,
         "Pakistani special forces ended the siege at the Reko Diq "
         "copper-gold mine in Balochistan, evacuating over 1,000 "
         "workers. All seven attackers were killed; three foreign "
         "workers and five Pakistanis died, and two Australians "
         "were among the hostages. One soldier was also killed, "
         "the army said.",
         17, 540, gap=5)
    source_line(d, 48, 420, "Source: AP / ISPR  \u2014  6 December 2026")


def middle_row(d):
    card(d, 24, 460, 478, 232, GOLD)
    y = kicker(d, 48, 478, "SPORT  \u2022  FORMULA 1", GOLD)
    y = headline(d, 48, y, "F1 FINALE IN ABU DHABI TODAY", 23, 430)
    para(d, 48, y + 4,
         "The season ends at Yas Marina at 13:00 UTC. Antonelli, "
         "20, is already champion \u2014 the youngest ever \u2014 "
         "with 10 wins. Russell, Hamilton and Norris fight for "
         "third.",
         15, 270, gap=5)
    source_line(d, 48, 668, "Source: Formula 1  \u2014  6 December 2026")
    f1_art(d, 340)

    card(d, 522, 460, 478, 232, NAVY)
    y = kicker(d, 546, 478, "MARKETS  \u2022  WALL STREET", NAVY)
    y = headline(d, 546, y, "WALL ST GOES 23 HOURS A DAY", 23, 430)
    para(d, 546, y + 4,
         "From 9 p.m. ET tonight, Nasdaq and NYSE Arca trade US "
         "shares 23 hours a day, five days a week, with a "
         "one-hour pause each evening.",
         15, 300, gap=5)
    source_line(d, 546, 668, "Source: Nasdaq  \u2014  6 December 2026")
    market_art(d, 828)


def bottom_row(d):
    stories = [
        {"x": 24, "accent": GREEN, "label": "THE GAMBIA  \u2022  VOTE",
         "title": "GAMBIA AWAITS VOTE RESULT",
         "text": "Gambians voted on Saturday, dropping marbles "
                 "into drums to choose a president. Results are "
                 "expected tonight; Adama Barrow seeks a third "
                 "term.",
         "source": "Source: Reuters  \u2014  6 December 2026",
         "icon": marble_icon},
        {"x": 355, "accent": NAVY, "label": "USA  \u2022  COURT",
         "title": "BOLTON JAILED FOR 6 MONTHS",
         "text": "Former Trump adviser John Bolton was sentenced "
                 "to six months in prison for sending classified "
                 "information to relatives.",
         "source": "Source: AP  \u2014  6 December 2026",
         "icon": gavel_icon},
        {"x": 686, "accent": PURPLE, "label": "UN  \u2022  ARMS",
         "title": "KEEP HUMANS IN CHARGE OF NUKES",
         "text": "Seventy-five nations at the UN called on "
                 "nuclear-armed states to keep human control of "
                 "all weapons, warning that AI raises the risk "
                 "of error.",
         "source": "Source: AP  \u2014  6 December 2026",
         "icon": atom_icon},
    ]
    for s in stories:
        x = s["x"]
        card(d, x, 708, 314, 212, s["accent"])
        s["icon"](d, x + 272, 728)
        y = kicker(d, x + 24, 726, s["label"], s["accent"])
        y = headline(d, x + 24, y, s["title"], 21, 266)
        para(d, x + 24, y + 4, s["text"], 14, 266, gap=4)
        source_line(d, x + 24, 896, s["source"])


def ticker(d):
    d.rectangle([0, 928, W, 984], fill=NAVY)
    text = ("ALSO TODAY:  US destroys 2nd Iranian mine drone in "
            "Hormuz  \u2022  Gaza force could enter in a month  "
            "\u2022  Saudi Arabia accuses Houthis of port attack  "
            "\u2022  Trump names Waltz press secretary")
    size = 16
    while size > 8:
        fnt = font("sans_bold", size)
        if fnt.getlength(text) <= 990:
            break
        size -= 1
    fnt = font("sans_bold", size)
    d.text(((W - fnt.getlength(text)) / 2, 928 + (56 - size) / 2),
           text, font=fnt, fill=CARD)


def footer(d):
    fnt = font("sans", 15)
    text = ("Sources: AP  \u2022  Reuters  \u2022  ISPR  \u2022  "
            "Formula 1  \u2022  Nasdaq        Sunday 6 December 2026")
    d.text(((W - fnt.getlength(text)) / 2, 996), text, font=fnt, fill=GREY)


def build():
    image = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(image)
    masthead(d)
    lead_story(d)
    middle_row(d)
    bottom_row(d)
    ticker(d)
    footer(d)
    image.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    build()
