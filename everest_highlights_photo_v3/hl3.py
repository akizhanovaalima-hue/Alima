import math,random,os
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance,ImageChops
random.seed(7)
U='/root/.claude/uploads/9a8775fd-f073-510f-ba05-d786d4483dac/'
OUT='/home/user/Alima/everest_highlights_photo_v3';os.makedirs(OUT,exist_ok=True)
W,H=1080,1920;S=2;CY=H//2
def bg_graphic():
    w,h=W*S,H*S;g=Image.new('RGB',(w,h));d=ImageDraw.Draw(g)
    for r in range(int(h*0.75),0,-6):
        t=r/(h*0.75);c=tuple(int(a+(b-a)*t) for a,b in zip((120,18,34),(22,4,10)))
        d.ellipse((w/2-r,h/2-r,w/2+r,h/2+r),fill=c)
    # glitter
    gl=Image.new('L',(w,h),0);gd=ImageDraw.Draw(gl)
    for _ in range(9000):
        x,y=random.random()*w,random.random()*h;s=random.choice([1,1,2,2,3,4]);gd.ellipse((x,y,x+s,y+s),fill=random.randint(60,255))
    gl=gl.filter(ImageFilter.GaussianBlur(0.8))
    g=Image.composite(Image.new('RGB',(w,h),(255,215,140)),g,gl.point(lambda v:int(v*0.55)))
    return g
def star_pts(cx,cy,R,r,rot=0):
    return [(cx+(R if i%2==0 else r)*math.sin(rot+i*math.pi/5),cy-(R if i%2==0 else r)*math.cos(rot+i*math.pi/5)) for i in range(10)]
def gold_star(img,cx,cy,R,rot=0):
    d=ImageDraw.Draw(img);p=star_pts(cx,cy,R,R*0.45,rot)
    sh=Image.new('L',img.size,0);ImageDraw.Draw(sh).polygon([(x+R*0.06,y+R*0.1) for x,y in p],fill=200)
    img.paste((10,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(R*0.12)))
    light=(255,236,180);dark=(150,100,40);mid1=(232,190,105);mid2=(190,140,60)
    for i in range(10):
        a,b=p[i],p[(i+1)%10]
        ang=math.atan2((a[1]+b[1])/2-cy,(a[0]+b[0])/2-cx)
        lit=(math.cos(ang+2.3)+1)/2  # light from top-left
        base=[light,mid1][i%2] if lit>0.5 else [mid2,dark][i%2]
        k=0.75+0.25*lit;col=tuple(min(255,int(c*k)) for c in base)
        d.polygon([(cx,cy),a,b],fill=col)
def bow(img,bx,by,k):
    lay=Image.new('RGBA',img.size,(0,0,0,0));d=ImageDraw.Draw(lay);u=k*S
    RED=(205,26,42);MID=(160,14,30);DK=(110,8,20);HI=(248,120,125)
    def rot(cx,cy,rx,ry,a,fill):
        d.polygon([(cx+rx*math.cos(t)*math.cos(a)-ry*math.sin(t)*math.sin(a),cy+rx*math.cos(t)*math.sin(a)+ry*math.sin(t)*math.cos(a)) for t in [2*math.pi*i/90 for i in range(90)]],fill=fill)
    for sg in (-1,1):
        x0=bx+sg*12*u;y0=by+10*u;x1=bx+sg*95*u;y1=by+175*u;w=34*u
        d.polygon([(x0-w/2,y0),(x0+w/2,y0),(x1+w/2*sg+w/2,y1),(x1,y1-26*u),(x1-w/2*sg-w/2,y1)],fill=MID)
        d.line([(x0,y0),(x1,y1-30*u)],fill=RED,width=int(14*u))
    for sg in (-1,1):
        a=math.radians(-18*sg);rot(bx+sg*88*u,by-28*u,98*u,58*u,a,RED);rot(bx+sg*70*u,by-22*u,52*u,24*u,a,DK);rot(bx+sg*100*u,by-58*u,60*u,12*u,a,HI)
    d.rounded_rectangle((bx-30*u,by-45*u,bx+30*u,by+20*u),radius=18*u,fill=RED)
    d.rounded_rectangle((bx-16*u,by-38*u,bx+4*u,by-25*u),radius=6*u,fill=HI)
    sh=lay.split()[3].filter(ImageFilter.GaussianBlur(10*S)).point(lambda v:int(v*0.5))
    img.paste((0,0,0),(0,8*S),sh);img.paste(lay,(0,0),lay)
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from logo import make_logo
def gold_v(size):
    w,h=size;g=Image.new('RGB',size);d=ImageDraw.Draw(g)
    for y in range(h):
        t=y/max(h-1,1);a,b,u=((250,228,170),(205,160,85),t/0.55) if t<0.55 else ((205,160,85),(160,112,48),(t-0.55)/0.45)
        d.line((0,y,w,y),fill=tuple(int(a[i]+(b[i]-a[i])*u) for i in range(3)))
    return g
