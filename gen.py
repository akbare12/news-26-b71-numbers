#!/usr/bin/env python3
"""news-26-b71-numbers — layout V69.
Masthead -> DATE CHECK (2 lines) -> LEFT 30% rail: ALSO 1 column
full-height (37 items) -> RIGHT 70%: 3 stacked hero bands, cards 2x5,
map strip + PIN INDEX, timeline strip, footer.
All strings measured with real PIL font metrics; no silent truncation.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2700
PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
RED = (179, 39, 30)
NAVY = (27, 58, 92)
GOLD = (176, 124, 22)
TEAL = (14, 107, 107)
RULE = (196, 188, 168)
RAIL_BG = (240, 235, 222)
CARD_BG = (255, 255, 255)
STAT_BG = (27, 58, 92)
OCEAN = (191, 211, 230)
LAND = (227, 217, 190)
LAND_EDGE = (138, 127, 102)
PIN_RED = (200, 30, 30)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(sz, bold=False):
    return ImageFont.truetype(FB if bold else FD, sz)


def tw(d, s, f):
    return d.textbbox((0, 0), s, font=f)[2]


# ---------------------------------------------------------------- data
HEROES = [
    {
        "tag": "[C]", "kicker": "NEW YORK  |  THANKSGIVING",
        "head": "MACY'S 100TH PARADE POSTPONED",
        "deck": "First weather delay ever: storm gusts to 60 mph push the "
                "NYC spectacle to Sat 28 Nov, 08:30 ET.",
        "why": "A century-old Thanksgiving ritual bows to the weather, "
               "leaving the holiday morning without its giant balloons.",
        "stat": "100TH EDITION  |  GUSTS 60 MPH  |  SAT 28 NOV 08:30 ET",
        "label": "100TH", "art": "balloon",
    },
    {
        "tag": "[CL]", "kicker": "STRAIT OF HORMUZ",
        "head": "IRGC CLAIMS 2 TANKERS HIT BY MINES",
        "deck": "Supertanker carrying 2M barrels said ablaze near Khasab; "
                "no ship names or flags given.",
        "why": "If true, the Iran war has reached the world's busiest oil "
               "chokepoint, and crude is already climbing.",
        "stat": "2M BARRELS  |  2 TANKERS  |  BRENT $93.8",
        "label": "2M", "art": "tanker",
    },
    {
        "tag": "[C]", "kicker": "GLOBAL MARKETS",
        "head": "MARKETS REBOUND AS TARIFF SALVO LANDS SOFT",
        "deck": "STOXX +1.6% and MSCI +0.4% as Trump's 14-partner tariffs "
                "won't stack on July duties.",
        "why": "Investors read the fine print and decided the feared trade "
               "shock is smaller than feared.",
        "stat": "STOXX +1.6%  |  MSCI +0.4%  |  CHINA 20%",
        "label": "+1.6%", "art": "chart",
    },
]

CARDS = [
    ("DEIR AL-BALAH", "[C]",
     "ISRAEL KILLS SENIOR HAMAS EDUCATION OFFICIAL",
     "Khaled Abu Nada and his wife die in a strike; 9 killed on the "
     "third night of raids."),
    ("KYIV", "[C]",
     "BALLISTIC STRIKE HITS KYIV MALL",
     "Desnianskyi mall hit in a barrage of 113 drones; 7 hurt, "
     "2 seriously."),
    ("BOGOR", "[C]",
     "ILLEGAL GOLD MINE FLOOD KILLS 13",
     "13 dead, 13 missing 100 m underground after heavy rain floods "
     "the shaft."),
    ("JERUSALEM", "[C]",
     "JUDGE URGES DROPPING NETANYAHU BRIBERY CHARGE",
     "Court recommends prosecutors drop Case 4000, the PM's only "
     "bribery count."),
    ("PYONGYANG", "[C]",
     "KIM TOURS NUCLEAR PLANT, PUSHES TACTICAL ARMS",
     "Kim Jong Un urges wider use of tactical nuclear weapons after "
     "a factory visit."),
    ("WASHINGTON", "[CL]",
     "FCC CLEARS SPACEX 1M ORBITAL DATA SATELLITES",
     "Starmind approval on 25 Nov opens the first space-based AI "
     "data centres."),
    ("LONDON", "[C]",
     "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures show."),
    ("MOSCOW", "[C]",
     "RUSSIA APPROVES RECORD POST-SOVIET MILITARY BUDGET",
     "Record defence spending signed off as the Ukraine war grinds on."),
    ("BANGKOK", "[C]",
     "BANGKOK OIL DEPOT BLAST HURTS 7",
     "Explosion triggers an evacuation alert; the fire is out in "
     "30 minutes."),
    ("COLOGNE", "[C]",
     "GERMANY ARRESTS 2 OVER SYNAGOGUE PLOT",
     "Iraqi suspects held in Cologne and Heidelberg over a planned "
     "March attack."),
]

ALSO = [
    ("[C]", "Eisenkot seals Israel's first coalition deal of the new government"),
    ("[C]", "Merz warns Russia's ambitions stretch beyond Ukraine"),
    ("[R]", "UK on drone alert at airbases after sightings"),
    ("[C]", "Norse Atlantic suspends all flights, warns of bankruptcy"),
    ("[C]", "Poundland enters administration; 11,000 jobs at risk"),
    ("[C]", "Malaysia sues Google for $146M over harmful content"),
    ("[C]", "Kenya court halts US-backed Ebola facility over consultation"),
    ("[C]", "Belarus offers to fly Zelensky to Moscow for talks; he refuses"),
    ("[C]", "Kushner calls Putin a 'historic figure' and 'grandmaster of politics'"),
    ("[C]", "Estonia decides to close its border"),
    ("[C]", "Copernicus confirms longest stretch above 2C of warming"),
    ("[R]", "Nvidia halts AI server shipments to 4 countries"),
    ("[C]", "US Bitcoin funds hit a record $4.94B"),
    ("[C]", "UKMTO 222-26: blast near tanker 50 nm west of Dubai; crew safe"),
    ("[CL]", "UKMTO 223-26: projectile strikes a vessel 18 nm east of Khasab - 25 Nov"),
    ("[CL]", "Houthi claim a strike on the Ras Tanura refinery - 25 Nov"),
    ("[CL]", "Saudi defences down 2 ballistic missiles bound for Riyadh - 25 Nov"),
    ("[CL]", "Minor damage at Jazan Port after drone attack - 25 Nov"),
    ("[CL]", "UN rights chief Volker Turk warns of widening atrocity crimes - 25 Nov"),
    ("[C]", "Ukraine drones damage 5 jets at Savasleyka airbase"),
    ("[C]", "Couple aged 37 and 38 killed in a Kharkiv apartment strike"),
    ("[C]", "18 wounded in a strike on Kryvyi Rih"),
    ("[C]", "Philadelphia's Thanksgiving parade, the oldest in the US, also cancelled"),
    ("[C]", "Nvidia falls 3.91% to $149.30, $2.3T below its October peak"),
    ("[C]", "Gold at $3,572/oz, down 8% in a month to a one-year low"),
    ("[C]", "Brent closed Wed up 3.5% at $94.61 before easing on Thu"),
    ("[C]", "OPEC+ to meet 29 Nov on 2027 output"),
    ("[C]", "NYC Mayor Mamdani to miss the rescheduled parade for leg surgery"),
    ("[C]", "NBC to air last year's parade on Thu; 2026 show goes live on the weekend"),
    ("[C]", "Wall Street shut for Thanksgiving; S&P and Nasdaq futures up 0.5%"),
    ("[CL]", "Eurostar walkout disrupts services - 25 Nov"),
    ("[CL]", "Syria reports a major Captagon bust - 25 Nov"),
    ("[C]", "Ukrainian drones set the Subkhankulovo pump station ablaze"),
    ("[R]", "Cargo vessel off Odesa said struck in overnight raids"),
    ("[CL]", "S&P 500 -0.25% and Nasdaq -0.62% at Wed close - 25 Nov"),
    ("[C]", "Dollar index flat at 103.71"),
    ("[C]", "Macy's balloons inflated Wed, then deflated again; no second inflation"),
]

# (num, label, lon, lat, pin-index text)
PINS = [
    (1, "NYC", -74.0, 40.7, "NYC - Macy's parade"),
    (2, "KHASAB", 56.2, 26.2, "KHASAB - Hormuz mines"),
    (3, "KYIV", 30.5, 50.45, "KYIV - Mall strike"),
    (4, "BOGOR", 106.8, -6.6, "BOGOR - Mine flood"),
    (5, "JERUSALEM", 35.2, 31.77, "JERUSALEM - Netanyahu"),
    (6, "PYONGYANG", 125.75, 39.03, "PYONGYANG - Kim tour"),
    (7, "LONDON", -0.12, 51.5, "LONDON - Migration 77k"),
    (8, "MOSCOW", 37.6, 55.75, "MOSCOW - Record budget"),
    (9, "BANGKOK", 100.5, 13.75, "BANGKOK - Depot blast"),
    (10, "RIYADH", 46.7, 24.6, "RIYADH - Missiles"),
    (11, "OSLO", 10.75, 59.9, "OSLO - Norse Atlantic"),
    (12, "DELHI", 77.2, 28.6, "DELHI - India tariff"),
]

TIMELINE = [
    ("10:00 ET", "NYC WIND WARNING"),
    ("SAT 08:30 ET", "PARADE MOVES"),
    ("29 NOV", "OPEC+ MEETS"),
    ("25 JAN", "TARIFF HEARING"),
]

DATECHECK = [
    "DATE CHECK  -  THURSDAY 26 NOV 2026  |  [CL] ITEMS HAPPENED 25 NOV - ALL OTHERS 26 NOV",
    "LEFT OUT (NOT 26 NOV):  COP31 FAIL - 22 NOV  |  SHENZHOU-24 - 25 NOV  |  "
    "DOW OVER 50,000 - 24 NOV  |  HUAWEI VERDICT - 24 NOV",
]

LAND_POLYS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 73), (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 22), (-110, 24),
     (-115, 30), (-120, 34), (-125, 40), (-125, 48), (-135, 58),
     (-150, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-20, 70), (-25, 76),
     (-40, 78), (-55, 76), (-60, 70)],
    [(-80, 10), (-75, 12), (-70, 12), (-62, 10), (-55, 5), (-50, 0),
     (-40, -5), (-35, -10), (-40, -20), (-48, -28), (-55, -35),
     (-65, -42), (-70, -50), (-73, -53), (-70, -40), (-72, -30),
     (-75, -20), (-80, -10), (-80, 0), (-80, 8)],
    [(-17, 15), (-15, 25), (-10, 30), (-5, 35), (0, 36), (10, 37),
     (20, 32), (30, 31), (35, 28), (40, 20), (43, 12), (48, 11),
     (51, 10), (45, 0), (40, -10), (35, -18), (32, -26), (28, -33),
     (20, -35), (15, -30), (12, -18), (9, -5), (9, 4), (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62),
     (35, 66), (45, 68), (55, 70), (65, 72), (75, 73), (90, 75),
     (105, 77), (120, 73), (135, 72), (150, 70), (160, 69), (170, 66),
     (178, 65), (170, 60), (162, 56), (158, 52), (150, 59), (142, 55),
     (140, 50), (135, 45), (130, 42), (127, 40), (122, 38), (120, 32),
     (115, 25), (110, 20), (108, 12), (105, 9), (100, 8), (98, 12),
     (95, 16), (92, 21), (88, 22), (85, 19), (80, 15), (77, 8),
     (75, 12), (72, 20), (68, 22), (65, 25), (61, 25), (58, 26),
     (56, 27), (52, 28), (50, 29), (48, 30), (44, 29), (40, 32),
     (36, 36), (30, 36), (26, 38), (23, 36), (19, 40), (15, 44),
     (10, 44), (5, 43), (0, 40), (-2, 37), (-6, 36)],
    [(95, 5), (100, 0), (105, -5), (104, -3), (98, 3)],
    [(109, 1), (116, 4), (119, -2), (114, -4), (110, -3)],
    [(105, -6), (112, -7), (114, -8), (106, -8)],
    [(131, -1), (138, -3), (146, -8), (141, -8), (134, -4)],
    [(113, -22), (114, -30), (118, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (146, -39), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (144, 44),
     (141, 40), (139, 37)],
    [(44, -16), (47, -15), (50, -17), (48, -22), (45, -25), (43, -20)],
    [(167, -45), (170, -42), (174, -40), (177, -38), (175, -36),
     (172, -41), (168, -46)],
]

# ---------------------------------------------------------------- helpers
TEXT_BOXES = []   # (x0, y0, x1, y1) of every drawn text block
DIVIDERS = []     # (x0, y0, x1, y1) of divider lines
CHART_SEGS = []   # line segments inside hero chart art


def wrap(d, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if tw(d, trial, f) <= maxw:
            cur = trial
        else:
            assert cur, "single word too wide: %r" % wd
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, f, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        bb = d.textbbox((x, y), ln, font=f)
        TEXT_BOXES.append(bb)
        y += lh
    return y


STOP = set("""a an the and or of to in on at for by with as is are was were be
been it its this that from into over after before up down out off per
via no not but he she his her they their we our you your i me my
""".split())


def norm_num(tok):
    if tok and tok[0] in "$" and tok[1:].replace(".", "", 1).replace(",", "", 1).isdigit():
        try:
            v = float(tok[1:].replace(",", ""))
            return "$%g" % v
        except ValueError:
            return tok
    return tok


def tokens(text):
    out = set()
    for raw in text.lower().replace("'", "").split():
        t = raw.strip(".,;:!?()[]{}\"'")
        if not t or t in STOP:
            continue
        if not any(c.isalnum() for c in t):
            continue
        if t in ("25", "nov"):
            continue
        if len(t) > 3 and t.endswith("s"):
            t = t[:-1]
        out.add(norm_num(t))
    return out


def dup_scan(items):
    """items: list of (name, text). Flag >=3 shared distinctive tokens."""
    toks = [(n, tokens(t)) for n, t in items]
    bad = []
    for i in range(len(toks)):
        for j in range(i + 1, len(toks)):
            shared = toks[i][1] & toks[j][1]
            if len(shared) >= 3:
                bad.append((toks[i][0], toks[j][0], sorted(shared)))
    return bad


def rect_dist(px, py, box):
    dx = max(box[0] - px, 0, px - box[2])
    dy = max(box[1] - py, 0, py - box[3])
    return (dx * dx + dy * dy) ** 0.5


def rects_overlap(a, b, pad=0):
    return not (a[2] + pad < b[0] or b[2] + pad < a[0]
                or a[3] + pad < b[1] or b[3] + pad < a[1])


def check_data():
    assert len(HEROES) == 3, len(HEROES)
    assert len(CARDS) == 10, len(CARDS)
    assert len(ALSO) == 37, len(ALSO)
    assert len(PINS) == 12, len(PINS)
    all_text = []
    for h in HEROES:
        all_text.append("HERO " + h["head"])
        for k in ("head", "deck", "why", "stat", "kicker", "label"):
            assert "\u2026" not in h[k], h[k]
            all_text.append(h[k])
        assert h["why"].endswith("."), h["why"]
        assert h["tag"] in ("[C]", "[R]", "[CL]"), h["tag"]
    for city, tag, head, deck in CARDS:
        assert tag in ("[C]", "[R]", "[CL]"), (city, tag)
        assert "\u2026" not in head + deck
        assert "third senior" not in (head + deck).lower()
        assert "3rd senior" not in (head + deck).lower()
        assert "bangchak" not in (head + deck).lower()
        if "25 Nov" in head + deck:
            assert tag == "[CL]", (city, head)
        all_text.append(head + " " + deck)
    for tag, text in ALSO:
        assert tag in ("[C]", "[R]", "[CL]"), text
        assert "\u2026" not in text
        assert "third senior" not in text.lower()
        assert "3rd senior" not in text.lower()
        assert "bangchak" not in text.lower()
        if "25 Nov" in text:
            assert tag == "[CL]", text
        all_text.append(text)
    for line in DATECHECK:
        assert "\u2026" not in line
    joined = " ".join(all_text).lower()
    assert joined.count("ras tanura") == 1, joined.count("ras tanura")
    assert joined.count("riyadh") == 1, joined.count("riyadh")
    assert "significant figure" not in joined
    assert "historic figure" in joined and "grandmaster of politics" in joined
    items = []
    for h in HEROES:
        items.append(("hero:" + h["head"][:20],
                      h["head"] + " " + h["deck"] + " " + h["why"] + " " + h["stat"]))
    for city, tag, head, deck in CARDS:
        items.append(("card:" + city, head + " " + deck))
    for tag, text in ALSO:
        items.append(("also:" + text[:25], text))
    bad = dup_scan(items)
    assert not bad, "DUP SCAN: %s" % (bad[:5],)
    return items

# ---------------------------------------------------------------- drawing
RAIL_X0, RAIL_X1 = 0, 470
RX0, RX1 = 490, 1600
MAST_H, DC_H = 150, 90


def draw_masthead(d):
    d.rectangle([0, 0, W, MAST_H], fill=NAVY)
    d.rectangle([0, MAST_H - 6, W, MAST_H], fill=GOLD)
    f1 = font(64, True)
    f2 = font(22, True)
    f3 = font(20)
    t1 = "THE WORLD IN ONE PAGE"
    assert tw(d, t1, f1) <= 1150
    d.text((40, 28), t1, font=f1, fill=(255, 255, 255))
    d.text((40, 104), "THURSDAY 26 NOVEMBER 2026", font=f2, fill=(255, 214, 90))
    r = "50 STORIES"
    d.text((W - 40 - tw(d, r, f1), 28), r, font=f1, fill=(255, 214, 90))
    d.text((W - 40 - tw(d, "NEWS-IMAGE-20261126", f3), 108),
           "NEWS-IMAGE-20261126", font=f3, fill=(200, 210, 225))
    DIVIDERS.append((0, MAST_H - 6, W, MAST_H))


def draw_datecheck(d):
    y = MAST_H
    d.rectangle([0, y, W, y + DC_H], fill=(255, 255, 255))
    f1 = font(24, True)
    f2 = font(21)
    for i, line in enumerate(DATECHECK):
        f = f1 if i == 0 else f2
        assert tw(d, line, f) <= W - 80, line
        d.text((40, y + 10 + i * 40), line, font=f,
               fill=RED if i == 0 else INK)
        bb = d.textbbox((40, y + 10 + i * 40), line, font=f)
        TEXT_BOXES.append(bb)
    d.line([0, y + DC_H, W, y + DC_H], fill=RULE, width=2)
    DIVIDERS.append((0, y + DC_H, W, y + DC_H))


def draw_rail(d, y1):
    y0 = MAST_H + DC_H
    d.rectangle([RAIL_X0, y0, RAIL_X1, y1], fill=RAIL_BG)
    d.line([RAIL_X1, y0, RAIL_X1, y1], fill=RULE, width=2)
    DIVIDERS.append((RAIL_X1, y0, RAIL_X1, y1))
    fh = font(26, True)
    d.text((24, y0 + 14), "ALSO TODAY", font=fh, fill=NAVY)
    d.line([24, y0 + 52, RAIL_X1 - 24, y0 + 52], fill=NAVY, width=3)
    DIVIDERS.append((24, y0 + 52, RAIL_X1 - 24, y0 + 52))
    ftag = font(12, True)
    ftx = font(12)
    x = 24
    maxw = RAIL_X1 - 48
    yy = y0 + 66
    slot = (y1 - yy) / 37.0
    for n, (tag, text) in enumerate(ALSO, 1):
        lines = wrap(d, tag + "  " + text, ftx, maxw - 8)
        assert len(lines) <= 2, (n, lines)
        # tag chip drawn bold on first line: re-wrap with bold tag width
        tagw = tw(d, tag + "  ", ftag)
        assert tw(d, lines[0], ftx) <= maxw - 8
        assert lines[0].startswith(tag)
        rest = lines[0][len(tag):].lstrip()
        assert x + tagw + tw(d, rest, ftx) <= RAIL_X1 - 24
        top = yy + (n - 1) * slot
        d.text((x, top), tag, font=ftag, fill=RED if tag == "[CL]" else NAVY)
        bb = d.textbbox((x, top), tag, font=ftag)
        TEXT_BOXES.append(bb)
        rest = lines[0][len(tag):].lstrip()
        d.text((x + tagw, top), rest, font=ftx, fill=INK)
        bb2 = d.textbbox((x + tagw, top), rest, font=ftx)
        TEXT_BOXES.append(bb2)
        ly = top
        for ln in lines[1:]:
            ly += 16
            d.text((x, ly), ln, font=ftx, fill=INK)
            TEXT_BOXES.append(d.textbbox((x, ly), ln, font=ftx))
        if n < 37:
            dy = top + slot - 6
            d.line([x, dy, RAIL_X1 - 24, dy], fill=(214, 207, 188), width=1)
            DIVIDERS.append((x, dy, RAIL_X1 - 24, dy))
    return y1


def art_chip(d, box, label):
    """Opaque label chip fully inside art box, >=2px from its edges."""
    f = font(30, True)
    lw = tw(d, label, f)
    cw, ch = lw + 28, 52
    cx = box[2] - cw - 10
    cy = box[1] + 10
    chip = (cx, cy, cx + cw, cy + ch)
    assert chip[0] >= box[0] + 2 and chip[1] >= box[1] + 2
    assert chip[2] <= box[2] - 2 and chip[3] <= box[3] - 2
    d.rounded_rectangle(chip, radius=8, fill=(255, 255, 255),
                        outline=INK, width=2)
    tx = cx + (cw - lw) // 2
    ty = cy + (ch - 30) // 2
    d.text((tx, ty), label, font=f, fill=RED)
    bb = d.textbbox((tx, ty), label, font=f)
    assert bb[0] >= chip[0] + 2 and bb[1] >= chip[1] + 2
    assert bb[2] <= chip[2] - 2 and bb[3] <= chip[3] - 2
    TEXT_BOXES.append(bb)
    return chip


def draw_art(d, kind, box, chip):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if kind == "balloon":
        d.rectangle(box, fill=(150, 190, 220))
        for i in range(5):
            d.rectangle([x0, y0 + i * h // 5, x1, y0 + (i + 1) * h // 5],
                        fill=(150, 190, 220) if i % 2 == 0 else (165, 200, 225))
        for bx in range(x0 + 18, x1 - 10, 42):
            d.rectangle([bx, y1 - 92, bx + 26, y1], fill=(90, 100, 115))
            d.rectangle([bx, y1 - 92, bx + 26, y1 - 78], fill=(255, 214, 90))
        # balloon: striped ellipse, kept clear of the chip rect
        cx, cy = x0 + w // 2 - 20, y0 + h // 2 + 6
        rx, ry = 92, 66
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=RED,
                  outline=(120, 20, 16), width=3)
        d.ellipse([cx - rx + 26, cy - ry, cx + rx - 26, cy + ry],
                  fill=(255, 255, 255))
        d.ellipse([cx - 30, cy - ry, cx + 30, cy + ry], fill=RED)
        d.polygon([(cx - 14, cy + ry - 4), (cx + 14, cy + ry - 4),
                   (cx + 8, cy + ry + 22), (cx - 8, cy + ry + 22)],
                  fill=(90, 60, 30))
        for gx in range(x0 + 30, x1 - 20, 55):
            d.line([gx, y0 + 8, gx - 18, y0 + 60], fill=(255, 255, 255), width=2)
    elif kind == "tanker":
        d.rectangle(box, fill=(226, 178, 110))
        d.rectangle([x0, y0 + h // 2, x1, y1], fill=(28, 68, 110))
        d.rectangle([x0, y0, x1, y0 + h // 2], fill=(240, 200, 130))
        # tanker hull + superstructure, inside box
        hx0, hx1 = x0 + 16, x1 - 16
        hy = y0 + h // 2 + 18
        d.polygon([(hx0, hy), (hx1, hy), (hx1 - 26, hy + 34),
                   (hx0 + 30, hy + 34)], fill=(30, 30, 34))
        d.rectangle([hx0 + 120, hy - 46, hx0 + 190, hy], fill=(220, 220, 220))
        d.rectangle([hx0 + 132, hy - 66, hx0 + 178, hy - 46], fill=(200, 40, 30))
        # fire plumes above hull, clear of chip
        for fx, fh in ((hx0 + 40, 52), (hx0 + 90, 70), (hx0 + 210, 56)):
            d.polygon([(fx, hy - 4), (fx + 14, hy - fh), (fx + 30, hy - 4)],
                      fill=(255, 140, 0))
            d.polygon([(fx + 7, hy - 4), (fx + 15, hy - fh + 18),
                       (fx + 23, hy - 4)], fill=(255, 210, 0))
        # mine circles with spikes, lower right
        for mx, my in ((x1 - 66, y1 - 56), (x1 - 120, y1 - 40)):
            d.ellipse([mx - 13, my - 13, mx + 13, my + 13], fill=(20, 20, 20))
            for ang in range(0, 360, 45):
                import math
                a = math.radians(ang)
                d.line([mx, my, mx + 20 * math.cos(a), my + 20 * math.sin(a)],
                       fill=(20, 20, 20), width=3)
    elif kind == "chart":
        d.rectangle(box, fill=(255, 255, 255))
        gy0, gy1 = y0 + 70, y1 - 30
        gx0, gx1 = x0 + 18, x1 - 18
        for gy in range(gy0, gy1 + 1, 34):
            d.line([gx0, gy, gx1, gy], fill=(220, 224, 230), width=1)
        pts = [(gx0, gy1 - 8), (gx0 + 50, gy1 - 34), (gx0 + 100, gy1 - 26),
               (gx0 + 150, gy1 - 62), (gx0 + 200, gy1 - 52),
               (gx1, gy1 - 96)]
        for a, b in zip(pts, pts[1:]):
            CHART_SEGS.append((a, b))
            d.line([a, b], fill=(14, 140, 60), width=5)
        for px, py in pts:
            d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(14, 140, 60))
        for a, b in CHART_SEGS:
            seg = (min(a[0], b[0]), min(a[1], b[1]),
                   max(a[0], b[0]), max(a[1], b[1]))
            assert not rects_overlap(seg, chip, 2), "chart line hits chip"


def draw_heroes(d, y_top):
    band_h = 310
    y = y_top
    for h in HEROES:
        d.rectangle([RX0, y, RX1, y + band_h], fill=CARD_BG)
        d.rectangle([RX0, y, RX1, y + band_h], outline=RULE, width=2)
        aw = int((RX1 - RX0) * 0.25)
        art = (RX0 + 2, y + 2, RX0 + aw, y + band_h - 2)
        chip = art_chip(d, art, h["label"])
        draw_art(d, h["art"], art, chip)
        # redraw chip on top so art never touches its glyphs
        f = font(30, True)
        lw = tw(d, h["label"], f)
        d.rounded_rectangle(chip, radius=8, fill=(255, 255, 255),
                            outline=INK, width=2)
        d.text((chip[0] + (chip[2] - chip[0] - lw) // 2,
                chip[1] + (chip[3] - chip[1] - 30) // 2),
               h["label"], font=f, fill=RED)
        tx = RX0 + aw + 22
        twd = RX1 - 22 - tx
        fy = y + 16
        fk = font(16, True)
        assert tw(d, h["tag"] + "  " + h["kicker"], fk) <= twd
        d.text((tx, fy), h["tag"], font=fk, fill=RED)
        d.text((tx + tw(d, h["tag"] + "  ", fk), fy), h["kicker"],
               font=fk, fill=NAVY)
        TEXT_BOXES.append(d.textbbox((tx, fy), h["tag"] + "  " + h["kicker"],
                                     font=fk))
        fy += 30
        fh = font(30, True)
        hl = wrap(d, h["head"], fh, twd)
        assert len(hl) <= 2, hl
        fy = draw_lines(d, hl, tx, fy, fh, INK, 36)
        fy += 4
        fd = font(17)
        dl = wrap(d, h["deck"], fd, twd)
        assert len(dl) <= 2, dl
        fy = draw_lines(d, dl, tx, fy, fd, (40, 40, 40), 22)
        fy += 6
        fw = font(15)
        wl = wrap(d, "WHY IT MATTERS: " + h["why"], fw, twd)
        assert len(wl) <= 2, wl
        why_bottom = draw_lines(d, wl, tx, fy, fw, MUTED, 19)
        stat_y = y + band_h - 46
        assert stat_y - why_bottom >= 6, (h["head"], stat_y - why_bottom)
        d.rectangle([tx, stat_y, RX1 - 22, stat_y + 32], fill=STAT_BG)
        fs = font(17, True)
        assert tw(d, h["stat"], fs) <= twd - 16, h["stat"]
        d.text((tx + 10, stat_y + 6), h["stat"], font=fs, fill=(255, 255, 255))
        TEXT_BOXES.append(d.textbbox((tx + 10, stat_y + 6), h["stat"], font=fs))
        y += band_h + 0
        if h is not HEROES[-1]:
            d.line([RX0, y, RX1, y], fill=RULE, width=2)
            DIVIDERS.append((RX0, y, RX1, y))
    return y


def draw_cards(d, y_top):
    rows, cols = 5, 2
    gap = 20
    cw = (RX1 - RX0 - gap) // 2
    ch = 140
    y = y_top
    for r in range(rows):
        for c in range(cols):
            city, tag, head, deck = CARDS[r * cols + c]
            x0 = RX0 + c * (cw + gap)
            d.rectangle([x0, y, x0 + cw, y + ch], fill=CARD_BG,
                        outline=RULE, width=2)
            fx = x0 + 16
            fw = cw - 32
            fk = font(13, True)
            assert tw(d, tag + "  " + city, fk) <= fw
            d.text((fx, y + 10), tag, font=fk, fill=RED)
            d.text((fx + tw(d, tag + "  ", fk), y + 10), city,
                   font=fk, fill=NAVY)
            TEXT_BOXES.append(d.textbbox((fx, y + 10), tag + "  " + city,
                                         font=fk))
            fh = font(19, True)
            hl = wrap(d, head, fh, fw)
            assert len(hl) <= 2, (city, hl)
            yy = draw_lines(d, hl, fx, y + 32, fh, INK, 23)
            fd = font(14)
            dl = wrap(d, deck, fd, fw)
            assert len(dl) <= 2, (city, dl)
            yy = draw_lines(d, dl, fx, yy + 2, fd, (40, 40, 40), 18)
            assert yy <= y + ch - 6, (city, yy - y)
        y += ch + 12
    return y - 12


def project(mx0, my0, mw, mh, lon, lat):
    return (mx0 + (lon + 180.0) / 360.0 * mw,
            my0 + (85.0 - lat) / 145.0 * mh)


def place_labels(d, dots, mx0, my0, mw, mh):
    """Greedy label placement, most-constrained pin first.
    Returns list of (pin, box)."""
    fl = font(11, True)
    info = []
    for (num, label, lon, lat, _txt) in PINS:
        px, py = dots[(num, label)]
        s = "%d %s" % (num, label)
        w = tw(d, s, fl) + 8
        h = 17
        near = sum(1 for (qx, qy) in dots.values()
                   if (qx - px) ** 2 + (qy - py) ** 2 < 70 ** 2)
        info.append(((num, label), px, py, w, h, near))
    info.sort(key=lambda t: (-t[5], t[0]))
    placed = []
    for (pin, px, py, w, h, _near) in info:
        offs = []
        for dx in (-w - 44, -w - 20, -w // 2, 20, 44):
            for dy in (-h - 44, -h - 20, -h - 6, 10, 24, 44):
                offs.append((dx, dy))
        offs.sort(key=lambda o: abs(o[0]) + abs(o[1]))
        cands = []
        for dx, dy in offs:
            if dx in (-w - 44, -w - 20, 44, 20):
                cands.append((px + dx, py + dy))
            else:
                cands.append((px - w // 2, py + dy))
        chosen = None
        for cx, cy in cands:
            box = (cx, cy, cx + w, cy + h)
            if box[0] < mx0 or box[2] > mx0 + mw:
                continue
            if box[1] < my0 or box[3] > my0 + mh:
                continue
            ok = True
            for (qx, qy) in dots.values():
                if rect_dist(qx, qy, box) < 17:
                    ok = False
                    break
            if not ok:
                continue
            for _p, pb in placed:
                if rects_overlap(box, pb, 4):
                    ok = False
                    break
            if ok:
                chosen = box
                break
        assert chosen is not None, "no label slot for %s" % pin[1]
        placed.append((pin, chosen))
    return placed


def leader_ok(dots, boxes, pin, box):
    """Leader from dot to label box must not cross other boxes/dots."""
    px, py = dots[pin]
    cx = min(max(px, box[0]), box[2])
    cy = min(max(py, box[1]), box[3])
    if rect_dist(px, py, box) <= 10:
        return None
    for i in range(21):
        t = i / 20.0
        sx = px + (cx - px) * t
        sy = py + (cy - py) * t
        for (qx, qy) in dots.values():
            if (qx, qy) != (px, py) and (sx - qx) ** 2 + (sy - qy) ** 2 < 12 ** 2:
                return None
        for _p, pb in boxes:
            if pb != box and pb[0] - 1 <= sx <= pb[2] + 1 and pb[1] - 1 <= sy <= pb[3] + 1:
                return None
    return (cx, cy)


def draw_map(d, y_top, img):
    y = y_top
    d.rectangle([RX0, y, RX1, y + 34], fill=NAVY)
    fh = font(19, True)
    d.text((RX0 + 14, y + 6), "WHERE IT HAPPENED  -  12 PINS",
           font=fh, fill=(255, 255, 255))
    TEXT_BOXES.append(d.textbbox((RX0 + 14, y + 6),
                                 "WHERE IT HAPPENED  -  12 PINS", font=fh))
    my0 = y + 34
    mh = 340
    mx0, mw = RX0, RX1 - RX0
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=OCEAN)
    for poly in LAND_POLYS:
        pts = [project(mx0, my0, mw, mh, lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    dots = {}
    for (num, label, lon, lat, _t) in PINS:
        dots[(num, label)] = project(mx0, my0, mw, mh, lon, lat)
    dpts = list(dots.values())
    for i in range(len(dpts)):
        for j in range(i + 1, len(dpts)):
            dd = ((dpts[i][0] - dpts[j][0]) ** 2
                  + (dpts[i][1] - dpts[j][1]) ** 2) ** 0.5
            assert dd >= 18, "pins too close: %.1f" % dd
    placed = place_labels(d, dots, mx0, my0, mw, mh)
    fl = font(11, True)
    for (num, label), box in placed:
        d.rectangle(box, fill=(255, 255, 255), outline=(90, 86, 76), width=1)
        s = "%d %s" % (num, label)
        d.text((box[0] + 4, box[1] + 3), s, font=fl, fill=INK)
    for (num, label), box in placed:
        end = leader_ok(dots, placed, (num, label), box)
        if end:
            px, py = dots[(num, label)]
            d.line([px, py, end[0], end[1]], fill=(90, 86, 76), width=1)
    for (num, label), (px, py) in dots.items():
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=PIN_RED,
                  outline=(255, 255, 255), width=2)
        ns = str(num)
        nw = tw(d, ns, font(10, True))
        d.text((px - nw / 2, py - 6), ns, font=font(10, True),
               fill=(255, 255, 255))
    # pixel scan: zero red pin pixels inside any label box
    px = img.load()
    for _p, box in placed:
        for xx in range(int(box[0]), int(box[2])):
            for yy in range(int(box[1]), int(box[3])):
                r, g, b = px[xx, yy][:3]
                assert not (r > 170 and g < 80 and b < 80), \
                    "red pixel inside label %s" % (_p,)
    # PIN INDEX, 2 rows x 6 cols
    iy = my0 + mh + 10
    fi = font(11)
    colw = (RX1 - RX0) // 6
    for i, (_n, _l, _lo, _la, txt) in enumerate(PINS):
        cx = RX0 + (i % 6) * colw
        cy = iy + (i // 6) * 22
        assert tw(d, txt, fi) <= colw - 8, txt
        d.text((cx, cy), txt, font=fi, fill=INK)
        TEXT_BOXES.append(d.textbbox((cx, cy), txt, font=fi))
    return iy + 48


def draw_timeline(d, y_top):
    y = y_top
    d.rectangle([RX0, y, RX1, y + 56], fill=(255, 255, 255),
                outline=RULE, width=2)
    ft = font(15, True)
    fv = font(15)
    segw = (RX1 - RX0) // len(TIMELINE)
    for i, (tm, what) in enumerate(TIMELINE):
        cx = RX0 + i * segw + 16
        assert tw(d, tm, ft) <= segw - 24, (tm, what)
        assert tw(d, what, fv) <= segw - 24, (tm, what)
        d.text((cx, y + 8), tm, font=ft, fill=RED)
        d.text((cx, y + 30), what, font=fv, fill=INK)
        TEXT_BOXES.append(d.textbbox((cx, y + 8), tm, font=ft))
        TEXT_BOXES.append(d.textbbox((cx, y + 30), what, font=fv))
        if i:
            d.line([RX0 + i * segw, y + 8, RX0 + i * segw, y + 48],
                   fill=RULE, width=1)
            DIVIDERS.append((RX0 + i * segw, y + 8,
                             RX0 + i * segw, y + 48))
    return y + 56


def draw_footer(d, y_top, y_bot):
    d.rectangle([0, y_top, W, y_bot], fill=NAVY)
    f1 = font(22, True)
    f2 = font(17)
    l1 = "[C] CONFIRMED   |   [R] REPORTED   |   [CL] CLAIM / 25 NOV EVENT"
    assert tw(d, l1, f1) <= W - 80
    d.text((40, y_top + 40), l1, font=f1, fill=(255, 214, 90))
    TEXT_BOXES.append(d.textbbox((40, y_top + 40), l1, font=f1))
    l2 = "SOURCES: REUTERS  |  AP  |  BBC  |  CNN  |  ONS  |  UKMTO  |  KCNA"
    assert tw(d, l2, f2) <= W - 80
    d.text((40, y_top + 80), l2, font=f2, fill=(255, 255, 255))
    TEXT_BOXES.append(d.textbbox((40, y_top + 80), l2, font=f2))
    l3 = "50 STORIES  |  THURSDAY 26 NOVEMBER 2026  |  LAYOUT V69  |  NEWS-26-B71"
    assert tw(d, l3, f2) <= W - 80
    d.text((40, y_top + 120), l3, font=f2, fill=(200, 210, 225))
    TEXT_BOXES.append(d.textbbox((40, y_top + 120), l3, font=f2))


def check_geometry():
    for (x0, y0, x1, y1) in DIVIDERS:
        for (bx0, by0, bx1, by1) in TEXT_BOXES:
            if x0 == x1:  # vertical
                if bx0 - 2 <= x0 <= bx1 + 2 and not (y1 < by0 - 2 or y0 > by1 + 2):
                    raise AssertionError("vertical divider hits text %s" % ((bx0, by0, bx1, by1),))
            else:  # horizontal
                if by0 - 2 <= y0 <= by1 + 2 and not (x1 < bx0 - 2 or x0 > bx1 + 2):
                    raise AssertionError("horizontal divider hits text %s" % ((bx0, by0, bx1, by1),))


def main():
    check_data()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_datecheck(d)
    rail_bottom = draw_rail(d, 2486)
    y = draw_heroes(d, MAST_H + DC_H)
    y = draw_cards(d, y + 20)
    y = draw_map(d, y + 20, img)
    y = draw_timeline(d, y + 20)
    foot_top = y + 20
    foot_bot = H - 20
    assert foot_bot - foot_top >= 110, foot_top
    draw_footer(d, foot_top, foot_bot)
    assert rail_bottom == foot_top, (rail_bottom, foot_top)
    check_geometry()
    out = os.environ.get("OUT", "entry.png")
    img.save(out)
    print("saved %s %dx%d" % (out, W, H))
    print("stories: 3 heroes + 10 cards + 37 also = 50")
    print("layout V69")


if __name__ == "__main__":
    main()
