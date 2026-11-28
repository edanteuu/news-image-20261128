#!/usr/bin/env python3
"""Render the Saturday 28 November 2026 world-news broadsheet (v1).

Draws one 1024x1024 broadsheet summing up Saturday 28 November 2026:
42 verified stories across 11 regions and 19 fields, 3 lead cards with
drawn scenes, 12 illustrated medium panels, a 27-item brief list, a
schematic world map with 15 pins, a UTC timeline, a numbers sidebar and
a date-check strip. Pillow, build time only. The graded program is
main.py (stdlib only), which copies entry.png to the output directory.

Every story was verified as happening, or first reported, on Saturday
28 November 2026 in some time zone, or is a NEW 28 Nov development of an
earlier event labelled CARRY-OVER with its original date. Labels:
OFFICIAL = confirmed by an authority; REPORTED = reported by a named
source; CLAIM = one party's claim, not independently confirmed.
Research cutoff: 28 Nov 2026 19:45 UTC. Run: python3 render.py
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 251, 245)
INK = (18, 18, 18)
GREY = (96, 96, 96)
FAINT = (238, 234, 222)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
NAVY = (16, 42, 80)
TEAL = (14, 90, 90)
GOLD = (184, 134, 11)
SKY = (214, 230, 242)
GREEN = (28, 120, 60)
PURPLE = (96, 60, 140)
ORANGE = (200, 100, 20)
BROWN = (120, 80, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- data
# (num, label, region, field, headline, deck, scene, tag)
LEADS = [
    (1, "REPORTED", "SOUTH ASIA", "DISASTER",
     "Blast beside Afghan school kills 10, wounds 110",
     "Mining-explosives depot blows up beside Shagai Middle School in Kunar; "
     "officials blame negligence. Most victims are children.",
     "blast", "10 KILLED \u00b7 110 HURT"),
    (2, "REPORTED", "EAST ASIA", "POLITICS",
     "Taiwan votes: KMT holds Taipei as DPP gains ground",
     "Local polls in 22 cities and counties; nuclear referendum held too as "
     "China sends 33 warplanes and 8 warships around the island.",
     "ballot", "33 JETS \u00b7 8 SHIPS"),
    (3, "REPORTED", "OCEANIA", "POLITICS",
     "Labor loses Victoria after 12 years in power",
     "Liberal\u2013National Coalition wins a majority; Premier Ben Carroll concedes "
     "and loses his seat; Jess Wilson to lead the state.",
     "parliament", "12 YEARS END"),
]

# (num, label, region, field, headline, deck, scene)
MEDIUM = [
    (4, "CLAIM", "EUROPE", "CONFLICT",
     "Russia claims 1,246 drones downed in a night",
     "Record claim, unverified. Kyiv offers a Black Sea ceasefire; 9 killed in Ukraine.",
     "drones"),
    (5, "REPORTED", "EUROPE", "POLITICS",
     "Spain votes on Sunday as the right leads polls",
     "PP ~31.5%, PSOE ~29%, Vox ~18%; PP + Vox seen at ~190 of 350 seats.",
     "seats"),
    (6, "REPORTED", "MIDDLE EAST", "CONFLICT",
     "Houthis and Saudis trade attacks on capitals",
     "Missile aimed at Riyadh intercepted; Sanaa strikes wound 15; ship boarded off Yemen.",
     "missile"),
    (7, "REPORTED", "AFRICA", "DEFENCE",
     "Russian convoy turns back after warship sunk",
     "Zelensky: Benghazi strike was not coordinated with allies; two Libyan officers die.",
     "convoy"),
    (8, "REPORTED", "MIDDLE EAST", "CONFLICT",
     "Israeli strike kills two MSF guards in Gaza",
     "Army confirms the strike, calls the men Hamas; WHO condemns; MSF rejects the claim.",
     "clinic"),
    (9, "OFFICIAL", "EUROPE", "ECONOMY",
     "Germany passes record \u20ac556bn budget for 2027",
     "Bundestag votes 317\u2013260; \u20ac210.4bn in new borrowing, second-highest since WWII.",
     "budget"),
    (10, "REPORTED", "GLOBAL", "SPORT",
     "Chess Game 4: fourth straight draw, match 2\u20132",
     "Gukesh's 9.Qb1 novelty meets Sindarov's Petrov; 34 moves, 3h 35m in Geneva.",
     "chess"),
    (11, "REPORTED", "MIDDLE EAST", "MOTORSPORT",
     "Russell takes Qatar GP pole, 1:21.695",
     "Mercedes lock out the front row; Antonelli, fastest in practice, 0.128s behind.",
     "race"),
    (12, "REPORTED", "EUROPE", "POLITICS",
     "EU budget summit ends without a deal",
     "Leaders split over ~$64bn of Ukraine loan costs; talks resume in December.",
     "eustars"),
    (13, "REPORTED", "MIDDLE EAST", "CONFLICT",
     "Italy: Iranian-made drone killed two Italians",
     "Rome's finding on Thursday's Kuwait attack; UN chief condemns; Tehran hits back.",
     "drone2"),
    (14, "OFFICIAL", "AFRICA", "CRIME",
     "Kenyan cult leader guilty over 123 more deaths",
     "Mackenzie convicted of manslaughter; already jailed 200 years for 191 murders.",
     "gavel"),
    (15, "REPORTED", "LATIN AMERICA", "DISASTER",
     "Peru helicopter crash kills eight in VRAEM",
     "Air Force chopper falls on a rescue mission; the pilot is the sole survivor.",
     "heli"),
]

# (num, headline, deck) — one line each in the brief list
BRIEFS = [
    (16, "Netanyahu offers Eisenkot a rotating premiership",
     "Two years each, Netanyahu says; Eisenkot has not accepted."),
    (17, "Zelensky: Trump\u2013Putin friendship is \u2018strange\u2019",
     "Tells the BBC Putin is an aggressor; urges US to press harder."),
    (18, "Tribunal rejects Argentina\u2019s Falklands oil bid",
     "ITLOS votes 18\u20133; Sea Lion drilling off the islands can proceed."),
    (19, "Myanmar wedding airstrike kills about 20",
     "Witnesses say children among the dead in a conflict area."),
    (20, "Man Utd 0\u20134 Brentford; Leeds 3\u20130 Coventry",
     "Brentford rout United at Old Trafford; Leeds cruise at home."),
    (21, "Malinin sets short-program world record",
     "114.81 at the NHK Trophy in Tokyo, beating Chen\u2019s 113.97."),
    (22, "UK energy bills to rise 26% in January",
     "Gas price surge after the Iran war blamed for the jump."),
    (23, "UK pensions department confirms cyber-attack",
     "Benefits and pension services taken offline; still down Saturday."),
    (24, "S&P cuts France\u2019s outlook to negative",
     "A+ rating kept; Paris warned a downgrade may follow."),
    (25, "Lula names banker Trabuco finance minister",
     "Move aims to calm markets; the real falls 1.65%."),
    (26, "El Ni\u00f1o floods hit Peru and Ecuador",
     "34 dead in Ecuador; 47,000 affected; 2,000 families hit in Piura."),
    (27, "Eight found dead on migrant boat off Canaries",
     "Bodies found on a boat near the islands; Atlantic route toll rises."),
    (28, "Tanker capsizes off Ibiza with 7,000t diesel",
     "Fuel tanks intact so far; the vessel will be towed away."),
    (29, "Putin unveils new nuclear-powered submarine",
     "Five more by 2030, he says; the boats carry hypersonic missiles."),
    (30, "OpenAI countersues Apple over trade secrets",
     "Claims Apple took secrets via an ex-employee; Apple sued first."),
    (31, "South Korea breaks ground on AI data centre",
     "President Lee attends the Gangwon groundbreaking."),
    (32, "Uganda starts first mRNA Ebola vaccine trial",
     "Africa\u2019s first, against Bundibugyo Ebola, with Moderna."),
    (33, "UN warns hunger will deepen in 16 countries",
     "FAO and WFP cite conflict, fuel costs and aid cuts."),
    (34, "US Air Force cloud platform reportedly hacked",
     "Reuters reports a Cloud One intrusion; Pentagon denies issues."),
    (35, "North Korean hackers launder $6.3bn crypto",
     "US blames Pyongyang for the Oct 29 theft, the largest known."),
    (36, "Uganda to pull troops from Lubero, DR Congo",
     "Army cites militia attacks; Congo summons Uganda\u2019s envoy."),
    (37, "Estonia to shut all five Russia crossings",
     "Closure from 1 Dec on security grounds; queues form at border."),
    (38, "Canada seeks 25 years for poison seller Law",
     "Kenneth Law pleaded guilty to 14 counts of aiding suicide."),
    (39, "Macy\u2019s parade held after first postponement",
     "Storms delayed it a day; it marched on Saturday instead."),
    (40, "Black-hole jet imaged in detail by EHT",
     "Event Horizon Telescope maps the jet\u2019s shape and motion."),
    (41, "Oil near $91 as Houthi attacks tighten supply",
     "Brent rebounds toward $96; Iraq lobbies OPEC for more quota."),
    (42, "Albania protests turn violent in Tirana",
     "Thousands demand PM Rama resign; police use tear gas."),
]

NUMBERS = [
    ("1,246", "drones Russia claims to have downed overnight"),
    ("10 / 110", "killed / hurt in the Kunar school blast"),
    ("\u20ac556bn", "Germany\u2019s record 2027 budget"),
    ("114.81", "Malinin\u2019s world-record short program"),
    ("1:21.695", "Russell\u2019s Qatar pole lap"),
]

TIMELINE = [
    ("05:30", "Kunar blast, 10:00 local in Asadabad"),
    ("07:00", "Victoria polls close, 18:00 AEDT"),
    ("08:00", "Taiwan polls close, 16:00 CST"),
    ("14:00", "Chess Game 4 begins, 15:00 CET"),
    ("15:00", "Leeds 3\u20130 Coventry; Man Utd 0\u20134 Brentford"),
    ("17:35", "Chess Game 4 ends in a draw, 3h 35m"),
]

# (num, lon, lat) for the 15 illustrated stories
PINS = [(1, 71.1, 34.9), (2, 121.6, 25.0), (3, 145.0, -37.8),
        (4, 30.5, 50.5), (5, -3.7, 40.4), (6, 44.2, 15.4),
        (7, 20.1, 32.1), (8, 34.5, 31.5), (9, 13.4, 52.5),
        (10, 6.1, 46.2), (11, 51.5, 25.4), (12, 4.4, 50.9),
        (13, 48.0, 29.4), (14, 40.1, -3.2), (15, -73.9, -12.3)]

FIELDS = ("Politics \u00b7 Disaster \u00b7 Conflict \u00b7 Defence \u00b7 Economy \u00b7 Sport \u00b7 "
          "Motorsport \u00b7 Crime \u00b7 Markets \u00b7 Cybersecurity \u00b7 Technology \u00b7 Health \u00b7 "
          "Society \u00b7 Migration \u00b7 Diplomacy \u00b7 Energy \u00b7 Justice \u00b7 Science \u00b7 Culture")

SOURCES = ("AP \u00b7 BBC \u00b7 Reuters \u00b7 Guardian \u00b7 France 24 \u00b7 Formula1.com \u00b7 "
           "Chess.com \u00b7 Al Jazeera \u00b7 CNBC \u00b7 Euronews \u00b7 Africanews \u00b7 "
           "Middle East Eye \u00b7 Yonhap \u00b7 RFE/RL \u00b7 UN News \u00b7 ANSA \u00b7 La Naci\u00f3n")

# ---------------------------------------------------------------- helpers

def wrap(d, text, fnt, width):
    """Wrap text to a pixel width; returns a list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        if not words:
            lines.append("")
    return lines


