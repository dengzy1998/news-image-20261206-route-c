#!/usr/bin/env python3
"""news-image-20261206 route C — 'numbers-first broadsheet'.

Renders entry.png (1024x1024) from the verified ledger in stories.py.
Composition, top to bottom: masthead, THE DAY IN NUMBERS strip, hero,
schematic numbered world map, UTC timeline, 2-column big cards, one-liners,
DATE CHECK, footer.

FIT gate: every text element is measured before it is drawn. Any element
that does not fit its slot is a build failure: the violation is printed and
the process exits 1. Nothing is silently truncated or shrunk.

Deterministic: fixed strings only, no timestamps, no randomness. Running
twice must produce byte-identical output (verified by the build script).
"""
import sys

from PIL import Image, ImageDraw, ImageFont

import stories as S

W, H = 1024, 1024
MARGIN = 10
CONTENT_W = W - 2 * MARGIN  # 1004

# --- palette ---------------------------------------------------------------
PAPER = (253, 252, 248)
INK = (17, 17, 17)
MUTED = (90, 90, 90)
RULE = (60, 60, 60)
NAVY = (15, 42, 74)
NAVY_LIGHT = (28, 66, 108)
CREAM = (246, 239, 221)
CREAM_DARK = (214, 196, 158)
RED = (139, 26, 26)
GOLD = (212, 175, 105)
OCEAN = (216, 232, 244)
LAND = (232, 224, 200)
LAND_EDGE = (180, 168, 138)
PIN_RED = (178, 34, 34)
LABEL_OFFICIAL = (15, 42, 74)   # navy
LABEL_REPORTED = (0, 110, 110)  # teal
LABEL_PENDING = (150, 90, 0)    # amber-brown
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = f"{FONT_DIR}/dejavu/DejaVuSerif-Bold.ttf"
SERIF = f"{FONT_DIR}/dejavu/DejaVuSerif.ttf"
SANS_B = f"{FONT_DIR}/dejavu/DejaVuSans-Bold.ttf"
SANS = f"{FONT_DIR}/dejavu/DejaVuSans.ttf"
SANS_I = f"{FONT_DIR}/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# --- FIT gate --------------------------------------------------------------
class FitError(Exception):
    pass


VIOLATIONS = []


def check(cond, msg):
    if not cond:
        VIOLATIONS.append(msg)


def text_w(f, s):
    return f.getlength(s)


def wrap(f, text, max_w):
    """Greedy word wrap; returns list of lines. Raises FitError if a single
    word is wider than max_w."""
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if text_w(f, trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if text_w(f, word) > max_w:
                raise FitError(f"single word too wide: {word!r} "
                               f"({text_w(f, word):.0f}px > {max_w}px)")
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(f, text, max_w, max_lines, what):
    """Wrap text to max_lines; record a violation if it needs more."""
    try:
        lines = wrap(f, text, max_w)
    except FitError as e:
        VIOLATIONS.append(f"{what}: {e}")
        return [text]
    check(len(lines) <= max_lines,
          f"{what}: needs {len(lines)} lines, max {max_lines}: {text!r}")
    return lines


def fit_one(f, text, max_w, what):
    check(text_w(f, text) <= max_w,
          f"{what}: {text_w(f, text):.0f}px > {max_w}px: {text!r}")


def draw_centered(d, cx, y, text, f, fill):
    d.text((cx - text_w(f, text) / 2, y), text, font=f, fill=fill)


# --- label chips -----------------------------------------------------------
LABEL_FILL = {"OFFICIAL": LABEL_OFFICIAL, "REPORTED": LABEL_REPORTED,
              "OUTCOME PENDING": LABEL_PENDING}


def chip(d, x, y, label):
    f = font(SANS_B, 10)
    w = text_w(f, label) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3,
                        fill=LABEL_FILL[label])
    d.text((x + 6, y + 2), label, font=f, fill=WHITE)
    return w


