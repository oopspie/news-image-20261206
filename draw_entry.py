#!/usr/bin/env python3
"""Draw the Sunday 6 December 2026 front page (1024x1024) with Pillow.

One-page newspaper: UTC timeline, numbers bar, 3 leads, 10 picture
stories, world map, 17 briefs, DATE CHECK. All 30 stories were verified
as first reported on Sunday 6 December 2026.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 32, 44)
RED = (178, 34, 34)
NAVY = (27, 48, 88)
TEAL = (18, 110, 105)
GOLD = (198, 148, 38)
LIGHT = (238, 231, 216)
BORDER = (27, 48, 88)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([4, 4, W - 5, H - 5], outline=BORDER, width=3)


def wrap(text, fnt, width):
    """Wrap text to a pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=fnt) <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def text_block(x, y, text, fnt, color, width, leading=None):
    if leading is None:
        leading = fnt.size + 2
    for line in wrap(text, fnt, width):
        d.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def tag(right, y, label, fill):
    """Small tag pill right-aligned to `right`; returns width used."""
    f = SANS_B(9)
    tw = d.textlength(label, font=f) + 10
    x = right - tw
    d.rounded_rectangle([x, y, x + tw, y + 15], radius=3, fill=fill)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return tw


# ---------- top strip ----------
y = 14
d.text((18, y), "THE WORLD ON ONE PAGE", font=SANS_B(11), fill=RED)
r = "30 STORIES  ·  6 REGIONS  ·  ALL FROM THIS SUNDAY"
d.text((W - 18 - d.textlength(r, font=SANS_B(11)), y), r, font=SANS_B(11), fill=INK)
y += 20
d.line([18, y, W - 18, y], fill=INK, width=2)
y += 6
# masthead
title = "Sunday 6 December 2026"
tf = SERIF_B(54)
d.text(((W - d.textlength(title, font=tf)) / 2, y), title, font=tf, fill=INK)
y += 62
d.line([18, y, W - 18, y], fill=INK, width=2)
y += 5

# ---------- UTC timeline ----------
def timeline_row(y0):
    d.rectangle([18, y0, 128, y0 + 34], fill=RED)
    d.text((24, y0 + 4), "THE DAY", font=SANS_B(12), fill=(255, 255, 255))
    d.text((24, y0 + 19), "IN UTC", font=SANS_B(12), fill=(255, 255, 255))
    cells = [
        ("00:30", "Hormuz claim"),
        ("03:00", "Gambia count"),
        ("06:15", "Hamas chief killed"),
        ("08:30", "Ukraine toll 12"),
        ("13:00", "Abu Dhabi finale"),
        ("22:00", "Eisenkot deadline"),
    ]
    x0, cw = 134, (W - 18 - 134) / 6
    for i, (t, label) in enumerate(cells):
        x = x0 + i * cw
        d.text((x + 4, y0 + 2), t, font=SANS_B(12), fill=RED)
        d.text((x + 4, y0 + 18), label, font=SANS(10), fill=INK)
        if i:
            d.line([x, y0 + 2, x, y0 + 32], fill=(190, 180, 160), width=1)
    return y0 + 38

y = timeline_row(y)
d.line([18, y, W - 18, y], fill=INK, width=1)
y += 4

# ---------- numbers bar ----------
def numbers_row(y0):
    d.rectangle([18, y0, 128, y0 + 34], fill=NAVY)
    d.text((24, y0 + 4), "THE DAY", font=SANS_B(12), fill=(255, 255, 255))
    d.text((24, y0 + 19), "IN NUMBERS", font=SANS_B(11), fill=(255, 255, 255))
    cells = [
        ("8", "hostages killed"),
        ("12", "dead in Ukraine"),
        ("1.5m", "teen accounts cut"),
        ("600,000", "Russian troops dead"),
        ("64", "killed in Papua"),
        ("49%", "Barrow leads"),
    ]
    x0, cw = 134, (W - 18 - 134) / 6
    for i, (n, label) in enumerate(cells):
        x = x0 + i * cw
        d.text((x + 4, y0 + 2), n, font=SANS_B(15), fill=NAVY)
        d.text((x + 4, y0 + 20), label, font=SANS(10), fill=INK)
        if i:
            d.line([x, y0 + 2, x, y0 + 32], fill=(190, 180, 160), width=1)
    return y0 + 38

