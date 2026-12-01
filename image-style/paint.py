import numpy as np, math, random
FONTS='/root/.claude/skills/synced/e670496f-9fcd-4610-9377-47738749d3c3_0352e14f-07f3-466d-a9bd-eeffb7164759/canvas-design/canvas-fonts'; OUT='/home/user/Sucksex/image-style/gilded-dusk.png'
from PIL import Image, ImageDraw, ImageFilter, ImageFont
rng=np.random.default_rng(7); random.seed(7)
W,H=1920,1080
Y,X=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None]
def hexc(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
ref=np.zeros((H,W,3))
# wall: warm umber, lighter toward window light
wall=hexc('#4e3f2d')*(1-Y[...,None]*0.35)
ref[:]=wall
glow=np.exp(-(((X-0.66)/0.22)**2+((Y-0.38)/0.35)**2))[...,None]
ref+=glow*(hexc('#cdb689')-wall)*0.75
# plaster mottling
n=np.asarray(Image.fromarray((rng.random((27,48))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC))/255
ref*= (0.85+0.3*n)[...,None]
floor=Y>0.80
ref[floor]=hexc('#2c2118')*(0.8+0.4*n[floor])[:,None]
P=lambda c: c
img=Image.fromarray(np.clip(ref,0,255).astype(np.uint8)); d=ImageDraw.Draw(img)
def R(x0,y0,x1,y1,c,**k): d.rectangle([x0*W,y0*H,x1*W,y1*H],fill=c,**k)
def poly(pts,c): d.polygon([(x*W,y*H) for x,y in pts],fill=c)
# left dark column
R(0,0,0.06,1,'#17110c')
# window + curtain (right)
R(0.80,0,0.89,0.86,'#eadcb4')
for xx in (0.83,0.86): R(xx,0,xx+0.004,0.86,'#6d5c40')
for yy in (0.22,0.48): R(0.80,yy,0.89,yy+0.006,'#6d5c40')
for i in range(14):
    x0=0.69+i*0.008; v=int(200+40*math.sin(i*1.7))
    R(x0,0,x0+0.009,0.80,(v,int(v*0.92),int(v*0.74)))
R(0.89,0,1,1,'#3f3123')
for i in range(22):
    x0=0.895+random.random()*0.08; y0=random.random()*0.95
    R(x0,y0,x0+0.03+random.random()*0.03,y0+0.03,random.choice(['#5a4731','#6e5a3c','#2a2017','#8a7350']))
# picture frames, left wall
def frame(x0,y0,x1,y1,figs):
    R(x0,y0,x1,y1,'#9b7a36'); R(x0+0.008,y0+0.014,x1-0.008,y1-0.014,'#2b2016')
    fw,fh=x1-x0,y1-y0
    for fx,fy,fr,c in figs:
        cx,cy=x0+fw*fx,y0+fh*fy; s_=fr*1.4
        poly([(cx-s_*0.9,cy+s_*3.2),(cx-s_*0.5,cy+s_*0.6),(cx,cy+s_*0.3),(cx+s_*0.6,cy+s_*0.7),(cx+s_*1.1,cy+s_*3.2)],c)
        poly([(cx-s_*0.2,cy+s_*0.8),(cx+s_*0.5,cy+s_*0.9),(cx+s_*0.8,cy+s_*3.0),(cx+s_*0.2,cy+s_*3.0)],'#b09068')
        d.ellipse([(cx-s_*0.32)*W,(cy-s_*0.25)*H,(cx+s_*0.32)*W,(cy+s_*0.55)*H],fill='#c9a77a')
frame(0.27,0.0,0.47,0.44,[(0.35,0.30,0.022,'#6e4a30'),(0.62,0.22,0.026,'#5e4a33'),(0.48,0.52,0.02,'#7a5a3a')])
frame(0.12,0.15,0.26,0.44,[(0.3,0.35,0.012,'#6b5538'),(0.5,0.30,0.013,'#5a4630'),(0.7,0.36,0.012,'#7a5a3a')])
frame(0.09,0.46,0.17,0.82,[(0.5,0.25,0.014,'#5f4b33')])
frame(0.07,0.0,0.22,0.12,[])
for i in range(10):
    x0=0.18+random.random()*0.34; y0=0.30+random.random()*0.36
    if 0.38<x0<0.56 and y0>0.40: continue
    R(x0,y0,x0+0.025+random.random()*0.02,y0+0.05+random.random()*0.04,random.choice(['#d2c49f','#c4b38c','#ddd0ad']))
# desk + paper stack
R(0.25,0.70,0.50,1.0,'#3a2217'); R(0.25,0.70,0.50,0.725,'#6e4a2f')
for i in range(9): R(0.26+i*0.002,0.66+i*0.0045,0.39-i*0.002,0.668+i*0.0045,['#bfa77b','#8c7550'][i%2])
# monitor
R(0.385,0.42,0.555,0.68,'#151515'); R(0.392,0.432,0.548,0.668,'#c8d0d2')
for gx in range(5):
    for gy in range(6):
        R(0.396+gx*0.026,0.44+gy*0.037,0.417+gx*0.026,0.468+gy*0.037,random.choice(['#6f7a74','#4c5a62','#8d7f68','#5d6b5a','#a39882']))
# chair
R(0.585,0.56,0.73,1.0,'#4a2117'); R(0.585,0.56,0.73,0.585,'#7a3a26'); R(0.715,0.56,0.73,1,'#8a4a30')
# figure (back view)
poly([(0.455,1.0),(0.465,0.66),(0.50,0.50),(0.545,0.46),(0.62,0.46),(0.66,0.50),(0.68,0.60),(0.75,1.0)],'#352719')
poly([(0.60,0.465),(0.655,0.49),(0.675,0.56),(0.64,0.53)],'#8f7148')
d.ellipse([0.553*W,0.335*H,0.615*W,0.47*H],fill='#4b3220'); d.ellipse([0.58*W,0.34*H,0.612*W,0.41*H],fill='#86613a')
for k in range(7):
    x0=0.52+k*0.022; poly([(x0,0.52+k*0.005),(x0+0.012,0.52),(x0+0.03+k*0.004,1.0),(x0+0.012+k*0.004,1.0)],['#2a1f15','#5a4430','#3d2e20','#6e5438'][k%4])
poly([(0.62,0.47),(0.665,0.50),(0.70,0.66),(0.745,1.0),(0.72,1.0),(0.67,0.62)],'#9a7a4c')
for k in range(9):
    a=0.56+k*0.006; d.line([(a*W,0.35*H),((a+0.01)*W,0.43*H)],fill=['#7a5530','#3a2414','#a07444'][k%3],width=5)
img=img.filter(ImageFilter.GaussianBlur(2))
ref=np.asarray(img).astype(float)
# light shaft from window
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).polygon([(0.78*W,0),(0.90*W,0),(0.74*W,H),(0.50*W,H)],fill=105)
sh=np.asarray(sh.filter(ImageFilter.GaussianBlur(42)))/255
fm=Image.new('L',(W,H),0); fdm=ImageDraw.Draw(fm)
fdm.polygon([(x*W,y*H) for x,y in [(0.455,1.0),(0.465,0.66),(0.50,0.50),(0.545,0.46),(0.62,0.46),(0.66,0.50),(0.68,0.60),(0.75,1.0)]],fill=255)
fdm.rectangle([0.585*W,0.56*H,0.73*W,H],fill=255); fdm.ellipse([0.553*W,0.335*H,0.615*W,0.47*H],fill=255)
fm=np.asarray(fm.filter(ImageFilter.GaussianBlur(6)))/255
sh=sh*(1-0.85*fm)
ref=ref+sh[...,None]*(hexc('#f3dfaa')-ref)
ref=np.clip(ref,0,255)

# ---------- painterly stroke rendering ----------
canvas=Image.fromarray(np.full((H,W,3),[40,30,22],np.uint8)); cd=ImageDraw.Draw(canvas)
for r,thr in [(26,0),(14,14),(7,16),(3.5,20)]:
    blur=np.asarray(Image.fromarray(ref.astype(np.uint8)).filter(ImageFilter.GaussianBlur(r*0.4))).astype(float)
    lum=blur@[.299,.587,.114]; gy,gx=np.gradient(lum)
    cur=np.asarray(canvas).astype(float); err=np.abs(cur-blur).sum(-1)
    step=max(2,int(r*0.9)); pts=[]
    for y in range(0,H,step):
        for x in range(0,W,step):
            if r<26 and err[y,x]<thr: continue
            pts.append((min(W-1,x+random.randint(0,step-1)),min(H-1,y+random.randint(0,step-1))))
    random.shuffle(pts)
    for x,y in pts:
        c=blur[y,x]+rng.normal(0,5,3)*(1 if r>5 else 0.6)
        g=math.hypot(gx[y,x],gy[y,x])
        ang=math.atan2(gy[y,x],gx[y,x])+math.pi/2 if g>0.6 else math.pi/2+random.gauss(0,0.5)
        ang+=random.gauss(0,0.18)
        L=r*random.uniform(2.6,6.0); line=[(x,y)]; cx,cy=x,y; a=ang
        for k in range(4):
            a+=random.gauss(0,0.12); cx+=math.cos(a)*L/4; cy+=math.sin(a)*L/4; line.append((cx,cy))
        w=max(1,int(r*1.3))
        cd.line(line,fill=tuple(np.clip(c,0,255).astype(int)),width=w,joint='curve')
        # bristle streaks
        nb=4 if r>5 else 2
        for b in range(nb):
            off=random.uniform(-0.45,0.45)*w; ox,oy=-math.sin(ang)*off,math.cos(ang)*off
            cc=np.clip(c*random.uniform(0.87,1.13),0,255).astype(int)
            cd.line([(px+ox,py+oy) for px,py in line[:random.randint(3,5)]],fill=tuple(cc),width=max(1,int(r*0.25)))
    print('pass',r,len(pts))
out=np.asarray(canvas).astype(float)
# ---------- finishing: varnish glaze, bloom, canvas weave, vignette ----------
lum=out@[.299,.587,.114]
bright=np.clip((lum-170)/85,0,1)[...,None]*out
bloom=np.asarray(Image.fromarray(bright.astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))).astype(float)
out=out+bloom*0.55
t=out/255; t=t*t*(3-2*t)*0.6+t*0.4                       # gentle S-curve
out=t*255*np.array([1.04,0.98,0.86])+np.array([6,3,0])     # amber varnish
weave=(np.sin(X*W*1.9)*np.sin(Y*H*1.9))[...,None]*5
grain=rng.normal(0,4,(H,W,1))
out=out+weave+grain
vig=1-0.62*np.clip(((X-0.58)/0.75)**2+((Y-0.48)/0.85)**2,0,1)**1.3
out=np.clip(out*vig[...,None],0,255).astype(np.uint8)
paint=Image.fromarray(out).filter(ImageFilter.UnsharpMask(2,45,3))
# ---------- cinematic frame + subtitle ----------
FW,FH=1920,1160; final=Image.new('RGB',(FW,FH),(8,7,6))
mask=Image.new('L',(W-80,H-40),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,W-81,H-41],radius=34,fill=255)
final.paste(paint.resize((W-80,H-40),Image.LANCZOS),(40,60),mask)
fd=ImageDraw.Draw(final)
font=ImageFont.truetype(FONTS+'/Lora-Bold.ttf',54)
txt='and the light kept the hours.'
tw=fd.textlength(txt,font=font); tx=(FW-tw)/2; ty=60+H-40-150
sh=Image.new('L',(FW,FH),0); ImageDraw.Draw(sh).text((tx+3,ty+4),txt,font=font,fill=230)
final.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(5)))
fd.text((tx,ty),txt,font=font,fill=(246,243,236))
final.save(OUT)
