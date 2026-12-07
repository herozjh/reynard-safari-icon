from PIL import Image, ImageDraw
import math
SS=4; S=1024*SS
img=Image.new('RGB',(S,S),(255,255,255))
cx=cy=S/2; R=0.43*S
grad=Image.new('RGB',(S,S)); gd=ImageDraw.Draw(grad)
top=(25,214,255); bot=(30,100,240)
for y in range(S):
    t=min(max((y-(cy-R))/(2*R),0),1)
    gd.line([(0,y),(S,y)],fill=tuple(int(top[k]+(bot[k]-top[k])*t) for k in range(3)))
mask=Image.new('L',(S,S),0); ImageDraw.Draw(mask).ellipse([cx-R,cy-R,cx+R,cy+R],fill=255)
img.paste(grad,(0,0),mask)
ov=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(ov)
for k in range(72):
    a=math.radians(k*5)
    card = k%2==0
    r1=R*0.94; r2=R*(0.74 if card else 0.83)
    w=int(S*0.0085)
    d.line([(cx+r1*math.sin(a),cy-r1*math.cos(a)),(cx+r2*math.sin(a),cy-r2*math.cos(a))],fill=(255,255,255,215),width=w)
img=Image.alpha_composite(img.convert('RGBA'),ov)
d=ImageDraw.Draw(img)
ang=math.radians(45); L=R*0.9; Wd=R*0.13
ux,uy=math.sin(ang),-math.cos(ang); px,py=-uy,ux
tip=(cx+ux*L,cy+uy*L); tail=(cx-ux*L,cy-uy*L)
left=(cx+px*Wd,cy+py*Wd); right=(cx-px*Wd,cy-py*Wd); c=(cx,cy)
d.polygon([tip,left,c],fill=(255,59,48)); d.polygon([tip,c,right],fill=(240,48,42))
d.polygon([tail,left,c],fill=(255,255,255)); d.polygon([tail,c,right],fill=(240,242,246))
img=img.convert('RGB').resize((1024,1024),Image.LANCZOS)
img.save('.safari-icon/icon-1024.png')
