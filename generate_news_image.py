#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news summary image (1024 x 1024 PNG).

Front-page layout: navy masthead with the date, two lead stories, five
regional blocks in two balanced columns, and an "Also today" strip.
Everything is drawn from the story data embedded below; no network, no
randomness, no timestamps, so repeated runs write identical bytes.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 16
GUTTER = 16
COL_W = (W - 2 * MARGIN - GUTTER) // 2  # 488

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")

PAPER = (253, 252, 248)
INK = (22, 22, 22)
GREY = (74, 74, 74)
NAVY = (16, 35, 63)
RED = (178, 28, 28)
LEAD_BG = (238, 242, 247)
ALSO_BG = (240, 240, 236)
RULE = (200, 200, 192)

LEADS = [
    ("Taiwan votes as China sends warplanes",
     "Taiwan voted in local elections as China flew warplanes around the "
     "island and state media attacked Taipei's ruling-party candidate."),
    ("Zelenskyy: press Putin \u2014 \u2018he can't be a friend\u2019",
     "Ukraine's president urged the US to pressure Russia and called "
     "Trump's description of Putin as \u2018my friend\u2019 strange."),
]

REGIONS = [
    ("NORTH AMERICA", (37, 99, 235), [
        ("Storm batters US East Coast at Thanksgiving",
         "Holiday storm disrupts travel and leaves nearly a million "
         "without power."),
        ("Two American Airlines jets clip wings",
         "Flight 638 clipped the wing of Flight 2152 while taxiing at "
         "Reagan National on Friday, the FAA says."),
        ("Thousands protest in Puerto Rico",
         "Crowds join a \u2018Day of National Outrage\u2019 in San Juan "
         "over power rates and the cost of living."),
        ("Quebec religious-symbols ban upheld",
         "Canada's top court upholds Quebec's ban on public workers "
         "wearing religious symbols."),
    ]),
    ("EUROPE", (8, 145, 178), [
        ("EU puts off \u20ac45bn Ukraine loan",
         "Leaders delay the loan to December as Hungary, Slovakia and "
         "Czechia hold out; 24 of 27 backed it."),
        ("Serbia's students pick professor for president",
         "The victorious student movement names an academic as its "
         "presidential candidate."),
        ("Belgium's stations go dark in IT outage",
         "A nationwide failure blanks departure boards and announcements "
         "at every station for about an hour."),
        ("UK condemns Russia's \u2018baseless\u2019 Nazi claims",
         "Britain tells the OSCE that Moscow's Nazi language is baseless "
         "and used to justify its war."),
        ("Spain votes Sunday on living costs",
         "Snap election fought over housing and prices; PSOE, the PP and "
         "Vox set out rival plans."),
    ]),
    ("MIDDLE EAST", (194, 65, 12), [
        ("Netanyahu offers rival the PM job first",
         "He offers Eisenkot the premiership first in a rotation deal as "
         "Israel's coalition deadline nears."),
        ("Israel and US put AI into cyber drills",
         "The two militaries integrate AI into a joint cyber-defence "
         "exercise for the first time."),
        ("Houthis say strike kills 11, mostly children",
         "They blame a Saudi strike on a building in Taiz; the toll is "
         "unverified and disputed."),
        ("Kuwait summons Iran envoy after deadly drone hit",
         "A drone strike kills two Italian technicians; Tehran denies "
         "any role."),
        ("US disables ship at Iran blockade",
         "American forces stop another vessel trying to breach the "
         "blockade of Iran's ports."),
    ]),
    ("ASIA-PACIFIC", (22, 163, 74), [
        ("Myanmar strikes kill at least 30",
         "Three military airstrikes kill at least 30, including about 20 "
         "at a wedding venue, witnesses say."),
        ("School blast in Afghanistan kills 10",
         "An explosion at a school in Kunar kills 10 and injures 110; "
         "blamed on a nearby explosives depot."),
        ("Denmark's foreign minister visits India",
         "Lars L\u00f8kke Rasmussen is in India on Nov 27\u201328 to "
         "deepen defence, tech and green ties."),
        ("India frees 164 trafficked for scam work",
         "Police rescue 164 foreigners trafficked into India to work in "
         "cyber-fraud centres."),
        ("Kim vows more nuclear weapons",
         "North Korea's leader pledges to expand the arsenal after "
         "ignoring Trump's meeting offer."),
        ("OpenAI countersues Apple",
         "It accuses Apple of stealing trade secrets and squeezing "
         "suppliers, after Apple sued in July."),
    ]),
    ("AFRICA", (147, 51, 234), [
        ("8 bodies found on migrant boat",
         "Eight migrants are found dead on a boat carrying about 100 "
         "people near the Canary Islands."),
        ("13 Niger guards killed in attack",
         "Militants kill 13 National Guard members and wound 20 at a "
         "post in Tillaberi; IS claims it."),
    ]),
]

# Two balanced columns: 11 stories each.
LEFT_REGIONS = [REGIONS[0], REGIONS[1], REGIONS[4]]
RIGHT_REGIONS = [REGIONS[2], REGIONS[3]]

ALSO = [
    ("Tribunal rejects Argentina's Falklands bid",
     "ITLOS votes 18\u20133 against halting Sea Lion oil drilling."),
    ("Ukraine hits Russia's elite drone unit",
     "Strike on Rubicon base in Berdiansk \u2018kills over 30\u2019, Kyiv says."),
    ("Uganda to pull troops from Congo town",
     "UPDF to leave Lubero within two weeks amid a row with Kinshasa."),
    ("Costa Rica bars UN rapporteur",
     "Entry denied to Francesca Albanese over alleged terror links."),
]

