import math
from PIL import Image,ImageDraw,ImageFilter,ImageChops
P='/home/user/Alima/everest_highlights_photo/'
src=Image.open(P+'01_Новый год.jpg').convert('RGB')
W,H=src.size;S=2
def make_bow(k):
    L=Image.new("RGBA",(900*S,700*S),(0,0,0,0));d=ImageDraw.Draw(L)
    bx,by=450*S,250*S;u=k*S
    RED=(200,24,40);MID=(160,14,30);DK=(110,8,20);HI=(245,110,115)
    def rot(cx,cy,rx,ry,a,fill):
        d.polygon([(cx+rx*math.cos(t)*math.cos(a)-ry*math.sin(t)*math.sin(a),cy+rx*math.cos(t)*math.sin(a)+ry*math.sin(t)*math.cos(a)) for t in [2*math.pi*i/90 for i in range(90)]],fill=fill)
    for sg in (-1,1):
        x0=bx+sg*12*u;y0=by+10*u;x1=bx+sg*95*u;y1=by+175*u;w=34*u
        d.polygon([(x0-w/2,y0),(x0+w/2,y0),(x1+w/2*sg+w/2,y1),(x1,y1-26*u),(x1-w/2*sg-w/2,y1)],fill=MID)
        d.line([(x0,y0),(x1,y1-30*u)],fill=RED,width=int(14*u))
    for sg in (-1,1):
        a=math.radians(-18*sg)
        rot(bx+sg*88*u,by-28*u,98*u,58*u,a,RED);rot(bx+sg*70*u,by-22*u,52*u,24*u,a,DK);rot(bx+sg*100*u,by-58*u,60*u,12*u,a,HI)
    d.rounded_rectangle((bx-30*u,by-45*u,bx+30*u,by+20*u),radius=18*u,fill=RED)
    d.rounded_rectangle((bx-16*u,by-38*u,bx+4*u,by-25*u),radius=6*u,fill=HI)
    return L.resize((900,700),Image.LANCZOS)
b=make_bow(0.85).rotate(12,resample=Image.BICUBIC,expand=True)
bb=b.getbbox();b=b.crop(bb)
x,y=262-b.width//2,(H-W)//2+215-b.height//2
sh=Image.new('L',(W,H),0);sh.paste(b.split()[3],(x+6,y+12));sh=sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*0.55))
out=Image.composite(Image.new('RGB',(W,H),(0,0,0)),src,sh);out.paste(b,(x,y),b)
out.save(P+'01_Новый год.jpg',quality=95)
# check circle
sq=out.crop((0,(H-W)//2,W,(H-W)//2+W)).resize((400,400),Image.LANCZOS)
m=Image.new('L',(400,400),0);ImageDraw.Draw(m).ellipse((0,0,399,399),fill=255)
c=Image.new('RGB',(420,420),'white');c.paste(sq,(10,10),m);c.save('ny_bow_check.png')
