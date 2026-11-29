"""Render the news-image-20261129 front page to entry.png (1024x1024).

All artwork is drawn from basic shapes with Pillow; no photos, logos or
copyrighted characters. Run locally:  python3 draw.py
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
RED = (178, 32, 44)
NAVY = (29, 78, 137)
GREY = (90, 86, 76)
PANEL = (233, 226, 205)
LIGHT_RED = (244, 222, 218)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def ballot_box(d, x, y, s):
    # ballot box pictogram: box, slot, slip, big red tick
    d.rounded_rectangle([x, y + s * 0.30, x + s, y + s * 0.95], 8, fill=NAVY)
    d.rectangle([x + s * 0.08, y + s * 0.18, x + s * 0.92, y + s * 0.34],
                fill=(255, 255, 255))
    d.rectangle([x + s * 0.30, y + s * 0.24, x + s * 0.70, y + s * 0.28],
                fill=INK)
    d.polygon([(x + s * 0.42, y + s * 0.02), (x + s * 0.62, y + s * 0.02),
               (x + s * 0.58, y + s * 0.20), (x + s * 0.46, y + s * 0.20)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + s * 0.18, y + s * 0.62), (x + s * 0.38, y + s * 0.82),
            (x + s * 0.82, y + s * 0.38)], fill=RED, width=14)


def taiwan_island(d, x, y, s):
    pts = [(x + s * 0.55, y + s * 0.05), (x + s * 0.72, y + s * 0.18),
           (x + s * 0.68, y + s * 0.45), (x + s * 0.58, y + s * 0.75),
           (x + s * 0.45, y + s * 0.95), (x + s * 0.35, y + s * 0.70),
           (x + s * 0.30, y + s * 0.40), (x + s * 0.38, y + s * 0.15)]
    d.polygon(pts, fill=(46, 139, 87), outline=INK)
    for cx, cy in [(x + s * 0.82, y + s * 0.22), (x + s * 0.86, y + s * 0.55),
                   (x + s * 0.78, y + s * 0.82)]:
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED)


def school_blast(d, x, y, s):
    # starburst behind a small schoolhouse
    cx, cy = x + s * 0.5, y + s * 0.42
    for ang in range(0, 360, 30):
        import math
        r1, r2 = s * 0.28, s * 0.46
        a = math.radians(ang)
        d.line([(cx, cy), (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
               fill=(232, 126, 20), width=9)
    d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22],
              fill=(245, 176, 65))
    d.polygon([(x + s * 0.12, y + s * 0.62), (x + s * 0.50, y + s * 0.42),
               (x + s * 0.88, y + s * 0.62)], fill=RED)
    d.rectangle([x + s * 0.18, y + s * 0.62, x + s * 0.82, y + s * 0.95],
                fill=(245, 222, 179), outline=INK)
    d.rectangle([x + s * 0.44, y + s * 0.76, x + s * 0.56, y + s * 0.95],
                fill=INK)


def wedding_strike(d, x, y, s):
    import math
    cx, cy = x + s * 0.5, y + s * 0.38
    for ang in range(15, 375, 30):
        a = math.radians(ang)
        d.line([(cx, cy),
                (cx + s * 0.44 * math.cos(a), cy + s * 0.44 * math.sin(a))],
               fill=RED, width=10)
    d.ellipse([cx - s * 0.20, cy - s * 0.20, cx + s * 0.20, cy + s * 0.20],
              fill=(250, 200, 60))
    # two wedding rings below
    d.ellipse([x + s * 0.28, y + s * 0.68, x + s * 0.52, y + s * 0.92],
              outline=(212, 175, 55), width=8)
    d.ellipse([x + s * 0.48, y + s * 0.68, x + s * 0.72, y + s * 0.92],
              outline=(212, 175, 55), width=8)


def clinic_cross(d, x, y, s):
    d.ellipse([x + s * 0.05, y + s * 0.05, x + s * 0.95, y + s * 0.95],
              fill=(255, 255, 255), outline=INK)
    d.rectangle([x + s * 0.42, y + s * 0.18, x + s * 0.58, y + s * 0.82],
                fill=RED)
    d.rectangle([x + s * 0.18, y + s * 0.42, x + s * 0.82, y + s * 0.58],
                fill=RED)


def card(d, x, y, w, h, kicker, headline, body, pict):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    px, py, ps = x + 14, y + 16, 120
    d.rounded_rectangle([px - 6, py - 6, px + ps + 6, py + ps + 6], 10,
                        fill=PANEL)
    pict(d, px, py, ps)
    tx = x + 158
    d.text((tx, y + 12), kicker, font=SANS_B(17), fill=RED)
    draw_text_block(d, tx, y + 38, headline, SANS_B(26), w - 172, 31)
    draw_text_block(d, tx, y + 106, body, SANS(18), w - 172, 23, GREY)


def footer_item(d, x, y, w, head, body):
    d.text((x, y), head, font=SANS_B(18), fill=NAVY)
    draw_text_block(d, x, y + 26, body, SANS(18), w, 23, GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28

    # masthead
    d.text((W // 2, 26), "THE WORLD TODAY", font=SERIF_B(72), fill=INK,
           anchor="ma")
    d.line([(m, 112), (W - m, 112)], fill=RED, width=6)
    d.text((W // 2, 126), "SUNDAY, 29 NOVEMBER 2026", font=SANS_B(40),
           fill=RED, anchor="ma")
    d.text((W // 2, 182), "The day's world news — one page",
           font=SANS(20), fill=GREY, anchor="ma")
    d.line([(m, 218), (W - m, 218)], fill=INK, width=2)

    # main story: Spain votes
    y0 = 234
    px, py, ps = m + 6, y0 + 8, 210
    d.rounded_rectangle([px - 8, py - 8, px + ps + 8, py + ps + 8], 12,
                        fill=LIGHT_RED)
    ballot_box(d, px, py, ps)
    tx = m + 260
    d.text((tx, y0), "SPAIN  •  ELECTION DAY", font=SANS_B(21), fill=RED)
    d.text((tx, y0 + 32), "SPAIN VOTES", font=SERIF_B(62), fill=INK)
    d.text((tx, y0 + 100), "TODAY", font=SERIF_B(62), fill=INK)
    draw_text_block(
        d, tx, y0 + 168,
        "38.6 million voters choose a new parliament. Polls put the "
        "right ahead — Vox could enter government for the first time "
        "since Franco.",
        SANS(21), W - m - tx, 27, GREY)
    d.line([(m, 486), (W - m, 486)], fill=INK, width=2)

    # 2x2 story cards
    cw, ch, gap = 478, 172, 10
    cards = [
        ("TAIWAN", "Ruling party gains in local vote",
         "DPP gains; KMT keeps Taipei. China flew 33 warplanes nearby.",
         taiwan_island),
        ("AFGHANISTAN", "Blast beside school kills 10",
         "Mining-depot blast in Kunar wounds 110, mostly children.",
         school_blast),
        ("MYANMAR", "Strikes kill dozens at wedding",
         "Wedding venue hit: 21 dead. A school hit days earlier: "
         "30 dead.",
         wedding_strike),
        ("GAZA", "Strike kills 2 MSF staff",
         "Strike hits a Gaza clinic; Israel says the men were Hamas.",
         clinic_cross),
    ]
    cy = 500
    for i, (kick, head, body, pict) in enumerate(cards):
        cx = m + (i % 2) * (cw + gap)
        cy2 = cy + (i // 2) * (ch + gap)
        card(d, cx, cy2, cw, ch, kick, head, body, pict)

    # footer: also today
    fy = 500 + 2 * ch + gap + 14
    d.line([(m, fy), (W - m, fy)], fill=RED, width=4)
    d.text((m, fy + 12), "ALSO TODAY", font=SANS_B(20), fill=RED)
    fw = (W - 2 * m - 24) // 3
    footer_item(d, m, fy + 44, fw,
                "LA QUAKE: MAGNITUDE 5.0",
                "Off Manhattan Beach; no major damage.")
    footer_item(d, m + fw + 12, fy + 44, fw,
                "CHESS: STILL LEVEL AT 2–2",
                "Gukesh v Sindarov draw a fourth straight game; Game 5 today.")
    footer_item(d, m + 2 * (fw + 12), fy + 44, fw,
                "OPENAI SUES APPLE BACK",
                "Countersuit over trade secrets in the AI device race.")
    d.text((W // 2, H - 34),
           "Macy's 100th parade marched on Saturday after a storm delay  •  Sources: AP, Reuters, BBC, FT",
           font=SANS(16), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