y = numbers_row(y)
d.line([18, y, W - 18, y], fill=INK, width=2)
y += 6

# ---------- lead illustrations ----------
def ill_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 52))
    for bx, bh in [(10, 42), (42, 60), (78, 36), (110, 52), (150, 30)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 26, y + h], fill=(40, 52, 84))
    d.ellipse([x + w - 52, y + 12, x + w - 28, y + 36], fill=(240, 200, 90))
    for sx, sy in [(30, 20), (90, 12), (150, 26)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    cx, cy = x + 130, y + 62
    for dx, dy in [(0, -16), (11, -11), (16, 0), (11, 11), (0, 16), (-11, 11), (-16, 0), (-11, -11)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=(255, 190, 60), width=3)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 220, 120))


def ill_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 178, 120))
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + 40), (x, y + 60)], fill=(190, 150, 92))
    d.rectangle([x + 60, y + 30, x + 76, y + h - 30], fill=(120, 80, 40))
    d.polygon([(x + 52, y + 32), (x + 84, y + 32), (x + 68, y + 8)], fill=(90, 60, 30))
    d.ellipse([x + w - 46, y + 10, x + w - 18, y + 38], fill=(245, 220, 130))
    for tx in (18, 130, 210):
        d.polygon([(x + tx, y + h - 28), (x + tx + 22, y + h - 28), (x + tx + 11, y + h - 48)], fill=(240, 235, 210))


def ill_dam(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 110, 150))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 130, 140))
    for i in range(6):
        d.line([x + 20 + i * 42, y + h - 34, x + 20 + i * 42, y + h - 14], fill=(90, 100, 110), width=3)
    d.polygon([(x + 30, y + 8), (x + 70, y + 8), (x + 50, y + 44)], fill=(200, 60, 50))
    d.line([x + 50, y + 44, x + 90, y + 70], fill=(255, 220, 120), width=3)
    d.ellipse([x + w - 60, y + 14, x + w - 34, y + 40], fill=(250, 240, 200))


LEADS = [
    ("1", "GAZA", "CONFIRMED - IDF", "Israel says it killed Hamas military chief",
     "Nafez Sabih, the fifth commander to lead the wing since Oct 2023, died in an overnight strike on a Gaza City flat. Hamas has not confirmed it.",
     ill_gaza),
    ("2", "PAKISTAN", "CONFIRMED - AP", "Barrick halts mine after 8 hostages killed",
     "Militants stormed the Reko Diq copper-gold camp; one Australian, two South Africans and five Pakistanis died. All seven attackers were killed.",
     ill_mine),
    ("3", "UKRAINE", "CONFIRMED - REUTERS", "12 dead as Russia hits Kyiv and Kaniv dam",
     "Missiles struck the capital and a Dnipro dam; the road across it is shut. Russia fired 25 cruise missiles and 123 drones.",
     ill_dam),
]

LEAD_H = 216
lx, lw = 18, (W - 36 - 12) / 3
for i, (num, region, tg, head, deck, ill) in enumerate(LEADS):
    x = lx + i * (lw + 6)
    d.rectangle([x, y, x + lw, y + LEAD_H], outline=(150, 140, 120), width=1)
    ill(x + 1, y + 1, lw - 2, 96)
    ty = y + 100
    d.ellipse([x + 6, ty + 2, x + 22, ty + 18], fill=RED)
    d.text((x + 11, ty + 3), num, font=SANS_B(12), fill=(255, 255, 255))
    d.text((x + 28, ty + 4), region, font=SANS_B(11), fill=RED)
    tag(x + lw - 4, ty + 2, tg, TEAL)
    hy = text_block(x + 6, ty + 22, head, SERIF_B(17), INK, lw - 12, 20)
    text_block(x + 6, hy + 2, deck, SANS(11), (60, 60, 60), lw - 12, 14)
