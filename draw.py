#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news image (1024x1024).

Six verified stories, one panel each, on a newspaper poster: a dark
masthead with the date, then two columns of three white cards. Every panel
carries a kicker (place/topic), a headline, two or three lines of body and
a source line. Facts were cross-checked on 29 Nov 2026; claims are
attributed and disputed tolls are labelled as such.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 27, 46)          # deep navy page
CARD = (255, 255, 255)
INK = (18, 24, 33)
MUTED = (90, 100, 115)
GOLD = (212, 160, 45)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

f_mast = ImageFont.truetype(BOLD, 44)
f_date = ImageFont.truetype(BOLD, 22)
f_kick = ImageFont.truetype(BOLD, 19)
f_head = ImageFont.truetype(BOLD, 30)
f_body = ImageFont.truetype(REG, 20)
f_src = ImageFont.truetype(REG, 15)

PANELS = [
    dict(kicker="MOSCOW  ·  PEACE TALKS", color=(31, 93, 140),
         head="US envoys meet\nPutin in Moscow",
         body=["Kushner and Witkoff hold talks",
               "with the Russian president after",
               "virtual discussions with Zelenskyy",
               "and European negotiators."],
         src="Nexus Europa  ·  29 Nov",
         icon="handshake"),
    dict(kicker="SPAIN  ·  ELECTION DAY", color=(178, 58, 48),
         head="Spain votes in\nsnap election",
         body=["Polls put the conservative",
               "People's Party narrowly ahead of",
               "the governing Socialists, with",
               "far-right Vox close to power."],
         src="Reuters  ·  29 Nov",
         icon="ballot"),
    dict(kicker="KAMCHATKA  ·  QUAKE", color=(158, 102, 22),
         head="M6.7 quake strikes\nKamchatka",
         body=["62 km from Yelizovo, 188 km deep.",
               "No tsunami threat, and no",
               "casualties or damage reported."],
         src="USGS  ·  29 Nov",
         icon="quake"),
    dict(kicker="MYANMAR  ·  AIRSTRIKE", color=(120, 40, 40),
         head="Airstrike hits\nwedding in Myanmar",
         body=["Witnesses count 17 dead; rescuers",
               "say 21, including five children.",
               "Tolls vary and are unverified."],
         src="AFP, via witnesses  ·  29 Nov",
         icon="house"),
    dict(kicker="HONDURAS  ·  BUS CRASH", color=(35, 110, 80),
         head="Bus plunges into\nravine, 9 killed",
         body=["28 injured after the bus hit a",
               "pickup on a steep road in",
               "Comayagua, en route to",
               "La Esperanza."],
         src="Reuters  ·  29 Nov",
         icon="bus"),
    dict(kicker="NEW YORK  ·  PARADE", color=(96, 64, 140),
         head="Macy's parade\nturns 100",
         body=["The centennial Thanksgiving Day",
               "Parade marches through New York",
               "after a historic weather delay."],
         src="AP  ·  29 Nov",
         icon="balloon"),
]


def wrap(draw, text, font, width):
    """Greedy word wrap to a pixel width."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, color):
    """Small geometric motif in the panel's top-right corner."""
    if kind == "handshake":
        d.ellipse([x + 2, y + 10, x + 26, y + 34], outline=color, width=5)
        d.ellipse([x + 20, y + 22, x + 44, y + 46], outline=color, width=5)
        d.line([x + 14, y + 46, x + 32, y + 28], fill=color, width=5)
    elif kind == "ballot":
        d.rectangle([x + 2, y + 14, x + 44, y + 52], outline=color, width=5)
        d.line([x + 10, y + 6, x + 22, y + 22], fill=color, width=5)
        d.line([x + 22, y + 22, x + 42, y + 2], fill=color, width=5)
    elif kind == "quake":
        for i, r in enumerate((8, 18, 28)):
            d.arc([x + 23 - r, y + 27 - r, x + 23 + r, y + 27 + r],
                  -60, 60, fill=color, width=4)
        d.ellipse([x + 18, y + 22, x + 28, y + 32], fill=color)
    elif kind == "house":
        d.polygon([(x + 23, y + 4), (x + 2, y + 26), (x + 44, y + 26)],
                  outline=color, width=5)
        d.rectangle([x + 8, y + 26, x + 38, y + 52], outline=color, width=5)
    elif kind == "bus":
        d.rounded_rectangle([x, y + 10, x + 46, y + 44], 6,
                            outline=color, width=5)
        d.ellipse([x + 8, y + 44, x + 16, y + 52], fill=color)
        d.ellipse([x + 30, y + 44, x + 38, y + 52], fill=color)
        d.line([x + 8, y + 26, x + 38, y + 26], fill=color, width=4)
    elif kind == "balloon":
        d.ellipse([x + 8, y, x + 38, y + 38], outline=color, width=5)
        d.line([x + 23, y + 38, x + 23, y + 54], fill=color, width=4)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 96], fill=(10, 20, 36))
    d.line([0, 96, W, 96], fill=GOLD, width=4)
    d.text((32, 22), "WORLD NEWS", font=f_mast, fill=(255, 255, 255))
    d.text((W - 32, 30), "29 NOVEMBER 2026", font=f_date,
           fill=GOLD, anchor="ra")

    # Grid: 2 columns x 3 rows.
    gx, gy, gap = 24, 116, 16
    cw = (W - 2 * gx - gap) // 2
    ch = (H - gy - 24 - 2 * gap) // 3
    for i, p in enumerate(PANELS):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], 10, fill=CARD)
        # Kicker band.
        d.rounded_rectangle([x, y, x + cw, y + 34], 10, fill=p["color"])
        d.rectangle([x, y + 24, x + cw, y + 34], fill=p["color"])
        d.text((x + 14, y + 6), p["kicker"], font=f_kick, fill=(255, 255, 255))
        draw_icon(d, p["icon"], x + cw - 62, y + 44, p["color"])
        # Headline (two lines, as written).
        ty = y + 46
        for line in p["head"].split("\n"):
            d.text((x + 14, ty), line, font=f_head, fill=INK)
            ty += 36
        # Body.
        ty += 8
        for line in p["body"]:
            d.text((x + 14, ty), line, font=f_body, fill=(45, 55, 70))
            ty += 26
        # Source line.
        d.text((x + 14, y + ch - 26), "Source: " + p["src"],
               font=f_src, fill=MUTED)

    img.save("/home/hatch/workspace/makefun/news29-entry/entry.png",
             optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
