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


def plant(d,t):
    # Mineral processing tanks and agitators under a live sensor trace.
    deep,side,metal,light="#0b2537","#245161","#76a7a4","#daefe0"
    for x,y in ((146,30),(153,22),(195,31)):
        d.rectangle((x,y,x+5,56),side)
        d.rectangle((x,y,x+1,49),metal)
        for yy in (y+3,y+11):
            d.rectangle((x,yy,x+5,yy+3),"#ff9676")
        for k in range(6):
            f=(t*2+k/6+x*.07)%1
            px=x+2+round(9*f+2*math.sin(TAU*f))
            py=y-2-round(f*19)
            r=round(1+3*math.sin(f*math.pi))
            d.ellipse((px-r,py-r,px+r,py+r),("#96ceb9","#66a997","#448787")[int(f*3)])
    d.line((132,57,132,35,165,35,165,45,209,45,209,57),metal,2)
    for x,y in ((144,45),(193,44),(169,39)):
        d.rectangle((x-13,y,x+13,y+16),deep)
        d.rectangle((x-11,y,x+5,y+14),side)
        d.rectangle((x-9,y,x-7,y+14),metal)
        d.line((x-12,y+9,x+12,y+9),metal)
        d.ellipse((x-13,y-5,x+13,y+5),metal)
        d.ellipse((x-11,y-3,x+11,y+3),"#3fc7ab")
        for j in range(8):
            p=TAU*(t+j/8)
            xx=x+round(8*math.cos(p))
            yy=y+round(2*math.sin(p))
            d.point((xx,yy),light if j%3==0 else "#2e6472")
        d.line((x,y,x,y-7),deep,2)
        d.rectangle((x-3,y-8,x+3,y-5),"#ffce75")
    d.line((126,60,213,60),deep,3)
    d.line((126,58,213,58),metal)
    points=[(124,32),(137,27),(144,29),(157,15),(175,22),(186,12),(198,17),(207,10)]
    d.line(points,"#183e46",3)
    d.line(points,"#9bffd2")
    n=int(7*t)
    k=7*t-n
    x,y=(round(a*(1-k)+b*k) for a,b in zip(points[n],points[n+1]))
    sparkle(d,x,y,2,"#ffe998")


def justice(d,t):
    # Two suspended pans stay upright while the balance rocks around the pin.
    shadow,amber,lit="#411735","#ee995b","#ffe7a8"
    cx=168
    d.rectangle((cx-2,17,cx+2,56),amber)
    d.line((cx-2,17,cx-2,56),lit)
    d.polygon([(153,58),(162,51),(174,51),(183,58)],amber)
    d.rectangle((148,58,188,62),shadow)
    d.rectangle((149,57,187,59),lit)
    tilt=round(5*math.sin(t*TAU))
    d.line((cx-28,23-tilt,cx,18,cx+28,23+tilt),shadow,5)
    d.line((cx-28,22-tilt,cx,17,cx+28,22+tilt),amber,3)
    d.line((cx-28,21-tilt,cx,16,cx+28,21+tilt),lit)
    d.polygon([(cx,7),(cx+6,15),(cx,24),(cx-6,15)],amber)
    d.polygon([(cx,7),(cx,19),(cx-6,15)],lit)
    d.ellipse((165,14,171,20),shadow)
    d.ellipse((166,15,170,19),"#ff9385")
    for s in (-1,1):
        x=cx+26*s; y=22+tilt*s
        d.line((x-13,y+20,x,y,x+13,y+20),lit)
        d.line((x,y+2,x,y+20),amber)
        d.ellipse((x-2,y-2,x+2,y+2),lit)
        d.polygon([(x-14,y+20),(x-8,y+26),(x,y+28),(x+8,y+26),(x+14,y+20)],shadow)
        d.polygon([(x-13,y+20),(x-7,y+25),(x,y+26),(x+7,y+25),(x+13,y+20)],amber)
        d.line((x-14,y+20,x+14,y+20),lit,2)
        d.line((x-8,y+23,x-5,y+24),lit)
    sparkle(d,168,7,2 if tilt>0 else 1,CREAM)


COVERS={
    "prisma": (prism, "PRISMA", "MODEL PLAYGROUND", "#f5c4ff",
                ("#19163b","#382367","#5d3790","#8055a4","#6f438d","#a27ade")),
    "dermalens": (lens, "DERMALENS", "EXPLAINABLE AI", "#8ceadb",
                   ("#0d1b37","#0b3550","#175478","#1a6981","#1f5b79","#48abb6")),
    "flotation": (plant, "FLOTATION", "TIME SERIES", "#90eacf",
                   ("#0b212d","#104336","#2c7164","#448873","#226454","#65a48f")),
    "cases": (justice, "CASE FILES", "INDONESIAN NLP", "#ffc99e",
              ("#2d1438","#5f2949","#a74b50","#be6c65","#944058","#ee947f"))
}


def backdrop(name,compact):
    width,height=(124,100) if compact else (W,H)
    img=Image.new('RGB',(width,height))
    d=ImageDraw.Draw(img)
    _,title,desc,detail,tones=COVERS[name]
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
    size=len(title)*12-4*title.count(" ")-2
    x,y=((width-size)//2,73) if compact else (min(14,125-size),21)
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
        art = COVERS[name][0]
        if compact:
            sprite=Image.new("RGBA",(W,H))
            art(ImageDraw.Draw(sprite),t)
            frame.paste(sprite,(-108,0),sprite)
        else:art(d,t)
        yield frame


if __name__=="__main__":
    for name in COVERS:
        export(frames(name),name)
        export(frames(name,compact=True),name+"-compact")
