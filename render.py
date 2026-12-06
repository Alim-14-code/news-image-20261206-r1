#!/usr/bin/env python3
"""Render THE WORLD TODAY - Saturday, 6 December 2026 (make.fun news-image-20261206).

Draws entry.png (1024x1024) next to this file using Pillow only. Deterministic:
same input bytes, same output bytes. 40 verified stories, 10 regions, 14 fields.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 34)
F_DATE = font("DejaVuSans-Bold.ttf", 19)
F_SUB = font("DejaVuSans.ttf", 13)
F_STAT_N = font("DejaVuSans-Bold.ttf", 22)
F_STAT_L = font("DejaVuSans-Bold.ttf", 10)
F_SEC = font("DejaVuSans-Bold.ttf", 13)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 19)
F_LEAD_B = font("DejaVuSans.ttf", 13)
F_MID_H = font("DejaVuSans-Bold.ttf", 14)
F_MID_B = font("DejaVuSans.ttf", 12)
F_BR_H = font("DejaVuSans-Bold.ttf", 12)
F_BR_B = font("DejaVuSans.ttf", 11)
F_CHIP = font("DejaVuSans-Bold.ttf", 10)
F_SRC = font("DejaVuSans.ttf", 10)
F_TL = font("DejaVuSans.ttf", 11)
F_TL_B = font("DejaVuSans-Bold.ttf", 11)
F_MAP_L = font("DejaVuSans.ttf", 11)
F_MAP_T = font("DejaVuSans-Bold.ttf", 12)
F_DC = font("DejaVuSans.ttf", 10)
F_DC_T = font("DejaVuSans-Bold.ttf", 12)
F_TODAY = font("DejaVuSans-Bold.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 10)
F_KICK = font("DejaVuSans-Bold.ttf", 11)

# Palette
PAPER = (246, 241, 231)
NAVY = (15, 37, 64)
NAVY2 = (23, 52, 88)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
RED = (179, 38, 30)
STAT_BG = (232, 220, 195)
CARD = (255, 255, 255)
CARD_BR = (255, 253, 247)
LINE = (200, 192, 175)
TL_BG = (223, 232, 242)
MAP_BG = (233, 240, 228)
DC_BG = (251, 233, 231)
GREEN = (30, 125, 50)
BLUE = (21, 101, 192)
AMBER = (178, 106, 0)

TAG_COLOR = {"CONFIRMED": GREEN, "REPORTED": BLUE, "CLAIM": AMBER}

def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def trunc(d, text, f, max_w):
    if d.textlength(text, font=f) <= max_w:
        return text
    while text and d.textlength(text + "...", font=f) > max_w:
        text = text[:-1]
    return text + "..."

def chips(d, x, y, date, tag, src, right):
    """Draw date chip, tag chip and source; `right` is the absolute right edge."""
    # date chip
    dw = d.textlength(date, font=F_CHIP) + 10
    d.rounded_rectangle([x, y, x + dw, y + 15], radius=3, fill=NAVY)
    d.text((x + 5, y + 2), date, font=F_CHIP, fill="white")
    x += dw + 4
    tw = d.textlength(tag, font=F_CHIP) + 10
    d.rounded_rectangle([x, y, x + tw, y + 15], radius=3, fill=TAG_COLOR[tag])
    d.text((x + 5, y + 2), tag, font=F_CHIP, fill="white")
    x += tw + 6
    if src:
        d.text((x, y + 2), trunc(d, src, F_SRC, max(right - x, 0)), font=F_SRC, fill=MUTED)
    return x

# ---------------------------------------------------------------- stories
# (headline, body, date, tag, source)
LEADS = [
    ("FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
     "Nidal Hasan, 56, pronounced dead at 1:17 p.m. CT \u2014 first US military "
     "execution since 1961. 55 victims' families witnessed.",
     "5 Dec", "CONFIRMED", "CNN / AP"),
    ("BITCOIN CRASHES TO $40,833",
     "Lowest since January 2024 on Binance, ~65% below its $126,200 record. "
     "AI/quantum fears, record ETF outflows, $3.8bn liquidations.",
     "5 Dec", "CONFIRMED", "CryptoNews / Reuters"),
    ("RUSSIA'S MASSIVE ATTACK ON KYIV AND KANIV DAM",
     "25 cruise missiles shot down, 123 drones and ballistic missiles overnight. "
     "12 killed across Ukraine; Zelenskyy renews Patriot plea.",
     "4\u20135 Dec", "REPORTED", "Reuters"),
]

MIDS = [
    ("Tunnel fire in Fujian kills 26",
     "A semi-trailer fire in a highway tunnel in China on Friday evening.",
     "4 Dec", "CONFIRMED", "Xinhua / Euronews"),
    ("US F-16 down; pilot rescued",
     "Jet crashed Friday; pilot rescued off Oman. Cause unconfirmed.",
     "4\u20135 Dec", "CLAIM", "CENTCOM / CBS"),
    ("Tanker struck off Fujairah",
     "Unknown projectile hit MT Desh Viraat off Fujairah; crew safe, fire out.",
     "5 Dec", "CONFIRMED", "UKMTO"),
    ("Iran: 3 tankers hit mines",
     "Three tankers hit mines, Guards navy says. Reuters could not verify.",
     "5 Dec", "CLAIM", "Reuters / gCaptain"),
    ("Houthi missile hits Farasan",
     "Missile struck the Red Sea port pier; no injuries. Riyadh hit a third night.",
     "5 Dec", "REPORTED", "Coalition"),
    ("Reko Diq hostages executed",
     "Gunmen seized ~30 mine workers; 8 hostages executed before rescue.",
     "4\u20135 Dec", "CONFIRMED", "CNN / AP"),
    ("Gambia votes for president",
     "1.14m voters, 7 candidates; Barrow seeks a third term.",
     "5 Dec", "CONFIRMED", "Reuters"),
    ("Tianwen-2 samples asteroid",
     "Samples scooped from Kamo'oalewa at 03:59 UTC \u2014 a first for China.",
     "5 Dec", "CONFIRMED", "CNSA"),
]

BRIEFS = [
    ("Ethiopia charter overhaul",
     "Parliament adopts overhaul; PM Abiy to become executive president in April 2027.",
     "3 Dec", "CONFIRMED", "PANA / AP"),
    ("Boat sinks off Tunisia",
     "At least 23 people, including four children, died off the east coast on Friday.",
     "4 Dec", "REPORTED", "AFP / Rtrs"),
    ("Somalia MPs scuffle",
     "Joint session descends into scuffles over electoral law; PM replaces two ministers.",
     "5 Dec", "REPORTED", "AP"),
    ("Gaza fuel running out",
     "Winter storm floods 20,000+ tents; WHO warns of disease among ~1.5m displaced.",
     "4\u20135 Dec", "REPORTED", "WHO / UN"),
    ("Man Utd 3\u20131 Coventry",
     "Cunha double ends 11-match winless run; kick-off delayed 95 minutes by fan protest.",
     "5 Dec", "CONFIRMED", "Reuters"),
    ("Chelsea 3\u20130 Liverpool",
     "Estev\u00e3o, Emegha and Caicedo score as ten-man Liverpool fall at Stamford Bridge.",
     "5 Dec", "CONFIRMED", "The Times"),
    ("Man City 1\u20131 at Brentford",
     "Haaland penalty cancelled out by Thiago after a Dias error.",
     "5 Dec", "CONFIRMED", "The Times"),
    ("Villa rally from 0\u20133 to 3\u20133",
     "Mbaye scores in the 96th minute to complete the comeback vs Crystal Palace.",
     "5 Dec", "CONFIRMED", "The Times"),
    ("HIV drug reaches Zambia",
     "Generic lenacapavir at ~$40 a year reaches nearly 190,000 people via Global Fund.",
     "5 Dec", "CONFIRMED", "G. Fund"),
    ("Cognition valued at $78bn",
     "AI coding firm valued at $78bn; its Devin agent works across 14,000 Citi engineers.",
     "5 Dec", "REPORTED", "News Obs."),
    ("Alibaba releases Qwen4",
     "Open multimodal Qwen4-35B-A3B ships with a native 1-million-token context window.",
     "5 Dec", "CONFIRMED", "News Obs."),
    ("Nvidia delays 10-Q filing",
     "Huang repeatedly says \u201cI do not recall\u201d on China chips; stock fell 7.8% on Friday.",
     "4\u20135 Dec", "REPORTED", "CNBC / WSJ"),
    ("Bolton jailed for 6 months",
     "Ex-adviser sentenced for mishandling classified files; $2.25m fine; reports to prison 8 Feb.",
     "4 Dec", "CONFIRMED", "CNN / WSJ"),
    ("Waltz is press secretary",
     "Trump names Waltz to the White House press job from 1 January.",
     "4\u20135 Dec", "CONFIRMED", "Euronews"),
    ("$1.5tn defence budget",
     "President renews advocacy for a $1.5 trillion defence budget, Reuters reports.",
     "5 Dec", "REPORTED", "Reuters"),
    ("Musk vs Gates on USAID",
     "Musk accuses Bill Gates of seeking control of the aid agency in a post on X.",
     "5 Dec", "CLAIM", "TASS"),
    ("UK backs NATO defences",
     "Defence chief Streeting backs shooting down missiles over Ukraine if NATO airspace threatened.",
     "5 Dec", "REPORTED", "Kyiv Indep."),
    ("UK protesters carry coffins",
     "Marchers carry coffins in protest against immigration reforms.",
     "5 Dec", "REPORTED", "mins.news"),
    ("Kremlin call denounced",
     "Paris and London call a fake Kremlin transcript disinformation as Moscow summons envoys.",
     "5 Dec", "REPORTED", "Horizon"),
    ("US access to Greenland",
     "Parliament approves expanded US military access to Greenland.",
     "5 Dec", "CONFIRMED", "NYIETH"),
    ("Belgium budget crisis",
     "PM De Wever calls renewed talks for Monday to avoid a government collapse.",
     "5 Dec", "REPORTED", "Reuters"),
    ("AfD eyes first premiership",
     "Germany's AfD aims to install its first state premier in Saxony-Anhalt.",
     "5 Dec", "REPORTED", "Reuters"),
    ("Carney wins Charlemagne",
     "Canada's Mark Carney honoured for strengthening EU ties.",
     "5 Dec", "REPORTED", "Euronews"),
    ("Venezuela convoy attack",
     "Objects thrown at a convoy carrying opposition leader Mar\u00eda Corina Machado.",
     "5 Dec", "REPORTED", "Open Chron."),
    ("Havana leaflet drop",
     "Aircraft drops leaflets over Havana calling for elections.",
     "5 Dec", "REPORTED", "Horizon"),
    ("Argentina outlook cut",
     "OECD cuts Argentina's 2026 growth forecast to 0.8%.",
     "5 Dec", "REPORTED", "Horizon"),
    ("Labour win confirmed",
     "Judicial recount confirms Labour's win in a close electorate; coalition talks unresolved.",
     "5 Dec", "CONFIRMED", "Reuters"),
    ("Sinner out of Aussie Open",
     "Two-time champion out after knee surgery; last played at Wimbledon in July.",
     "4 Dec", "CONFIRMED", "Al Jazeera"),
    ("Malang body exhumed",
     "Police exhume Silva Nur Intania Putri, 17, and hold a closed reconstruction; 8 suspects named.",
     "4\u20135 Dec", "REPORTED", "ABC / JP"),
]

assert len(LEADS) + len(MIDS) + len(BRIEFS) == 40, "story count must be 40"

STATS = [
    ("$40,833", "BITCOIN LOW"),
    ("1:17 p.m. CT", "HASAN EXECUTED"),
    ("25", "MISSILES DOWN, KYIV"),
    ("8", "HOSTAGES EXECUTED"),
    ("26", "DEAD, FUJIAN FIRE"),
    ("1.14m", "GAMBIA VOTERS"),
]

TIMELINE = [
    ("03:59", "Tianwen-2"),
    ("04:56", "Tanker off Fujairah"),
    ("overnight", "Kyiv attack"),
    ("13:09", "Bitcoin $40,833"),
    ("daytime", "Gambia votes"),
    ("19:17", "Hasan executed"),
]

EXCLUDED = [
    ("Michael Caine died", "1 Dec"),
    ("Sarov nuclear-centre blast", "3 Dec"),
    ("Kyiv \u201c25 killed\u201d strike", "2 Dec"),
    ("COP31 collapse", "22 Nov"),
    ("ICJ Rohingya judgment", "19 Nov"),
    ("US jobs / Wall St / RBI hike", "3\u20134 Dec"),
    ("WMO El Ni\u00f1o warning", "3 Dec"),
    ("UAE quits Sudan Quad", "2 Dec"),
]

REGIONS = [
    ("1", "North America", "7"),
    ("2", "Europe", "12"),
    ("3", "Middle East", "5"),
    ("4", "South Asia", "1"),
    ("5", "East Asia", "3"),
    ("6", "SE Asia", "1"),
    ("7", "Africa", "5"),
    ("8", "Latin America", "3"),
    ("9", "Oceania", "2"),
    ("10", "World", "1"),
]

# Rough continent outlines in lon/lat
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-117, 32),
     (-125, 48), (-150, 60)],
    [(-58, 64), (-45, 60), (-30, 68), (-22, 70), (-40, 76), (-58, 74)],
    [(-80, 10), (-70, 12), (-60, 5), (-50, 0), (-40, -5), (-35, -8), (-40, -20),
     (-48, -28), (-55, -35), (-65, -40), (-70, -50), (-73, -40), (-80, -20), (-80, -5)],
    [(-10, 36), (-5, 44), (0, 50), (5, 58), (10, 60), (18, 56), (25, 60), (30, 60),
     (28, 55), (30, 45), (25, 40), (15, 38), (5, 38)],
    [(-10, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (48, 10),
     (51, 12), (48, 5), (42, -2), (40, -10), (35, -18), (30, -25), (20, -30),
     (15, -27), (12, -18), (9, -5), (9, 4), (-8, 5), (-15, 12)],
    [(30, 42), (45, 38), (55, 26), (65, 25), (75, 8), (80, 7), (88, 22), (95, 16),
     (100, 8), (104, 2), (108, 12), (118, 25), (122, 32), (127, 40), (135, 44),
     (142, 50), (155, 60), (170, 66), (178, 65), (170, 72), (140, 72), (110, 76),
     (80, 73), (55, 68), (40, 66), (32, 60), (30, 48)],
    [(95, 5), (100, -2), (105, -5), (110, -7), (115, -8), (120, -10), (125, -8),
     (130, -3), (135, 0), (130, 5), (120, 5), (110, 0)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (136, -12), (132, -11),
     (126, -14), (122, -17), (118, -20)],
]
PINS = [("1", -100, 45), ("2", 12, 52), ("3", 48, 28), ("4", 78, 22),
        ("5", 112, 32), ("6", 105, -2), ("7", 20, 5), ("8", -60, -15),
        ("9", 134, -25)]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 12  # margin
    CW = W - 2 * MX  # 1000

    # ---- masthead ----
    d.rectangle([0, 0, W, 54], fill=NAVY)
    d.text((MX, 5), "THE WORLD TODAY", font=F_TITLE, fill="white")
    d.text((MX, 38), "40 dated stories  \u00b7  10 regions  \u00b7  14 fields  \u2014  every story dated as first reported",
           font=F_SUB, fill=(200, 212, 228))
    date_txt = "SATURDAY, 6 DECEMBER 2026"
    dw = d.textlength(date_txt, font=F_DATE)
    d.text((W - MX - dw, 9), date_txt, font=F_DATE, fill=(255, 214, 130))
    d.text((W - MX - d.textlength("6 Dec 2026 \u00b7 $100 \u00b7 top 50", font=F_SUB), 36),
           "6 Dec 2026 \u00b7 $100 \u00b7 top 50", font=F_SUB, fill=(200, 212, 228))

    # ---- stat band ----
    y = 54
    d.rectangle([0, y, W, y + 32], fill=STAT_BG)
    d.line([0, y + 32, W, y + 32], fill=LINE, width=1)
    seg = CW / 6
    for i, (num, lab) in enumerate(STATS):
        x = MX + i * seg
        d.text((x + 4, y + 1), num, font=F_STAT_N, fill=RED)
        d.text((x + 4, y + 20), lab, font=F_STAT_L, fill=NAVY)
        if i:
            d.line([x, y + 2, x, y + 30], fill=LINE, width=1)

    # ---- 3 lead panels ----
    y = 92
    lead_h = 154
    lead_w = (CW - 12) / 3
    kickers = ["LEAD 1 \u00b7 JUSTICE", "LEAD 2 \u00b7 MARKETS", "LEAD 3 \u00b7 WAR"]
    for i, (head, body, date, tag, src) in enumerate(LEADS):
        x = MX + i * (lead_w + 6)
        d.rounded_rectangle([x, y, x + lead_w, y + lead_h], radius=4, fill=CARD, outline=LINE, width=1)
        d.rectangle([x, y, x + lead_w, y + 5], fill=RED)
        d.text((x + 8, y + 10), kickers[i], font=F_KICK, fill=RED)
        hl = wrap(d, head, F_LEAD_H, lead_w - 16)
        ty = y + 28
        for ln in hl[:2]:
            d.text((x + 8, ty), ln, font=F_LEAD_H, fill=INK)
            ty += 22
        bl = wrap(d, body, F_LEAD_B, lead_w - 16)
        for ln in bl[:3]:
            d.text((x + 8, ty), ln, font=F_LEAD_B, fill=(50, 50, 50))
            ty += 16
        chips(d, x + 8, y + lead_h - 21, date, tag, src, x + lead_w - 8)

    # ---- mid section ----
    y = 92 + lead_h + 6
    d.text((MX, y), "MORE OF THE DAY \u2014 8 BIG STORIES", font=F_SEC, fill=NAVY)
    y += 14
    mid_h = 86
    mid_w = (CW - 18) / 4
    for r in range(2):
        for c in range(4):
            i = r * 4 + c
            head, body, date, tag, src = MIDS[i]
            x = MX + c * (mid_w + 6)
            yy = y + r * (mid_h + 6)
            d.rounded_rectangle([x, yy, x + mid_w, yy + mid_h], radius=4, fill=CARD, outline=LINE, width=1)
            hl = wrap(d, head, F_MID_H, mid_w - 14)
            ty = yy + 5
            for ln in hl[:2]:
                d.text((x + 7, ty), ln, font=F_MID_H, fill=INK)
                ty += 17
            bl = wrap(d, body, F_MID_B, mid_w - 14)
            for ln in bl[:2]:
                d.text((x + 7, ty), ln, font=F_MID_B, fill=(50, 50, 50))
                ty += 14
            chips(d, x + 7, yy + mid_h - 19, date, tag, src, x + mid_w - 7)
    y = y + 2 * mid_h + 6

    # ---- brief section: 29 cards, 5 cols x 6 rows ----
    d.text((MX, y + 4), "ALSO ON \u2014 29 MORE STORIES", font=F_SEC, fill=NAVY)
    y += 18
    br_h = 52
    br_w = (CW - 24) / 5
    for r in range(6):
        for c in range(5):
            i = r * 5 + c
            if i >= len(BRIEFS):
                break
            head, body, date, tag, src = BRIEFS[i]
            x = MX + c * (br_w + 6)
            yy = y + r * (br_h + 3)
            d.rounded_rectangle([x, yy, x + br_w, yy + br_h], radius=3, fill=CARD_BR, outline=LINE, width=1)
            d.text((x + 6, yy + 3), trunc(d, head, F_BR_H, br_w - 12), font=F_BR_H, fill=INK)
            d.text((x + 6, yy + 18), trunc(d, body, F_BR_B, br_w - 12), font=F_BR_B, fill=(60, 60, 60))
            chips(d, x + 6, yy + br_h - 17, date, tag, src, x + br_w - 6)
    y = y + 6 * br_h + 5 * 3

    # ---- UTC timeline ----
    d.rectangle([MX, y + 3, W - MX, y + 37], fill=TL_BG)
    d.text((MX + 8, y + 5), "UTC TIMELINE \u2014 SAT 5 DEC INTO SUN 6 DEC", font=F_TL_B, fill=NAVY)
    tl_y = y + 19
    seg = (CW - 16) / 6
    for i, (t, label) in enumerate(TIMELINE):
        x = MX + 8 + i * seg
        d.text((x, tl_y), t + " \u2014 ", font=F_TL_B, fill=RED)
        tw = d.textlength(t + " \u2014 ", font=F_TL_B)
        d.text((x + tw, tl_y), trunc(d, label, F_TL, seg - tw - 6), font=F_TL, fill=INK)
    y = y + 40

    # ---- bottom row: map + date check ----
    bot_h = 148
    map_x, map_w = MX, 496
    dc_x, dc_w = MX + 504, 496
    d.rounded_rectangle([map_x, y, map_x + map_w, y + bot_h], radius=4, fill=MAP_BG, outline=LINE, width=1)
    d.text((map_x + 8, y + 6), "WHERE IT HAPPENED \u2014 NUMBERED MAP", font=F_MAP_T, fill=NAVY)
    mx0, my0, mw, mh = map_x + 6, y + 22, 300, 118
    def proj(lon, lat):
        return (mx0 + (lon + 170) / 360.0 * mw, my0 + (75 - lat) / 130.0 * mh)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(120, 150, 110), outline=(70, 100, 70))
    for num, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline="white", width=1)
        tw = d.textlength(num, font=F_CHIP)
        d.text((px - tw / 2, py - 6), num, font=F_CHIP, fill="white")
    lx = map_x + 316
    d.text((lx, y + 6), "REGIONS (10 = worldwide)", font=F_MAP_T, fill=NAVY)
    ly = y + 20
    for num, name, cnt in REGIONS:
        d.ellipse([lx, ly + 1, lx + 11, ly + 12], fill=RED)
        tw = d.textlength(num, font=F_CHIP)
        d.text((lx + 5.5 - tw / 2, ly + 2), num, font=F_CHIP, fill="white")
        d.text((lx + 16, ly + 1), f"{name} \u00b7 {cnt}", font=F_MAP_L, fill=INK)
        ly += 12

    d.rounded_rectangle([dc_x, y, dc_x + dc_w, y + bot_h], radius=4, fill=DC_BG, outline=RED, width=1)
    d.text((dc_x + 8, y + 6), "DATE CHECK \u2014 EXCLUDED (NOT 6 DEC NEWS)", font=F_DC_T, fill=RED)
    d.text((dc_x + 8, y + 20), "Big stories from earlier days, deliberately NOT used as 6 Dec news:",
           font=F_DC, fill=INK)
    ex_y = y + 36
    col_w = dc_w / 2 - 8
    for i, (name, when) in enumerate(EXCLUDED):
        ex = dc_x + 8 + (i // 4) * col_w
        ey = ex_y + (i % 4) * 24
        d.text((ex, ey), "\u2715", font=F_DC_T, fill=RED)
        d.text((ex + 14, ey), trunc(d, name, F_DC, col_w - 70), font=F_DC, fill=INK)
        d.text((ex + col_w - 58, ey), when, font=F_DC_T, fill=RED)
    y = y + bot_h + 3

    # ---- today strip ----
    d.rectangle([0, y, W, y + 20], fill=NAVY)
    today_txt = ("TODAY \u2014 SUN 6 DEC (not results):  Chess Game 10 \u2014 Sindarov leads Gukesh 5.5\u20133.5  \u00b7  "
                 "SMAT final: Baroda vs Andhra  \u00b7  Gambia results expected")
    d.text((MX, y + 3), trunc(d, today_txt, F_TODAY, CW), font=F_TODAY, fill="white")
    y = y + 20

    # ---- footer ----
    d.text((MX, y + 2),
           "Sources: Reuters \u00b7 AP \u00b7 CNN \u00b7 BBC \u00b7 The Times \u00b7 WSJ \u00b7 CNBC \u00b7 Xinhua \u00b7 CNSA \u00b7 UKMTO \u00b7 PANA \u00b7 Al Jazeera \u00b7 "
           "Euronews \u00b7 Global Fund \u2014 claims tagged CLAIM; all stories dated as first reported.",
           font=F_FOOT, fill=MUTED)
    assert y + 14 <= H, f"layout overflow: {y + 14} > {H}"

    img.save(OUT, optimize=True)
    print(f"saved {OUT} {os.path.getsize(OUT)} bytes")

if __name__ == "__main__":
    main()
