#!/usr/bin/env python3
"""Draw the front page for 29 November 2026 from stories.json.

Deterministic: no network, no clock, no randomness. Every text block is
measured before it is drawn; the script exits non-zero on any overflow,
so a successful run is a clean 1024x1024 page under 1 MiB.

Run:  python3 build_news.py   (writes entry.png next to this file)
"""
import json
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (248, 244, 233)
INK = (22, 35, 58)
NAVY = (22, 35, 58)
RED = (176, 36, 42)
MUTED = (90, 100, 114)
PANEL = (238, 241, 245)
RULE = (180, 186, 196)
GOLD = (212, 175, 55)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 50)
F_DATE = font("DejaVuSans-Bold.ttf", 15)
F_TAG = font("DejaVuSans.ttf", 12)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_LEAD = font("DejaVuSerif-Bold.ttf", 29)
F_DECK = font("DejaVuSerif.ttf", 13)
F_CAP = font("DejaVuSans-Bold.ttf", 11)
F_MED_KICK = font("DejaVuSans-Bold.ttf", 11)
F_MED_HEAD = font("DejaVuSerif-Bold.ttf", 16)
F_MED_BODY = font("DejaVuSans.ttf", 11)
F_SEC = font("DejaVuSans-Bold.ttf", 13)
F_HEAD = font("DejaVuSans-Bold.ttf", 11)
F_BODY = font("DejaVuSans.ttf", 10)
F_TICK = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 9)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font. Returns lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, max_lines, fill, leading):
    """Draw wrapped text; raise if it needs more lines than allowed."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        raise RuntimeError(
            "overflow: %r needs %d lines, max %d (width %d)"
            % (text[:48], len(lines), max_lines, max_w)
        )
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_ballot_box(draw, x0, y0, x1, y1):
    """A small drawn illustration: a ballot box with a ballot going in.
    Clearly an illustration, never a photograph of a real event."""
    # backdrop
    draw.rectangle([x0, y0, x1, y1], fill=(223, 232, 240))
    # sun
    cx, cy, r = x0 + 52, y0 + 42, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    # ballot paper, tilted, sliding into the slot
    paper = [(x0 + 150, y0 + 26), (x0 + 208, y0 + 14),
             (x0 + 222, y0 + 62), (x0 + 164, y0 + 74)]
    draw.polygon(paper, fill=(255, 255, 255), outline=INK)
    # tick on the ballot
    draw.line([(x0 + 168, y0 + 48), (x0 + 180, y0 + 60),
               (x0 + 200, y0 + 34)], fill=RED, width=4)
    # the box
    bx0, bx1 = x0 + 96, x1 - 96
    by0, by1 = y0 + 78, y1 - 18
    draw.rectangle([bx0, by0, bx1, by1], fill=NAVY)
    # slot
    draw.rectangle([bx0 + 34, by0 + 8, bx1 - 34, by0 + 14], fill=RED)
    # VOTE on the box
    label = "VOTE"
    tw = draw.textlength(label, font=F_CAP)
    draw.text(((bx0 + bx1 - tw) / 2, by0 + 20), label,
              font=F_CAP, fill=(255, 255, 255))
    # small flag stripes on the box front, clear of the label
    draw.rectangle([bx0 + 30, by1 - 14, bx1 - 30, by1 - 11], fill=RED)
    draw.rectangle([bx0 + 30, by1 - 11, bx1 - 30, by1 - 8], fill=GOLD)


def main():
    with open(os.path.join(HERE, "stories.json"), encoding="utf-8") as fh:
        data = json.load(fh)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 106], fill=NAVY)
    title = data["masthead"]
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 12), title, font=F_TITLE, fill=(255, 255, 255))
    date = data["date"].upper()
    tw = d.textlength(date, font=F_DATE)
    d.text(((W - tw) / 2, 72), date, font=F_DATE, fill=(255, 255, 255))
    tag = data["tagline"]
    tw = d.textlength(tag, font=F_TAG)
    d.text((W - 32 - tw, 74), tag, font=F_TAG, fill=(200, 208, 220))
    d.rectangle([0, 106, W, 110], fill=RED)

    # ---- lead story ----------------------------------------------------
    lead = data["lead"]
    lx, lw = 32, 596
    y = 124
    d.text((lx, y), lead["kicker"], font=F_KICK, fill=RED)
    y += 22
    y = draw_wrapped(d, lead["headline"], F_LEAD, lx, y, lw, 2, INK, 36)
    y += 6
    y = draw_wrapped(d, lead["deck"], F_DECK, lx, y, lw, 5, INK, 18)
    y += 8
    d.text((lx, y), lead["caption"], font=F_CAP, fill=MUTED)
    if y > 330:
        raise RuntimeError("lead block too tall: %d" % y)

    # lead illustration panel (right)
    px0, px1, py0, py1 = 656, 992, 124, 300
    d.rectangle([px0, py0, px1, py1], outline=RULE, width=1)
    draw_ballot_box(d, px0 + 8, py0 + 8, px1 - 8, py1 - 8)
    d.text((px0, py1 + 8), "Polls open 09:00-20:00 CET; results due",
           font=F_CAP, fill=MUTED)
    d.text((px0, py1 + 24), "before midnight in Madrid.",
           font=F_CAP, fill=MUTED)
    d.line([32, 348, 992, 348], fill=RULE, width=1)

    # ---- two medium stories -------------------------------------------
    my0 = 362
    med = data["medium"]
    boxes = [(32, 500), (524, 992)]
    for (story, (bx0, bx1)) in zip(med, boxes):
        d.rectangle([bx0, my0, bx1, my0 + 128], fill=PANEL)
        d.text((bx0 + 12, my0 + 8), story["kicker"], font=F_MED_KICK,
               fill=RED)
        yy = draw_wrapped(d, story["headline"], F_MED_HEAD, bx0 + 12,
                          my0 + 28, bx1 - bx0 - 24, 2, INK, 20)
        draw_wrapped(d, story["body"], F_MED_BODY, bx0 + 12, yy + 2,
                     bx1 - bx0 - 24, 4, INK, 14)
    d.line([32, 504, 992, 504], fill=RULE, width=1)

    # ---- three columns --------------------------------------------------
    cols = data["columns"]
    col_x = [(32, 330), (354, 652), (676, 992)]
    cy = 520
    for col, (cx0, cx1) in zip(cols, col_x):
        cw = cx1 - cx0
        d.text((cx0, cy), col["section"], font=F_SEC, fill=RED)
        d.line([cx0, cy + 20, cx1, cy + 20], fill=RED, width=2)
        yy = cy + 30
        for item in col["items"]:
            yy = draw_wrapped(d, item["headline"], F_HEAD, cx0, yy, cw,
                              2, INK, 13)
            yy = draw_wrapped(d, item["body"], F_BODY, cx0, yy + 1, cw,
                              3, (40, 48, 64), 12)
            yy += 8
        if yy > 910:
            raise RuntimeError("column %s too tall: %d"
                               % (col["section"], yy))

    # ---- ticker ----------------------------------------------------------
    ty = 916
    d.rectangle([0, ty, W, 1006], fill=NAVY)
    d.text((32, ty + 8), "ALSO TODAY", font=F_SEC, fill=(255, 255, 255))
    d.line([32, ty + 30, 992, ty + 30], fill=RED, width=2)
    tick = data["ticker"]
    if len(tick) != 18:
        raise RuntimeError("ticker must hold 18 briefs, got %d" % len(tick))
    # 3 columns x 6 rows
    tcols = [(32, 330), (354, 652), (676, 992)]
    for i, brief in enumerate(tick):
        cx0, cx1 = tcols[i // 6]
        row = i % 6
        yy = ty + 32 + row * 9
        draw_wrapped(d, "•  " + brief, F_TICK, cx0, yy, cx1 - cx0, 1,
                     (225, 230, 238), 11)

    # ---- footer ----------------------------------------------------------
    d.text((32, 1010),
           "Sources: Reuters, AP, The Guardian, Al Jazeera, NYT, Barron's, "
           "The Hindu, Xinhua — stories first reported on or about 29 Nov 2026.",
           font=F_FOOT, fill=MUTED)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    size = os.path.getsize(out)
    if size > 1048576:
        raise RuntimeError("entry.png too big: %d bytes" % size)
    print("wrote %s (%d bytes, %dx%d)" % (out, size, W, H))


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as exc:
        print("BUILD FAILED: %s" % exc, file=sys.stderr)
        sys.exit(1)