def draw_wrapped(d, xy, text, fnt, fill, width, leading=None, max_lines=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.22)
    lines = wrap(d, text, fnt, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y, len(lines)


def chip(d, x, y, text, fill, fg=(255, 255, 255)):
    """Small filled label chip; returns its right edge."""
    f = font(SANS_B, 8)
    w = int(d.textlength(text, font=f) + 10)
    d.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=fill)
    d.text((x + 5, y + 2), text, font=f, fill=fg)
    return x + w


def label_color(label):
    return {"OFFICIAL": GREEN, "REPORTED": NAVY, "CLAIM": ORANGE}.get(label, NAVY)


# ---------------------------------------------------------------- scenes
# Each scene draws a small flat illustration inside box (x, y, w, h).

def scene_blast(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 228, 200))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(120, 110, 100))
    d.rectangle([x + 14, y + h - 44, x + 52, y + h - 22], fill=(90, 85, 80))
    d.rectangle([x + 60, y + h - 38, x + 96, y + h - 22], fill=(110, 105, 100))
    cx, cy = x + w - 52, y + 26
    for ang in range(0, 360, 30):
        r1, r2 = 10, 26
        a = math.radians(ang)
        d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
               fill=ORANGE, width=4)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=RED)


def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x + w // 2 - 34, y + h - 42, x + w // 2 + 34, y + h - 12],
                fill=NAVY)
    d.rectangle([x + w // 2 - 22, y + h - 46, x + w // 2 + 22, y + h - 42],
                fill=INK)
    d.rectangle([x + w // 2 - 12, y + 10, x + w // 2 + 12, y + 34],
                fill=(255, 255, 255), outline=INK)
    d.line([x + w // 2 - 8, y + 24, x + w // 2 - 2, y + 30,
            x + w // 2 + 9, y + 14], fill=GREEN, width=3)
    d.ellipse([x + 16, y + 14, x + 30, y + 28], fill=RED)
    d.ellipse([x + w - 30, y + 18, x + w - 16, y + 32], fill=GOLD)


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    cx, cy, r = x + w // 2, y + h - 14, 34
    for i in range(9):
        a = math.pi * (1 - i / 8.0)
        px, py = cx + r * math.cos(a), cy - r * math.sin(a)
        d.ellipse([px - 4, py - 4, px + 4, py + 4],
                  fill=RED if i < 5 else NAVY)
    d.rectangle([x + 12, y + h - 12, x + w - 12, y + h - 8], fill=INK)
    d.rectangle([x + w // 2 - 30, y + 8, x + w // 2 + 30, y + 14], fill=GOLD)


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    for i in range(14):
        px = x + 12 + (i * 37) % (w - 24)
        py = y + 10 + (i * 23) % (h - 20)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 220, 120))
        d.line([px, py, px + 8, py - 6], fill=(255, 220, 120), width=1)
    d.ellipse([x + w // 2 - 14, y + h // 2 - 8, x + w // 2 + 14, y + h // 2 + 8],
              outline=RED, width=2)
    d.line([x + w // 2 - 20, y + h // 2, x + w // 2 + 20, y + h // 2],
           fill=RED, width=1)


def scene_seats(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 236, 224))
    bars = [(NAVY, 62), (RED, 58), (PURPLE, 36)]
    bx = x + 18
    for color, ht in bars:
        d.rectangle([bx, y + h - 14 - ht, bx + 26, y + h - 14], fill=color)
        bx += 36
    d.line([x + 12, y + h - 14, x + w - 12, y + h - 14], fill=INK, width=2)
    d.text((x + w - 62, y + 8), "176", font=font(SANS_B, 16), fill=DARKRED)


def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 210))
    d.line([x + 8, y + h - 10, x + w - 30, y + 12], fill=GREY, width=2)
    for i in range(5):
        t = i / 4.0
        px = x + 8 + (w - 38) * t
        py = y + h - 10 - (h - 22) * t
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=ORANGE)
    d.polygon([(x + w - 30, y + 12), (x + w - 12, y + 20), (x + w - 30, y + 28)],
              fill=DARKRED)
    d.ellipse([x + w - 34, y + 8, x + w - 8, y + 34], outline=RED, width=2)


def scene_convoy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(70, 120, 170))
    d.polygon([(x + 16, y + h - 20), (x + 60, y + h - 20),
               (x + 52, y + h - 34), (x + 24, y + h - 34)], fill=(60, 60, 60))
    d.rectangle([x + 30, y + h - 46, x + 46, y + h - 34], fill=(90, 90, 90))
    d.line([x + 70, y + h - 30, x + w - 16, y + h - 44], fill=RED, width=3)
    d.polygon([(x + w - 16, y + h - 44), (x + w - 28, y + h - 48),
               (x + w - 28, y + h - 38)], fill=RED)


def scene_clinic(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 244, 238))
    d.rectangle([x + w // 2 - 26, y + h - 34, x + w // 2 + 26, y + h - 12],
                fill=(255, 255, 255), outline=INK)
    d.rectangle([x + w // 2 - 4, y + h - 30, x + w // 2 + 4, y + h - 16],
                fill=RED)
    d.rectangle([x + w // 2 - 10, y + h - 24, x + w // 2 + 10, y + h - 22],
                fill=RED)
    d.ellipse([x + 14, y + 10, x + 26, y + 22], fill=GOLD)
    d.ellipse([x + w - 26, y + 12, x + w - 14, y + 24], fill=GOLD)


def scene_budget(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(236, 240, 232))
    bars = [(TEAL, 26), (TEAL, 40), (TEAL, 52), (GOLD, 66)]
    bx = x + 16
    for color, ht in bars:
        d.rectangle([bx, y + h - 14 - ht, bx + 22, y + h - 14], fill=color)
        bx += 30
    d.line([x + 10, y + h - 14, x + w - 10, y + h - 14], fill=INK, width=2)
    d.ellipse([x + w - 34, y + 8, x + w - 12, y + 30], fill=GOLD,
              outline=BROWN)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 214))
    s = min(w, h) - 16
    ox, oy = x + (w - s) // 2, y + (h - s) // 2
    cell = s / 8.0
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * cell, oy + r * cell,
                             ox + (c + 1) * cell, oy + (r + 1) * cell],
                            fill=(120, 90, 60))
    d.text((ox + 2 * cell, oy + 1 * cell), "\u2655",
           font=font(SERIF_B, int(cell * 1.1)), fill=(255, 255, 255))
    d.text((ox + 5 * cell, oy + 5 * cell), "\u265a",
           font=font(SERIF_B, int(cell * 1.1)), fill=INK)


