"""SHIRO Meta-Ads Runde 5 (12.12.2026): Performance-Layout.
Logo gross oben mit Adresse, Angebot und Preis gross, Button hell auf dunkel mit Pfeil (hoher Kontrast),
9:16 innerhalb der Reels-Sperrzonen (oben 14 %, unten 35 %, seitlich 6 %).
"""
import sys
sys.path.insert(0, '/home/claude/work')
import render_v3 as r3
from PIL import Image, ImageDraw, ImageFilter

CREAM = (240, 235, 224)
CHAMP = (214, 202, 178)
SUB = (222, 218, 206)
INK = (12, 12, 12)
ADDR = 'MÜNCHNER BUNDESSTRASSE 1  ·  SALZBURG'


def F(p, s, w): return r3.font(p, s, w)


def scrim(w, h, top_end, bot_start, top_a=0.88, bot_a=0.95):
    m = Image.new('L', (1, h)); px = m.load()
    for y in range(h):
        a = 0.0
        if y < top_end:
            t = 1 - y / top_end; a = top_a * t ** 1.3
        if y > bot_start:
            t = min(1, (y - bot_start) / max(1, (h - bot_start) * 0.55)); a = max(a, bot_a * t ** 1.1)
        px[0, y] = int(255 * a)
    return m.resize((w, h))


def button(d, lay, x, y, text, s, center_w=None):
    fb = F(r3.SANS, round(44 * s), 600); tr = 44 * s * 0.18
    arrow_w = round(54 * s); padx = round(70 * s); bh = round(150 * s)
    tw = r3.tlen(d, text, fb, tr); bw = round(tw + arrow_w + round(26 * s) + 2 * padx)
    if center_w: x = (center_w - bw) // 2
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x, y + 10 * s, x + bw, y + bh + 18 * s], radius=bh // 2, fill=(0, 0, 0, 170))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22 * s)))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x, y, x + bw, y + bh], radius=bh // 2, fill=CREAM + (255,))
    asc, desc = fb.getmetrics(); ty = y + (bh - (asc + desc)) / 2 + 2 * s
    r3.tdraw(d, x + padx, ty, text, fb, INK + (255,), tr)
    ax = x + padx + tw + round(26 * s); ay = y + bh / 2; L = arrow_w; t = 5 * s
    d.line([(ax, ay), (ax + L, ay)], fill=INK + (255,), width=round(t))
    d.line([(ax + L - 18 * s, ay - 17 * s), (ax + L, ay), (ax + L - 18 * s, ay + 17 * s)], fill=INK + (255,), width=round(t), joint='curve')
    return d, bw, bh


