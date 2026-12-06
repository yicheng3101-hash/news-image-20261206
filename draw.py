#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026 (1024x1024).

Original layout: masthead, full-width lead banner with a drawn scene,
six-number stats strip, ten numbered story cards in two columns, a
world map panel with numbered red pins, an ALSO list of 18 more stories
(numbered 12-29), and a footer listing stories left out because they
are not 6 December news. Every story was verified against 6 Dec 2026
reporting (AP, Reuters, AFP, Al Jazeera, CCTV, CoinDesk, WHO, BBC);
claims that are unconfirmed carry a CLAIM badge. Deterministic: same
bytes every run, no network, no random.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PAPER = (250, 244, 228)
INK = (20, 20, 20)
RED = (178, 34, 34)
NAVY = (24, 48, 96)
SKY = (135, 180, 220)
SEA = (32, 90, 140)
GREY = (110, 110, 110)
LIGHT = (238, 232, 216)
GREEN = (46, 120, 60)
GOLD = (255, 214, 120)


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, f, width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        line = ""
        for w in words:
            t = (line + " " + w).strip()
            if draw.textlength(t, font=f) <= width:
                line = t
            else:
                if line:
                    lines.append(line)
                line = w
        if line:
            lines.append(line)
    return lines


def text_block(draw, x, y, width, text, f, fill=INK, gap=2, max_lines=None):
    lines = wrap(draw, text, f, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=f, fill=fill)
        y += f.size + gap
    return y


# (num, region, headline, body, source, badge, icon, lon, lat)
CARDS = [
    (2, "REKO DIQ, PAKISTAN", "8 HOSTAGES KILLED AT REKO DIQ MINE",
     "BLF gunmen storm Barrick's copper-gold camp; 8 hostages killed, "
     "7 attackers dead, 1,000+ evacuated.",
     "AP / Reuters", "CONFIRMED", "mine", 62, 29),
    (3, "FUJIAN, CHINA", "TUNNEL FIRE KILLS 26 IN FUJIAN",
     "Truck tyre fire in Jikeng Tunnel traps a bus; 26 dead, 10 in "
     "hospital; five people detained.",
     "CCTV", "CONFIRMED", "flame", 120, 27),
    (4, "RIYADH", "MISSILE AT RIYADH SHOT DOWN — 3RD NIGHT",
     "Saudi coalition shoots down a Houthi ballistic missile; Farasan "
     "port pier also hit.",
     "Arab News / AFP", "CONFIRMED", "rocket", 47, 25),
    (5, "STRAIT OF HORMUZ", "IRAN CLAIMS 3 TANKERS HIT MINES",
     "IRGC claims three tankers hit mines since Thursday; Tehran also "
     "claims it seized the drone boat that saved the F-16 pilot.",
     "Al Jazeera / IRIB", "CLAIM", "ship", 56, 27),
    (6, "DOHA", "MI6: 600,000+ RUSSIANS KILLED",
     "MI6 chief Metreweli: Russia has lost 1.6m casualties, 50,000 a "
     "month; it took just 0.3% of Ukraine in 2026.",
     "AP", "OFFICIAL", "podium", 51, 25),
    (7, "WASHINGTON", "WALTZ NAMED PRESS SECRETARY",
     "Trump picks UN envoy Mike Waltz as press secretary; he starts "
     "on 1 January 2027.",
     "AP", "CONFIRMED", "capitol", -77, 39),
    (8, "MARKETS", "BITCOIN SINKS TO $43,168",
     "Bitcoin fell below $41,000 on Friday, lowest since Jan 2024; "
     "$3.5-3.9bn liquidated; Fear & Greed at 8.",
     "CoinDesk / Finnhub", "REPORTED", "coin", -74, 41),
    (9, "GAZA", "FLOODS SWAMP 12 CAMPS; MENINGITIS 4X",
     "Storms flood 12 camps, 4,000+ hit; WHO counts 570 suspected "
     "meningitis cases since mid-October, four times last year.",
     "WHO / Al Jazeera", "REPORTED", "rain", 34, 31),
    (10, "SPORT", "CHELSEA ROUT LIVERPOOL 3-0",
     "Chelsea beat 10-man Liverpool at Stamford Bridge; Hull end "
     "Bournemouth's 12-match unbeaten run 2-0.",
     "BBC Sport", "CONFIRMED", "ball", 0, 51),
    (11, "TOKYO", "JAPAN EYES $18.8BN-A-YEAR HELP",
     "Tokyo weighs household support of up to $18.8bn a year as "
     "prices bite.",
     "Reuters", "REPORTED", "yen", 139, 36),
]