y += LEAD_H + 6
d.line([18, y, W - 18, y], fill=INK, width=1)
y += 6

# ---------- picture stories ----------
def ill_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 70, 110))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(20, 50, 85))
    d.rectangle([x + 22, y + 34, x + w - 22, y + 52], fill=(150, 50, 40))
    d.rectangle([x + 30, y + 22, x + 44, y + 34], fill=(200, 200, 200))
    for fx, fh in [(40, 22), (70, 30), (105, 20)]:
        d.polygon([(x + fx, y + 34), (x + fx + 8, y + 34 - fh), (x + fx + 16, y + 34)], fill=(255, 160, 40))


def ill_flag(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 240, 235))
    for i in range(5):
        d.rectangle([x, y + i * 12, x + w, y + i * 12 + 6], fill=(178, 34, 34))
    d.rectangle([x, y, x + 56, y + 30], fill=(27, 48, 88))
    for sx in (10, 26, 42):
        for sy in (8, 20):
            d.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill=(255, 255, 255))


def ill_phone(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 235, 245))
    d.rounded_rectangle([x + w / 2 - 22, y + 8, x + w / 2 + 22, y + h - 8], radius=6, fill=(40, 40, 50))
    d.text((x + w / 2 - 14, y + 16), "16-", font=SANS_B(16), fill=(255, 255, 255))
    d.line([x + w / 2 - 18, y + h - 22, x + w / 2 + 18, y + 14], fill=(220, 60, 50), width=4)


def ill_marbles(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 190))
    d.ellipse([x + 30, y + 22, x + w - 30, y + h - 10], outline=(90, 60, 30), width=4)
    for mx, my, c in [(55, 30, RED), (85, 42, NAVY), (115, 30, TEAL), (70, 52, GOLD), (100, 55, (120, 60, 140))]:
        d.ellipse([x + mx, y + my, x + mx + 12, y + my + 12], fill=c)


def ill_knesset(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 225, 215))
    d.rectangle([x + 30, y + 30, x + w - 30, y + h - 12], fill=(180, 175, 150))
    d.polygon([(x + 26, y + 32), (x + w / 2, y + 10), (x + w - 26, y + 32)], fill=(140, 135, 115))
    for cx in (45, 75, 105, 135):
        d.rectangle([x + cx, y + 40, x + cx + 10, y + h - 12], fill=(240, 240, 230))


def ill_f1(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 30, 60))
    d.rectangle([x + 20, y + 30, x + 110, y + 44], fill=(200, 30, 30))
    d.ellipse([x + 34, y + 44, x + 52, y + 58], fill=(20, 20, 20))
    d.ellipse([x + 88, y + 44, x + 106, y + 58], fill=(20, 20, 20))
    d.rectangle([x + w - 44, y + 8, x + w - 8, y + 26], fill=(255, 255, 255))
    for i in range(3):
        for j in range(2):
            if (i + j) % 2 == 0:
                d.rectangle([x + w - 44 + i * 12, y + 8 + j * 9, x + w - 32 + i * 12, y + 17 + j * 9], fill=(20, 20, 20))


def ill_drone(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 220, 190))
    d.rectangle([x + 90, y + 8, x + 104, y + h - 8], fill=(120, 110, 100))
    d.polygon([(x + 82, y + 8), (x + 112, y + 8), (x + 97, y - 2)], fill=(90, 80, 70))
    d.ellipse([x + 30, y + 20, x + 54, y + 32], fill=(60, 60, 70))
    d.line([x + 18, y + 26, x + 66, y + 26], fill=(60, 60, 70), width=3)