FOOTER = ("Sources: The Hindu \u00b7 Dawn \u00b7 NDTV \u00b7 Reuters \u00b7 AP \u00b7 AFP "
          "\u00b7 Al Jazeera \u00b7 Kyiv Independent \u00b7 UN News  \u2014  28 November 2026")


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        # Bundled font unreadable in this environment: fall back to
        # Pillow's built-in font so we still emit a real image instead
        # of failing. The normal path never takes this branch, so the
        # output bytes are unchanged there.
        try:
            return ImageFont.load_default(size=size)
        except TypeError:  # Pillow < 10.1: load_default takes no size
            return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, x, y, width, headline, detail, f_head, f_det,
               max_head_lines=2, max_det_lines=2):
    """Draw one story; return the y just below it."""
    lines = wrap(draw, headline, f_head, width)[:max_head_lines]
    for line in lines:
        draw.text((x, y), line, font=f_head, fill=INK)
        y += 17
    dlines = wrap(draw, detail, f_det, width)[:max_det_lines]
    for line in dlines:
        draw.text((x, y), line, font=f_det, fill=GREY)
        y += 15
    return y + 8


def draw_region_header(draw, x, y, width, name, color, f_reg):
    draw.text((x, y), name, font=f_reg, fill=NAVY)
    draw.rectangle([x, y + 19, x + width, y + 22], fill=color)
    return y + 34


def draw_column(draw, x, regions, y_top, y_bottom, f_head, f_det, f_reg):
    """Flow regions down one column; return the final y."""
    y = y_top
    for name, color, stories in regions:
        if y > y_bottom:
            return y
        y = draw_region_header(draw, x, y, COL_W, name, color, f_reg)
        for headline, detail in stories:
            if y > y_bottom:
                return y
            y = draw_story(draw, x, y, COL_W, headline, detail,
                           f_head, f_det)
        y += 10
    return y


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    f_title = font("DejaVuSans-Bold.ttf", 34)
    f_sub = font("DejaVuSans-Bold.ttf", 15)
    f_kicker = font("DejaVuSans-Bold.ttf", 11)
    f_lead_head = font("DejaVuSans-Bold.ttf", 17)
    f_lead_det = font("DejaVuSans.ttf", 12)
    f_reg = font("DejaVuSans-Bold.ttf", 13)
    f_head = font("DejaVuSans-Bold.ttf", 13)
    f_det = font("DejaVuSans.ttf", 11)
    f_also_head = font("DejaVuSans-Bold.ttf", 11)
    f_also_det = font("DejaVuSans.ttf", 10)
    f_foot = font("DejaVuSans.ttf", 9)

    # --- masthead ---
    draw.rectangle([0, 0, W, 82], fill=NAVY)
    title = "SATURDAY, 28 NOVEMBER 2026"
    tw = draw.textlength(title, font=f_title)
    draw.text(((W - tw) / 2, 10), title, font=f_title, fill=(255, 255, 255))
    sub = "WORLD NEWS IN ONE IMAGE"
    sw = draw.textlength(sub, font=f_sub)
    draw.text(((W - sw) / 2, 52), sub, font=f_sub, fill=(191, 204, 219))

    # --- lead stories ---
    lead_y, lead_h = 92, 124
    for i, (headline, detail) in enumerate(LEADS):
        x = MARGIN + i * (COL_W + GUTTER)
        draw.rectangle([x, lead_y, x + COL_W, lead_y + lead_h], fill=LEAD_BG)
        draw.rectangle([x, lead_y, x + COL_W, lead_y + 4], fill=RED)
        y = lead_y + 14
        draw.text((x + 12, y), "TOP STORY", font=f_kicker, fill=RED)
        y += 20
        for line in wrap(draw, headline, f_lead_head, COL_W - 24)[:2]:
            draw.text((x + 12, y), line, font=f_lead_head, fill=INK)
            y += 22
        for line in wrap(draw, detail, f_lead_det, COL_W - 24)[:2]:
            draw.text((x + 12, y), line, font=f_lead_det, fill=GREY)
            y += 16

    # --- regional columns ---
    body_top = lead_y + lead_h + 10
    body_bottom = 908
    left_x = MARGIN
    right_x = MARGIN + COL_W + GUTTER
    draw_column(draw, left_x, LEFT_REGIONS, body_top, body_bottom,
                f_head, f_det, f_reg)
    draw_column(draw, right_x, RIGHT_REGIONS, body_top, body_bottom,
                f_head, f_det, f_reg)

    # --- also today ---
    also_y = 916
    draw.rectangle([MARGIN, also_y, W - MARGIN, also_y + 80], fill=ALSO_BG)
    draw.text((MARGIN + 10, also_y + 6), "ALSO TODAY", font=f_kicker,
              fill=NAVY)
    item_w = (W - 2 * MARGIN - 20 - 3 * 12) // 4
    for i, (headline, detail) in enumerate(ALSO):
        x = MARGIN + 10 + i * (item_w + 12)
        y = also_y + 28
        for line in wrap(draw, headline, f_also_head, item_w)[:2]:
            draw.text((x, y), line, font=f_also_head, fill=INK)
            y += 14
        for line in wrap(draw, detail, f_also_det, item_w)[:2]:
            draw.text((x, y), line, font=f_also_det, fill=GREY)
            y += 13

    # --- footer ---
    fw = draw.textlength(FOOTER, font=f_foot)
    draw.text(((W - fw) / 2, 1002), FOOTER, font=f_foot, fill=GREY)

    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    import sys
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
