"""SHIRO Gutschein-Anzeige (12.12.2026): bestehendes Gutschein-Motiv plus Kaufbutton."""
import sys; sys.path.insert(0, '/home/claude/work')
import render_v3 as r3, render_v6 as r6
from PIL import Image, ImageDraw, ImageFilter
SRC = '/home/claude/shirosocialmedia/posts/shiro_gutschein_full.jpg'
OUT = '/home/claude/work/r6/'
CTA = 'JETZT GUTSCHEIN KAUFEN'
base = Image.open(SRC).convert('RGB')  # 1080x1350
# 4:5
s = 1080 / 1440 * 0.92
im = base.copy().convert('RGBA'); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
r6.button(d, lay, 0, 1030, CTA, s, center_w=1080)
Image.alpha_composite(im, lay).convert('RGB').save(OUT + 'SHIRO_70_Gutschein_4x5.jpg', quality=93, subsampling=0)
# 9:16
W, H = 1080, 1920
amb = base.resize((round(base.width * H / base.height), H)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(50))
cv = Image.blend(Image.new('RGB', (W, H), r3.BG), amb, 0.30)
k = 0.74; cr = base.crop((0, 150, W, 1030)); cr = cr.resize((round(W * k), round(cr.height * k)), Image.LANCZOS)
mk = Image.new('L', cr.size, 255); md = ImageDraw.Draw(mk)
fe = 60
for i in range(fe):
    v = int(255 * i / fe); md.rectangle([i, i, cr.width - 1 - i, cr.height - 1 - i], outline=v)
X0, Y0 = (W - cr.width) // 2, 385
cv.paste(cr, (X0, Y0), mk)
cv = cv.convert('RGBA')
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
lw = 330; logo = r3.LOGO.resize((lw, round(r3.LOGO.height * lw / r3.LOGO.width)), Image.LANCZOS)
lay.alpha_composite(logo, ((W - lw) // 2, 280))
fs = r3.font(r3.SANS, 32, 400); t = 'Online kaufen, sofort per E-Mail oder zum Ausdrucken.'
d.text(((W - d.textlength(t, font=fs)) / 2, 1035), t, font=fs, fill=r6.SUB + (255,))
r6.button(d, lay, 0, 1100, CTA, 0.72, center_w=W)
Image.alpha_composite(cv, lay).convert('RGB').save(OUT + 'SHIRO_70_Gutschein_9x16.jpg', quality=93, subsampling=0)
print('ok')
