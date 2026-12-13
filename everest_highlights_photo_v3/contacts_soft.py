import math
exec(open('contacts_alt.py').read().split("a=icon_cover(handset")[0])
def soft_gold(size):
    w,h=size;g=Image.new('RGB',(w//4,h//4));px=g.load()
    for y in range(h//4):
        for x in range(w//4):
            t=min(1,max(0,((x/(w/4))+(y/(h/4)))/2));a,b=(255,240,200),(212,168,96);px[x,y]=tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
    return g.resize(size,Image.BILINEAR)
def soft_cover(draw_fn,name):
    bg=bg_graphic();w,h=bg.size
    m=Image.new('L',(w,h),0);draw_fn(ImageDraw.Draw(m),w/2,h/2)
    bb=m.getbbox();fill=Image.new('RGB',(w,h));fill.paste(soft_gold((bb[2]-bb[0],bb[3]-bb[1])),(bb[0],bb[1]))
    lay=Image.new('RGBA',(w,h),(0,0,0,0))
    glow=m.filter(ImageFilter.GaussianBlur(26*S)).point(lambda v:int(v*0.45))
    lay.paste((255,205,130),(0,0),glow)
    lay.paste((20,0,5),(0,0),ImageChops.offset(m,5*S,8*S).filter(ImageFilter.GaussianBlur(10*S)).point(lambda v:int(v*0.35)))
    lay.paste(fill,(0,0),m)
    out=compose(bg,lay);out.resize((W,H),Image.LANCZOS).save(f'{OUT}/{name}.png');return out
def thin_phone(d,cx,cy,R,wd,pad,plen):
    d.arc((cx-R,cy-R,cx+R,cy+R),62,208,fill=255,width=int(wd))
    for ang in (62,208):
        a=math.radians(ang);x0=cx+(R-wd/2)*math.cos(a);y0=cy+(R-wd/2)*math.sin(a)
        x1=cx+(R-wd/2-plen)*math.cos(a);y1=cy+(R-wd/2-plen)*math.sin(a)
        d.line((x0,y0,x1,y1),fill=255,width=int(pad))
        for (x,y) in ((x0,y0),(x1,y1)): d.ellipse((x-pad/2,y-pad/2,x+pad/2,y+pad/2),fill=255)
def bubble_soft(d,cx,cy):
    cy-=70*S;r=255*S;t=22*S
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255)
    d.polygon([(cx-190*S,cy+150*S),(cx-275*S,cy+285*S),(cx-95*S,cy+225*S)],fill=255)
    r2=r-t;d.ellipse((cx-r2,cy-r2,cx+r2,cy+r2),fill=0)
    d.polygon([(cx-178*S,cy+150*S),(cx-238*S,cy+250*S),(cx-108*S,cy+205*S)],fill=0)
    thin_phone(d,cx+30*S,cy-30*S,150*S,30*S,52*S,36*S)
soft_cover(bubble_soft,'04_Контакты')
im=Image.open(OUT+'/04_Контакты.png');sq=im.crop((0,(H-W)//2,W,(H-W)//2+W)).resize((460,460),Image.LANCZOS)
m=Image.new('L',(460,460),0);ImageDraw.Draw(m).ellipse((0,0,459,459),fill=255);P=Image.new('RGB',(500,500),'white');P.paste(sq,(20,20),m);P.save('soft_check.png')
