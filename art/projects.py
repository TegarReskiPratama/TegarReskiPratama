"""Animated cartridges for the projects. Run with Pillow 12.1+."""
import math
import random
from PIL import Image, ImageDraw
from dusk import TAU, CREAM, gradient, sparkle, lettering, export

W, H = 220, 72


def prism(d, t):
    # A floating, faceted prism with a moving beam and a split spectrum.
    y = round(3*math.sin(t*TAU))
    x = 165
    top, left, right, front = (x+5, 10+y), (x-23, 48+y), (x+30, 46+y), (x+3, 57+y)
    d.ellipse((x-20-y,61,x+23+y,65),"#492381")
    d.ellipse((x-14-y,62,x+15+y,64),"#9b59da")
    d.line((x-34,63,x-26,63),"#7841b1")
    d.line((x+30,63,x+35,63),"#9b59da")
    d.polygon([top,left,front],"#9262eb")
    d.polygon([top,right,front],"#5733ae")
    d.polygon([left,right,front],"#573888")
    d.polygon([top,(x-8,32+y),front],"#7e49e5")
    d.polygon([top,(x+9,28+y),front],"#ae84ff")
    d.polygon([left,(x-14,45+y),(x-3,51+y)],"#d27cfc")
    d.polygon([right,(x+23,44+y),(x+9,52+y)],"#ab54cd")
    d.line((left,top,right,front,left),"#e5ceff")
    d.line((top,front),"#ffebd4")
    for i, color in enumerate(("#ff6f8a","#ff997e","#ffe194","#61e4c1","#69c9ff","#b892ff")):
        exit_y=30+i*2+y
        d.polygon([(168,34+y),(182,exit_y),(219,12+8*i+y),(219,18+8*i+y),(182,exit_y+1)],color)
    d.line((125,42+y,155,35+y,168,34+y),"#e2dcff",2)
    d.line((120,41+y,153,34+y,168,33+y),"#fffcea")
    sparkle(d,151,35+y,1,CREAM)
    sparkle(d,170,11+y,2 if y>1 else 1,CREAM)
    sparkle(d,120+int(t*31),41+y-int(t*6),1,"#ffeda9")
    d.line((left[0]+2,left[1],front[0],front[1]-1),"#a7bcff")


def lens(d,t):
    # A heatmap on a sensor grid, inspected by the moving lens.
    field = ("#173757", "#205372", "#197495", "#14aba9", "#66dad1", "#ffdc86", "#ff8774")
    y=round(3*math.sin(t*TAU))
    x=round(5*math.cos(t*TAU))
    cx,cy=166+x,32+y
    for i in range(19):
        for j in range(12):
            px,py=134+4*i,12+4*j
            u,v=px-cx,py-cy
            distance=math.hypot(u,v)
            k=max(0,1.2-math.hypot(px-162,py-36)/19, .92-math.hypot(px-172,py-27)/13)
            k=round(k*6)
            if distance>20:k=min(k,2)
            d.rectangle((px,py,px+2,py+2),field[min(6,k)])
    for ax,bx in ((131,1),(211,-1)):
        for ay,by in ((9,1),(59,-1)):
            d.line((ax,ay+by*6,ax,ay,ax+bx*6,ay),"#61d8db")
    for i,c in enumerate(["#071a34","#5e8fbb","#97dcd8","#366698"]):
        d.line((cx+14,cy+14,cx+32,cy+31),c,12-i*3)
    d.line((cx+17,cy+21,cx+23,cy+14),"#162940",3)
    for r,c in zip((23,22,21,20,19,18),("#081934","#6abebf","#b8ffe6","#4489a7","#265383","#081f41")):
        d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=c)
    for r in (15,16):
        d.arc((cx-r,cy-r,cx+r,cy+r),203,256,"#e5ffff")
    d.arc((cx-14,cy-14,cx+14,cy+14),30,68,"#7bd0dc")
    sparkle(d,cx-14,cy-16,2 if x>0 else 1,CREAM)
    d.line((cx-4,cy-3,cx-2,cy-3),"#fff2d3")
    d.point((cx,cy-6),"#fff2d3")


def backdrop(name,compact):
    width,height=(124,100) if compact else (W,H)
    img=Image.new('RGB',(width,height))
    d=ImageDraw.Draw(img)
    if name=="prisma":
        tones=("#19163b","#382367","#5d3790","#8055a4","#6f438d","#a27ade")
    else:
        tones=("#0d1b37","#0b3550","#175478","#1a6981","#1f5b79","#48abb6")
    gradient(img,[(0,tones[0]),(37,tones[1]),(height,tones[2])],3)
    rng=random.Random(125)
    for _ in range(125):
        px,py=rng.randrange(width),rng.randrange(height)
        if compact and py>68:continue
        if not compact and 11<px<125 and 15<py<54:continue
        d.point((px,py),rng.choice(tones[3:]))
    # Two layers of distant hills
    for index,c in enumerate((tones[3],tones[4])):
        h=0
        for x in range(width):
            h=max(-2,min(2,h+rng.choice((-1,0,0,0,1))))
            y=round(height-8+5*index+math.sin(.086*x+index)*3+math.cos(.14*x+.7)*2+h)
            d.line((x,y,x,height),c)
    if name=="prisma":
        title,desc,detail="PRISMA","MODEL PLAYGROUND","#f5c4ff"
    else:
        title,desc,detail="DERMALENS","EXPLAINABLE AI","#8ceadb"
    x,y=((width-len(title)*12+2)//2,73) if compact else (14,21)
    lettering(d,x,y+2,title,"#12112c",2)
    lettering(d,x,y,title,CREAM,2)
    if not compact:lettering(d,14,43,desc,detail)
    return img


def frames(name,compact=False):
    background=backdrop(name,compact)
    for i in range(36):
        t=i/36
        frame=background.copy()
        d=ImageDraw.Draw(frame)
        for n,(x,y) in enumerate([(12,12),(124,29),(103,55),(59,8),(194,8),(131,60),(210,44)]):
            s=math.cos(TAU*(2*t+n*.25))
            sparkle(d,x,y,1 if s>.4 else 0,CREAM if s>.1 else "#b28cca")
        art = prism if name=="prisma" else lens
        if compact:
            sprite=Image.new("RGBA",(W,H))
            art(ImageDraw.Draw(sprite),t)
            frame.paste(sprite,(-108,0),sprite)
        else:art(d,t)
        yield frame


if __name__=="__main__":
    for name in ("prisma","dermalens"):
        export(frames(name),name)
        export(frames(name,compact=True),name+"-compact")