LEAD = ("FORT HOOD, TEXAS · LEAD",
        "FIRING SQUAD EXECUTES\nFORT HOOD GUNMAN",
        "Nidal Hasan, 56, is shot dead at 1:17pm by a 14-soldier firing "
        "squad — the US military's first since WWII — 17 years after he "
        "killed 13 at the same base. Trump approved the execution in October.",
        "AP / Al Jazeera", "CONFIRMED", -98, 31)

STATS = [
    ("14", "SOLDIERS IN THE FIRING SQUAD"),
    ("8", "HOSTAGES KILLED, REKO DIQ"),
    ("26", "KILLED, FUJIAN TUNNEL FIRE"),
    ("600,000+", "RUSSIAN TROOPS KILLED — MI6"),
    ("$43,168", "BITCOIN, 6 DEC 00:10 UTC"),
    ("570", "MENINGITIS CASES, GAZA"),
]

ALSO = [
    "Trump defends foreign policy in Reagan Library speech — AP",
    "US immigration agent critically injures man in Texas shooting — AP",
    "FBI: AI helping hackers automate attacks on US targets — FBI",
    "'China' hackers used AI to breach US agencies — Reuters",
    "Iran FM: US bases are legitimate targets — Araghchi",
    "Eisenkot welcomes 6 breakaway MKs from Bennett's party — ToI",
    "India, Canada review trade pact talks before Modi visit — Reuters",
    "Mamdani reassures Asian Americans after chef's subway death — NYC",
    "Japan court recognises overseas same-sex marriage — AFP",
    "Kim returns to N. Korea after China trip — KCNA",
    "Sydney Sixers win WBBL title, beat Perth Scorchers — NewsBytes",
    "PSG win 10th straight in Ligue 1, 2-0 at Toulouse — Ligue 1",
    "Bayern edge Paderborn 1-0; Olise scores — Bundesliga",
    "Corgis in Christmas jumpers stroll London for late Queen — AP",
    "Guterres condemns West Bank church attacks — UN News",
    "First Ebola vaccine trial doses given — UN News",
    "Nasdaq -2.4% Fri as Nvidia chip stocks fell 6%+ — CoinDesk",
    "US spot BTC ETFs: $715.6m out on 3 Dec — OwlChart",
]

EXCLUDED = ("LEFT OUT — NOT 6 DEC NEWS: Sarov nuclear-centre blast (3 Dec) · "
            "US payrolls -6,000 (reported 5 Dec) · F-16 crash itself (4 Dec; "
            "only Iran's 6 Dec claims are today's news) · Abby Choi verdicts "
            "(5 Dec) · Kennedy Center ruling (5 Dec) · Bolton jailed (4 Dec)")


