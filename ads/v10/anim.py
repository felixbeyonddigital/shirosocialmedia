"""9:16-Animation: langsamer Zoom aufs Foto, Balken laeuft 0,4 bis 1,6 s auf 94 % und bleibt stehen. 8 s, Ton aus Clip 18."""
import sys; sys.path.insert(0, '/home/claude/work/silvester'); sys.path.insert(0, '/home/claude/work')
import sil, render_v3 as r3, subprocess, os
from PIL import Image
W, H, FPS, DUR = 1080, 1920, 25, 8.0
sil.L916['grad'] = [(0, .92), (760, .86), (1020, .45), (1300, 0), (1700, .6), (1920, .8)]
big = r3.cover(sil.SRC, int(W * 1.08), int(H * 1.08), cx=0.52, cy=0.66, zoom=1.12).convert('RGBA')
os.makedirs('fr', exist_ok=True)
n = int(DUR * FPS)
for i in range(n):
    t = i / FPS; z = 1.08 - 0.08 * (t / DUR)          # 1.08 -> 1.00, rauszoomen
    cw, ch = W * z / 1.08 * 1.08, H * z / 1.08 * 1.08
    s = 1.08 / z; pw, ph = round(big.width / s), round(big.height / s)
    im = big.resize((pw, ph), Image.BILINEAR); x0 = (pw - W) // 2; y0 = (ph - H) // 2
    photo = im.crop((x0, y0, x0 + W, y0 + H))
    e = min(1, max(0, (t - 0.2) / 1.0)); frac = 1 - (1 - e) ** 3
    sil.layout(W, H, sil.L916, frac, photo).convert('RGB').save(f'fr/{i:04d}.jpg', quality=92)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', 'fr/%04d.jpg', '-ss', '2.0', '-i', '/mnt/user-data/uploads/Videos ohne Logo/18 - HD 1080p.mov',
                '-map', '0:v', '-map', '1:a', '-af', f'atrim=0:{DUR},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={DUR-1.2}:d=1.2',
                '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(DUR),
                '-movflags', '+faststart', 'SHIRO_Silvester_9x16.mp4'], check=True)
