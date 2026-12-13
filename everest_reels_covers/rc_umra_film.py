import random
src=open('rc_umra2.py').read().replace("cover(im,'','','/home/user/Alima/everest_reels_covers/rc_umra2.jpg')","")
exec(src)
from PIL import ImageChops,ImageEnhance,ImageFilter,ImageDraw,Image
random.seed(3)
W,H=1080,1920
im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,40,2))
im=im.point(lambda v:int(255*(v/255)**0.85))
# teal-orange split toning: shadows teal, highlights warm
L=im.convert('L')
sh=L.point(lambda v:int(max(0,(140-v))*1.2));hi=L.point(lambda v:int(max(0,(v-110))*0.9))
im=Image.composite(Image.new('RGB',(W,H),(20,70,80)),im,sh.point(lambda v:int(v*0.35)))
im=ImageChops.blend(im,ImageChops.multiply(im,Image.new('RGB',(W,H),(255,225,190))),0.5) if False else im
im=Image.composite(Image.new('RGB',(W,H),(255,190,130)),im,hi.point(lambda v:int(v*0.22)))
# faded matte blacks + slight desat
im=im.point(lambda v:int(22+v*0.9));im=ImageEnhance.Color(im).enhance(0.92);im=ImageEnhance.Contrast(im).enhance(1.08)
# halation (red glow around highlights)
hl=L.point(lambda v:255 if v>215 else 0).filter(ImageFilter.GaussianBlur(14))
im=ImageChops.screen(im,Image.merge('RGB',(hl.point(lambda v:int(v*0.45)),hl.point(lambda v:int(v*0.12)),hl.point(lambda v:0))))
# subtle chromatic aberration
r,g,b=im.split();r=ImageChops.offset(r,2,0);b=ImageChops.offset(b,-2,0);im=Image.merge('RGB',(r,g,b))
# film grain (luma, medium)
n=Image.effect_noise((W//2,H//2),40).resize((W,H),Image.BICUBIC)
im=Image.blend(im,ImageChops.overlay(im,Image.merge('RGB',(n,n,n))),0.35)
# soft vignette
v=Image.new('L',(W,H),0);ImageDraw.Draw(v).ellipse((-200,-100,W+200,H+100),fill=255);v=v.filter(ImageFilter.GaussianBlur(200))
im=Image.composite(im,Image.new('RGB',(W,H),(10,10,12)),v.point(lambda x:int(185+x*70/255)))
# light leak top-right
lk=Image.new('L',(W,H),0);ImageDraw.Draw(lk).ellipse((W-380,-260,W+320,420),fill=170);lk=lk.filter(ImageFilter.GaussianBlur(140))
im=ImageChops.screen(im,Image.merge('RGB',(lk,lk.point(lambda v:int(v*0.55)),lk.point(lambda v:int(v*0.2)))))
# letterbox bars (outside 3:4 grid zone)
d=ImageDraw.Draw(im);d.rectangle((0,0,W,130),fill=(8,8,8));d.rectangle((0,H-130,W,H),fill=(8,8,8))
src2=open('reels_cover.py').read()
cover(im,'','','/home/user/Alima/everest_reels_covers/rc_umra_film.jpg')
