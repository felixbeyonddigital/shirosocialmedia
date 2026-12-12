"""SHIRO Reels Runde 5 (12.12.2026): wie build6, aber Button hell mit Pfeil (hoher Kontrast),
Preis schon in den ersten Sekunden, staerkerer Verlauf hinter Logo und Hook-Text. Schnitt und Ton unveraendert."""
import sys, json
sys.path.insert(0, '/home/claude/work'); sys.path.insert(0, '/home/claude/work/reels6')
import build6 as b6, render_v6 as r6
from PIL import Image, ImageDraw
b6.OUT = '/home/claude/work/reels7/'
import os; os.makedirs(b6.OUT, exist_ok=True)
b6.VIDEOS['N1_Feuer'].update(A=('All you can enjoy.', None, 'Mittags 24,90 €  ·  Abends 44,40 € pro Person'), B='Jedes Gericht frisch an deinen Tisch.')
b6.VIDEOS['N2_Abend'].update(A=('Dein neuer', 'Lieblingsort.', 'Abends All you can enjoy  ·  44,40 €'), B='Moderne asiatische Küche in Salzburg.')
_grad = b6.grad
b6.grad = lambda W, H, y1, a0=0.86: _grad(W, H, round(y1 * 1.1), 0.93)
def button(L):
    W, H = L['W'], L['H']; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r6.button(d, im, 0, L['btn_y'] - 10, 'JETZT RESERVIEREN', 0.82, center_w=W); return im
b6.button = button
if __name__ == '__main__':
    for k, v in b6.VIDEOS.items():
        segs, es, total, off = b6.timeline(v)
        base = '/home/claude/work/reels6/out/' + f'{k}_base.mov'
        for fmt in ('9x16', '4x5'): b6.compose(k, v, fmt, base, es, total)
        print(k, es, total)
