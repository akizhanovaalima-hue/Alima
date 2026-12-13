import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageEnhance
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from logo import make_logo
U='/root/.claude/uploads/9a8775fd-f073-510f-ba05-d786d4483dac/'
from fontTools.ttLib import TTFont
def fam(base,w):
    out=[]
    for sub in ['latin','cyrillic','cyrillic-ext']:
        p=f'fonts/{base}-{sub}-{w}.ttf';out.append((p,set(TTFont(p).getBestCmap())))
    return out
SERIF=fam('cormorant-garamond','600');SANS=fam('montserrat','500')
def draw_text(d,y,text,famly,size,track=0,fill=255):
    fs=[(ImageFont.truetype(p,size),c) for p,c in famly]
    def pick(ch):
        for f,c in fs:
            if ord(ch) in c: return f
        return fs[0][0]
    tw=sum(d.textlength(ch,font=pick(ch))+track for ch in text)-track
    x=(W-tw)/2
    for ch in text:
        f=pick(ch);d.text((x,y),ch,font=f,fill=fill);x+=d.textlength(ch,font=f)+track
W,H=1080,1920
def gold(size):
    w,h=size;g=Image.new("RGB",size);d=ImageDraw.Draw(g)
    for y in range(h):
        t=y/max(h-1,1);a,b,u=((246,222,160),(200,156,82),t/0.55) if t<0.55 else ((200,156,82),(150,105,45),(t-0.55)/0.45)
        d.line((0,y,w,y),fill=tuple(int(a[i]+(b[i]-a[i])*u) for i in range(3)))
    return g
def cover(src,title,sub,out):
    im=Image.open(U+src+'-image.jpg').convert('RGB')
    im=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS).crop((0,0,W,H)) if im.height*W/im.width>=H else im.resize((W,H))
    im=ImageEnhance.Contrast(im).enhance(1.05)
    # gradients top & bottom for legibility
    sh=Image.new('L',(W,H),0);d=ImageDraw.Draw(sh)
    for y in range(H):
        a=0
        if y<620: a=int(170*(1-y/620)**1.4)
        if y>950: a=max(a,int(235*min(1,((y-950)/700))**1.1))
        d.line((0,y,W,y),fill=a)
    im=Image.composite(Image.new('RGB',(W,H),(12,8,4)),im,sh)
    # logo top (inside 3:4 safe zone: y 240..1680)
    m=make_logo(frame=False,U=3)
    s=440/m.width;m=m.resize((440,int(m.height*s)),Image.LANCZOS)
    lx,ly=(W-m.width)//2,300
    glow=Image.new('L',(W,H),0);glow.paste(m,(lx,ly));glow=glow.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(min(255,v*0.9)))
    im=Image.composite(Image.new('RGB',(W,H),(0,0,0)),im,glow)
    full=Image.new('L',(W,H),0);full.paste(m,(lx,ly))
    im=Image.composite(gold((W,H)),im,full)
    # title
    tm=Image.new('L',(W,H),0);td=ImageDraw.Draw(tm)
    draw_text(td,1290,title,SERIF,120,track=6)
    td.line((W/2-150,1452,W/2+150,1452),fill=220,width=2)
    draw_text(td,1480,sub,SANS,34,track=7)
    shd=tm.filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(v*0.7))
    im=Image.composite(Image.new('RGB',(W,H),(0,0,0)),im,shd)
    im=Image.composite(gold((W,H)),im,tm)
    im.save(out,quality=95);return im
a=cover('51f081b5','Біз туралы','САЛТАНАТ САРАЙЫ','rc_facade.jpg')
b=cover('7dff56d2','Банкет залы','ТОЙ · МЕРЕКЕ · КОРПОРАТИВ','rc_zal.jpg')
c=cover('07f05a41','Мәзір','БАНКЕТТІК ДАСТАРХАН','rc_menu.jpg')
# preview: full + grid crops 3:4
P=Image.new('RGB',(W+3*362+60,H),(255,255,255));P.paste(b,(0,0))
for i,x in enumerate([a,b,c]):
    g=x.crop((0,240,W,1680)).resize((360,480),Image.LANCZOS);P.paste(g,(W+30+i*362,300))
d=ImageDraw.Draw(P);d.text((W+30,250),"Так в сетке профиля (3:4):",fill=(0,0,0),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28))
P.save('rc_preview.jpg',quality=90)
