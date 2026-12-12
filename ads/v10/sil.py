"""SHIRO Silvester-Anzeige 31.12.2026. Verfuegbarkeitsbalken mit gemessenem Wert aus ResPilot (12.12.2026, 16:45):
32 von 34 Tischen haben fuer den Silvesterabend mindestens eine Reservierung = 94 %. Ab 19:30 Uhr ausgebucht (Felix 12.12.)."""
import sys; sys.path.insert(0, '/home/claude/work'); import render_v3 as r3
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, subprocess, os
OUT = '/home/claude/work/silvester/'
SRC = '/mnt/user-data/uploads/SHIRO/Speisen/5F8A3691.JPG'
CHAMP = (201, 189, 166, 255); SUBC = (214, 210, 198, 245); GOLD = r3.GOLD + (255,)
PCT = 94
def F(p, s, w): return r3.font(p, s, w)
def vgrad(W, H, stops):
    ys = np.arange(H); a = np.interp(ys, [s[0] for s in stops], [s[1] for s in stops])
    im = Image.new('RGBA', (W, H), (8, 8, 8, 0)); im.putalpha(Image.fromarray((np.tile(a[:, None], (1, W)) * 255).astype('uint8'))); return im
def ctext(d, y, s, f, fill, W, tr=0):
    w = r3.tlen(d, s, f, tr) if tr else d.textlength(s, font=f)
    (r3.tdraw(d, (W - w) / 2, y, s, f, fill, tr) if tr else d.text(((W - w) / 2, y), s, font=f, fill=fill))
def layout(W, H, L, frac=1.0, photo=None):
    """L: Positionen. frac: Fuellstand des Balkens 0..1 (fuer Animation)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if photo is not None: im.paste(photo, (0, 0))
    im.alpha_composite(vgrad(W, H, L['grad']))
    d = ImageDraw.Draw(im); lw = L['logo_w']
    logo = r3.LOGO.resize((lw, round(r3.LOGO.height * lw / r3.LOGO.width)), Image.LANCZOS); im.alpha_composite(logo, ((W - lw) // 2, L['logo']))
    fe = F(r3.SANS, 22, 500); ctext(d, L['eyebrow'], 'SILVESTER  ·  31. DEZEMBER', fe, GOLD[:3] + (255,) if False else (186, 176, 152, 255), W, 22 * 0.35)
    fh = F(r3.SER, L['hs'], 400); y = L['head']
    for ln in ('Der letzte Abend', 'des Jahres.'): ctext(d, y, ln, fh, CHAMP, W); y += L['lh']
    fi = F(r3.SANS, L['isz'], 400); ctext(d, L['info'], 'Welcome Drink  ·  halber Hummer  ·  Silvester-Dessert', fi, SUBC, W)
    ctext(d, L['info'] + L['isz'] + 16, '59,90 € pro Person', F(r3.SANS, L['isz'], 500), CHAMP, W)
    # Verfuegbarkeit
    bx0, bx1, by = L['bar_x0'], W - L['bar_x0'], L['bar']
    fl = F(r3.SANS, 20, 500); r3.tdraw(d, bx0, by - 36, 'BEREITS RESERVIERT', fl, SUBC, 20 * 0.3)
    pt = f'{round(PCT * frac)} %'; fp = F(r3.SANS, 24, 600); d.text((bx1 - d.textlength(pt, font=fp), by - 40), pt, font=fp, fill=CHAMP)
    tl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(tl).rounded_rectangle([bx0, by, bx1, by + 10], radius=5, fill=(255, 255, 255, 46)); im.alpha_composite(tl); d = ImageDraw.Draw(im)
    fx = bx0 + (bx1 - bx0) * PCT / 100 * frac
    if fx > bx0 + 10: d.rounded_rectangle([bx0, by, fx, by + 10], radius=5, fill=(201, 189, 166, 255))
    fn = F(r3.SANS, L['ns'], 400); ctext(d, by + 30, 'Ab 19:30 Uhr ausgebucht. Frei nur noch um 17:30 und 18:00 Uhr.', fn, SUBC, W)
    # Button
    BY, BH = L['btn'], 100; fb = F(r3.SANS, 30, 500); cta = 'JETZT RESERVIEREN'; tr = 30 * 0.4
    bw = round(r3.tlen(d, cta, fb, tr) + 2 * 78); bx = (W - bw) // 2
    d.rounded_rectangle([bx, BY, bx + bw, BY + BH], radius=BH // 2, fill=GOLD); asc, desc = fb.getmetrics()
    r3.tdraw(d, bx + 78, BY + (BH - (asc + desc)) / 2 + 2, cta, fb, r3.BG + (255,), tr)
    return im
L45 = dict(grad=[(0, .9), (470, .78), (640, 0), (860, 0), (1000, .85), (1350, .97)], logo_w=220, logo=56, eyebrow=150, head=192, hs=96, lh=100, info=420, isz=26,
           bar=1050, bar_x0=150, ns=23, btn=1178)
L916 = dict(grad=[(0, .92), (760, .82), (980, 0), (1300, 0), (1700, .6), (1920, .8)], logo_w=280, logo=290, eyebrow=400, head=446, hs=110, lh=114, info=700, isz=29,
            bar=880, bar_x0=130, ns=25, btn=1108)
if __name__ == '__main__':
    p45 = r3.cover(SRC, 1080, 1350, cx=0.5, cy=0.50).convert('RGBA')
    layout(1080, 1350, L45, 1.0, p45).convert('RGB').save(OUT + 'SHIRO_Silvester_4x5.jpg', quality=93)
    p916 = r3.cover(SRC, 1080, 1920, cx=0.52, cy=0.66, zoom=1.12).convert('RGBA')
    layout(1080, 1920, L916, 1.0, p916).convert('RGB').save(OUT + 'SHIRO_Silvester_9x16.jpg', quality=93)
