"""SHIRO Reels Runde 4 (12.12.2026): schnelle Schnitte auf den Takt, Hook-Text ab Bild 1,
Marke ab Bild 1, Button JETZT RESERVIEREN ab 0,5 s dauerhaft. Je Video 9:16 (Stories/Reels) und 4:5 (Feed)."""
import sys, subprocess, json
sys.path.insert(0, '/home/claude/work'); import render_v3 as r3
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
FPS = 25
SRC_NEW = '/mnt/user-data/uploads/Videos ohne Logo/'
SRC_OLD = '/mnt/user-data/uploads/SHIRO/Videos ohne Logo/'
OLD = {6, 7, 8, 9, 10, 12, 13, 14, 15, 17, 20, 26, 27}
def src(n): return (SRC_OLD if n in OLD else SRC_NEW) + f'{n} - HD 1080p.mov'
OUT = '/home/claude/work/reels6/out/'
CHAMP = (201, 189, 166, 255); SUBC = (214, 210, 198, 245); GOLD = r3.GOLD + (255,)
ADDR = 'MÜNCHNER BUNDESSTRASSE 1  ·  SALZBURG'
BEDS = {1: (0.488, 0.302), 2: (0.418, 0.395), 5: (0.464, 0.209)}   # Beat-Periode, Phase (gemessen)

VIDEOS = {
 'N1_Feuer': dict(bed=5, shots=[(7,1.0,2),(5,9.3,2),(25,7.4,2),(16,3.0,2),(5,10.6,2),(29,7.0,2),(9,9.6,2),(28,7.0,3),(19,6.5,3)], end_beats=10,
   A=('All you can enjoy.', None, 'Jedes Gericht frisch an deinen Tisch.'), B='Mittags ab 24,90 €  ·  Abends 44,40 €',
   E=('Dein Tisch', 'wartet.', 'All you can enjoy · ab 24,90 € pro Person')),
 'N2_Abend': dict(bed=1, shots=[(28,11.0,2),(1,16.0,2),(21,4.5,2),(2,5.0,2),(19,7.0,2),(6,11.5,2),(1,18.5,2),(18,7.0,2),(19,12.5,3),(1,14.0,3)], end_beats=8,
   A=('Dein neuer', 'Lieblingsort.', 'Moderne asiatische Küche in Salzburg.'), B='Abends All you can enjoy  ·  44,40 €',
   E=('Dein Abend', 'im SHIRO.', 'All you can enjoy · ab 24,90 € pro Person')),
 'N3_Mittag': dict(bed=2, shots=[(9,4.0,2),(17,4.5,2),(3,3.0,2),(16,9.5,2),(25,11.0,2),(29,1.0,2),(7,7.5,2),(5,6.0,2),(2,12.0,2),(19,3.0,3),(29,10.0,3)], end_beats=10,
   A=('Mittags.', 'All you can enjoy.', 'Mo bis Fr  ·  24,90 € pro Person'), B='Sushi, Sashimi und warme Gerichte.',
   E=('Mittagspause,', 'neu gedacht.', 'Mo bis Fr · 24,90 € pro Person')),
}
LAY = {
 '9x16': dict(W=1080, H=1920, crop_y=0, grad=1000, logo_w=300, logo_y=290, head_y=480, head_sz=112, lh=118, sub_gap=34, sub_sz=34,
              B_y=1000, btn_y=1108, e_logo=470, e_head=660, e_sub=942, e_addr=1010),
 '4x5':  dict(W=1080, H=1350, crop_y=285, grad=700, logo_w=250, logo_y=64, head_y=210, head_sz=104, lh=110, sub_gap=30, sub_sz=32,
              B_y=1050, btn_y=1172, e_logo=330, e_head=500, e_sub=770, e_addr=835),
}
def F(p, s, w): return r3.font(p, s, w)
def grad(W, H, y1, a0=0.86):
    a = np.zeros((H,), float); ys = np.arange(H); t = np.clip(ys / y1, 0, 1); a = a0 * (1 - t) ** 1.6
    im = Image.new('RGBA', (W, H), (8, 8, 8, 0)); im.putalpha(Image.fromarray((np.tile(a[:, None], (1, W)) * 255).astype('uint8'))); return im