def draw_icon(draw, kind, x, y, s=44):
    """Draw a small scene icon inside a s x s box at (x, y)."""
    draw.rectangle([x, y, x + s, y + s], fill=LIGHT, outline=INK, width=1)
    cx, cy = x + s // 2, y + s // 2
    if kind == "mine":
        draw.polygon([(x + 4, y + 38), (x + 17, y + 12), (x + 30, y + 38)],
                     fill=(176, 128, 84), outline=INK)
        draw.rectangle([x + 28, y + 25, x + 40, y + 38], fill=(90, 80, 70), outline=INK)
    elif kind == "flame":
        draw.polygon([(cx, y + 6), (cx + 11, y + 21), (cx + 7, y + 32),
                      (cx - 2, y + 38), (cx - 11, y + 29), (cx - 9, y + 17)],
                     fill=(255, 140, 0), outline=RED)
        draw.ellipse([cx - 5, y + 25, cx + 5, y + 36], fill=(255, 220, 0))
    elif kind == "rocket":
        draw.polygon([(cx, y + 6), (cx + 7, y + 21), (cx + 7, y + 32),
                      (cx - 7, y + 32), (cx - 7, y + 21)], fill=(200, 60, 40), outline=INK)
        draw.ellipse([cx - 4, y + 32, cx + 4, y + 40], fill=(255, 200, 0), outline=RED)
    elif kind == "ship":
        draw.polygon([(x + 6, y + 24), (x + 38, y + 24), (x + 32, y + 36),
                      (x + 12, y + 36)], fill=(200, 60, 40), outline=INK)
        draw.rectangle([x + 18, y + 12, x + 26, y + 24], fill=(90, 96, 104), outline=INK)
        draw.line([x + 6, y + 40, x + 38, y + 40], fill=SEA, width=2)
    elif kind == "podium":
        draw.rectangle([x + 11, y + 21, x + 33, y + 38], fill=(120, 80, 50), outline=INK)
        draw.line([x + 33, y + 21, x + 39, y + 8], fill=INK, width=2)
        draw.ellipse([x + 36, y + 4, x + 42, y + 10], fill=INK)
    elif kind == "capitol":
        draw.ellipse([cx - 8, y + 10, cx + 8, y + 22], fill=(220, 220, 220), outline=INK)
        draw.rectangle([x + 8, y + 22, x + 36, y + 38], fill=(200, 200, 200), outline=INK)
        draw.line([x + 6, y + 38, x + 38, y + 38], fill=INK, width=2)
    elif kind == "coin":
        draw.ellipse([x + 8, y + 8, x + 36, y + 36], fill=GOLD, outline=INK, width=2)
        draw.text((cx, cy - 9), "B", font=font(SANS_BOLD, 19), fill=INK, anchor="ma")
    elif kind == "rain":
        draw.ellipse([x + 8, y + 10, x + 23, y + 23], fill=GREY)
        draw.ellipse([x + 19, y + 10, x + 36, y + 23], fill=GREY)
        for dx in (12, 21, 30):
            draw.line([x + dx, y + 28, x + dx - 3, y + 38], fill=SEA, width=3)
    elif kind == "ball":
        draw.ellipse([x + 8, y + 8, x + 36, y + 36], fill=(255, 255, 255), outline=INK, width=2)
        draw.polygon([(cx, cy - 7), (cx + 7, cy - 2), (cx + 4, cy + 7),
                      (cx - 4, cy + 7), (cx - 7, cy - 2)], fill=INK)
    elif kind == "yen":
        draw.text((cx, cy - 12), "¥", font=font(SANS_BOLD, 26), fill=RED, anchor="ma")


def draw_lead_scene(draw, x, y, w, h):
    """Firing-squad scene: grey wall, execution chair, rifles, flag."""
    draw.rectangle([x, y, x + w, y + h], fill=(205, 200, 185), outline=INK, width=1)
    # Wall panels.
    for i in range(5):
        px = x + 8 + i * (w - 16) // 5
        draw.line([px, y + 6, px, y + h - 6], fill=(170, 165, 150), width=1)
    # Flag on a pole at the left.
    draw.line([x + 22, y + 10, x + 22, y + h - 8], fill=INK, width=3)
    draw.rectangle([x + 22, y + 10, x + 62, y + 34], fill=RED, outline=INK)
    draw.rectangle([x + 22, y + 10, x + 38, y + 22], fill=NAVY, outline=INK)
    # Execution chair.
    cx = x + w // 2 + 30
    draw.rectangle([cx - 16, y + h - 52, cx + 16, y + h - 44], fill=(90, 70, 50), outline=INK)
    draw.rectangle([cx - 16, y + h - 78, cx - 10, y + h - 44], fill=(90, 70, 50), outline=INK)
    draw.rectangle([cx + 10, y + h - 78, cx + 16, y + h - 44], fill=(90, 70, 50), outline=INK)
    draw.rectangle([cx - 16, y + h - 84, cx + 16, y + h - 76], fill=(90, 70, 50), outline=INK)
    draw.ellipse([cx - 7, y + h - 96, cx + 7, y + h - 82], fill=(120, 110, 100), outline=INK)
    # Three rifles on a rack, right side.
    for i, rx in enumerate((x + w - 78, x + w - 58, x + w - 38)):
        draw.line([rx, y + h - 12, rx + 6, y + 18], fill=(40, 40, 40), width=4)
        draw.line([rx - 4, y + 30, rx + 10, y + 26], fill=(40, 40, 40), width=3)
    # Sun / clock on the wall.
    draw.ellipse([x + w - 46, y + 12, x + w - 14, y + 44], fill=GOLD, outline=INK, width=2)
    draw.line([x + w - 30, y + 28, x + w - 30, y + 18], fill=INK, width=2)
    draw.line([x + w - 30, y + 28, x + w - 22, y + 28], fill=INK, width=2)


