#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Own generator, written fresh in this session. Layout: masthead, one lead
story (Nepal), four mid panels (Kyiv, Gaza, Riyadh, Beijing), a bottom
famine panel, an "also today" strip and a source footer. Text is drawn
first in every panel; each scene only uses the space left below (lead:
to the right of) the text, so words and art can never overlap.
Deterministic: no randomness, no timestamps, fixed fonts.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
PANEL = (255, 253, 247)
NAVY = (26, 35, 64)
NAVY2 = (52, 68, 112)
GOLD = (196, 154, 32)
RED = (176, 32, 32)
DARK = (22, 22, 22)
GREY = (96, 92, 86)
LINE = (150, 144, 132)
SKY = (178, 205, 224)
SKY2 = (214, 228, 238)
MOUNT = (96, 110, 138)
MOUNT2 = (70, 84, 112)
SNOW = (245, 248, 250)
WAVE = (52, 110, 148)
WAVE2 = (84, 142, 176)
SMOKE = (120, 120, 122)
FIRE = (224, 110, 40)
TENT = (196, 122, 54)
TENT2 = (140, 92, 60)
RAIN = (90, 130, 170)
FLAG = (196, 40, 40)
EARTH = (176, 138, 92)
CRACK = (110, 78, 46)
SUN = (232, 176, 48)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    """Greedy word wrap; returns lines that fit `width` px."""
    out = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            out.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def block(d, x, y, lines, fnt, fill=DARK):
    """Draw lines top to bottom; return y just below the last line."""
    lead = int(fnt.size * 1.26)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lead
    return y


def kicker_head_body(d, x, y, w, kicker, head, body, head_size=25, body_size=17):
    """Kicker + headline + body inside width w; returns y below body."""
    kf = F(SANS_B, 14)
    hf = F(SERIF_B, head_size)
    bf = F(SANS, body_size)
    y = block(d, x, y, [kicker], kf, fill=RED)
    y += 2
    y = block(d, x, y, wrap(d, head, hf, w), hf)
    y += 3
    y = block(d, x, y, wrap(d, body, bf, w), bf, fill=(52, 50, 46))
    return y


def scene_nepal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY2)
    # two ridges, snow-capped
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.18), (x + w * 0.62, y + h)],
              fill=MOUNT2)
    d.polygon([(x + w * 0.30, y + h * 0.18), (x + w * 0.24, y + h * 0.38),
               (x + w * 0.36, y + h * 0.38)], fill=SNOW)
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + h * 0.05),
               (x + w, y + h)], fill=MOUNT)
    d.polygon([(x + w * 0.72, y + h * 0.05), (x + w * 0.66, y + h * 0.26),
               (x + w * 0.78, y + h * 0.26)], fill=SNOW)
    # flood water with wave lines
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=WAVE)
    for i, yy in enumerate((0.78, 0.86, 0.94)):
        d.arc([x + 8 + i * 14, y + h * yy, x + w - 8 - i * 10, y + h * (yy + 0.10)],
              200, 340, fill=WAVE2, width=3)


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 196))
    # skyline
    base = y + h
    for bx, bw, bh in ((0.02, 0.16, 0.42), (0.20, 0.13, 0.58), (0.36, 0.17, 0.48),
                       (0.55, 0.14, 0.66), (0.72, 0.12, 0.50), (0.86, 0.12, 0.40)):
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                    fill=NAVY2)
        for wy in range(3):
            d.rectangle([x + w * (bx + 0.03), base - h * bh + 6 + wy * 12,
                         x + w * (bx + 0.08), base - h * bh + 12 + wy * 12],
                        fill=(240, 210, 110))
    # smoke plume + blast star over the middle tower
    cx = x + w * 0.62
    for r, c in ((26, SMOKE), (18, (150, 150, 152)), (11, (180, 180, 182))):
        d.ellipse([cx - r, y + 6, cx + r, y + 6 + 2 * r], fill=c)
    d.ellipse([cx - 6, y + 34, cx + 6, y + 46], fill=SMOKE)
    for a in range(8):
        import math
        ang = a * math.pi / 4
        x2 = cx + 22 * math.cos(ang)
        y2 = y + 52 + 22 * math.sin(ang)
        d.line([cx, y + 52, x2, y2], fill=FIRE, width=3)


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 214, 222))
    base = y + h
    # flooded ground
    d.rectangle([x, base - h * 0.22, x + w, base], fill=(120, 150, 178))
    # three tents
    for tx, tw, th, col in ((0.06, 0.26, 0.52, TENT), (0.38, 0.26, 0.62, TENT2),
                            (0.68, 0.24, 0.46, TENT)):
        d.polygon([(x + w * tx, base - h * 0.22),
                   (x + w * (tx + tw / 2), base - h * 0.22 - h * th),
                   (x + w * (tx + tw), base - h * 0.22)], fill=col)
        d.rectangle([x + w * (tx + tw * 0.42), base - h * 0.22 - h * 0.16,
                     x + w * (tx + tw * 0.58), base - h * 0.22], fill=(60, 46, 34))
    # rain streaks
    for i in range(14):
        rx = x + 10 + i * (w - 20) // 13
        ry = y + 4 + (i % 4) * 8
        d.line([rx, ry, rx - 6, ry + 14], fill=RAIN, width=2)


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 54))
    # office towers, lit windows
    for bx, bw, bh in ((0.05, 0.20, 0.62), (0.30, 0.24, 0.80), (0.58, 0.18, 0.55),
                       (0.80, 0.16, 0.68)):
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h],
                    fill=(58, 72, 104))
        for r in range(4):
            for c in range(2):
                d.rectangle([x + w * (bx + 0.04 + c * 0.09),
                             y + h - h * bh + 8 + r * 14,
                             x + w * (bx + 0.09 + c * 0.09),
                             y + h - h * bh + 16 + r * 14],
                            fill=(238, 206, 110))
    # falling debris streaks + impact flash on the tall tower
    for dx, dy in ((0.42, 0.10), (0.47, 0.22), (0.52, 0.06)):
        d.line([x + w * dx, y + h * dy, x + w * (dx - 0.03), y + h * (dy + 0.12)],
               fill=FIRE, width=3)
    d.ellipse([x + w * 0.36, y + h * 0.34, x + w * 0.46, y + h * 0.44],
              fill=(250, 180, 60))