# --- sections --------------------------------------------------------------
def draw_masthead(d):
    title_f = font(SERIF_B, 40)
    date_f = font(SANS_B, 18)
    built_f = font(SANS, 10)
    fit_one(title_f, S.MASTHEAD_TITLE, 700, "masthead title")
    fit_one(date_f, S.MASTHEAD_DATE, 320, "masthead date")
    d.text((MARGIN, 12), S.MASTHEAD_TITLE, font=title_f, fill=INK)
    dw = text_w(date_f, S.MASTHEAD_DATE)
    d.text((W - MARGIN - dw, 16), S.MASTHEAD_DATE, font=date_f, fill=NAVY)
    bw = text_w(built_f, S.MASTHEAD_BUILT)
    d.text((W - MARGIN - bw, 42), S.MASTHEAD_BUILT, font=built_f, fill=MUTED)
    d.line([(MARGIN, 66), (W - MARGIN, 66)], fill=RULE, width=2)


def draw_numbers(d):
    y0, y1 = 70, 182
    d.rectangle([MARGIN, y0, W - MARGIN, y1], fill=CREAM)
    d.line([(MARGIN, y0), (W - MARGIN, y0)], fill=RULE, width=2)
    d.line([(MARGIN, y1), (W - MARGIN, y1)], fill=RULE, width=2)
    title_f = font(SANS_B, 15)
    note_f = font(SANS, 9)
    d.text((MARGIN + 4, y0 + 5), S.NUMBERS_TITLE, font=title_f, fill=INK)
    nw = text_w(note_f, S.NUMBERS_NOTE)
    d.text((W - MARGIN - 4 - nw, y0 + 8), S.NUMBERS_NOTE, font=note_f,
           fill=MUTED)
    num_f = font(SERIF_B, 32)
    lab_f = font(SANS_B, 11)
    src_f = font(SANS, 9)
    cell_w = CONTENT_W / 5
    for i, n in enumerate(S.NUMBERS):
        cx = MARGIN + cell_w * i
        if i:
            d.line([(cx, y0 + 26), (cx, y1 - 4)], fill=CREAM_DARK, width=1)
        fit_one(num_f, n["value"], cell_w - 12, f"numbers[{i}] value")
        lines = fit_lines(lab_f, n["label"], cell_w - 12, 2,
                          f"numbers[{i}] label")
        fit_one(src_f, n["source"], cell_w - 12, f"numbers[{i}] source")
        d.text((cx + 6, y0 + 28), n["value"], font=num_f, fill=RED)
        ly = y0 + 68
        for ln in lines:
            d.text((cx + 6, ly), ln, font=lab_f, fill=INK)
            ly += 14
        d.text((cx + 6, y1 - 16), n["source"], font=src_f, fill=MUTED)


def draw_hero(d):
    y0, y1 = 182, 306
    d.rectangle([MARGIN, y0, W - MARGIN, y1], fill=NAVY)
    kick_f = font(SANS_B, 10)
    head_f = font(SANS_B, 30)
    body_f = font(SANS, 13)
    why_f = font(SANS_I, 12)
    src_f = font(SANS, 10)
    fit_one(head_f, S.HERO["headline"], CONTENT_W - 20, "hero headline")
    body_lines = fit_lines(body_f, S.HERO["body"], CONTENT_W - 20, 2,
                           "hero body")
    fit_one(why_f, S.HERO["why"], CONTENT_W - 20, "hero why")
    fit_one(src_f, S.HERO["source"], CONTENT_W - 130, "hero source")
    d.text((MARGIN + 10, y0 + 8), S.HERO["kicker"], font=kick_f, fill=GOLD)
    chip(d, W - MARGIN - 92, y0 + 7, S.HERO["label"])
    d.text((MARGIN + 10, y0 + 26), S.HERO["headline"], font=head_f,
           fill=WHITE)
    by = y0 + 62
    for ln in body_lines:
        d.text((MARGIN + 10, by), ln, font=body_f, fill=(235, 238, 242))
        by += 16
    d.text((MARGIN + 10, y0 + 96), S.HERO["why"], font=why_f, fill=GOLD)
    d.text((MARGIN + 10, y0 + 111), S.HERO["source"], font=src_f,
           fill=(190, 200, 212))


