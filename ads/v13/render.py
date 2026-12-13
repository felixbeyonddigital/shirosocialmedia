import segno, io
from PIL import Image, ImageDraw, ImageFont, ImageFilter
URL="https://shiro-restaurant.at/gutschein/?utm_source=restaurant&utm_medium=tablet&utm_campaign=gutscheine-2026"
F="/home/claude/fonts/"
def serif(sz,w=400):
    f=ImageFont.truetype(F+"CormorantGaramond-Italic%5Bwght%5D.ttf",sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def sans(sz,w=400):
    f=ImageFont.truetype(F+"Sora%5Bwght%5D.ttf",sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
CREAM=(240,235,224); CHAMP=(201,189,166); INK=(20,19,17); GREY=(181,176,162); BG=(12,11,10)
photo=Image.open('/mnt/user-data/uploads/7f46f76d-image.png').convert('RGB')

def qr_img(px):
    q=segno.make(URL,error="m")
    b=io.BytesIO(); q.save(b,kind='png',scale=20,border=0,dark=INK,light=CREAM)
    im=Image.open(b).convert('RGB').resize((px,px),Image.NEAREST)
    pad=int(px*0.08)
    tile=Image.new('RGB',(px+2*pad,px+2*pad),CREAM); tile.paste(im,(pad,pad))
    m=Image.new('L',tile.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,tile.size[0]-1,tile.size[1]-1],radius=int(px*0.06),fill=255)
    return tile,m,q.version

def spaced(d,xy,text,font,fill,track,anchor_center=None):
    x,y=xy
    w=sum(d.textlength(c,font=font) for c in text)+track*(len(text)-1)
    if anchor_center is not None: x=anchor_center-w/2
    for c in text:
        d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+track
    return w

def text_block(d,cx,y,s,center=True):
    # kicker
    spaced(d,(0,y),"AB SOFORT ONLINE",sans(int(30*s),500),CHAMP,int(9*s),anchor_center=cx); y+=int(80*s)
    for line in ["Gutscheine","zum Verschenken."]:
        f=serif(int(104*s),400); w=d.textlength(line,font=f); d.text((cx-w/2,y),line,font=f,fill=CREAM); y+=int(112*s)
    y+=int(22*s)
    d.line([(cx-int(40*s),y),(cx+int(40*s),y)],fill=CHAMP,width=max(2,int(3*s))); y+=int(42*s)
    f=sans(int(36*s),300)
    for line in ["Betrag frei wählbar ab 50 €.","Sofort per E-Mail oder zum Ausdrucken."]:
        w=d.textlength(line,font=f); d.text((cx-w/2,y),line,font=f,fill=GREY); y+=int(52*s)
    return y

def qr_block(base,d,cx,y,qpx,s):
    tile,m,ver=qr_img(qpx)
    base.paste(tile,(int(cx-tile.size[0]/2),int(y)),m); y+=tile.size[1]+int(34*s)
    spaced(d,(0,y),"QR-CODE SCANNEN UND GUTSCHEIN KAUFEN",sans(int(26*s),600),CREAM,int(5*s),anchor_center=cx); y+=int(50*s)
    f=sans(int(24*s),300); t="shiro-restaurant.at/gutschein"; w=d.textlength(t,font=f); d.text((cx-w/2,y),t,font=f,fill=GREY)
    return ver

# Landscape 1920x1080
W,H=1920,1080
L=Image.new('RGB',(W,H),BG)
ph=photo.resize((int(1080*H/800),H),Image.LANCZOS)   # 1458x1080
L.paste(ph,(W-ph.size[0],0))
# fade photo into left panel
grad=Image.new('L',(W,H),0); gd=ImageDraw.Draw(grad)
x0=W-ph.size[0]; fadew=520
for x in range(W):
    a=255 if x<x0 else max(0,255-int(255*(x-x0)/fadew)) if x<x0+fadew else 0
    gd.line([(x,0),(x,H)],fill=a)
L=Image.composite(Image.new('RGB',(W,H),BG),L,grad)
d=ImageDraw.Draw(L)
cxL=480
y=text_block(d,cxL,150,0.85)
ver=qr_block(L,d,cxL,y+30,230,0.9)
# QR placed beside? check overflow
L.save('/home/claude/work/tablet/SHIRO_Tablet_Gutschein_1920x1080.jpg',quality=93)

# Portrait 1080x1920
W,H=1080,1920
P=Image.new('RGB',(W,H),BG)
ph=photo.resize((1080,800),Image.LANCZOS)
P.paste(ph,(0,0))
m=Image.new('L',(W,H),0); md=ImageDraw.Draw(m)
for yy in range(560,800): md.line([(0,yy),(W,yy)],fill=int(255*(yy-560)/240))
md.rectangle([0,800,W,H],fill=255)
P=Image.composite(Image.new('RGB',(W,H),BG),P,m)
d=ImageDraw.Draw(P)
y=text_block(d,540,890,0.85)
qr_block(P,d,540,y+50,290,1.0)
P.save('/home/claude/work/tablet/SHIRO_Tablet_Gutschein_1080x1920.jpg',quality=93)
print('qr version',ver)