def scene_beijing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 210))
    # gate silhouette
    d.rectangle([x + w * 0.08, y + h * 0.42, x + w * 0.92, y + h * 0.86],
                fill=(150, 40, 36))
    d.rectangle([x + w * 0.04, y + h * 0.34, x + w * 0.96, y + h * 0.44],
                fill=(120, 28, 26))
    d.polygon([(x + w * 0.50, y + h * 0.16), (x + w * 0.36, y + h * 0.34),
               (x + w * 0.64, y + h * 0.34)], fill=(120, 28, 26))
    d.rectangle([x + w * 0.46, y + h * 0.62, x + w * 0.54, y + h * 0.86],
                fill=(238, 226, 210))
    # flag on the gate
    d.line([x + w * 0.50, y + h * 0.16, x + w * 0.50, y + h * 0.02],
           fill=(60, 40, 30), width=2)
    d.polygon([(x + w * 0.50, y + h * 0.02), (x + w * 0.66, y + h * 0.07),
               (x + w * 0.50, y + h * 0.12)], fill=FLAG)
    # crowd dots below
    for i in range(9):
        d.ellipse([x + 12 + i * (w - 24) // 8, y + h * 0.90,
                   x + 20 + i * (w - 24) // 8, y + h * 0.90 + 8],
                  fill=NAVY2)


def scene_famine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 222, 196))
    d.ellipse([x + w * 0.78, y + 4, x + w * 0.78 + 34, y + 38], fill=SUN)
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=EARTH)
    for cx0, cy0, cx1, cy1 in ((0.10, 0.62, 0.22, 0.82), (0.22, 0.82, 0.34, 0.70),
                               (0.45, 0.62, 0.52, 0.88), (0.62, 0.62, 0.70, 0.78),
                               (0.70, 0.78, 0.84, 0.70), (0.84, 0.70, 0.92, 0.86)):
        d.line([x + w * cx0, y + h * cy0, x + w * cx1, y + h * cy1],
               fill=CRACK, width=2)
    # a drooping wheat stalk with a grain head
    d.line([x + w * 0.30, y + h * 0.62, x + w * 0.26, y + h * 0.22],
           fill=(150, 128, 60), width=3)
    for gx, gy in ((0.26, 0.20), (0.235, 0.26), (0.285, 0.26), (0.26, 0.30)):
        d.ellipse([x + w * gx - 5, y + h * gy, x + w * gx + 5, y + h * gy + 10],
                  fill=(196, 164, 80))