def ill_papua(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 200))
    d.polygon([(x + 20, y + 40), (x + 60, y + 18), (x + 120, y + 26), (x + 150, y + 48), (x + 100, y + 58), (x + 40, y + 56)], fill=(150, 190, 130))
    for fx, fy in [(60, 30), (95, 40), (125, 32)]:
        d.polygon([(x + fx, y + fy), (x + fx + 5, y + fy - 12), (x + fx + 10, y + fy)], fill=(255, 140, 30))


def ill_chart(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 240, 245))
    d.ellipse([x + 18, y + 12, x + 50, y + 44], outline=(40, 40, 60), width=3)
    d.line([x + 34, y + 12, x + 34, y + 24], fill=(40, 40, 60), width=3)
    d.line([x + 34, y + 28, x + 44, y + 28], fill=(40, 40, 60), width=3)
    pts = [(60, 50), (85, 42), (110, 46), (135, 30), (160, 24)]
    d.line([(x + px, y + py) for px, py in pts], fill=(18, 140, 60), width=3)
    d.polygon([(x + 152, y + 18), (x + 162, y + 26), (x + 150, y + 28)], fill=(18, 140, 60))


def ill_henna(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 225, 200))
    d.ellipse([x + 55, y + 14, x + 115, y + 62], outline=(150, 60, 40), width=3)
    d.ellipse([x + 72, y + 28, x + 98, y + 50], fill=(200, 90, 50))
    for a in range(8):
        import math
        ang = a * 3.14159 / 4
        px = x + 85 + int(34 * math.cos(ang))
        py = y + 38 + int(26 * math.sin(ang))
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(150, 60, 40))


PICS = [
    ("4", "HORMUZ", "CLAIM - IRGC", "Iran says 5 tankers ablaze", "IRGC claims the ships broke its blockade; UKMTO confirms three hit.", ill_tanker),
    ("5", "FORT HOOD", "CONFIRMED - ARMY", "Fort Hood gunman executed by firing squad", "First US military execution since 1961; first by firing squad since WWII.", ill_flag),
    ("6", "AUSTRALIA", "CONFIRMED - META", "Meta blocks 1.5m teen accounts", "1,536,000 accounts barred in the ban's first year.", ill_phone),
    ("7", "GAMBIA", "REPORTED - IEC", "Barrow leads marble-vote count", "49% with a fifth of results in; official result due today.", ill_marbles),
    ("8", "ISRAEL", "CONFIRMED - REUTERS", "Eisenkot faces Sunday deadline", "Ex-army chief must form a government by tonight or seek two more weeks.", ill_knesset),
    ("9", "ABU DHABI", "CONFIRMED - F1", "Hadjar on pole for season finale", "Maiden pole, 0.117s ahead of Antonelli. The race starts at 17:00 local.", ill_f1),
    ("10", "RIYADH", "CONFIRMED - ARAB NEWS", "Saudi defences down 2 Houthi drones", "Drones aimed at Riyadh intercepted; coalition hit a launcher in Sanaa.", ill_drone),
    ("11", "PAPUA", "REPORTED - POLICE", "Papua toll now 64", "Police raise the count after days of unrest; 69 hurt, 11,000 displaced.", ill_papua),
    ("12", "MARKETS", "CONFIRMED - NYSE", "US stocks go 23-hour trading", "Equities trade almost round the clock from 21:00 ET tonight.", ill_chart),
    ("13", "CULTURE", "CONFIRMED - UNESCO", "India's mehndi joins UNESCO list", "Henna traditions added to the heritage list; India among the countries named.", ill_henna),
]