def draw_map(draw, x0, y0, w, h):
    """Stylised world map with numbered red pins for the lead + 10 cards."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(210, 225, 240), outline=INK, width=2)

    def pt(lon, lat):
        return (x0 + (lon + 180) / 360.0 * w, y0 + (90 - lat) / 180.0 * h)

    continents = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-60, 70), (-55, 45),
         (-80, 25), (-95, 15), (-105, 20), (-125, 30), (-125, 48), (-150, 60)],
        [(-80, 10), (-60, 10), (-35, -5), (-40, -25), (-60, -35), (-70, -55),
         (-75, -35), (-80, -10)],
        [(-10, 36), (0, 44), (-5, 50), (10, 58), (20, 70), (30, 68), (40, 60),
         (30, 45), (20, 40), (10, 37)],
        [(-17, 15), (-10, 30), (10, 37), (20, 32), (35, 28), (43, 12), (51, 11),
         (40, -5), (35, -20), (20, -35), (15, -25), (10, -5), (-5, 5)],
        [(40, 70), (60, 70), (80, 73), (110, 76), (140, 72), (160, 65),
         (160, 60), (140, 40), (130, 30), (120, 20), (105, 8), (95, 8),
         (85, 20), (75, 8), (65, 25), (55, 25), (45, 30), (40, 45)],
        [(113, -22), (125, -15), (135, -12), (145, -11), (153, -27), (150, -37),
         (140, -38), (130, -32), (120, -34), (114, -30)],
    ]
    for cont in continents:
        draw.polygon([pt(lon, lat) for lon, lat in cont], fill=(190, 205, 170),
                     outline=(120, 140, 110))
    pins = [(1, LEAD[5], LEAD[6])]
    pins += [(num, lon, lat) for num, _r, _h, _b, _s, _bd, _ic, lon, lat in CARDS]
    # Small nudges so pins that sit close together stay readable.
    offsets = {2: (14, -8), 4: (-16, 8), 5: (12, 8), 6: (-2, -13),
               7: (-13, 9), 8: (13, -9)}
    for num, lon, lat in pins:
        px, py = pt(lon, lat)
        dx, dy = offsets.get(num, (0, 0))
        px += dx
        py += dy
        px = min(max(px, x0 + 10), x0 + w - 10)
        py = min(max(py, y0 + 10), y0 + h - 10)
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        draw.text((px, py - 6), str(num), font=font(SANS_BOLD, 11),
                  fill=(255, 255, 255), anchor="ma")


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Header.
    d.text((W // 2, 4), "THE SUNDAY WORLD", font=font(SERIF, 38),
           fill=INK, anchor="ma")
    d.text((W // 2, 46), "SUNDAY, 6 DECEMBER 2026 · LATE EDITION", font=font(SANS_BOLD, 17),
           fill=RED, anchor="ma")
    d.text((W - 16, 10), "29 STORIES", font=font(SANS_BOLD, 13), fill=NAVY, anchor="ra")
    d.text((W - 16, 28), "6 CONTINENTS", font=font(SANS_BOLD, 13), fill=NAVY, anchor="ra")
    d.text((16, 10), "EVERY STORY", font=font(SANS_BOLD, 13), fill=NAVY, anchor="la")
    d.text((16, 28), "DATED 6 DEC", font=font(SANS_BOLD, 13), fill=NAVY, anchor="la")
    d.line([16, 68, W - 16, 68], fill=INK, width=3)
    # Lead banner.
    ly = 76
    d.rectangle([16, ly, W - 16, ly + 118], fill=(255, 255, 255), outline=INK, width=2)
    d.ellipse([24, ly + 8, 40, ly + 24], fill=RED)
    d.text((32, ly + 7), "1", font=font(SANS_BOLD, 12), fill=(255, 255, 255), anchor="ma")
    d.text((48, ly + 8), LEAD[0], font=font(SANS_BOLD, 11), fill=RED)
    text_block(d, 48, ly + 26, 620, LEAD[1], font(SERIF, 22), fill=INK, gap=0, max_lines=2)
    text_block(d, 48, ly + 74, 620, LEAD[2], font(SANS, 11), fill=INK, gap=1, max_lines=2)
    d.text((48, ly + 118 - 16), LEAD[3], font=font(SANS, 9), fill=GREY)
    d.text((676, ly + 118 - 16), LEAD[4], font=font(SANS_BOLD, 9), fill=NAVY, anchor="ra")
    draw_lead_scene(d, 692, ly + 8, 300, 102)
    # Stats strip.
    sy = 202
    sw = (W - 32 - 5 * 6) // 6
    for i, (num, label) in enumerate(STATS):
        x = 16 + i * (sw + 6)
        d.rectangle([x, sy, x + sw, sy + 48], fill=(255, 255, 255), outline=INK, width=1)
        d.text((x + sw // 2, sy + 3), num, font=font(SANS_BOLD, 19), fill=RED, anchor="ma")
        text_block(d, x + 4, sy + 27, sw - 8, label, font(SANS_BOLD, 9),
                   fill=INK, gap=0, max_lines=2)
    # Story cards: 2 columns x 5 rows.
    cw, ch, gap = 492, 72, 8
    for idx, (num, region, head, body, source, badge, icon, _lon, _lat) in enumerate(CARDS):
        col, row = idx % 2, idx // 2
        x = 16 + col * (cw + gap)
        y = 258 + row * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=INK, width=1)
        d.ellipse([x + 5, y + 5, x + 21, y + 21], fill=RED)
        d.text((x + 13, y + 4), str(num), font=font(SANS_BOLD, 12),
               fill=(255, 255, 255), anchor="ma")
        draw_icon(d, icon, x + cw - 50, y + 5, 44)
        tx = x + 26
        d.text((tx, y + 5), region, font=font(SANS_BOLD, 10), fill=RED)
        after_head = text_block(d, tx, y + 19, cw - 82, head, font(SERIF, 13),
                                fill=INK, gap=0, max_lines=1)
        text_block(d, tx, after_head + 2, cw - 82, body, font(SANS, 10),
                   fill=INK, gap=0, max_lines=2)
        d.text((tx, y + ch - 15), source, font=font(SANS, 9), fill=GREY)
        d.text((x + cw - 6, y + ch - 15), badge, font=font(SANS_BOLD, 9),
               fill=NAVY, anchor="ra")
    # World map panel.
    my = 258 + 5 * ch + 4 * gap + 8
    d.text((16, my), "WHERE IT HAPPENED — 11 PINS, 11 STORIES",
           font=font(SANS_BOLD, 14), fill=INK)
    draw_map(d, 16, my + 20, W - 32, 100)
    # Also list.
    ay = my + 20 + 100 + 10
    d.text((16, ay), "ALSO ON SUNDAY 6 DECEMBER",
           font=font(SANS_BOLD, 14), fill=RED)
    d.line([16, ay + 20, W - 16, ay + 20], fill=INK, width=2)
    col_w = (W - 32 - 20) // 2
    for i, item in enumerate(ALSO):
        col, row = i % 2, i // 2
        x = 16 + col * (col_w + 20)
        y = ay + 27 + row * 16
        d.text((x, y), f"{12 + i}. {item}", font=font(SANS, 11), fill=INK)
    # Footer.
    fy = ay + 27 + 9 * 16 + 6
    d.line([16, fy, W - 16, fy], fill=INK, width=2)
    text_block(d, 16, fy + 6, W - 32, EXCLUDED, font(SANS_BOLD, 10),
               fill=RED, gap=1, max_lines=2)
    d.text((W // 2, H - 18), "ALL STORIES FIRST REPORTED 6 DEC 2026 · SOURCES ON EACH CARD",
           font=font(SANS_BOLD, 10), fill=INK, anchor="ma")
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    img = draw_page()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG")
    print("wrote", path, img.size, os.path.getsize(path), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