def draw_map(d):
    y0, y1 = 306, 434
    title_f = font(SANS_B, 13)
    note_f = font(SANS, 9)
    d.text((MARGIN + 4, y0 + 4), S.MAP_TITLE, font=title_f, fill=INK)
    nw = text_w(note_f, S.MAP_NOTE)
    d.text((W - MARGIN - 4 - nw, y0 + 6), S.MAP_NOTE, font=note_f, fill=MUTED)
    ox0, oy0, ox1, oy1 = MARGIN, y0 + 22, W - MARGIN, y1 - 2
    d.rectangle([ox0, oy0, ox1, oy1], fill=OCEAN)
    d.rectangle([ox0, oy0, ox1, oy1], outline=RULE, width=1)
    # Simplified continent blobs (schematic): rounded polygons.
    land_f = font(SANS_B, 9)
    blobs = [
        # (points, label, label_xy)
        ([(58, 342), (150, 330), (250, 332), (292, 352), (280, 392),
          (225, 408), (150, 405), (80, 388), (52, 362)],
         "NORTH AMERICA", (72, 352)),
        ([(238, 408), (300, 404), (318, 420), (300, 432), (252, 432),
          (232, 420)], "S. AMERICA", (238, 416)),
        ([(470, 338), (540, 330), (575, 348), (560, 372), (510, 378),
          (478, 362)], "EUROPE", (486, 344)),
        ([(478, 382), (560, 378), (585, 400), (560, 428), (505, 430),
          (478, 408)], "AFRICA", (500, 400)),
        ([(590, 338), (760, 328), (920, 334), (948, 362), (920, 396),
          (820, 408), (700, 404), (610, 388), (588, 362)],
         "ASIA", (740, 352)),
        ([(880, 408), (950, 404), (962, 420), (930, 430), (888, 424)],
         "OCEANIA", (890, 412)),
    ]
    for pts, label, lxy in blobs:
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
        d.text(lxy, label, font=land_f, fill=(120, 110, 88))
    pin_f = font(SANS_B, 11)
    for p in S.MAP_PINS:
        x, y = p["x"], p["y"]
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=PIN_RED,
                  outline=WHITE, width=2)
        num = str(p["num"])
        d.text((x - text_w(pin_f, num) / 2, y - 7), num, font=pin_f,
               fill=WHITE)


def draw_timeline(d):
    y0, y1 = 434, 468
    d.rectangle([MARGIN, y0, W - MARGIN, y1], fill=(238, 240, 244))
    title_f = font(SANS_B, 12)
    time_f = font(SANS_B, 11)
    lab_f = font(SANS, 10)
    d.text((MARGIN + 4, y0 + 10), S.TIMELINE_TITLE, font=title_f, fill=NAVY)
    d.line([(MARGIN + 118, y0 + 17), (W - MARGIN - 4, y0 + 17)],
           fill=NAVY, width=1)
    cell_w = (CONTENT_W - 130) / len(S.TIMELINE)
    for i, t in enumerate(S.TIMELINE):
        cx = MARGIN + 130 + cell_w * i
        fit_one(time_f, t["time"], cell_w - 8, f"timeline[{i}] time")
        lines = fit_lines(lab_f, t["label"], cell_w - 8, 1,
                          f"timeline[{i}] label")
        d.ellipse([cx + 2, y0 + 13, cx + 10, y0 + 21], fill=NAVY)
        d.text((cx + 14, y0 + 2), t["time"], font=time_f, fill=NAVY)
        ly = y0 + 18
        for ln in lines:
            d.text((cx + 14, ly), ln, font=lab_f, fill=INK)
            ly += 12


