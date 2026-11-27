#!/usr/bin/env python3
"""World news of Friday 27 November 2026 — dark editorial infographic 1024x1024."""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
W = H = 1024
BG = (22, 24, 29)
CARD = (26, 29, 36)
CARD_EDGE = (38, 42, 52)
TXT = (232, 234, 238)
DIM = (150, 156, 168)
RED = (227, 60, 60)

def F(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(FONT_DIR + name, size)

def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def ellipsize(draw, text, font, max_w):
    if draw.textlength(text, font=font) <= max_w:
        return text
    t = text
    while t and draw.textlength(t + "…", font=font) > max_w:
        t = t[:-1]
    return t + "…"

def draw_bullet(draw, x, y, max_w, text, size=15):
    f = F(size)
    tw = draw.textlength("•", font=f)
    draw.text((x, y), "•", font=f, fill=DIM)
    lines = wrap(draw, text, f, max_w - tw - 10)
    yy = y
    for ln in lines:
        draw.text((x + tw + 10, yy), ln, font=f, fill=(190, 195, 204))
        yy += size + 6
    return yy

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
M = 48
GAP = 8

# ---- masthead ----
d.rectangle([M, 40, M + 60, 46], fill=RED)  # thin red kicker bar
d.text((M, 60), "WORLD NEWS", font=F(52), fill=TXT)
kf = F(19, bold=False)
d.text((M, 126), "FRIDAY · 27 NOVEMBER 2026", font=F(19), fill=(210, 90, 90))
# right-aligned tagline
tag = "The day in brief"
tw = d.textlength(tag, font=kf)
d.text((W - M - tw, 132), tag, font=kf, fill=DIM)

STORIES = [
    {
        "color": (240, 90, 90),
        "tag": "UKRAINE",
        "head": "Zelenskyy: Russia mass strike days away",
        "body": ("Trump presses Putin to pull back 'all military aggression', calls the monthly "
                 "toll 'a complete bloodbath'; EU signs off a EUR 45 bn loan, repaid after "
                 "reparations. Leaked Rosstat data: 490,000 Russian dead."),
        "take": "Kyiv urges: heed every missile alarm",
    },
    {
        "color": (240, 170, 70),
        "tag": "TARIFFS",
        "head": "US plots +20% China tariffs on excess capacity",
        "body": ("Stacked on the 25% first-term levies after an 8-month probe. Duties likely "
                 "delayed to Feb–Mar, risking the truce before the Miami summit; Jan 10 pact "
                 "expires. China reserves 'the right to take measures'."),
        "take": "Stocks rally: fears smaller than priced",
    },
    {
        "color": (90, 170, 240),
        "tag": "MIDEAST · OIL",
        "head": "Gulf refinery attacks fire up crude",
        "body": ("Smoke plume over Ras Tanura after a Houthi claim; a projectile hits Jazan, "
                 "killing a Nepalese worker. Two tankers burn on mines in Hormuz; blast at a "
                 "Bangkok oil site hurts nine."),
        "take": "Brent settles +1.2% at $96.57",
    },
    {
        "color": (130, 220, 140),
        "tag": "MONEY · TECH",
        "head": "De Cos front-runner for ECB chief",
        "body": ("Markets digest the likely nod for the Spanish central-bank veteran. Brussels "
                 "plans up to EUR 50 bn tech fund to cut reliance on US and Chinese tech; "
                 "Nikkei near bear-market territory as AI trade cools."),
        "take": "Anthropic stumble: AI reality check",
    },
]

BULLET_TEXTS = [
    "Black Friday: shoppers out across the globe",
    "UN experts: Vietnam must explain abductions",
    "Trump–Putin met in Shenzhen last week; Rutte hosted in Florida",
    "EU summit closes two-day session on Ukraine aid",
]

# ---- 2x2 story cards ----
top = 178
cw = (W - 2 * M - GAP) // 2
ch = 316
PAD = 20

for i, s in enumerate(STORIES):
    x = M + (i % 2) * (cw + GAP)
    y = top + (i // 2) * (ch + GAP)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD, outline=CARD_EDGE, width=1)
    # colored left bar
    d.rounded_rectangle([x, y, x + 6, y + ch], radius=3, fill=s["color"])
    ix = x + 6 + PAD  # inner text x
    iw = cw - 6 - 2 * PAD

    # tag chip
    tf = F(14)
    tw = d.textlength(s["tag"], font=tf)
    d.text((ix, y + 16), s["tag"], font=tf, fill=s["color"])

    # headline (up to 2 lines)
    hf = F(23)
    hl = wrap(d, s["head"], hf, iw)
    yy = y + 44
    for ln in hl[:2]:
        d.text((ix, yy), ln, font=hf, fill=TXT)
        yy += 28

    # body
    bf = F(14, bold=False)
    bl = wrap(d, s["body"], bf, iw)
    yy += 8
    for ln in bl[:5]:
        d.text((ix, yy), ln, font=bf, fill=DIM)
        yy += 19

    # takeaway strip at card bottom
    ty = y + ch - 44
    d.rectangle([ix, ty - 6, x + cw - PAD, ty + 22], fill=(31, 35, 43))
    d.text((ix + 8, ty), "▸", font=F(14), fill=s["color"])
    t2 = ellipsize(d, s["take"], F(15), iw - 30)
    d.text((ix + 30, ty), t2, font=F(15), fill=TXT)

# ---- footer strip ----
fy = top + 2 * ch + 2 * GAP + 12
d.rectangle([M, fy, W - M, fy + 2], fill=(60, 65, 78))
d.text((M, fy + 16), "ALSO ON THE WIRE", font=F(15), fill=(210, 90, 90))
col_w = (W - 2 * M) // 2
# pre-wrap each bullet, lay out rows so wrapped lines never collide
def bullet_lines(text, max_w):
    f = F(15)
    return wrap(d, text, f, max_w - 20)

rows = []
y0 = fy + 46
for k in range(4):
    x = M + (k % 2) * col_w
    yy = y0 + (k // 2) * 52
    lines = bullet_lines(BULLET_TEXTS[k], col_w - 20)
    draw_bullet(d, x, yy, col_w - 20, BULLET_TEXTS[k])
rows_bottom = y0 + 40 * 1 + 2 * (15 + 6) + 8

# bottom credit line
cr = "Compiled from the day's reporting · 27 Nov 2026"
cwf = F(12, bold=False)
tw = d.textlength(cr, font=cwf)
d.text((W - M - tw, H - 34), cr, font=cwf, fill=(110, 116, 128))

out = os.environ.get("NI_OUT", "/output/entry.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out))