CARD_W = (W - 36 - 4 * 6) / 5
CARD_H = 128
for row in range(2):
    for col in range(5):
        i = row * 5 + col
        num, region, tg, head, deck, ill = PICS[i]
        x = 18 + col * (CARD_W + 6)
        cy = y + row * (CARD_H + 6)
        d.rectangle([x, cy, x + CARD_W, cy + CARD_H], outline=(150, 140, 120), width=1)
        ill(x + 1, cy + 1, CARD_W - 2, 52)
        d.ellipse([x + 5, cy + 57, x + 19, cy + 71], fill=RED)
        d.text((x + 9, cy + 58), num, font=SANS_B(10), fill=(255, 255, 255))
        d.text((x + 23, cy + 59), region, font=SANS_B(8), fill=RED)
        tag(x + CARD_W - 4, cy + 57, tg, TEAL)
        hy = text_block(x + 5, cy + 74, head, SERIF_B(12), INK, CARD_W - 10, 14)
        text_block(x + 5, hy + 1, deck, SANS(9), (60, 60, 60), CARD_W - 10, 11)
y += 2 * CARD_H + 6 + 6
d.line([18, y, W - 18, y], fill=INK, width=1)
y += 6

# ---------- map + briefs ----------
MAP_W, MAP_H = 330, 186
d.text((18, y), "WHERE IT HAPPENED", font=SANS_B(12), fill=RED)
d.text((18 + MAP_W + 16, y), "ALSO ON SUNDAY 6 DECEMBER  —  17 BRIEFS", font=SANS_B(12), fill=RED)
y += 18
my = y
# map
d.rectangle([18, my, 18 + MAP_W, my + MAP_H], fill=(205, 225, 235), outline=(150, 140, 120), width=1)
# stylised continents (coordinates relative to the map origin)
def _poly(pts):
    return [(18 + px, my + py) for px, py in pts]
d.polygon(_poly([(30, 60), (70, 30), (120, 26), (150, 50), (120, 80), (60, 88)]), fill=(222, 208, 170))  # N America
d.polygon(_poly([(95, 100), (125, 95), (135, 130), (110, 150), (95, 128)]), fill=(222, 208, 170))  # S America
d.polygon(_poly([(170, 40), (215, 30), (240, 48), (225, 78), (190, 80), (172, 60)]), fill=(222, 208, 170))  # Europe
d.polygon(_poly([(185, 88), (225, 85), (245, 115), (230, 155), (200, 150), (185, 115)]), fill=(222, 208, 170))  # Africa
d.polygon(_poly([(250, 45), (320, 35), (345, 70), (320, 100), (270, 95), (248, 70)]), fill=(222, 208, 170))  # Asia
d.polygon(_poly([(300, 140), (330, 135), (340, 160), (315, 168), (298, 155)]), fill=(222, 208, 170))  # Oceania
PINS = {
    1: (222, 64), 2: (278, 62), 3: (218, 44), 4: (244, 68), 5: (58, 62),
    6: (322, 148), 7: (192, 100), 8: (236, 74), 9: (266, 88), 10: (240, 88),
    11: (318, 108), 12: (78, 52), 13: (292, 82),
}
for n, (px, py) in PINS.items():
    d.ellipse([18 + px - 8, my + py - 8, 18 + px + 8, my + py + 8], fill=RED, outline=(255, 255, 255), width=1)
    d.text((18 + px - 3, my + py - 6), str(n), font=SANS_B(9), fill=(255, 255, 255))
d.text((18, my + MAP_H + 4), "Middle East 10  ·  Europe 5  ·  Asia 3  ·  Africa 2  ·  Americas 7  ·  Oceania 3",
       font=SANS(10), fill=INK)
d.text((18, my + MAP_H + 18), "Pins 1-13 are the picture stories above.", font=SANS(9), fill=(100, 100, 100))