def render(src, out, w, h, crop, head, offer, kicker=None, cta='JETZT RESERVIEREN', story=False, photo=None):
    s = w / 1440
    if photo is not None:
        img = photo.copy()
    elif story:
        BY1 = round(h * 0.45)
        band = r3.cover(src, w, BY1, **crop)
        amb = r3.cover(src, w, h - round(h * 0.60), cx=0.5, cy=0.5).filter(ImageFilter.GaussianBlur(40))
        amb = Image.blend(Image.new('RGB', amb.size, r3.BG), amb, 0.28)
        img = Image.new('RGB', (w, h), r3.BG); img.paste(band, (0, 0)); img.paste(amb, (0, round(h * 0.60)))
        fm = Image.new('L', (1, h)); fp = fm.load()
        tL, tA, b0, b1, c0, c1 = round(h * 0.215), round(h * 0.31), BY1 - round(h * 0.07), BY1, round(h * 0.60), round(h * 0.70)
        for y in range(h):
            if y < tL: v = int(255 * 0.80)
            elif y < tA: v = int(255 * 0.80 * (1 - (y - tL) / (tA - tL)) ** 1.3)
            elif y < b0: v = 0
            elif y < b1: v = int(255 * ((y - b0) / (b1 - b0)) ** 1.1)
            elif y < c0: v = 255
            elif y < c1: v = int(255 * (1 - (y - c0) / (c1 - c0)))
            else: v = 0
            fp[0, y] = v
        img = Image.composite(Image.new('RGB', (w, h), r3.BG), img, fm.resize((w, h)))
    else:
        img = r3.cover(src, w, h, **crop)
    if story:
        side = round(w * 0.06) + round(30 * s); logo_y = round(h * 0.14) + round(10 * s); y_bottom = round(h * 0.65) - round(20 * s)
    else:
        side = round(w * 0.07); logo_y = round(84 * s); y_bottom = h - round(96 * s)
    if story: kicker = None
    fh = F(r3.SER, round((124 if story else 140) * s), 400); fo = F(r3.SANS, round(46 * s), 500); fk = F(r3.SANS, round(28 * s), 500)
    fa = F(r3.SANS, round(26 * s), 500)
    lines = head.split('\n'); lh = round((130 if story else 146) * s)
    tmp = ImageDraw.Draw(Image.new('RGBA', (w, h)))
    bh = round(150 * s)
    y_btn = y_bottom - bh
    y_off = y_btn - round(58 * s) - round(58 * s)
    y_head = y_off - round(40 * s) - lh * len(lines)
    y_kick = y_head - round(64 * s)
    block_top = (y_kick if kicker else y_head) - round(40 * s)
    logo_w = round(470 * s)
    logo = r3.LOGO.resize((logo_w, round(r3.LOGO.height * logo_w / r3.LOGO.width)), Image.LANCZOS)
    top_end = logo_y + logo.height + round(330 * s)
    bot_start = block_top - round((200 if story else 360) * s)
    if not story: img = Image.composite(Image.new('RGB', (w, h), r3.BG), img, scrim(w, h, top_end, bot_start))
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    lay.alpha_composite(logo, ((w - logo_w) // 2, logo_y))
    d = ImageDraw.Draw(lay)
    tra = 26 * s * 0.3; aw = r3.tlen(d, ADDR, fa, tra)
    r3.tdraw(d, (w - aw) / 2, logo_y + logo.height + round(26 * s), ADDR, fa, SUB + (235,), tra)
    x = side
    if kicker:
        trk = 28 * s * 0.32; r3.tdraw(d, x, y_kick, kicker, fk, CHAMP + (255,), trk)
    for i, ln in enumerate(lines):
        d.text((x, y_head + i * lh - round(22 * s)), ln, font=fh, fill=CREAM + (255,))
    d.text((x, y_off), offer, font=fo, fill=CREAM + (255,))
    d, bw, _ = button(d, lay, x, y_btn, cta, s)
    img = Image.alpha_composite(img.convert('RGBA'), lay).convert('RGB')
    img.save(out, quality=93, subsampling=0)
    right = max(x + bw, x + max(d.textlength(l, font=fh) for l in lines), x + d.textlength(offer, font=fo))
    return dict(right=round(right), limit=w - (round(w * 0.06) if story else 0), bottom=y_bottom)


U = '/mnt/user-data/uploads/SHIRO/Speisen/'
M = '/mnt/user-data/uploads/BYND 4TB--SHIRO/模特艺术照Model-Fotos/'
MOT = [
    ('60_Sushi', U + '5F8A3686.JPG', 'Sushi, so oft\ndu willst.', 'All you can enjoy · ab 24,90 €', 'ALL YOU CAN ENJOY IN SALZBURG',
     dict(cx=0.5, cy=0.62, zoom=1.0), dict(cx=0.5, cy=0.40, zoom=1.0)),
    ('61_Abend', M + 'DSC08137.JPG', 'Teilen. Probieren.\nGenießen.', 'Abends All you can enjoy · 44,40 €', 'DEIN ABEND IM SHIRO',
     dict(cx=0.5, cy=0.40, zoom=1.0), dict(cx=0.5, cy=0.45, zoom=1.0)),
    ('62_Mittag', U + '5F8A3617.JPG', 'Mittags.\nAll you can enjoy.', 'Mo bis Fr · 24,90 € pro Person', 'MITTAGSPAUSE IM SHIRO',
     dict(cx=0.5, cy=0.62, zoom=1.0), dict(cx=0.5, cy=0.5, zoom=1.0)),
    ('63_Lieblingsort', M + 'DSC08217.JPG', 'Dein neuer\nLieblingsort.', 'All you can enjoy · ab 24,90 €', 'MODERNE ASIATISCHE KÜCHE',
     dict(cx=0.45, cy=0.36, zoom=1.0), dict(cx=0.45, cy=0.40, zoom=1.0)),
]

if __name__ == '__main__':
    out = '/home/claude/work/r6/'
    import os; os.makedirs(out, exist_ok=True)
    only = sys.argv[1:]
    for key, f, head, offer, kick, c45, c916 in MOT:
        if only and key not in only: continue
        a = render(f, out + f'SHIRO_{key}_4x5.jpg', 1440, 1800, c45, head, offer, kick)
        b = render(f, out + f'SHIRO_{key}_9x16.jpg', 1440, 2560, c916, head, offer, kick, story=True)
        print(key, a, b)
