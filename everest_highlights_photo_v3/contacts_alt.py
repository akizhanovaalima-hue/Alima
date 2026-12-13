import math
exec(open('hl3.py').read().split('# Отзывы: 5 stars')[0])  # load helpers only
random.seed(11)
def diag_gold(size):
    w,h=size;g=Image.new('RGB',(w//4,h//4));px=g.load()
    for y in range(h//4):
        for x in range(w//4):
            t=min(1,max(0,((x/(w/4))+(y/(h/4)))/2));t=(t-0.25)/0.5;t=min(1,max(0,t))
            a,b=(252,230,170),(160,108,42);px[x,y]=tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
    return g.resize(size,Image.BILINEAR)
def icon_cover(draw_fn,name):
    bg=bg_graphic();w,h=bg.size
    m=Image.new('L',(w,h),0);draw_fn(ImageDraw.Draw(m),w/2,h/2)
    bb=m.getbbox();gl=diag_gold((bb[2]-bb[0],bb[3]-bb[1]))
    fill=Image.new('RGB',(w,h));fill.paste(gl,(bb[0],bb[1]))
    lay=Image.new('RGBA',(w,h),(0,0,0,0))
    lay.paste((10,0,0),(0,0),ImageChops.offset(m,16*S,24*S).filter(ImageFilter.GaussianBlur(20*S)).point(lambda v:int(v*0.7)))
    lay.paste(fill,(0,0),m)
    # inner bevel highlight
    edge=ImageChops.subtract(m,ImageChops.offset(m,6*S,8*S)).filter(ImageFilter.GaussianBlur(2*S))
    lay.paste((255,246,215),(0,0),edge.point(lambda v:int(v*0.8)))
    out=compose(bg,lay);out.resize((W,H),Image.LANCZOS).save(f'{OUT}/{name}.png');return out
def phone_shape(d,cx,cy,R,wd,pad,plen):
    d.arc((cx-R,cy-R,cx+R,cy+R),60,210,fill=255,width=int(wd))
    for ang in (60,210):
        a=math.radians(ang);x0=cx+(R-wd/2)*math.cos(a);y0=cy+(R-wd/2)*math.sin(a)
        x1=cx+(R-wd/2-plen)*math.cos(a);y1=cy+(R-wd/2-plen)*math.sin(a)
        d.line((x0,y0,x1,y1),fill=255,width=int(pad))
        for (x,y) in ((x0,y0),(x1,y1)): d.ellipse((x-pad/2,y-pad/2,x+pad/2,y+pad/2),fill=255)
def handset(d,cx,cy):
    phone_shape(d,cx+60*S,cy-130*S,300*S,105*S,150*S,90*S)
def bubble(d,cx,cy):
    cy-=70*S;w2,h2=290*S,215*S
    d.rounded_rectangle((cx-w2,cy-h2,cx+w2,cy+h2),radius=110*S,fill=255)
    d.polygon([(cx-170*S,cy+h2-40*S),(cx-230*S,cy+h2+120*S),(cx-40*S,cy+h2-5*S)],fill=255)
    for dx in (-140,0,140): d.ellipse((cx+dx*S-42*S,cy-42*S,cx+dx*S+42*S,cy+42*S),fill=0)
def bubble_phone(d,cx,cy):
    cy-=70*S;r=270*S
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255)
    d.polygon([(cx-200*S,cy+150*S),(cx-290*S,cy+300*S),(cx-80*S,cy+240*S)],fill=255)
    r2=215*S;d.ellipse((cx-r2,cy-r2,cx+r2,cy+r2),fill=0)
    phone_shape(d,cx+35*S,cy-35*S,165*S,58*S,82*S,45*S)
a=icon_cover(handset,'alt_A_телефон');b=icon_cover(bubble,'alt_B_сообщение');c2=icon_cover(bubble_phone,'alt_C_whatsapp')
P=Image.new('RGB',(1500,540),'white');dd=ImageDraw.Draw(P);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',34) if False else None
from PIL import ImageFont;f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
for i,(im,lab) in enumerate([(a,'A'),(b,'B'),(c2,'C')]):
    im=im.resize((W,H));sq=im.crop((0,(H-W)//2,W,(H-W)//2+W)).resize((440,440),Image.LANCZOS)
    m=Image.new('L',(440,440),0);ImageDraw.Draw(m).ellipse((0,0,439,439),fill=255);P.paste(sq,(30+i*490,20),m)
    dd.text((30+i*490+205,475),lab,fill='black',font=f)
P.save(OUT+'/contacts_variants.jpg',quality=92)
