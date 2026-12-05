#!/usr/bin/env python3
"""Render the Sunday Globe front page for Sunday 6 December 2026.

One PNG, 1024x1024, under 1 MiB: a lead story plus six cards plus four
briefs. Every story is real, dated 6 December 2026 (one background item
is labelled with its own date, Friday 4 December), and names its source
on the page. Drawn with Pillow only; no network, no fonts beyond the
system DejaVu set.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "news.png"

INK = (25, 25, 25)
PAPER = (247, 242, 231)
RED = (163, 22, 33)
GOLD = (176, 132, 40)
TEAL = (14, 96, 98)
NAVY = (28, 52, 92)
GREEN = (31, 110, 60)
PLUM = (104, 48, 96)
BROWN = (122, 74, 38)
GREY = (90, 86, 78)
CARD = (255, 253, 247)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured with the real font; returns lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, width, max_lines):
    lines = wrap(draw, text, fnt, width)
    assert len(lines) <= max_lines, f"OVERFLOW ({len(lines)}>{max_lines}): {text!r}"
    return lines


def para(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def tag(draw, x, y, label, bg):
    f = font(SANS_B, 13)
    w = draw.textlength(label, font=f) + 14
    draw.rounded_rectangle([x, y, x + w, y + 20], radius=3, fill=bg)
    draw.text((x + 7, y + 3), label, font=f, fill=(255, 255, 255))
    return w


def scene_lead(d, x0, y0, x1, y1):
    """Ballot drum and ballot box, flat shapes on a warm sky."""
    d.rectangle([x0, y0, x1, y1], fill=(233, 214, 178))
    d.ellipse([x0 + 30, y0 + 18, x0 + 150, y0 + 138], fill=(250, 246, 236),
              outline=INK, width=3)
    d.ellipse([x0 + 58, y0 + 46, x0 + 122, y0 + 110], fill=(196, 120, 40),
              outline=INK, width=2)
    d.ellipse([x0 + 74, y0 + 62, x0 + 106, y0 + 94], fill=(247, 242, 231),
              outline=INK, width=2)
    for cx, cy, col in [(x0 + 200, y0 + 60, RED), (x0 + 235, y0 + 95, TEAL),
                        (x0 + 205, y0 + 130, GOLD), (x0 + 250, y0 + 140, NAVY)]:
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=col, outline=INK, width=2)
    d.rectangle([x0 + 170, y0 + 165, x0 + 300, y0 + 250], fill=(250, 246, 236),
                outline=INK, width=3)
    d.rectangle([x0 + 205, y0 + 150, x0 + 265, y0 + 168], fill=(250, 246, 236),
                outline=INK, width=3)
    d.rectangle([x0 + 228, y0 + 128, x0 + 242, y0 + 152], fill=(255, 255, 255),
                outline=INK, width=2)
    d.text((x0 + 196, y0 + 200), "VOTE", font=font(SANS_B, 26), fill=RED)


def scene_bondi(d, x0, y0, x1, y1):
    """Band is 54px tall: sun, waves and a small candle, all inside it."""
    d.rectangle([x0, y0, x1, y1], fill=(250, 214, 150))
    d.ellipse([x0 + 230, y0 + 4, x0 + 262, y0 + 36], fill=(240, 140, 40),
              outline=INK, width=2)
    for yy in (y0 + 42, y0 + 49):
        d.line([(x0 + 10, yy), (x1 - 10, yy)], fill=TEAL, width=3)
    d.rectangle([x0 + 24, y0 + 24, x0 + 40, y0 + 50], fill=(255, 255, 255),
                outline=INK, width=2)
    d.ellipse([x0 + 28, y0 + 14, x0 + 36, y0 + 24], fill=(255, 200, 40),
              outline=INK, width=1)


def scene_bitcoin(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(24, 28, 44))
    d.ellipse([x0 + 14, y0 + 8, x0 + 50, y0 + 44], fill=(240, 170, 30),
              outline=(255, 255, 255), width=2)
    d.text((x0 + 24, y0 + 12), "B", font=font(SANS_B, 28), fill=(24, 28, 44))
    pts = [(x0 + 70, y0 + 12), (x0 + 120, y0 + 24), (x0 + 160, y0 + 18),
           (x0 + 210, y0 + 36), (x0 + 260, y0 + 44), (x0 + 300, y0 + 48)]
    d.line(pts, fill=(255, 90, 70), width=4, joint="curve")
    d.line([(x0 + 288, y0 + 38), (x0 + 300, y0 + 48), (x0 + 286, y0 + 50)],
           fill=(255, 90, 70), width=4)


def scene_cyprus(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(222, 232, 244))
    d.rectangle([x0 + 16, y0 + 10, x0 + 130, y0 + 44], fill=(255, 255, 255),
                outline=INK, width=2)
    d.rectangle([x0 + 16, y0 + 10, x0 + 130, y0 + 22], fill=NAVY)
    d.text((x0 + 26, y0 + 26), "PARLIAMENT", font=font(SANS_B, 12), fill=INK)
    for cx, cy, col in [(x0 + 180, y0 + 18, RED), (x0 + 220, y0 + 34, GOLD),
                        (x0 + 262, y0 + 20, TEAL)]:
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=col, outline=INK, width=2)


def scene_bangkok(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(250, 232, 190))
    for yy, ww in [(y0 + 32, 220), (y0 + 17, 150), (y0 + 4, 90)]:
        x = x0 + (314 - ww) // 2
        d.polygon([(x, yy + 14), (x + ww // 2, yy), (x + ww, yy + 14)],
                  fill=GOLD, outline=INK)
        d.rectangle([x, yy + 14, x + ww, yy + 20], fill=(140, 90, 20))


def scene_prague(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(238, 238, 232))
    d.rectangle([x0 + 20, y0 + 12, x0 + 130, y0 + 27], fill=(255, 255, 255),
                outline=INK, width=2)
    d.rectangle([x0 + 20, y0 + 27, x0 + 130, y0 + 42], fill=RED, outline=INK, width=2)
    d.polygon([(x0 + 20, y0 + 12), (x0 + 70, y0 + 27), (x0 + 20, y0 + 42)],
              fill=NAVY)
    d.rectangle([x0 + 160, y0 + 12, x0 + 270, y0 + 42], fill=RED, outline=INK, width=2)
    d.text((x0 + 205, y0 + 14), "*", font=font(SANS_B, 24), fill=(255, 220, 40))


def scene_derby(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(46, 130, 60))
    d.line([(x0 + 10, y0 + 46), (x1 - 10, y0 + 46)], fill=(255, 255, 255), width=3)
    d.ellipse([x0 + 130, y0 + 10, x0 + 166, y0 + 46], fill=(255, 255, 255),
              outline=INK, width=2)
    d.polygon([(x0 + 148, y0 + 20), (x0 + 156, y0 + 28), (x0 + 153, y0 + 38),
               (x0 + 143, y0 + 38), (x0 + 140, y0 + 28)], fill=INK)
    d.rectangle([x0 + 240, y0 + 12, x0 + 295, y0 + 46], outline=(255, 255, 255),
                width=3)


SCENES = {"bondi": scene_bondi, "bitcoin": scene_bitcoin,
          "cyprus": scene_cyprus, "bangkok": scene_bangkok,
          "prague": scene_prague, "derby": scene_derby}


def draw_card(d, x, y, w, h, kicker, kcolor, headline, body, source,
              conf, conf_color, scene=None):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=kcolor)
    yy = y + 14
    if scene:
        SCENES[scene](d, x + 2, y + 8, x + w - 2, y + 62)
        yy = y + 70
    d.text((x + 12, yy), kicker, font=font(SANS_B, 13), fill=kcolor)
    yy += 20
    hl = fit_lines(d, headline, font(SERIF, 24), w - 24, 2)
    yy = para(d, (x + 12, yy), hl, font(SERIF, 24), INK, 28)
    yy += 4
    bl = fit_lines(d, body, font(SANS, 16), w - 24, 3)
    para(d, (x + 12, yy), bl, font(SANS, 16), INK, 18)
    fy = y + h - 26
    d.text((x + 12, fy), source, font=font(SANS, 11), fill=GREY)
    tag(d, x + w - 104, fy - 3, conf, conf_color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((24, 16), "SUNDAY EDITION", font=font(SANS_B, 15), fill=INK)
    rx = 1024 - 24 - d.textlength("6 DECEMBER 2026", font=font(SANS_B, 15))
    d.text((rx, 16), "6 DECEMBER 2026", font=font(SANS_B, 15), fill=INK)
    title = "THE SUNDAY GLOBE"
    tf = font(SERIF, 58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 36), title, font=tf, fill=INK)
    d.rectangle([24, 104, 1000, 107], fill=RED)
    d.rectangle([24, 110, 1000, 111], fill=INK)
    stand = "The world in one page  —  Sunday 6 December 2026 (UTC)"
    sf = font(SERIF_R, 17)
    d.text(((W - d.textlength(stand, font=sf)) / 2, 116), stand, font=sf, fill=INK)

    # ---- lead: Gambia ----
    lx, ly, lw, lh = 24, 140, 976, 288
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=INK, width=2)
    d.rectangle([lx, ly, lx + lw, ly + 6], fill=RED)
    d.text((lx + 16, ly + 16), "WEST AFRICA  ·  ELECTION",
           font=font(SANS_B, 15), fill=RED)
    hl = fit_lines(d, "Gambia counts the vote as Barrow chases a third term",
                   font(SERIF, 36), 600, 2)
    yy = para(d, (lx + 16, ly + 44), hl, font(SERIF, 36), INK, 42)
    body = ("Gambians voted on Saturday, and the count runs into Sunday "
            "night. Incumbent Adama Barrow seeks a third term against six "
            "challengers, with prices and jobs at the centre of the race.")
    bl = fit_lines(d, body, font(SANS, 19), 600, 4)
    yy = para(d, (lx + 16, yy + 8), bl, font(SANS, 19), INK, 24)
    d.text((lx + 16, ly + lh - 30), "Source: Reuters  ·  6 DEC 2026",
           font=font(SANS, 14), fill=GREY)
    tag(d, lx + lw - 140, ly + lh - 33, "CONFIRMED", TEAL)
    scene_lead(d, lx + 640, ly + 8, lx + lw - 2, ly + lh - 2)

    # ---- rows of three cards ----
    cw, ch, gap = 315, 232, 16
    xs = [24, 24 + cw + gap, 24 + 2 * (cw + gap)]
    y2, y3 = 440, 684
    draw_card(d, xs[0], y2, cw, ch, "AUSTRALIA  ·  REMEMBRANCE", NAVY,
              "Sydney remembers Bondi, one year on",
              "A year after the Bondi Beach attack, Sydney holds the "
              "We Are One concert at 7pm AEDT.",
              "Channel 7  ·  6 DEC 2026", "CONFIRMED", TEAL, "bondi")
    draw_card(d, xs[1], y2, cw, ch, "MARKETS  ·  CRYPTO", GOLD,
              "Bitcoin steadies near $43,600 after rout",
              "Bitcoin holds near $43,600 on Sunday after Friday's plunge "
              "below $42,000 wiped out $3.8bn in bets.",
              "CoinDesk  ·  6 DEC 2026", "CONFIRMED", TEAL, "bitcoin")
    draw_card(d, xs[2], y2, cw, ch, "EUROPE  ·  ELECTION", PLUM,
              "Northern Cyprus votes for parliament",
              "Voters elect the 50-seat Assembly on Sunday, in a poll "
              "watched across the divided island.",
              "Devdiscourse  ·  6 DEC 2026", "REPORTED", GOLD, "cyprus")
    draw_card(d, xs[0], y3, cw, ch, "ASIA  ·  ROYAL", BROWN,
              "Bangkok palace closed for rehearsal",
              "The Grand Palace and Wat Phra Kaew close Sunday for a "
              "rehearsal of Queen Sirikit's cremation rites.",
              "The Nation  ·  6 DEC 2026", "CONFIRMED", TEAL, "bangkok")
    draw_card(d, xs[1], y3, cw, ch, "EUROPE  ·  DIPLOMACY", TEAL,
              "Czech PM Babis begins Vietnam visit",
              "Andrej Babis starts an official visit to Vietnam on "
              "Sunday, running to 9 December.",
              "Devdiscourse  ·  6 DEC 2026", "REPORTED", GOLD, "prague")
    draw_card(d, xs[2], y3, cw, ch, "SPORT  ·  FOOTBALL", GREEN,
              "Derby day: Spurs host leaders Arsenal",
              "Tottenham host Arsenal in the North London derby at "
              "4:30pm; the Gunners lead by six points.",
              "Premier League  ·  6 DEC 2026", "REPORTED", GOLD, "derby")

    # ---- also-today strip ----
    sy, sh = 928, 84
    d.rectangle([24, sy, 1000, sy + sh], fill=CARD, outline=INK, width=2)
    d.text((36, sy + 6), "ALSO TODAY", font=font(SANS_B, 14), fill=RED)
    d.line([(36, sy + 24), (988, sy + 24)], fill=(200, 195, 180), width=1)
    briefs = [
        ("SPACE", "SpaceX launch delayed",
         "Falcon 9 carries 32 satellites.",
         "Ventura County Star · 6 DEC 2026"),
        ("SINGAPORE", "Singapore marathon today",
         "Full marathon runs Sunday morning.",
         "InSingapura · 6 DEC 2026"),
        ("INDIA", "Police chiefs meet opens",
         "61st DGP and IGP meet in Tirupati.",
         "The Daily Jagran · 6 DEC 2026"),
        ("BACKGROUND · FRI 4 DEC", "Waltz is press secretary",
         "UN envoy takes podium 1 Jan 2027.",
         "Wall Street Journal · 4 DEC 2026"),
    ]
    bw = (976 - 24) // 4
    for i, (kick, head, body, src) in enumerate(briefs):
        bx = 36 + i * bw
        d.text((bx, sy + 30), kick, font=font(SANS_B, 11),
               fill=RED if i == 3 else INK)
        hl = fit_lines(d, head, font(SANS_B, 14), bw - 16, 1)
        para(d, (bx, sy + 44), hl, font(SANS_B, 14), INK, 16)
        bl = fit_lines(d, body, font(SANS, 12), bw - 16, 1)
        para(d, (bx, sy + 60), bl, font(SANS, 12), INK, 14)
        d.text((bx, sy + sh - 13), src, font=font(SANS, 10), fill=GREY)
        if i < 3:
            d.line([(bx + bw - 8, sy + 30), (bx + bw - 8, sy + sh - 8)],
                   fill=(200, 195, 180), width=1)

    img.save(OUT, optimize=True)
    print(f"saved {OUT} {img.size}")


if __name__ == "__main__":
    main()
