exec(open('render.py').read().split('# Landscape 1920x1080')[0])
W,H=1080,800
C=Image.new('RGB',(W,H),BG)
sc=0.85
ph=photo.resize((int(1080*sc),int(800*sc)),Image.LANCZOS)
ox,oy=170,800-int(800*sc)
C.paste(ph,(ox,oy))
# fade: left edge of photo and bottom edge into background
m=Image.new('L',(W,H),255); md=ImageDraw.Draw(m)
md.rectangle([ox,oy,ox+ph.size[0],oy+ph.size[1]],fill=0)
im=m.load()
for x in range(ox,min(W,ox+ph.size[0])):
    ax=max(0,255-int(255*(x-ox)/260)) if x<ox+260 else 0
    for y in range(oy,oy+ph.size[1]):
        ay=0
        pass
        if y<oy+140: ay=max(ay,int(255*(oy+140-y)/140))
        im[x,y]=max(ax,ay)
C=Image.composite(Image.new('RGB',(W,H),BG),C,m)
d=ImageDraw.Draw(C)
cx=232
y=text_block(d,cx,135,0.52)
qr_block(C,d,cx,y+18,190,0.5)
C.save('SHIRO_Tablet_Gutschein_1080x800.jpg',quality=93)
