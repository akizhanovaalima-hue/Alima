import random
src=open('rc_umra2.py').read().replace("cover(im,'','','/home/user/Alima/everest_reels_covers/rc_umra2.jpg')","")
exec(src)
from PIL import ImageChops,ImageEnhance,ImageFilter,ImageDraw,Image
random.seed(5)
im=im.resize((1080,1920),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(1.6,45,2))
sharp=im
# warm gold grade
r,g,b=im.split();r=r.point(lambda v:min(255,int(v*1.05+6)));b=b.point(lambda v:int(v*0.9));im=Image.merge('RGB',(r,g,b))
im=ImageEnhance.Contrast(im).enhance(1.06)
# bloom (dreamy glow)
hl=im.point(lambda v:max(0,(v-150))*2).filter(ImageFilter.GaussianBlur(28))
im=ImageChops.screen(im,ImageEnhance.Brightness(hl).enhance(0.55))
soft=im.filter(ImageFilter.GaussianBlur(6));im=Image.blend(im,ImageChops.screen(im,soft),0.18)
# dreamy edge blur, sharp centre
rm=Image.new('L',(1080,1920),0);ImageDraw.Draw(rm).ellipse((40,300,1040,1700),fill=255);rm=rm.filter(ImageFilter.GaussianBlur(160))
im=Image.composite(im,im.filter(ImageFilter.GaussianBlur(7)),rm)
# vignette
v=Image.new('L',(1080,1920),0);vd=ImageDraw.Draw(v);vd.ellipse((-260,-160,1340,2080),fill=255);v=v.filter(ImageFilter.GaussianBlur(220))
im=Image.composite(im,Image.new('RGB',im.size,(25,12,5)),v.point(lambda x:int(225+x*30/255)))
# gold bokeh sparkles at edges
lay=Image.new('L',im.size,0);ld=ImageDraw.Draw(lay)
for _ in range(26):
    x=random.choice([random.uniform(20,200),random.uniform(880,1060)]);y=random.uniform(100,1850)
    rr=random.uniform(10,26);ld.ellipse((x-rr,y-rr,x+rr,y+rr),fill=random.randint(90,160))
for _ in range(18):
    x=random.choice([random.uniform(20,220),random.uniform(860,1060)]);y=random.uniform(80,1850);L=random.uniform(14,34)
    ld.line((x-L,y,x+L,y),fill=255,width=2);ld.line((x,y-L,x,y+L),fill=255,width=2);ld.ellipse((x-3,y-3,x+3,y+3),fill=255)
lay=lay.filter(ImageFilter.GaussianBlur(1.6))
im=ImageChops.screen(im,Image.merge('RGB',[lay.point(lambda v:int(v*k)) for k in (1.0,0.8,0.45)]))
# fine grain
n=Image.effect_noise((1080,1920),12).point(lambda v:v-128 if v>128 else 0)
im=ImageChops.add(im,Image.merge('RGB',(n,n,n)),scale=2.2)
im=im.point(lambda v:int(255*(v/255)**0.78));im=ImageEnhance.Brightness(im).enhance(1.12);im=ImageEnhance.Color(im).enhance(1.15)
cover(im,'','','/home/user/Alima/everest_reels_covers/rc_umra2_effect.jpg')