def compose(bg,lay,k=0.74,up=95):
    w,h=bg.size;nl=lay.resize((int(w*k),int(h*k)),Image.LANCZOS)
    out=bg.copy();out.paste(nl,((w-nl.width)//2,(h-nl.height)//2-up*S),nl)
    m=make_logo(frame=False,U=6);lw=400*S;m=m.resize((lw,int(m.height*lw/m.width)),Image.LANCZOS)
    x,y=(w-lw)//2,h//2+275*S
    sh=Image.new('L',(w,h),0);sh.paste(m,(x+3*S,y+5*S));out.paste((15,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(6*S)).point(lambda v:int(v*0.7)))
    full=Image.new('L',(w,h),0);full.paste(m,(x,y));out.paste(gold_v((w,h)),(0,0),full)
    return out
def fin(big,name):
    big.resize((W,H),Image.LANCZOS).save(f'{OUT}/{name}.png')
# Отзывы: 5 stars like Dariya, gold on burgundy
g=bg_graphic();cx,cy=W*S/2,CY*S
bgsave=g;g=Image.new('RGBA',bgsave.size,(0,0,0,0))
for (dx,dy,R,rt) in [(0,-40,230,0),(-300,-170,150,-0.25),(300,-170,150,0.25),(-250,220,170,-0.15),(260,230,160,0.2)]:
    gold_star(g,cx+dx*S,cy+dy*S,R*S,rt)
fin(compose(bgsave,g),'06_Отзывы')
# Новый год: gold faceted tree + star + red bow
bgsave=bg_graphic();g=Image.new('RGBA',bgsave.size,(0,0,0,0));d=ImageDraw.Draw(g)
tiers=[(-250,170,330),(-40,250,430),(190,330,520)]  # (top dy, height, half-width)
for i,(ty,hh,hw) in enumerate([(-300,260,190),(-130,300,280),(60,330,370)]):
    top=(cx,cy+ty*S);bl=(cx-hw*S,cy+(ty+hh)*S);br=(cx+hw*S,cy+(ty+hh)*S);mid=(cx,cy+(ty+hh)*S)
    sh=Image.new('L',g.size,0);ImageDraw.Draw(sh).polygon([(x+14*S,y+22*S) for x,y in (top,bl,br)],fill=170)
    g.paste((10,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(18*S)))
    d.polygon([top,bl,mid],fill=(240,205,130));d.polygon([top,mid,br],fill=(176,126,52))
d.rectangle((cx-45*S,cy+390*S,cx+45*S,cy+470*S),fill=(120,80,35))
for (bxx,byy) in [(-90,-40),(120,120),(-170,200),(60,330),(220,330),(-260,360)]:
    d.ellipse((cx+bxx*S-24*S,cy+byy*S-24*S,cx+bxx*S+24*S,cy+byy*S+24*S),fill=(200,25,40));d.ellipse((cx+bxx*S-12*S,cy+byy*S-16*S,cx+bxx*S-2*S,cy+byy*S-6*S),fill=(250,150,150))
gold_star(g,cx,cy-330*S,95*S)
bow(g,cx,cy+395*S,0.62)
fin(compose(bgsave,g),'01_Новый год')
# photos
items=[('02_Блюда','395dbdb7',(800,1420,1150)),
('03_Наш зал','d077da05',(700,1200,1350)),
('04_Контакты','51f081b5',(700,960,1000)),
('05_Гости','f4259739',(720,1350,1250)),
('07_Цены','07f05a41',(740,1330,1050))]
for name,src,(x,y,s) in items:
    im=Image.open(U+src+'-image.jpg').convert('RGB')
    sq=im.crop((x-s//2,y-s//2,x+s//2,y+s//2)).filter(ImageFilter.MedianFilter(3)).resize((W,W),Image.LANCZOS)
    sq=sq.filter(ImageFilter.UnsharpMask(2,60,3))
    bg=im.resize((W,int(im.height*W/im.width))).resize((W,H)).filter(ImageFilter.GaussianBlur(40));bg=ImageEnhance.Brightness(bg).enhance(0.55)
    c=bg.copy();c.paste(sq,(0,(H-W)//2));c.save(f'{OUT}/{name}.png')
# preview
from PIL import ImageFont
names=['01_Новый год','02_Блюда','03_Наш зал','04_Контакты','05_Гости','06_Отзывы','07_Цены']
r=220;P=Image.new('RGB',(len(names)*270+40,360),'white');d=ImageDraw.Draw(P);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',30)
for i,n in enumerate(names):
    im=Image.open(f'{OUT}/{n}.png').crop((0,(H-W)//2,W,(H-W)//2+W)).resize((r,r),Image.LANCZOS)
    m=Image.new('L',(r,r),0);ImageDraw.Draw(m).ellipse((0,0,r-1,r-1),fill=255);x=40+i*270
    d.ellipse((x-8,22,x+r+8,38+r),outline=(200,200,200),width=3);P.paste(im,(x,30),m)
    lab=n[3:];tw=d.textlength(lab,font=f);d.text((x+r/2-tw/2,280),lab,fill='black',font=f)
P.save(f'{OUT}/00_preview.jpg',quality=92)
# Контакты: gold faceted map pin
bgsave=bg_graphic();g=Image.new('RGBA',bgsave.size,(0,0,0,0));d=ImageDraw.Draw(g)
R=200*S;px,py=cx,cy-120*S;dist=2.4*R;tip=(px,py+dist)
th=math.acos(R/dist)
# ground rings
for i,(rx,ry,wd) in enumerate([(300,70,6),(200,46,7),(110,24,8)]):
    d.ellipse((tip[0]-rx*S,tip[1]-ry*S,tip[0]+rx*S,tip[1]+ry*S),outline=(225,180,100,255-i*0) if i else (190,140,70,200),width=wd*S)
# shadow
sh=Image.new('L',g.size,0);sd=ImageDraw.Draw(sh)
def pin_poly(ox,oy):
    pts=[]
    a0=math.pi/2-th;a1=math.pi/2+th  # angles (y down) of tangent points measured from +x
    n=120
    for i in range(n+1):
        a=a1+(2*math.pi-(a1-a0))*i/n
        pts.append((ox+R*math.cos(a),oy+R*math.sin(a)))
    pts.append((ox,oy+dist));return pts
sd.polygon([(x+16*S,y+24*S) for x,y in pin_poly(px,py)],fill=180)
g.paste((10,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(20*S)))
poly=pin_poly(px,py)
left=[p for p in poly if p[0]<=px+0.5]+[(px,py+dist),(px,py-R)]
mask_l=Image.new('L',g.size,0);ImageDraw.Draw(mask_l).polygon(poly,fill=255)
half=Image.new('L',g.size,0);ImageDraw.Draw(half).rectangle((0,0,px,g.size[1]),fill=255)
from PIL import ImageChops as IC
ml=IC.multiply(mask_l,half);mr=IC.subtract(mask_l,half)
g.paste((242,208,135),(0,0),ml);g.paste((178,128,55),(0,0),mr)
# top highlight facet
hl=Image.new('L',g.size,0);ImageDraw.Draw(hl).pieslice((px-R,py-R,px+R,py+R),200,265,fill=90)
g.paste((255,240,200),(0,0),IC.multiply(hl,mask_l))
# hole
hr=0.42*R
d.ellipse((px-hr,py-hr,px+hr,py+hr),fill=(70,10,20))
d.pieslice((px-hr,py-hr,px+hr,py+hr),180,360,fill=(45,6,14))
fin(compose(bgsave,g),'04_Контакты')
