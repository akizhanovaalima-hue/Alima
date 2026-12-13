src=open('reels_cover.py').read().split("a=cover(")[0]
src=src.replace("im=Image.open(U+src+'-image.jpg').convert('RGB')","im=src")
src=src.replace("s=440/m.width;m=m.resize((440,","s=330/m.width;m=m.resize((330,").replace("lx,ly=(W-m.width)//2,300","lx,ly=(W-m.width)//2,170")
src=src.replace("if y<620: a=int(170*(1-y/620)**1.4)","if y<520: a=int(200*(1-y/520)**1.3)")
src=src.replace("if y>950: a=max(a,int(235*min(1,((y-950)/700))**1.1))","if y>1550: a=max(a,int(140*min(1,((y-1550)/370))))").replace("td.line((W/2-150,1452,W/2+150,1452),fill=220,width=2)","")
src=src.replace("if y<520: a=int(200*(1-y/520)**1.3)","if y<480: a=int(140*(1-y/480)**1.5)").replace("if y>1550: a=max(a,int(140*min(1,((y-1550)/370))))","if y>1650: a=max(a,int(90*min(1,((y-1650)/270))))")
exec(src)
from PIL import Image
im=Image.open('/root/.claude/uploads/9a8775fd-f073-510f-ba05-d786d4483dac/664971b9-image.png').convert('RGB').crop((0,312,1150,2356))
cover(im,'','','/home/user/Alima/everest_reels_covers/rc_umra2.jpg')
