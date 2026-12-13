from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import os
U='/root/.claude/uploads/9a8775fd-f073-510f-ba05-d786d4483dac/'
OUT='/home/user/Alima/everest_highlights_photo';os.makedirs(OUT,exist_ok=True)
W,H=1080,1920
items=[('01_Новый год','5646a745',(630,850,1050)),
('02_Блюда','0ebbaa80',(720,1480,1100)),
('03_Наш зал','d077da05',(720,1160,1300)),
('04_Контакты','51f081b5',(720,960,1350)),
('05_Гости','f4259739',(720,1290,1400)),
('06_Отзывы','fc662897',(720,1420,1300)),
('07_Цены','07f05a41',(720,1350,1200))]
covers=[]
for name,src,(cx,cy,s) in items:
    im=Image.open(U+src+'-image.jpg').convert('RGB')
    sq=im.crop((cx-s//2,cy-s//2,cx+s//2,cy+s//2)).resize((W,W),Image.LANCZOS)
    sq=ImageEnhance.Color(sq).enhance(1.08);sq=ImageEnhance.Contrast(sq).enhance(1.06)
    bg=im.resize((W,int(im.height*W/im.width))).crop((0,0,W,H)).resize((W,H)).filter(ImageFilter.GaussianBlur(40))
    bg=ImageEnhance.Brightness(bg).enhance(0.6)
    c=bg.copy();c.paste(sq,(0,(H-W)//2));c.save(f'{OUT}/{name}.jpg',quality=95);covers.append((name[3:],sq))
# preview like profile row
r=220;P=Image.new('RGB',(len(covers)*270+40,360),(255,255,255));d=ImageDraw.Draw(P)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',30)
for i,(lab,sq) in enumerate(covers):
    x=40+i*270;t=sq.resize((r,r),Image.LANCZOS);m=Image.new('L',(r,r),0);ImageDraw.Draw(m).ellipse((0,0,r-1,r-1),fill=255)
    d.ellipse((x-8,22,x+r+8,30+r+8-8+8),outline=(200,200,200),width=3);P.paste(t,(x,30),m)
    tw=d.textlength(lab,font=f);d.text((x+r/2-tw/2,280),lab,fill=(0,0,0),font=f)
P.save(OUT+'/00_preview.jpg',quality=92)