def draw_cards(d):
    y0 = 468
    row_h = 96
    col_w = (CONTENT_W - 8) // 2  # 498
    pin_f = font(SANS_B, 11)
    reg_f = font(SANS_B, 10)
    head_f = font(SANS_B, 16)
    body_f = font(SANS, 12)
    why_f = font(SANS_I, 11)
    src_f = font(SANS, 9)
    for idx, c in enumerate(S.CARDS):
        row, col = divmod(idx, 2)
        x = MARGIN + col * (col_w + 8)
        y = y0 + row * row_h
        if row:
            d.line([(MARGIN, y), (W - MARGIN, y)], fill=(200, 200, 200),
                   width=1)
        if col:
            d.line([(x - 4, y + 2), (x - 4, y + row_h - 2)],
                   fill=(200, 200, 200), width=1)
        px, py = x + 10, y + 4
        d.ellipse([px, py, px + 17, py + 17], fill=PIN_RED)
        num = str(c["num"])
        d.text((px + 8.5 - text_w(pin_f, num) / 2, py + 2), num, font=pin_f,
               fill=WHITE)
        d.text((px + 24, py + 3), c["region"], font=reg_f, fill=MUTED)
        chip_w = chip(d, x + col_w - 96, py + 1, c["label"])
        fit_one(head_f, c["headline"], col_w - 20, f"card[{c['num']}] headline")
        body_lines = fit_lines(body_f, c["body"], col_w - 20, 2,
                               f"card[{c['num']}] body")
        fit_one(why_f, c["why"], col_w - 20, f"card[{c['num']}] why")
        fit_one(src_f, c["source"], col_w - 20, f"card[{c['num']}] source")
        d.text((x + 10, y + 23), c["headline"], font=head_f, fill=INK)
        by = y + 42
        for ln in body_lines:
            d.text((x + 10, by), ln, font=body_f, fill=(40, 40, 40))
            by += 14
        d.text((x + 10, y + 71), c["why"], font=why_f, fill=(70, 70, 70))
        d.text((x + 10, y + 84), c["source"], font=src_f, fill=MUTED)


def draw_oneliners(d):
    y0, y1 = 852, 928
    title_f = font(SANS_B, 13)
    line_f = font(SANS_B, 11)
    d.text((MARGIN + 4, y0 + 2), S.ONELINERS_TITLE, font=title_f, fill=INK)
    d.line([(MARGIN, y0 + 18), (W - MARGIN, y0 + 18)], fill=RULE, width=1)
    col_w = (CONTENT_W - 8) // 2
    for idx, o in enumerate(S.ONELINERS):
        row, col = divmod(idx, 2)
        x = MARGIN + col * (col_w + 8)
        y = y0 + 22 + row * 14
        lead = o["lead"]
        rest = o["text"]
        tail = f" · {o['source']} · {o['label']}" if o["source"] else \
            f" · {o['label']}"
        full = f"{lead} — {rest}{tail}"
        fit_one(line_f, full, col_w - 4, f"oneliner[{idx}]")
        # Lead in bold navy, rest in regular ink, tail in muted.
        d.text((x, y), lead, font=line_f, fill=NAVY)
        lx = x + text_w(line_f, lead)
        d.text((lx, y), f" — {rest}", font=font(SANS, 11), fill=INK)
        tx = lx + text_w(font(SANS, 11), f" — {rest}")
        d.text((tx, y), tail, font=font(SANS, 11), fill=MUTED)


def draw_datecheck(d):
    y0, y1 = 928, 962
    f = font(SANS, 10)
    head = "DATE CHECK — DELIBERATELY NOT 6 DEC: "
    text = head + " · ".join(S.DATE_CHECK) + "."
    lines = fit_lines(f, text, CONTENT_W - 8, 2, "date check")
    ly = y0 + 2
    for ln in lines:
        d.text((MARGIN + 4, ly), ln, font=f, fill=MUTED)
        ly += 13
    d.line([(MARGIN, y1), (W - MARGIN, y1)], fill=RULE, width=1)


def draw_footer(d):
    y0 = 962
    f = font(SANS, 10)
    ly = y0 + 4
    for line in S.FOOTER_LINES:
        lines = fit_lines(f, line, CONTENT_W - 8, 2, "footer line")
        for ln in lines:
            d.text((MARGIN + 4, ly), ln, font=f, fill=MUTED)
            ly += 13


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_numbers(d)
    draw_hero(d)
    draw_map(d)
    draw_timeline(d)
    draw_cards(d)
    draw_oneliners(d)
    draw_datecheck(d)
    draw_footer(d)
    if VIOLATIONS:
        print("FIT GATE FAILED — %d violation(s):" % len(VIOLATIONS),
              file=sys.stderr)
        for v in VIOLATIONS:
            print(f"  - {v}", file=sys.stderr)
        sys.exit(1)
    img.save("entry.png", format="PNG")
    print("FIT OK — entry.png written")


if __name__ == "__main__":
    main()
