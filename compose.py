#!/usr/bin/env python3
"""Compose the 1024x1024 front-page image for
u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1
("Today's News in One Image: Sunday 6 December 2026").

Layout: navy masthead, one lead story with a drawn temple scene, two rows of
two story cards each with its own drawn scene, one full-width chess card, and
a navy footer carrying clearly-labelled background items from 4-5 December
(with their true dates). All text is typeset with PIL, so every headline and
caption is crisp and legible. All six main stories are from Sunday
6 December 2026, each naming its source on the page.

Deterministic: no network, no randomness, no clock reads. Run twice and the
PNG bytes are identical.

    python3 compose.py        # writes entry.png next to this file
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (14, 34, 64)
NAVY_D = (9, 24, 46)
GOLD = (217, 164, 65)
GOLD_L = (232, 196, 110)
PAPER = (248, 243, 232)
PANEL = (255, 253, 246)
INK = (24, 24, 22)
MUTED = (88, 84, 74)
RED = (178, 38, 30)
RULE = (216, 207, 184)
SKY = (186, 214, 232)
SKY_DUSK = (242, 196, 130)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap to pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def vgrad(img, top, bottom):
    """Vertical gradient fill over the whole image."""
    w, h = img.size
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=col)
    return img


# ---------------------------------------------------------------- scenes
def scene_temple(w, h):
    """Tirupati gopuram at sunrise (lead illustration)."""
    img = Image.new("RGB", (w, h), SKY)
    d = ImageDraw.Draw(img)
    vgrad(img, (247, 196, 120), (214, 164, 110))
    # sun
    d.ellipse([w * 0.68, h * 0.06, w * 0.92, h * 0.06 + w * 0.24], fill=(255, 236, 170))
    # distant hills
    d.ellipse([-w * 0.35, h * 0.62, w * 0.55, h * 1.05], fill=(122, 142, 92))
    d.ellipse([w * 0.45, h * 0.66, w * 1.35, h * 1.08], fill=(104, 126, 80))
    # gopuram: five stacked tiers, terracotta with gold trim
    cx = w * 0.42
    base_w, tier_h = w * 0.62, h * 0.115
    y = h * 0.88
    for i in range(5):
        tw = base_w * (1 - i * 0.14)
        th = tier_h * (1 - i * 0.06)
        y -= th
        d.rectangle([cx - tw / 2, y, cx + tw / 2, y + th], fill=(176, 84, 45))
        d.rectangle([cx - tw / 2, y, cx + tw / 2, y + th * 0.28], fill=(217, 164, 65))
        # little arched niches
        n = 5 - i
        for k in range(n):
            nx = cx - tw / 2 + (k + 0.5) * (tw / n)
            d.ellipse([nx - tw * 0.045, y + th * 0.45, nx + tw * 0.045,
                       y + th * 0.92], fill=(92, 38, 22))
    # finial + flag
    d.polygon([(cx - 8, y), (cx + 8, y), (cx, y - h * 0.055)], fill=GOLD)
    d.line([cx, y - h * 0.055, cx, y - h * 0.10], fill=(60, 40, 20), width=3)
    d.polygon([(cx, y - h * 0.10), (cx + w * 0.09, y - h * 0.088),
               (cx, y - h * 0.076)], fill=(178, 38, 30))
    # base platform + steps
    d.rectangle([cx - base_w * 0.62, h * 0.88, cx + base_w * 0.62, h * 0.94],
                fill=(140, 66, 36))
    d.rectangle([0, h * 0.94, w, h], fill=(96, 118, 74))
    # palm tree at right
    px = w * 0.86
    d.line([px, h * 0.94, px + 6, h * 0.62], fill=(74, 52, 30), width=6)
    for ang in (-55, -25, 5, 35, 65):
        import math
        a = math.radians(ang)
        ex = px + 6 + math.cos(a) * w * 0.13
        ey = h * 0.62 + math.sin(a) * h * 0.07
        d.line([px + 6, h * 0.62, ex, ey], fill=(56, 96, 52), width=4)
    return img


def scene_ballot(w, h):
    """Ballot box for the Northern Cyprus election."""
    img = Image.new("RGB", (w, h), (232, 238, 244))
    d = ImageDraw.Draw(img)
    d.rectangle([0, h * 0.82, w, h], fill=(196, 204, 214))
    # ballot paper going in (bottom edge meets the slot)
    d.polygon([(w * 0.42, h * 0.10), (w * 0.62, h * 0.10), (w * 0.58, h * 0.46),
               (w * 0.46, h * 0.46)], fill=(255, 255, 255))
    d.line([w * 0.47, h * 0.18, w * 0.57, h * 0.18], fill=(150, 150, 150), width=2)
    d.line([w * 0.47, h * 0.25, w * 0.57, h * 0.25], fill=(150, 150, 150), width=2)
    d.line([w * 0.48, h * 0.31, w * 0.56, h * 0.31], fill=(178, 38, 30), width=3)
    # box
    d.rectangle([w * 0.18, h * 0.42, w * 0.82, h * 0.84], fill=NAVY)
    d.rectangle([w * 0.18, h * 0.42, w * 0.82, h * 0.50], fill=GOLD)
    d.rectangle([w * 0.40, h * 0.455, w * 0.60, h * 0.475], fill=(24, 24, 22))
    # check mark on the box front
    d.line([w * 0.38, h * 0.66, w * 0.47, h * 0.75], fill=(255, 255, 255), width=6)
    d.line([w * 0.47, h * 0.75, w * 0.64, h * 0.56], fill=(255, 255, 255), width=6)
    return img


def scene_mosque(w, h):
    """Omani mosque domes and minarets at dusk."""
    img = Image.new("RGB", (w, h), (58, 110, 128))
    d = ImageDraw.Draw(img)
    vgrad(img, (44, 92, 116), (96, 148, 158))
    # crescent moon
    d.ellipse([w * 0.72, h * 0.08, w * 0.88, h * 0.08 + w * 0.16], fill=(250, 240, 200))
    d.ellipse([w * 0.76, h * 0.06, w * 0.92, h * 0.06 + w * 0.16], fill=(62, 112, 130))
    # minarets
    for mx in (w * 0.12, w * 0.88):
        d.rectangle([mx - w * 0.035, h * 0.28, mx + w * 0.035, h * 0.86],
                    fill=(240, 234, 220))
        d.polygon([(mx - w * 0.05, h * 0.28), (mx + w * 0.05, h * 0.28),
                   (mx, h * 0.16)], fill=GOLD)
    # main dome + side domes
    d.rectangle([w * 0.22, h * 0.62, w * 0.78, h * 0.86], fill=(240, 234, 220))
    d.pieslice([w * 0.30, h * 0.34, w * 0.70, h * 0.74], 180, 360, fill=GOLD)
    d.pieslice([w * 0.16, h * 0.52, w * 0.34, h * 0.70], 180, 360, fill=(232, 196, 110))
    d.pieslice([w * 0.66, h * 0.52, w * 0.84, h * 0.70], 180, 360, fill=(232, 196, 110))
    # arched doorway
    d.pieslice([w * 0.44, h * 0.62, w * 0.56, h * 0.86], 180, 360, fill=NAVY_D)
    d.rectangle([0, h * 0.86, w, h], fill=(214, 188, 150))
    return img


def scene_bali(w, h):
    """Bali split gate (candi bentar) over rice terraces."""
    img = Image.new("RGB", (w, h), (168, 200, 222))
    d = ImageDraw.Draw(img)
    vgrad(img, (150, 190, 220), (232, 214, 170))
    d.ellipse([w * 0.40, h * 0.07, w * 0.60, h * 0.07 + w * 0.20], fill=(255, 240, 180))
    # two stepped gate towers
    for side in (-1, 1):
        cx = w * 0.5 + side * w * 0.17
        bw = w * 0.26
        y = h * 0.80
        for i in range(4):
            tw = bw * (1 - i * 0.16)
            th = h * 0.085
            y -= th
            d.rectangle([cx - tw / 2, y, cx + tw / 2, y + th], fill=(96, 92, 88))
            d.rectangle([cx - tw / 2, y, cx + tw / 2, y + th * 0.3], fill=(70, 66, 62))
        d.polygon([(cx - bw * 0.28, y), (cx + bw * 0.28, y), (cx, y - h * 0.06)],
                  fill=(60, 56, 52))
    # terraces
    for i, col in enumerate(((112, 150, 82), (96, 134, 70), (80, 118, 60))):
        y0 = h * (0.80 + i * 0.067)
        d.rectangle([0, y0, w, y0 + h * 0.067], fill=col)
    return img


def scene_stadium(w, h):
    """Floodlit football stadium at night."""
    img = Image.new("RGB", (w, h), (16, 28, 52))
    d = ImageDraw.Draw(img)
    vgrad(img, (12, 24, 48), (30, 52, 88))
    # floodlight glows
    for fx in (w * 0.12, w * 0.88):
        d.ellipse([fx - w * 0.07, h * 0.04, fx + w * 0.07, h * 0.04 + w * 0.14],
                  fill=(255, 244, 200))
        d.polygon([(fx - 4, h * 0.20), (fx + 4, h * 0.20), (fx + 2, h * 0.42),
                   (fx - 2, h * 0.42)], fill=(120, 130, 150))
    # stands with crowd dots
    d.rectangle([0, h * 0.42, w, h * 0.62], fill=(52, 62, 84))
    import random
    rnd = random.Random(20261206)  # fixed seed: deterministic
    for _ in range(90):
        x = rnd.uniform(6, w - 6)
        y = rnd.uniform(h * 0.44, h * 0.60)
        d.ellipse([x, y, x + 3, y + 3],
                  fill=rnd.choice([(232, 232, 232), (217, 164, 65),
                                   (178, 60, 50), (90, 140, 200)]))
    # pitch
    d.rectangle([0, h * 0.62, w, h], fill=(46, 130, 62))
    d.rectangle([w * 0.08, h * 0.66, w * 0.92, h * 0.96], outline=(240, 240, 240),
                width=3)
    d.line([w * 0.5, h * 0.66, w * 0.5, h * 0.96], fill=(240, 240, 240), width=3)
    d.ellipse([w * 0.40, h * 0.72, w * 0.60, h * 0.72 + w * 0.20],
              outline=(240, 240, 240), width=3)
    # ball
    bx, by, br = w * 0.68, h * 0.80, w * 0.085
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=(255, 255, 255),
              outline=(30, 30, 30), width=2)
    d.polygon([(bx, by - br * 0.45), (bx + br * 0.43, by - br * 0.14),
               (bx + br * 0.27, by + br * 0.36), (bx - br * 0.27, by + br * 0.36),
               (bx - br * 0.43, by - br * 0.14)], fill=(30, 30, 30))
    return img


def scene_chess(w, h):
    """Chess board with king and pawn."""
    img = Image.new("RGB", (w, h), (240, 226, 200))
    d = ImageDraw.Draw(img)
    sq = w / 8
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([c * sq, r * sq, (c + 1) * sq, (r + 1) * sq],
                            fill=(232, 214, 176))
            else:
                d.rectangle([c * sq, r * sq, (c + 1) * sq, (r + 1) * sq],
                            fill=(122, 84, 52))
    # white king on e4-ish, black pawn on d5-ish
    kx, ky = w * 0.62, h * 0.58
    d.ellipse([kx - w * 0.13, ky - h * 0.30, kx + w * 0.13, ky - h * 0.04],
              fill=(250, 248, 242), outline=(60, 50, 40), width=2)
    d.rectangle([kx - w * 0.05, ky - h * 0.42, kx + w * 0.05, ky - h * 0.28],
                fill=(250, 248, 242), outline=(60, 50, 40), width=2)
    d.line([kx - w * 0.05, ky - h * 0.35, kx + w * 0.05, ky - h * 0.35],
           fill=(60, 50, 40), width=2)
    d.polygon([(kx - w * 0.16, ky + h * 0.10), (kx + w * 0.16, ky + h * 0.10),
               (kx + w * 0.09, ky - h * 0.04), (kx - w * 0.09, ky - h * 0.04)],
              fill=(250, 248, 242), outline=(60, 50, 40), width=2)
    d.rectangle([kx - w * 0.19, ky + h * 0.10, kx + w * 0.19, ky + h * 0.17],
                fill=(250, 248, 242), outline=(60, 50, 40), width=2)
    px, py = w * 0.28, h * 0.42
    d.ellipse([px - w * 0.07, py - h * 0.16, px + w * 0.07, py - h * 0.02],
              fill=(28, 24, 20))
    d.polygon([(px - w * 0.09, py + h * 0.10), (px + w * 0.09, py + h * 0.10),
               (px + w * 0.05, py - h * 0.02), (px - w * 0.05, py - h * 0.02)],
              fill=(28, 24, 20))
    d.rectangle([px - w * 0.11, py + h * 0.10, px + w * 0.11, py + h * 0.16],
                fill=(28, 24, 20))
    return img


# ---------------------------------------------------------------- page
def card(d, x, y, pw, ph, kicker, head, body, source, img, img_w=170):
    d.rectangle([x, y, x + pw - 1, y + ph - 1], fill=PANEL, outline=RULE, width=1)
    page.paste(img, (x + 1, y + 1))
    tx = x + img_w + 12
    tw = pw - img_w - 24
    d.text((tx, y + 10), kicker, font=font(SANS_B, 14), fill=RED)
    head_f = font(SERIF_B, 23)
    lines = wrap(d, head, head_f, tw)
    hy = y + 32
    for line in lines[:2]:
        d.text((tx, hy), line, font=head_f, fill=INK)
        hy += 28
    body_f = font(SANS, 15)
    blines = wrap(d, body, body_f, tw)
    by = hy + 5
    for line in blines[:4]:
        d.text((tx, by), line, font=body_f, fill=(58, 56, 50))
        by += 19
    d.text((tx, y + ph - 22), source, font=font(SANS_B, 12), fill=MUTED)


def main():
    global page
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # ---------- Masthead ----------
    d.rectangle([0, 0, W, 100], fill=NAVY)
    title_f = font(SERIF_B, 50)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 10), title, font=title_f, fill=(250, 247, 238))
    d.line([60, 74, W - 60, 74], fill=GOLD, width=2)
    date_f = font(SANS_B, 18)
    d.text((60, 80), "SUNDAY, 6 DECEMBER 2026", font=date_f, fill=GOLD)
    right = "SIX STORIES  ·  ONE DAY"
    d.text((W - 60 - d.textlength(right, font=date_f), 80), right, font=date_f,
           fill=(250, 247, 238))

    # ---------- Lead story ----------
    ly = 108
    lead_img = scene_temple(360, 304)
    page.paste(lead_img, (16, ly))
    d.rectangle([16, ly, 375, ly + 303], outline=(0, 0, 0), width=1)
    tx = 392
    d.text((tx, ly + 4), "INDIA  ·  LEAD STORY", font=font(SANS_B, 16), fill=RED)
    head_f = font(SERIF_B, 37)
    head = "Modi closes police chiefs' meet, heads to Madurai temple"
    lines = wrap(d, head, head_f, 1008 - tx)
    hy = ly + 28
    for line in lines:
        d.text((tx, hy), line, font=head_f, fill=NAVY)
        hy += 44
    body_f = font(SANS, 18)
    body = ("Prime Minister Narendra Modi wraps up the 61st All India Conference "
            "of police chiefs at IISER Tirupati on Sunday, then travels to Madurai "
            "to pray at the Subramaniya Swami Temple. The three-day meet assessed "
            "national security challenges.")
    blines = wrap(d, body, body_f, 1008 - tx)
    by = hy + 8
    for line in blines[:4]:
        d.text((tx, by), line, font=body_f, fill=(58, 56, 50))
        by += 24
    d.text((tx, ly + 304 - 24), "Source: Prime Minister's Office (pmindia.gov.in)  ·  6 December 2026",
           font=font(SANS_B, 13), fill=MUTED)

    # ---------- Divider ----------
    d.line([16, 420, 1008, 420], fill=NAVY, width=3)

    # ---------- Row 2 ----------
    gx, gy = 16, 428
    pw, ph, gap = 488, 200, 16
    cards2 = [
        ("WORLD", "Northern Cyprus votes for a new parliament",
         "Voters elect the Assembly of the Republic on Sunday, in a poll across "
         "the north of the island.",
         "Source: Reuters  ·  6 December 2026",
         scene_ballot(170, 200)),
        ("DIPLOMACY", "Singapore's president begins Oman state visit",
         "President Tharman Shanmugaratnam starts a state visit to Oman on "
         "Sunday, at the Sultanate's invitation.",
         "Source: Royal Court of Oman  ·  6 Dec 2026",
         scene_mosque(170, 200)),
    ]
    for idx, (kicker, head, body, source, img) in enumerate(cards2):
        x = gx + idx * (pw + gap)
        card(d, x, gy, pw, ph, kicker, head, body, source, img)

    # ---------- Row 3 ----------
    gy2 = 636
    cards3 = [
        ("BUSINESS", "Bali forum lines up $194bn of investment",
         "Indonesia's first New Asia Forum closes with a $194bn project pipeline "
         "— $124bn of it energy — and 30+ deals signed.",
         "Source: Media OutReach  ·  6 December 2026",
         scene_bali(170, 200)),
        ("SPORT", "Derby day: Spurs host leaders Arsenal",
         "Arsenal, four points clear of Man City, visit Spurs for the North "
         "London derby at 16:30. Also today: Everton–Fulham and Newcastle–"
         "Sunderland.",
         "Source: Premier League  ·  6 December 2026",
         scene_stadium(170, 200)),
    ]
    for idx, (kicker, head, body, source, img) in enumerate(cards3):
        x = gx + idx * (pw + gap)
        card(d, x, gy2, pw, ph, kicker, head, body, source, img)

    # ---------- Chess card (full width) ----------
    cy = 844
    d.rectangle([16, cy, 1007, cy + 103], fill=PANEL, outline=RULE, width=1)
    chess = scene_chess(103, 103)
    page.paste(chess, (16, cy))
    tx = 16 + 103 + 14
    d.text((tx, cy + 8), "SPORT  ·  CHESS", font=font(SANS_B, 14), fill=RED)
    d.text((tx, cy + 28), "Another draw in Geneva",
           font=font(SERIF_B, 24), fill=INK)
    body_f = font(SANS, 15)
    cbody = ("World champion D Gukesh and challenger Javokhir Sindarov share the "
             "point again at the World Chess Championship in Geneva; Sindarov "
             "still leads the match.")
    blines = wrap(d, cbody, body_f, 1008 - tx - 12)
    by = cy + 58
    for line in blines[:2]:
        d.text((tx, by), line, font=body_f, fill=(58, 56, 50))
        by += 19
    d.text((1008 - d.textlength("Source: The Daily Jagran  ·  6 December 2026",
                                 font=font(SANS_B, 12)), cy + 8),
           "Source: The Daily Jagran  ·  6 December 2026",
           font=font(SANS_B, 12), fill=MUTED)

    # ---------- Footer: labelled background + credit ----------
    d.rectangle([0, 956, W, H], fill=NAVY)
    foot_f = font(SANS_B, 14)
    f1 = ("THE WEEKEND SO FAR — US F-16 down near the Strait of Hormuz, pilot "
          "rescued (AP, 4 Dec)  ·  Trump names Mike Waltz press secretary from "
          "1 Jan (BBC, 5 Dec)")
    for i, line in enumerate(wrap(d, f1, foot_f, 992)):
        d.text((16, 964 + i * 18), line, font=foot_f, fill=(250, 247, 238))
    f2 = "SUNDAY 6 DECEMBER 2026  ·  THE WORLD IN ONE DAY  ·  make.fun"
    d.text(((W - d.textlength(f2, font=foot_f)) / 2, 1000), f2, font=foot_f,
           fill=GOLD)

    out = os.path.join(BASE, "entry.png")
    page.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    digest = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print(f"saved {out} {page.size} {size} bytes sha256={digest}")
    assert page.size == (1024, 1024), page.size
    assert size <= 1048576, size


if __name__ == "__main__":
    main()
