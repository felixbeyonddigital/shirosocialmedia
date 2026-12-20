"""SHIRO Gutschein Last-Minute (20.12.2026): gleiche Anordnung wie v2 (Headline oben, Button unter dem Gutschein,
Logo und Adresse unter dem Button), Text auf Last-Minute-Weihnachtsgeschenk und Print at Home."""
import sys, os
sys.path.insert(0, '/home/claude/work')
import render_v3 as r3, render_v6 as r6
from PIL import Image, ImageDraw
CLEAN = '/mnt/user-data/uploads/7f46f76d-image.png'   # 1080x800, ohne Text
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
CTA = 'JETZT KAUFEN & DRUCKEN'
KICK = 'LAST MINUTE'
HEAD = ['Weihnachtsgeschenk', 'in letzter Minute.']
SUBL = 'SOFORT ZUM AUSDRUCKEN  ·  AB 50 €'
ADDR = 'Münchner Bundesstraße 1 · 5020 Salzburg'
ph = Image.open(CLEAN).convert('RGB')
s = 1080 / 1440 * 0.92
lw = 230
logo = r3.LOGO.resize((lw, round(r3.LOGO.height * lw / r3.LOGO.width)), Image.LANCZOS)


def kicker(d, W, y, size, center):
    f = r3.font(r3.SANS, size, 600); tr = size * 0.42
    w = r3.tlen(d, KICK, f, tr); x = (W - w) / 2 if center else 95
    r3.tdraw(d, x, y, KICK, f, r6.CHAMP + (255,), tr)
    # kurzer Akzentstrich links/rechts
    ly = y + size * 0.62
    if center:
        d.line([(x - 70, ly), (x - 22, ly)], fill=r6.CHAMP + (200,), width=2)
        d.line([(x + w + 22, ly), (x + w + 70, ly)], fill=r6.CHAMP + (200,), width=2)
    else:
        d.line([(x + w + 24, ly), (x + w + 90, ly)], fill=r6.CHAMP + (200,), width=2)


def subline(d, W, y, size, center):
    f = r3.font(r3.SANS, size, 400); tr = size * 0.22
    w = r3.tlen(d, SUBL, f, tr); x = (W - w) / 2 if center else 97
    r3.tdraw(d, x, y, SUBL, f, r6.SUB + (230,), tr)


# ---------- 4:5 ----------
W, H = 1080, 1350
k = 1.15
p = ph.resize((round(1080 * k), round(800 * k)), Image.LANCZOS).crop((150, 0, 150 + W, round(800 * k)))
oy = 300
cv = Image.new('RGB', (W, H), r3.BG)
cv.paste(p.crop((0, 0, W, 4)).resize((W, oy)), (0, 0)); cv.paste(p, (0, oy))
m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
for y in range(H):
    a = 255 if y < oy else 0
    if oy <= y < oy + 200: a = int(255 * (oy + 200 - y) / 200)
    if y > oy + p.height - 260: a = max(a, min(255, int(255 * (y - (oy + p.height - 260)) / 260)))
    md.line([(0, y), (W, y)], fill=a)
cv = Image.composite(Image.new('RGB', (W, H), r3.BG), cv, m).convert('RGBA')
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
kicker(d, W, 120, 34, False)
fh = r3.font(r3.SER, 92, 300)
d.text((92, 175), HEAD[0], font=fh, fill=r6.CHAMP + (255,))
d.text((92, 280), HEAD[1], font=fh, fill=r6.CHAMP + (255,))
subline(d, W, 418, 26, False)
r6.button(d, lay, 0, 1060, CTA, s, center_w=W)
ly = 1210
lay.alpha_composite(logo, ((W - lw) // 2, ly))
fa = r3.font(r3.SER, 26, 400)
d.text(((W - d.textlength(ADDR, font=fa)) / 2, ly + logo.height + 22), ADDR, font=fa, fill=r6.SUB + (200,))
Image.alpha_composite(cv, lay).convert('RGB').save(OUT + 'SHIRO_72_Gutschein_LastMinute_4x5.jpg', quality=93, subsampling=0)

# ---------- 9:16 (Button endet bei 65 % Hoehe) ----------
W2, H2 = 1080, 1920
oy2 = 440
cv2 = Image.new('RGB', (W2, H2), r3.BG); cv2.paste(ph, (0, oy2))
m2 = Image.new('L', (W2, H2), 0); md2 = ImageDraw.Draw(m2)
for y in range(H2):
    a = 255 if y < oy2 else 0
    if oy2 <= y < oy2 + 220: a = int(255 * (oy2 + 220 - y) / 220)
    if y > oy2 + ph.height - 140: a = max(a, min(255, int(255 * (y - (oy2 + ph.height - 140)) / 140)))
    md2.line([(0, y), (W2, y)], fill=a)
cv2 = Image.composite(Image.new('RGB', (W2, H2), r3.BG), cv2, m2).convert('RGBA')
lay2 = Image.new('RGBA', (W2, H2), (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay2)
kicker(d2, W2, 215, 36, True)
fh2 = r3.font(r3.SER, 96, 300)
for i, t in enumerate(HEAD):
    d2.text(((W2 - d2.textlength(t, font=fh2)) / 2, 275 + i * 110), t, font=fh2, fill=r6.CHAMP + (255,))
subline(d2, W2, 520, 28, True)
bh = round(150 * s); by = round(1920 * 0.65) - bh
r6.button(d2, lay2, 0, by, CTA, s, center_w=W2)
ly2 = by + bh + 42
lay2.alpha_composite(logo, ((W2 - lw) // 2, ly2))
d2.text(((W2 - d2.textlength(ADDR, font=fa)) / 2, ly2 + logo.height + 22), ADDR, font=fa, fill=r6.SUB + (200,))
Image.alpha_composite(cv2, lay2).convert('RGB').save(OUT + 'SHIRO_72_Gutschein_LastMinute_9x16.jpg', quality=93, subsampling=0)
print('9x16 button', by, by + bh, '=', round((by + bh) / 1920 * 100, 1), '%')