def mid_panel(d, x, y, w, h, kicker, head, body, scene):
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=LINE, width=1)
    pad = 12
    ty = kicker_head_body(d, x + pad, y + 10, w - 2 * pad, kicker, head, body,
                          head_size=24, body_size=16)
    sy = ty + 6
    if sy + 30 < y + h - 8:
        scene(d, x + pad, sy, w - 2 * pad, y + h - 8 - sy)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    # ---- masthead ----
    title = "THE WORLD IN ONE DAY"
    tf = F(SERIF_B, 56)
    d.text(((W - d.textlength(title, font=tf)) / 2, 14), title, font=tf, fill=NAVY)
    dat = "THURSDAY 3 DECEMBER 2026"
    df = F(SANS_B, 25)
    d.text(((W - d.textlength(dat, font=df)) / 2, 84), dat, font=df, fill=GOLD)
    d.line([M, 118, W - M, 118], fill=GOLD, width=3)
    d.line([M, 123, W - M, 123], fill=NAVY, width=1)

    # ---- lead: Nepal ----
    ly, lh = 134, 258
    d.rectangle([M, ly, W - M, ly + lh], fill=PANEL, outline=LINE, width=1)
    lx, lw = M + 14, 590
    ty = kicker_head_body(
        d, lx, ly + 12, lw, "NEPAL  •  DISASTER",
        "Nepal declares 3,915 missing flood victims dead",
        "Three months after the August 26 glacial flood, Nepal formally "
        "declared the missing dead on Thursday. The toll now stands at "
        "5,366 — 3,292 Nepali and 623 foreign nationals from 19 countries.",
        head_size=32, body_size=18)
    scene_nepal(d, lx + lw + 12, ly + 12, W - M - 14 - (lx + lw + 12), lh - 24)

    # ---- mid rows: Kyiv / Gaza, Riyadh / Beijing ----
    gap = 10
    pw = (W - 2 * M - gap) // 2
    rows = [
        (404, [
            ("UKRAINE  •  WAR",
             "Missile hits Kyiv mall; four killed",
             "A Russian missile struck a shopping centre in Kyiv on Thursday, "
             "killing four and wounding seven. Strikes also damaged the German "
             "embassy, as the US warns the war risks spreading.",
             scene_kyiv),
            ("GAZA  •  STORM",
             "Storm floods 20,000 tents in Gaza",
             "Torrential rain and high winds flooded or damaged more than "
             "20,000 tents sheltering displaced families across Gaza.",
             scene_gaza),
        ]),
        (632, [
            ("SAUDI ARABIA  •  MISSILE",
             "Houthi missile debris hits Riyadh tower",
             "Debris from a Houthi cruise missile intercepted over Riyadh fell "
             "on an office tower in the Olaya district early Thursday, "
             "injuring four people.",
             scene_riyadh),
            ("CHINA  •  DIPLOMACY",
             "Kim's first state visit to China",
             "North Korea's Kim Jong Un received a lavish welcome in Beijing "
             "on his first state visit to China in over a decade, as Xi called "
             "the trip \"momentous\".",
             scene_beijing),
        ]),
    ]
    for y, pair in rows:
        for i, (kick, head, body, scene) in enumerate(pair):
            mid_panel(d, M + i * (pw + gap), y, pw, 216, kick, head, body, scene)

    # ---- bottom: famine panel ----
    fy, fh = 860, 92
    d.rectangle([M, fy, W - M, fy + fh], fill=PANEL, outline=LINE, width=1)
    kicker_head_body(
        d, M + 14, fy + 8, 640, "AFRICA  •  HUNGER",
        "UN warns of famine in Sudan, South Sudan, Somalia",
        "Secretary-General Guterres sounds the alarm as famine alerts spread.",
        head_size=21, body_size=16)
    scene_famine(d, M + 668, fy + 8, W - M - 14 - (M + 668), fh - 16)

    # ---- also today + footer ----
    ay = 964
    af = F(SANS, 15)
    also = ("Also today: record El Niño to peak this winter (WMO)  •  Michael "
            "Caine dies at 93  •  41 elephants die in Botswana")
    d.text((M, ay), also, font=af, fill=GREY)
    d.line([M, 996, W - M, 996], fill=LINE, width=1)
    ff = F(SANS, 13)
    foot = "Sources: AFP, AP, Reuters, BBC, Washington Post, United Nations, WMO — 3 December 2026"
    d.text((M, 1002), foot, font=ff, fill=GREY)

    img.save("entry.png", format="PNG", optimize=False)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
