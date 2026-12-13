exec(open('contacts_soft.py').read().split("soft_cover(bubble_soft")[0])
from PIL import ImageFont
T=22*S
def o_phone(d,cx,cy):
    thin_phone(d,cx+70*S,cy-140*S,250*S,34*S,78*S,58*S)
def o_pin(d,cx,cy):
    cy-=120*S;R=150*S;dist=2.3*R;th=math.acos(R/dist)
    def poly(R0,ox,oy,dd):
        a0=math.pi/2-th;a1=math.pi/2+th;pts=[(ox+R0*math.cos(a1+(2*math.pi-(a1-a0))*i/120),oy+R0*math.sin(a1+(2*math.pi-(a1-a0))*i/120)) for i in range(121)];pts.append((ox,oy+dd));return pts
    d.polygon(poly(R,cx,cy,dist),fill=255);d.polygon(poly(R-T,cx,cy,dist-T*2.6),fill=0)
    r=55*S;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255);r-=T;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=0)
    d.ellipse((cx-150*S,cy+dist+18*S,cx+150*S,cy+dist+58*S),outline=255,width=int(T*0.8))
def o_smart(d,cx,cy):
    cy-=70*S;w2,h2=150*S,260*S
    d.rounded_rectangle((cx-w2,cy-h2,cx+w2,cy+h2),radius=45*S,fill=255);d.rounded_rectangle((cx-w2+T,cy-h2+T,cx+w2-T,cy+h2-T),radius=30*S,fill=0)
    d.rounded_rectangle((cx-45*S,cy-h2+40*S,cx+45*S,cy-h2+52*S),radius=6*S,fill=255)
    d.ellipse((cx-22*S,cy+h2-75*S,cx+22*S,cy+h2-31*S),outline=255,width=int(T*0.7))
    thin_phone(d,cx+15*S,cy-25*S,80*S,20*S,34*S,22*S)
def o_mail(d,cx,cy):
    cy-=70*S;w2,h2=260*S,180*S
    d.rounded_rectangle((cx-w2,cy-h2,cx+w2,cy+h2),radius=30*S,fill=255);d.rounded_rectangle((cx-w2+T,cy-h2+T,cx+w2-T,cy+h2-T),radius=18*S,fill=0)
    d.line((cx-w2+30*S,cy-h2+35*S,cx,cy+25*S,cx+w2-30*S,cy-h2+35*S),fill=255,width=T,joint='curve')
names=[('o_phone','1'),('o_pin','2'),('o_smart','3'),('o_mail','4')]
P=Image.new('RGB',(1960,540),'white');dd=ImageDraw.Draw(P);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
for i,(fn,lab) in enumerate(names):
    im=soft_cover(globals()[fn],'opt'+lab).resize((W,H));sq=im.crop((0,(H-W)//2,W,(H-W)//2+W)).resize((440,440),Image.LANCZOS)
    m=Image.new('L',(440,440),0);ImageDraw.Draw(m).ellipse((0,0,439,439),fill=255);P.paste(sq,(30+i*480,20),m);dd.text((30+i*480+205,475),lab,fill='black',font=f)
P.save(OUT+'/contacts_options.jpg',quality=92)
