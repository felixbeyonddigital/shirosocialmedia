"""SHIRO Runde 4 (12.12.2026): Statics mit Menschen im Bild (Meta: human presence), Premium-Linie wie render_v5."""
import sys; sys.path.insert(0, '/home/claude/work')
import render_v3 as r3, render_v5 as r5
M = '/mnt/user-data/uploads/BYND 4TB--SHIRO/模特艺术照Model-Fotos/'
OUT = '/home/claude/work/r4/'
MOT = [
 ('40_Lieblingsort', 'DSC08217.JPG', 'Dein neuer\nLieblingsort.', 'All you can enjoy · ab 24,90 € pro Person', dict(cx=0.45, cy=0.42, zoom=1.0), dict(cx=0.45, cy=0.40, zoom=1.0)),
 ('41_Teilen', 'DSC08137.JPG', 'Teilen. Probieren.\nGenießen.', 'Mittags 24,90 € · Abends 44,40 € pro Person', dict(cx=0.5, cy=0.42, zoom=1.0), dict(cx=0.5, cy=0.45, zoom=1.0)),
]
for key, f, head, sub, c45, c916 in MOT:
    a = r3.compose(M + f, OUT + f'SHIRO_{key}_4x5.jpg', 1440, 1800, c45, head, sub)
    b = r5.story(M + f, OUT + f'SHIRO_{key}_9x16.jpg', c916, head, sub)
    print(key, round(a['right']), round(b['right']), 1440 - b['side'], b['bottom'])