BRIEFS = [
    ("14", "DOHA", "Iran hints at nuclear doctrine shift, Araghchi says."),
    ("15", "DOHA", "MI6: 600,000 Russians killed in Ukraine."),
    ("16", "THE HAGUE", "Witness: Duterte ran Davao death squads, ICC told."),
    ("17", "NEW YORK", "Chef dies in subway attack; boy, 12, charged."),
    ("18", "WASHINGTON", "Trump warns of 300% tariffs on firms not building in US."),
    ("19", "WASHINGTON", "US probes if friendly fire downed the F-16."),
    ("20", "GAZA", "Floods swamp tent camps as winter rains hit."),
    ("21", "BEIRUT", "Hezbollah vows protests 'indefinitely'."),
    ("22", "DAMASCUS", "Al-Sharaa awaits new Israeli government."),
    ("23", "PARIS", "France halves tourist visas for Russians."),
    ("24", "CHANNEL", "Three migrants dead in two days."),
    ("25", "QUITO", "Ecuador floods kill 1, three missing."),
    ("26", "DAKAR", "Senegal president visits Bargny tragedy families."),
    ("27", "SYDNEY", "Surfer killed by shark in New South Wales."),
    ("28", "ATHENS", "Greece tax site taken offline in cyber-attack."),
    ("29", "OTTAWA", "New horned dinosaur unveiled in Canada."),
    ("30", "SYDNEY", "Sixers win WBBL final by one wicket, last ball."),
]
bx = 18 + MAP_W + 16
bw = W - 18 - bx
col_w = (bw - 10) / 2
by = my
for i, (n, region, text) in enumerate(BRIEFS):
    col = 0 if i < 9 else 1
    xx = bx + col * (col_w + 10)
    yy = by + (i % 9) * 21
    d.ellipse([xx, yy + 1, xx + 15, yy + 16], fill=TEAL)
    d.text((xx + 2, yy + 2), n, font=SANS_B(8), fill=(255, 255, 255))
    d.text((xx + 19, yy + 2), region + ": ", font=SANS_B(10), fill=RED)
    rw = d.textlength(region + ": ", font=SANS_B(10))
    text_block(xx + 19 + rw, yy + 2, text, SANS(10), INK, col_w - 19 - rw, 12)
y = my + MAP_H + 34
d.line([18, y, W - 18, y], fill=INK, width=1)
y += 5

# ---------- DATE CHECK ----------
d.rectangle([18, y, 128, y + 44], fill=RED)
d.text((24, y + 6), "DATE", font=SANS_B(13), fill=(255, 255, 255))
d.text((24, y + 22), "CHECK", font=SANS_B(13), fill=(255, 255, 255))
dc = ("Every story on this page happened, or was first reported, on Sunday 6 December 2026. Left out on purpose, "
      "first reported before Sunday: the F-16 down near Hormuz, the Fujian tunnel fire (26 dead), Nvidia's delayed "
      "filing, Bitcoin under $42,000, the US jobs fall, Chelsea's 3-0 win over Liverpool, the Billie Holiday pardon, "
      "Gaia's star map (2 Dec) and China's satellite weapon test (4 Dec). Not yet: the Gambia official result; "
      "Eisenkot's government; the Abu Dhabi winner.")
text_block(134, y + 2, dc, SANS(10), INK, W - 18 - 134, 13)
y += 48
d.line([18, y, W - 18, y], fill=INK, width=1)
y += 4
d.text((18, y), "CONFIRMED = on the record  ·  REPORTED = news report  ·  CLAIM = one side's account  ·  FORECAST = forecast",
       font=SANS(9), fill=(80, 80, 80))
d.text((18, y + 12), "All stories first reported Sunday 6 December 2026. Sources: AP, Reuters, AFP, Xinhua, IDF, UKMTO. Drawings: original.",
       font=SANS(9), fill=(80, 80, 80))
d.text((W - 18 - d.textlength("THE WORLD TODAY", font=SANS_B(9)), y + 12), "THE WORLD TODAY",
       font=SANS_B(9), fill=NAVY)

img.save("entry.png")
print("saved entry.png", img.size)