def shadowed(W, H, draw_fn, blur=14, sa=190):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); tx = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(sh), (0, 0, 0, sa), True); draw_fn(ImageDraw.Draw(tx), None, False)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.alpha_composite(sh); out.alpha_composite(sh); out.alpha_composite(tx); return out
def top(L):
    W, H = L['W'], L['H']; im = grad(W, H, L['grad']); lw = L['logo_w']
    logo = r3.LOGO.resize((lw, round(r3.LOGO.height * lw / r3.LOGO.width)), Image.LANCZOS)
    im.alpha_composite(logo, ((W - lw) // 2, L['logo_y']))
    d = ImageDraw.Draw(im); fa = F(r3.SANS, 20, 500); tr = 20 * 0.32; aw = r3.tlen(d, ADDR, fa, tr)
    r3.tdraw(d, (W - aw) / 2, L['logo_y'] + logo.height + 22, ADDR, fa, SUBC, tr); return im
def layerA(L, A):
    W, H = L['W'], L['H']; h1, h2, sub = A; fh = F(r3.SER, L['head_sz'], 400); fs = F(r3.SANS, L['sub_sz'], 400)
    lines = [x for x in (h1, h2) if x]
    def draw(d, col, sh):
        y = L['head_y']
        for ln in lines:
            tw = d.textlength(ln, font=fh); d.text(((W - tw) / 2, y), ln, font=fh, fill=col or CHAMP); y += L['lh']
        y += L['sub_gap']; tw = d.textlength(sub, font=fs); d.text(((W - tw) / 2, y), sub, font=fs, fill=col or SUBC)
    return shadowed(W, H, draw)
def layerB(L, B):
    W, H = L['W'], L['H']; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fs = F(r3.SANS, 32, 400); tw = d.textlength(B, font=fs); pw, ph = tw + 64, 66; x = (W - pw) / 2; y = L['B_y']
    d.rounded_rectangle([x, y, x + pw, y + ph], radius=ph // 2, fill=(10, 10, 10, 165))
    asc, desc = fs.getmetrics(); d.text(((W - tw) / 2, y + (ph - asc - desc) / 2 + 1), B, font=fs, fill=SUBC); return im
def button(L):
    W, H = L['W'], L['H']; BY, BH = L['btn_y'], 100
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fb = F(r3.SANS, 30, 500); cta = 'JETZT RESERVIEREN'; tr = 30 * 0.4; bw = round(r3.tlen(d, cta, fb, tr) + 2 * 78); bx = (W - bw) // 2
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([bx - 6, BY + 4, bx + bw + 6, BY + BH + 14], radius=BH // 2, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([bx, BY, bx + bw, BY + BH], radius=BH // 2, fill=GOLD); asc, desc = fb.getmetrics()
    r3.tdraw(d, bx + 78, BY + (BH - (asc + desc)) / 2 + 2, cta, fb, r3.BG + (255,), tr); return im
def endcard(L, E):
    W, H = L['W'], L['H']; h1, h2, sub = E; im = Image.new('RGBA', (W, H), (10, 10, 10, 155)); d = ImageDraw.Draw(im)
    lw = 360 if W == 1080 and H == 1920 else 320
    logo = r3.LOGO.resize((lw, round(r3.LOGO.height * lw / r3.LOGO.width)), Image.LANCZOS); im.alpha_composite(logo, ((W - lw) // 2, L['e_logo']))
    f = F(r3.SER, 112, 300); y = L['e_head']
    for ln in (h1, h2):
        tw = d.textlength(ln, font=f); d.text(((W - tw) / 2, y), ln, font=f, fill=CHAMP); y += 120
    fs = F(r3.SANS, 30, 300); tw = d.textlength(sub, font=fs); d.text(((W - tw) / 2, L['e_sub']), sub, font=fs, fill=SUBC)
    fa = F(r3.SANS, 21, 500); tra = 21 * 0.32; aw = r3.tlen(d, ADDR, fa, tra); r3.tdraw(d, (W - aw) / 2, L['e_addr'], ADDR, fa, SUBC, tra); return im

def timeline(v):
    per, off = BEDS[v['bed']]; t = 0.0; cuts = []
    for (n, s, b) in v['shots']:
        cuts.append((n, s, t, t + b * per)); t += b * per
    end_start = t; total = t + v['end_beats'] * per
    fr = lambda x: round(x * FPS)
    segs = []
    for i, (n, s, a, b) in enumerate(cuts):
        e = total if i == len(cuts) - 1 else b
        segs.append((n, s, fr(e) - fr(a)))
    return segs, fr(end_start) / FPS, fr(total) / FPS, off

def base(key, v):
    segs, es, total, off = timeline(v); ins = []; fc = []
    for i, (n, s, nf) in enumerate(segs):
        ins += ['-ss', f'{s:.3f}', '-t', f'{nf / FPS + 0.5:.3f}', '-i', src(n)]
        fc.append(f'[{i}:v]fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=end_frame={nf},setpts=PTS-STARTPTS,format=yuv420p[s{i}]')
    fc.append(''.join(f'[s{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0[v]')
    a_i = len(segs); ins += ['-ss', f'{off:.3f}', '-i', src(v['bed'])]
    fc.append(f'[{a_i}:a]atrim=0:{total},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.12,afade=t=out:st={total - 1.3:.2f}:d=1.3[a]')
    out = OUT + f'{key}_base.mov'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-c:a', 'pcm_s16le', '-t', f'{total}', out], check=True)
    return out, es, total

def compose(key, v, fmt, b, es, total):
    L = LAY[fmt]; W, H = L['W'], L['H']; P = OUT + f'{key}_{fmt}_'
    top(L).save(P + 'top.png'); layerA(L, v['A']).save(P + 'A.png'); layerB(L, v['B']).save(P + 'B.png')
    button(L).save(P + 'btn.png'); endcard(L, v['E']).save(P + 'end.png')
    a_end = min(4.3, es - 0.6)
    crop = f'crop={W}:{H}:0:{L["crop_y"]},' if H != 1920 else ''
    fc = (f"[0:v]{crop}format=yuv420p,split[v1][v2];"
          f"[v2]boxblur=28:3,format=rgba,fade=in:st={es:.2f}:d=0.6:alpha=1[bl];[v1][bl]overlay=0:0[b0];"
          f"[1:v]format=rgba,fade=out:st={es - 0.2:.2f}:d=0.5:alpha=1[tp];[b0][tp]overlay=0:0[b1];"
          f"[2:v]format=rgba,fade=out:st={a_end:.2f}:d=0.3:alpha=1[ha];[b1][ha]overlay=0:0[b2];"
          f"[3:v]format=rgba,fade=in:st={a_end + 0.2:.2f}:d=0.3:alpha=1,fade=out:st={es - 0.3:.2f}:d=0.3:alpha=1[hb];[b2][hb]overlay=0:0[b3];"
          f"[4:v]format=rgba,fade=in:st={es + 0.1:.2f}:d=0.5:alpha=1[ec];[b3][ec]overlay=0:0[b4];"
          f"[5:v]format=rgba,fade=in:st=0.4:d=0.3:alpha=1[bt];[b4][bt]overlay=0:0,format=yuv420p[v]")
    ins = ['-i', b] + sum([['-loop', '1', '-framerate', str(FPS), '-t', f'{total}', '-i', P + x] for x in ('top.png', 'A.png', 'B.png', 'end.png', 'btn.png')], [])
    out = OUT + f'SHIRO_{key}_{fmt}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[v]', '-map', '0:a',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{total}', '-movflags', '+faststart', out], check=True)
    return out

if __name__ == '__main__':
    only = sys.argv[1:]; info = {}
    for k, v in VIDEOS.items():
        if only and k not in only: continue
        b, es, total = base(k, v)
        for fmt in ('9x16', '4x5'): compose(k, v, fmt, b, es, total)
        info[k] = dict(endcard=es, total=total); print(k, info[k])
    json.dump(info, open(OUT + 'info.json', 'w'))
