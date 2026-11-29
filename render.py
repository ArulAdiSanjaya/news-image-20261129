#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

Renders a 1024x1024 newspaper-style image with Pillow only. No network,
no randomness, no timestamps: the same run always writes the same bytes.
Usage: python3 render.py [output-path]  (default: entry.png)
"""

import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 242, 231)
NAVY = (20, 38, 74)
NAVY_DARK = (14, 28, 56)
GOLD = (232, 182, 76)
RED = (176, 30, 40)
INK = (24, 24, 24)
MUTED = (96, 89, 78)
PANEL_BG = (255, 253, 246)
PANEL_BORDER = (216, 207, 192)
SKY = (32, 52, 92)
BOX_RED = (163, 31, 40)
BOX_DARK = (125, 22, 29)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines fitting max_width."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def fit_lines(draw, text, path, size, max_width, max_lines):
    """Largest font size (stepping down by 2) whose wrap fits max_lines."""
    s = size
    while s >= 12:
        fnt = font(path, s)
        lines = wrap(draw, text, fnt, max_width)
        if len(lines) <= max_lines:
            return fnt, lines
        s -= 2
    fnt = font(path, 12)
    return fnt, wrap(draw, text, fnt, max_width)


def draw_panel(draw, x, y, w, h, kicker, headline, deck):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG, outline=PANEL_BORDER, width=1)
    draw.rectangle([x, y, x + 6, y + h], fill=RED)
    inner = x + 18
    iw = w - 30
    kf = font(SANS_BOLD, 18)
    draw.text((inner, y + 10), kicker, font=kf, fill=RED)
    hf, hlines = fit_lines(draw, headline, SERIF_BOLD, 28, iw, 2)
    hy = y + 36
    for ln in hlines:
        draw.text((inner, hy), ln, font=hf, fill=INK)
        hy += 33
    df, dlines = fit_lines(draw, deck, SANS, 18, iw, 2)
    dy = y + 36 + 2 * 33 + 4
    for ln in dlines:
        draw.text((inner, dy), ln, font=df, fill=(52, 50, 46))
        dy += 22


def draw_ballot_box(draw, ix, iy, iw, ih):
    """Stylised ballot box with a Spanish-flag corner, inside (ix, iy, iw, ih)."""
    draw.rectangle([ix, iy, ix + iw, iy + ih], fill=SKY)
    # gold sun
    draw.ellipse([ix + iw - 78, iy + 18, ix + iw - 18, iy + 78], fill=GOLD)
    # Spanish flag stripes, top-left corner
    fx, fy, fw = ix + 16, iy + 16, 66
    draw.rectangle([fx, fy, fx + fw, fy + 11], fill=(170, 21, 27))
    draw.rectangle([fx, fy + 11, fx + fw, fy + 25], fill=(241, 191, 0))
    draw.rectangle([fx, fy + 25, fx + fw, fy + 36], fill=(170, 21, 27))
    # ballot box body
    bx0, by0 = ix + 92, iy + 158
    bx1, by1 = ix + iw - 92, iy + ih - 62
    draw.rectangle([bx0, by0, bx1, by1], fill=BOX_RED)
    draw.rectangle([bx0 - 10, by0 - 18, bx1 + 10, by0], fill=BOX_DARK)
    # slot
    draw.rectangle([ix + iw // 2 - 34, by0 - 13, ix + iw // 2 + 34, by0 - 7], fill=(10, 10, 14))
    # ballot slip rising out of the slot, tilted
    cx = ix + iw // 2
    slip = [(cx - 34, by0 - 10), (cx + 26, by0 - 26), (cx + 34, by0 - 88),
            (cx - 26, by0 - 72)]
    draw.polygon(slip, fill=(250, 248, 242), outline=(200, 192, 178))
    # red tick on the slip
    draw.line([(cx - 16, by0 - 52), (cx - 6, by0 - 40), (cx + 16, by0 - 66)],
              fill=RED, width=5)
    # ruled lines on the slip
    draw.line([(cx - 18, by0 - 34), (cx + 12, by0 - 40)], fill=(170, 164, 152), width=2)
    draw.line([(cx - 20, by0 - 24), (cx + 8, by0 - 30)], fill=(170, 164, 152), width=2)
    # floor shadow
    draw.rectangle([ix, iy + ih - 34, ix + iw, iy + ih], fill=NAVY_DARK)
    cap = font(SANS_BOLD, 17)
    text = "POLLS OPEN 09:00–20:00 CET"
    tw = draw.textlength(text, font=cap)
    draw.text((ix + (iw - tw) / 2, iy + ih - 28), text, font=cap, fill=(255, 255, 255))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- masthead ---
    draw.rectangle([0, 0, W, 116], fill=NAVY)
    title = font(SERIF_BOLD, 62)
    t = "THE WORLD IN ONE PAGE"
    tw = draw.textlength(t, font=title)
    draw.text(((W - tw) / 2, 14), t, font=title, fill=(255, 255, 255))
    date_f = font(SANS_BOLD, 28)
    d = "SUNDAY 29 NOVEMBER 2026"
    dw = draw.textlength(d, font=date_f)
    draw.text(((W - dw) / 2, 78), d, font=date_f, fill=GOLD)
    draw.rectangle([0, 116, W, 122], fill=RED)

    # --- lead story ---
    lead_x, lead_w = 36, 572
    kf = font(SANS_BOLD, 23)
    draw.text((lead_x, 134), "ELECTION · SPAIN", font=kf, fill=RED)
    hf, hlines = fit_lines(draw, "Spain votes in snap election as far right eyes power",
                           SERIF_BOLD, 48, lead_w, 3)
    hy = 164
    for ln in hlines:
        draw.text((lead_x, hy), ln, font=hf, fill=INK)
        hy += 54
    deck = ("38.7 million Spaniards vote today; the PP leads the polls "
            "but needs far-right Vox for a majority.")
    df, dlines = fit_lines(draw, deck, SANS, 22, lead_w, 3)
    dy = hy + 6
    for ln in dlines:
        draw.text((lead_x, dy), ln, font=df, fill=(52, 50, 46))
        dy += 27

    # --- lead illustration ---
    draw_ballot_box(draw, 624, 130, 364, 282)

    # --- six panels ---
    panels = [
        ("ELECTION · TAIPEI",
         "Taiwan count ends: KMT takes 11 of 22 posts",
         "KMT held Taipei; the DPP flipped six posts. Voters backed "
         "nuclear power, 62% to 38%."),
        ("DIPLOMACY · JERUSALEM",
         "Netanyahu offers rival first turn as PM",
         "The PM offered ex-army chief Eisenkot the first turn as "
         "leader; talks are due today."),
        ("SPORT · BOLOGNA",
         "Davis Cup final today: Spain v holders Italy",
         "Spain beat Britain 2–0 on Saturday; Italy chase a fourth "
         "straight title."),
        ("CHESS · GENEVA",
         "World chess title still level at 2–2",
         "Gukesh and Sindarov drew all four games so far; Game 5 is "
         "played today."),
        ("EDUCATION · LONDON",
         "Pupils to learn money skills and spot fake news",
         "England's curriculum overhaul adds money and misinformation "
         "lessons for pupils."),
        ("ROYALS · LONDON",
         "Harry 'makes secret visit' to the King",
         "Sunday's papers lead with reports of the duke's visit to "
         "King Charles."),
    ]
    pw, ph, gap = 464, 150, 24
    for i, (kicker, headline, deck) in enumerate(panels):
        x = 36 + (i % 2) * (pw + gap)
        y = 424 + (i // 2) * (ph + 10)
        draw_panel(draw, x, y, pw, ph, kicker, headline, deck)

    # --- ticker ---
    ty0, ty1 = 906, 990
    draw.rectangle([0, ty0, W, ty1], fill=NAVY)
    tf = font(SANS_BOLD, 19)
    draw.text((36, ty0 + 4), "ALSO TODAY", font=tf, fill=GOLD)
    ticker_left = [
        "Spain's first results expected about 22:30 CET",
        "Spain: 1.6m first-time voters in this election",
        "Met Office yellow warnings as November ends wet",
    ]
    ticker_right = [
        "Ministers weigh new funding for terror victims",
        "First Sunday of Advent",
        "India: special Parliament sitting opens Monday",
    ]
    itf = font(SANS, 16)
    for r, item in enumerate(ticker_left):
        draw.text((52, ty0 + 28 + r * 19), "•  " + item, font=itf, fill=(255, 255, 255))
    for r, item in enumerate(ticker_right):
        draw.text((540, ty0 + 28 + r * 19), "•  " + item, font=itf, fill=(255, 255, 255))

    # --- footer ---
    ff = font(SANS, 15)
    foot = "Sources: Reuters · BBC · Taiwan CEC · ChessDada — All events of Sunday 29 November 2026"
    fw = draw.textlength(foot, font=ff)
    draw.text(((W - fw) / 2, 998), foot, font=ff, fill=MUTED)

    img.save(out, format="PNG")
    print(f"wrote {out} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
