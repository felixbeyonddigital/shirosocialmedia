"""SHIRO Gutschein-Anzeige v2 (13.12.2026): Headline hoeher, Logo unter dem Button."""
import sys; sys.path.insert(0, '/home/claude/work')
import render_v3 as r3, render_v6 as r6
from PIL import Image, ImageDraw, ImageFilter
CLEAN = '/mnt/user-data/uploads/7f46f76d-image.png'   # 1080x800, ohne Text
OUT = '/home/claude/work/r7/'
import os; os.makedirs(OUT, exist_ok=True)
CTA = 'JETZT GUTSCHEIN KAUFEN'
ph = Image.open(CLEAN).convert('RGB')
W, H = 1080, 1350
k = 1.15
p = ph.resize((round(1080 * k), round(800 * k)), Image.LANCZOS).crop((150, 0, 150 + W, round(800 * k)))
oy = 250
cv = Image.new('RGB', (W, H), r3.BG)
# Hintergrund oben mit der dunklen Bildkante fuellen
top = p.crop((0, 0, W, 4)).resize((W, oy))
cv.paste(top, (0, 0)); cv.paste(p, (0, oy))
# weicher Uebergang oben und unten
m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
for y in range(H):
    a = 0
    if y < oy + 200: a = max(0, int(255 * (oy + 200 - y) / 200)) if y >= oy else 255
    if y > oy + p.height - 260: a = max(a, min(255, int(255 * (y - (oy + p.height - 260)) / 260)))
    md.line([(0, y), (W, y)], fill=a)
cv = Image.composite(Image.new('RGB', (W, H), r3.BG), cv, m).convert('RGBA')
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
# Headline hoeher (vorher ca. y 360)
fh = r3.font(r3.SER, 96, 300)
d.text((95, 175), 'Ein Abend,', font=fh, fill=r6.CHAMP + (255,))
d.text((95, 285), 'den man verschenkt.', font=fh, fill=r6.CHAMP + (255,))
# Button unter der Karte
s = 1080 / 1440 * 0.92
r6.button(d, lay, 0, 1040, CTA, s, center_w=W)
# Logo deutlich unter dem Button, darunter Adresse
lw = 230; logo = r3.LOGO.resize((lw, round(r3.LOGO.height * lw / r3.LOGO.width)), Image.LANCZOS)
ly = 1205
lay.alpha_composite(logo, ((W - lw) // 2, ly))
fa = r3.font(r3.SER, 26, 400); t = 'Münchner Bundesstraße 1 · 5020 Salzburg'
d.text(((W - d.textlength(t, font=fa)) / 2, ly + logo.height + 22), t, font=fa, fill=r6.SUB + (200,))
img = Image.alpha_composite(cv, lay).convert('RGB')
img.save(OUT + 'SHIRO_70_Gutschein_4x5_v2.jpg', quality=93, subsampling=0)
print(logo.size)

# 9:16 mit gleicher Anordnung, Button unter 65 % Hoehe
W2, H2 = 1080, 1920
oy2 = 400
p2 = ph
cv2 = Image.new('RGB', (W2, H2), r3.BG); cv2.paste(p2, (0, oy2))
m2 = Image.new('L', (W2, H2), 0); md2 = ImageDraw.Draw(m2)
for y in range(H2):
    a = 255 if y < oy2 else 0
    if oy2 <= y < oy2 + 220: a = int(255 * (oy2 + 220 - y) / 220)
    if y > oy2 + p2.height - 140: a = max(a, min(255, int(255 * (y - (oy2 + p2.height - 140)) / 140)))
    md2.line([(0, y), (W2, y)], fill=a)
cv2 = Image.composite(Image.new('RGB', (W2, H2), r3.BG), cv2, m2).convert('RGBA')
lay2 = Image.new('RGBA', (W2, H2), (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay2)
fh2 = r3.font(r3.SER, 100, 300)
for i, t in enumerate(['Ein Abend,', 'den man verschenkt.']):
    d2.text(((W2 - d2.textlength(t, font=fh2)) / 2, 265 + i * 115), t, font=fh2, fill=r6.CHAMP + (255,))
bh = round(150 * s); by = 1248 - bh
r6.button(d2, lay2, 0, by, CTA, s, center_w=W2)
ly2 = by + bh + 42
lay2.alpha_composite(logo, ((W2 - lw) // 2, ly2))
d2.text(((W2 - d2.textlength(t2 := 'Münchner Bundesstraße 1 · 5020 Salzburg', font=fa)) / 2, ly2 + logo.height + 22), t2, font=fa, fill=r6.SUB + (200,))
Image.alpha_composite(cv2, lay2).convert('RGB').save(OUT + 'SHIRO_70_Gutschein_9x16_v2.jpg', quality=93, subsampling=0)
print('9x16 button', by, by + bh, 'logo', ly2)