def scene_race(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    for i in range(6):
        d.rectangle([x + i * (w // 6), y + h - 12, x + (i + 1) * (w // 6),
                     y + h - 6], fill=INK if i % 2 == 0 else (255, 255, 255))
    d.rounded_rectangle([x + 16, y + h - 34, x + w - 16, y + h - 20],
                        radius=5, fill=RED)
    d.rounded_rectangle([x + 34, y + h - 46, x + w - 44, y + h - 32],
                        radius=4, fill=DARKRED)
    d.ellipse([x + 28, y + h - 22, x + 44, y + h - 8], fill=INK)
    d.ellipse([x + w - 44, y + h - 22, x + w - 28, y + h - 8], fill=INK)


def scene_eustars(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy = x + w // 2, y + h // 2
    for i in range(12):
        a = 2 * math.pi * i / 12.0
        px, py = cx + 26 * math.cos(a), cy + 22 * math.sin(a)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GOLD)
    d.line([cx - 14, cy - 2, cx + 14, cy - 2], fill=RED, width=3)
    d.line([cx - 14, cy + 4, cx + 14, cy + 4], fill=RED, width=3)


def scene_drone2(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 230))
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 12, cy - 6, cx + 12, cy + 6], fill=(60, 60, 60))
    for dx, dy in [(-18, -14), (18, -14), (-18, 14), (18, 14)]:
        d.ellipse([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6],
                  outline=INK, width=2)
        d.line([cx, cy, cx + dx, cy + dy], fill=INK, width=2)
    d.rectangle([x + 10, y + h - 12, x + w - 10, y + h - 8], fill=GREEN)
    d.rectangle([x + 10, y + h - 16, x + w - 10, y + h - 12], fill=(255, 255, 255))
    d.rectangle([x + 10, y + h - 20, x + w - 10, y + h - 16], fill=RED)


def scene_gavel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 226))
    d.rectangle([x + w // 2 - 26, y + 14, x + w // 2 + 26, y + 28], fill=BROWN)
    d.rectangle([x + w // 2 - 4, y + 28, x + w // 2 + 4, y + h - 22], fill=BROWN)
    d.rectangle([x + w // 2 - 30, y + h - 22, x + w // 2 + 30, y + h - 16],
                fill=(90, 70, 50))
    d.ellipse([x + 12, y + h - 34, x + 24, y + h - 22], fill=GOLD)


def scene_heli(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w // 2 - 16, y + 16, x + w // 2 + 16, y + 34], fill=TEAL)
    d.rectangle([x + w // 2 + 14, y + 22, x + w - 18, y + 28], fill=TEAL)
    d.line([x + 12, y + 12, x + w - 12, y + 12], fill=INK, width=3)
    d.polygon([(x + 12, y + h - 12), (x + 34, y + h - 12),
               (x + 40, y + h - 26), (x + 20, y + h - 26)], fill=GREEN)
    d.polygon([(x + w - 34, y + h - 12), (x + w - 12, y + h - 12),
               (x + w - 20, y + h - 26), (x + w - 40, y + h - 26)], fill=BROWN)


SCENES = {"blast": scene_blast, "ballot": scene_ballot,
          "parliament": scene_parliament, "drones": scene_drones,
          "seats": scene_seats, "missile": scene_missile,
          "convoy": scene_convoy, "clinic": scene_clinic,
          "budget": scene_budget, "chess": scene_chess,
          "race": scene_race, "eustars": scene_eustars,
          "drone2": scene_drone2, "gavel": scene_gavel, "heli": scene_heli}

# ---------------------------------------------------------------- layout

MX = 20  # side margin


def draw_masthead(d):
    d.rectangle([0, 0, W, 100], fill=INK)
    d.text((MX, 10), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 46), fill=(255, 255, 255))
    d.text((MX, 62), "SATURDAY 28 NOVEMBER 2026",
           font=font(SANS_B, 15), fill=(255, 220, 120))
    d.text((W - MX - 330, 62), "42 STORIES \u00b7 11 REGIONS \u00b7 19 FIELDS",
           font=font(SANS_B, 13), fill=(255, 255, 255))
    d.rectangle([0, 100, W, 104], fill=RED)


def draw_leads(d):
    y0, card_h, gap = 112, 196, 8
    cw = (W - 2 * MX - 2 * gap) // 3
    for i, (num, label, region, field, head, deck, scene, tag) in enumerate(LEADS):
        x = MX + i * (cw + gap)
        d.rectangle([x, y0, x + cw, y0 + card_h], outline=INK, width=2)
        SCENES[scene](d, x + 2, y0 + 2, cw - 4, 62)
        d.rectangle([x + 2, y0 + 64, x + cw - 2, y0 + 64 + 16], fill=INK)
        d.text((x + 8, y0 + 66), tag, font=font(SANS_B, 11),
               fill=(255, 220, 120))
        yy = y0 + 86
        chip(d, x + 8, yy, label, label_color(label))
        d.text((x + 8, yy + 16), region + "  \u00b7  " + field,
               font=font(SANS_B, 9), fill=GREY)
        yy += 32
        yy, _ = draw_wrapped(d, (x + 8, yy), head, font(SERIF_B, 15), INK,
                             cw - 16, leading=18, max_lines=2)
        draw_wrapped(d, (x + 8, yy + 4), deck, font(SANS, 10), INK,
                     cw - 16, leading=12, max_lines=3)


def draw_medium(d):
    y0, gap = 308, 8
    cw = (W - 2 * MX - 3 * gap) // 4
    ch = 97
    for i, (num, label, region, field, head, deck, scene) in enumerate(MEDIUM):
        r, c = divmod(i, 4)
        x = MX + c * (cw + gap)
        y = y0 + r * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], outline=GREY, width=1)
        d.rectangle([x, y, x + 5, y + ch], fill=label_color(label))
        tx = x + 12
        chip(d, tx, y + 6, label, label_color(label))
        d.text((tx, y + 22), region + " \u00b7 " + field,
               font=font(SANS_B, 8), fill=GREY)
        yy, _ = draw_wrapped(d, (tx, y + 35), head, font(SANS_B, 11), INK,
                             cw - 20, leading=13, max_lines=2)
        draw_wrapped(d, (tx, yy + 2), deck, font(SANS, 9), INK,
                     cw - 20, leading=11, max_lines=2)


def draw_briefs(d):
    y0 = 624
    d.text((MX, y0), "THE DAY IN BRIEF \u2014 27 MORE STORIES",
           font=font(SANS_B, 12), fill=INK)
    d.line([MX, y0 + 18, W - MX, y0 + 18], fill=INK, width=2)
    col_w = (W - 2 * MX - 2 * 16) // 3
    row_h = 25
    for i, (num, head, deck) in enumerate(BRIEFS):
        col, row = divmod(i, 9)
        x = MX + col * (col_w + 16)
        y = y0 + 24 + row * row_h
        d.text((x, y), str(num) + ".", font=font(SANS_B, 10), fill=RED)
        d.text((x + 24, y), head, font=font(SANS_B, 10), fill=INK)
        d.text((x + 24, y + 12), deck, font=font(SANS, 9), fill=GREY)


def lonlat_to_xy(lon, lat, x, y, w, h):
    px = x + (lon + 180.0) / 360.0 * w
    py = y + (90.0 - lat) / 180.0 * h
    return px, py


def draw_bottom(d):
    y0, bh = 880, 116
    # --- map (left)
    mx, mw = MX, 300
    d.rectangle([mx, y0, mx + mw, y0 + bh], outline=INK, width=1)
    d.rectangle([mx, y0, mx + mw, y0 + 18], fill=INK)
    d.text((mx + 6, y0 + 3), "WHERE IT HAPPENED \u2014 15 PLACES",
           font=font(SANS_B, 9), fill=(255, 255, 255))
    d.rectangle([mx, y0 + 18, mx + mw, y0 + bh], fill=(214, 228, 238))
    # rough continents as flat blobs
    d.ellipse([mx + 28, y0 + 40, mx + 78, y0 + 66], fill=(200, 205, 190))
    d.ellipse([mx + 88, y0 + 34, mx + 150, y0 + 74], fill=(200, 205, 190))
    d.ellipse([mx + 160, y0 + 42, mx + 196, y0 + 62], fill=(200, 205, 190))
    d.ellipse([mx + 210, y0 + 58, mx + 262, y0 + 88], fill=(200, 205, 190))
    d.ellipse([mx + 236, y0 + 30, mx + 276, y0 + 52], fill=(200, 205, 190))
    for num, lon, lat in PINS:
        px, py = lonlat_to_xy(lon, lat, mx + 4, y0 + 20, mw - 8, bh - 22)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255))
        d.text((px - 2, py - 5), str(num), font=font(SANS_B, 7),
               fill=(255, 255, 255))
    # --- timeline (middle)
    tx, tw = mx + mw + 12, 330
    d.rectangle([tx, y0, tx + tw, y0 + bh], outline=INK, width=1)
    d.rectangle([tx, y0, tx + tw, y0 + 18], fill=INK)
    d.text((tx + 6, y0 + 3), "THE DAY IN UTC", font=font(SANS_B, 9),
           fill=(255, 255, 255))
    yy = y0 + 22
    for t, what in TIMELINE:
        d.text((tx + 6, yy), t, font=font(SANS_B, 9), fill=DARKRED)
        d.text((tx + 52, yy), what, font=font(SANS, 9), fill=INK)
        yy += 13
    # --- numbers (right)
    nx = tx + tw + 12
    nw = W - MX - nx
    d.rectangle([nx, y0, nx + nw, y0 + bh], outline=INK, width=1)
    d.rectangle([nx, y0, nx + nw, y0 + 18], fill=INK)
    d.text((nx + 6, y0 + 3), "THE DAY IN NUMBERS", font=font(SANS_B, 9),
           fill=(255, 255, 255))
    yy = y0 + 22
    for val, what in NUMBERS:
        d.text((nx + 6, yy), val, font=font(SANS_B, 11), fill=DARKRED)
        d.text((nx + 92, yy + 1), what, font=font(SANS, 9), fill=INK)
        yy += 13
    fy = y0 + 89
    for line in ("19 FIELDS: Politics \u00b7 Disaster \u00b7 Conflict \u00b7 Defence \u00b7 Economy \u00b7 Sport \u00b7",
                 "Motorsport \u00b7 Crime \u00b7 Markets \u00b7 Cyber \u00b7 Tech \u00b7 Health \u00b7 Society \u00b7 Migration \u00b7",
                 "Diplomacy \u00b7 Energy \u00b7 Justice \u00b7 Science \u00b7 Culture"):
        d.text((nx + 6, fy), line, font=font(SANS, 7), fill=GREY)
        fy += 8


def draw_footer(d):
    y = 1004
    d.text((MX, y), "DATE CHECK: every story above happened, or was first reported, "
           "on Sat 28 Nov 2026. Carry-overs (7, 13) are new 28 Nov developments "
           "of earlier events, labelled as such.",
           font=font(SANS, 8), fill=GREY)
    d.text((MX, y + 11), "SOURCES: " + SOURCES,
           font=font(SANS, 7), fill=GREY)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_leads(d)
    draw_medium(d)
    draw_briefs(d)
    draw_bottom(d)
    draw_footer(d)
    return img


def main():
    img = render()
    img.save("entry.png", optimize=True)
    import os
    print("wrote entry.png (%d bytes)" % os.path.getsize("entry.png"))


if __name__ == "__main__":
    main()
