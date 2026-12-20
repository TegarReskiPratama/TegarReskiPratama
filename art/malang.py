"""Looping rainy-night scene for the bottom of the profile. No external assets."""
import math
import random

from PIL import Image, ImageDraw
from dusk import export, gradient, lettering, TAU

NAVY = "#12132f"
INK = "#0b0b23"
ROSE = "#f984a3"
PEACH = "#ffb174"
LEMON = "#ffedaf"
AQUA = "#69e5db"
VIOLET = "#674184"


def background(w):
    img=Image.new("RGB",(w,101),INK)
    d=ImageDraw.Draw(img)
    gradient(img,[(0,"#0d1339"),(27,"#413683"),(51,"#9d55a4"),(75,"#eb7c93")],steps=2)
    rng=random.Random(225)
    # The compact skyline moves the moon into the gap between the two buildings.
    moon=round(w*.43)
    for r,c in ((20,"#4f438c"),(17,"#6855a1"),(14,"#9775b8"),(11,"#ffdab6"),(10,"#fff5cd")):
        d.ellipse((moon-r,9-r,moon+r,9+r),c)
    for i in range(70):
        x=rng.randrange(w)
        y=rng.randint(12,42)
        if abs(x-moon)<24 and y<21:continue
        d.line((x,y,x+rng.randrange(3,27),y),rng.choice(["#78519d","#845ba6","#5c438c"]))
    d.line((moon-21,14,moon-3,14),"#eb99b9")
    d.line((moon+7,8,moon+18,8),"#ffe1c5")
    d.line((moon-7,18,moon+26,18),"#c785bf")
    # Volcanic ridges
    for off,c in [(0,"#65448e"),(9,"#483779")]:
        for x in range(w):
            r=abs(x-(moon-15+off*3))
            y=round(28+off+min(14,r*.45)+math.sin(.15*x+off)*1.8+math.cos(.073*x+off)*3)
            d.line((x,y,x,74),c)
    lights=[]
    for layer,(front,side,bottom) in enumerate([
            ("#4a326f","#86508b",67),("#332659","#643b78",76),
            ("#201d45","#493060",82)]):
        x=rng.randint(-10,0)
        while x<w:
            width=rng.randrange(6,14)+layer*2
            y=bottom-rng.randrange(9,26)
            if rng.randint(0,8)==0:y-=8
            d.rectangle((x,y,x+width,bottom),front)
            d.rectangle((x+width-3,y,x+width,bottom),side)
            d.rectangle((x+1,y-2,x+5,y),front)
            if rng.random()<.4:
                d.line((x+2,y-6,x+2,y),front)
                lights.append((x+2,y-7,ROSE))
            for i in range(x+1,x+width-3,3):
                for j in range(y+2,bottom,4):
                    if rng.random()<.52:continue
                    d.line((i,j,i+1,j),rng.choice([side,side,"#e7859d",PEACH,"#896ead","#8dd0d7"]))
            x+=width+rng.randrange(1,3)
    # Railing and wet pavement
    for x in range(0,w,20):
        d.rectangle((x,63,x+1,81),NAVY)
    for y in [63,70,78]:
        d.line((0,y,w,y),INK,2)
        d.line((0,y-1,w,y-1),"#bd7593")
    gradient(img,[(80,"#513963"),(87,"#281c4b"),(100,"#141535")])
    for _ in range(w):
        x=rng.randrange(w); y=rng.randint(82,100)
        d.line((x,y,x+rng.randint(1,9),y),rng.choice([NAVY,"#4c3066","#392551"]))
    for x,c in [(39,"#287885"),(80,"#794477"),(w-82,"#a45873"),(w-32,"#b76583")]:
        for i in range(45):
            dx=x+rng.randint(-15,15)
            y=rng.randint(82,99)
            d.line((dx,y,dx+rng.randint(3,11),y),c)
    return img,lights


def cables(d,w):
    for y,sag in ((7,16),(10,22),(-10,21)):
        d.line([(x,round(y+sag*math.sin(math.pi*x/(w-83))-.072*x)) for x in range(w)],NAVY)
    d.rectangle((90,1,93,80),INK)
    d.rectangle((78,7,103,8),INK)
    d.line((79,9,92,16,102,8),INK)
    d.rectangle((84,19,93,32),NAVY)
    d.line((86,33,86,37,91,39),INK)
    for x in (82,88,98):
        d.rectangle((x,4,x+1,7),INK)
        d.line((x-1,3,x+2,3),VIOLET)


def plants(d,x,y,seed):
    rng=random.Random(seed)
    for j in range(16):
        a=x+rng.randint(-9,9);b=y-rng.randint(7,18)
        d.polygon([(x,y),(a,b),(a+1,b+6)],rng.choice(["#195065","#28717a","#362956","#273458"]))
        if j%3==0:d.line((a,b,a+1,b+2),"#469188")
    d.rectangle((x-6,y-6,x+6,y),NAVY)
    d.rectangle((x-7,y-7,x+7,y-6),"#9f5367")
    d.rectangle((x-5,y-5,x-3,y),"#54305a")


def station(d):
    d.rectangle((0,6,66,77),"#241937")
    d.rectangle((0,32,62,66),"#3b285a")
    d.rectangle((0,35,52,62),"#1b1b42")
    for x in range(0,51,12):
        d.rectangle((x,36,x+8,60),"#24607a")
        d.line((x+1,37,x+1,54),"#3e8e9c")
        d.line((x,39,x+8,39),"#49aaa7")
    d.rectangle((0,6,72,27),INK)
    d.rectangle((0,8,70,25),"#5a4088")
    d.rectangle((0,9,69,24),"#17203c")
    d.line((0,10,63,10),"#347387")
    lettering(d,19,14,"MALANG",AQUA)
    d.line((4,17,14,17),AQUA)
    d.line((7,14,4,17,7,20),AQUA)
    for x in range(3,68,6):d.line((x,28,x-5,33),VIOLET,2)
    d.rectangle((0,33,65,34),INK)
    d.line((0,35,52,35),"#7fe7dc")
    d.rectangle((0,67,64,77),NAVY)
    d.rectangle((0,77,68,80),INK)
    d.line((0,77,64,77),"#3d486d")
    # Vending machine, drink rows and the coin slot
    d.rectangle((45,38,68,78),INK)
    d.rectangle((46,39,64,77),"#873768")
    d.rectangle((47,40,64,77),"#c75477")
    d.rectangle((48,42,63,61),"#46274f")
    for y in (44,50,56):
        for i,c in enumerate([PEACH,ROSE,"#91bdf3",LEMON,AQUA]):
            x=49+3*i
            d.rectangle((x,y,x+1,y+2),c)
        d.line((49,y+3,62,y+3),"#ffc59f")
    d.rectangle((56,63,63,67),NAVY)
    d.rectangle((50,70,61,74),NAVY)
    d.line((50,70,61,70),PEACH)
    plants(d,27,79,6);plants(d,16,80,8)
    # Enamel station clock
    d.line((65,43,87,43),INK,2)
    d.ellipse((69,35,84,50),INK)
    d.ellipse((71,37,82,48),"#ffd8a7")
    d.line((74,40,76,43,80,43),NAVY)


def shop(d,w):
    x=w-118
    d.rectangle((x,0,w,80),INK)
    d.rectangle((x+5,1,w,78),"#472148")
    d.rectangle((x+8,25,w,65),"#ac5358")
    d.rectangle((x+11,28,w,61),"#ef925d")
    d.rectangle((x+13,31,w,54),"#904356")
    for a in range(x+14,w,18):
        d.rectangle((a,30,a+1,60),"#4a2845")
    # Coffee jars, shelving and warm backlights
    for yy in [38,50]:
        for i in range(14):
            xx=x+12+i*8
            d.rectangle((xx,yy-5,xx+5,yy-1),[PEACH,"#65314b","#ffc587"][i%3])
            d.line((xx+1,yy-6,xx+4,yy-6),NAVY)
            d.line((xx+1,yy-3,xx+2,yy-3),"#ffd5a9")
        d.rectangle((x+11,yy,w,yy+1),"#60213c")
    d.rectangle((x+4,60,w,64),INK)
    d.rectangle((x+5,60,w,61),PEACH)
    for a in range(x+7,w,6):
        d.rectangle((a,65,a+4,78),"#6b3253")
        d.line((a,65,a,78),"#a34a59")
    d.rectangle((x-7,12,w,26),NAVY)
    for a in range(x-7,w+10,13):
        d.polygon([(a,12),(a+12,12),(a+9,20),(a-3,20)],"#a23859")
        d.polygon([(a,12),(a+5,12),(a+2,20),(a-3,20)],"#fa775e")
        d.rectangle((a-3,21,a+2,23),"#bd4b58")
    d.line((x-8,25,w,25),PEACH)
    d.rectangle((x+14,0,w-13,15),INK)
    d.rectangle((x+15,1,w-14,14),"#512444")
    lettering(d,x+22,4,"KOPI",LEMON)
    lettering(d,x+53,4,"CRYPTYX","#fd94af")
    for xx in [x+31,x+92]:
        d.line((xx,25,xx,33),NAVY)
        d.ellipse((xx-5,32,xx+5,40),"#f79d62")
        d.ellipse((xx-3,34,xx+3,39),"#ffdf93")
        d.polygon([(xx-7,35),(xx,30),(xx+7,35)],"#3f2340")
    d.rectangle((w-10,25,w-7,80),INK)
    d.rectangle((x+4,21,x+6,80),INK)
    d.line((x+7,26,x+7,80),"#ffae64")
    plants(d,x-4,81,37)
    plants(d,w-10,80,3)
    d.rectangle((x+12,65,x+35,80),NAVY)
    d.rectangle((x+13,66,x+34,79),"#2d2b46")
    d.line((x+15,67,x+15,73),AQUA)
    d.line((x+15,67,x+18,67),AQUA)
    for i in (1,4,7): d.line((x+21,67+i,x+31,67+i),"#6db49e")

def coder(d,w,t):
    # Side view of a visitor typing at the counter.
    x=w-52
    bounce=round(math.sin(2*t*TAU))
    d.rectangle((x-2,68,x+16,71),INK)
    d.line((x+6,70,x+5,82),INK,3)
    d.line((x-1,82,x+12,82),INK,2)
    d.line((x-6,83,x-5,70,x+8,67),INK,6)
    d.line((x-12,84,x-4,84),"#89518c",2)
    d.polygon([(x+1,48),(x+15,48),(x+19,65),(x+16,69),(x-3,69)],INK)
    d.polygon([(x+5,51),(x+14,51),(x+16,63),(x+4,66)],"#332457")
    d.polygon([(x+2,47),(x+14,47),(x+17,50),(x+9,55),(x+5,53)],"#593169")
    d.line((x+15,51,x+12,53,x+8,53),VIOLET)
    d.ellipse((x-3,32+bounce,x+14,49+bounce),INK)
    d.rectangle((x-3,40+bounce,x+5,46+bounce),"#c37068")
    d.line((x-3,40+bounce,x-3,45+bounce,x,47+bounce),"#ffe6a8")
    d.polygon([(x-6,41+bounce),(x-3,33+bounce),(x+6,29+bounce),
               (x+4,32+bounce),(x+11,31+bounce),(x+17,38+bounce),
               (x+15,45+bounce),(x+10,48+bounce),(x,39+bounce)],INK)
    d.line((x-6,40+bounce,x-2,33+bounce,x+5,31+bounce),"#fc967c")
    d.line((x+6,41+bounce,x+4,33+bounce,x+1,32+bounce),"#805698",2)
    d.ellipse((x+2,38+bounce,x+10,46+bounce),NAVY)
    d.ellipse((x+3,39+bounce,x+9,45+bounce),"#473066")
    d.arc((x+3,39+bounce,x+9,45+bounce),80,300,AQUA)
    d.line((x+4,53,x,60,x-8,60),INK,5)
    d.line((x+3,52,x,57,x-7,58),"#384270")
    d.line((x-8,58,x-13,58+round(math.sin(8*t*TAU))),PEACH,2)
    # Laptop and steam rising from a cup.
    d.line((x-19,59,x-8,59),INK,2)
    d.polygon([(x-29,47),(x-15,47),(x-12,59),(x-26,59)],NAVY)
    d.line((x-29,47,x-15,47,x-12,58),AQUA)
    d.line((x-23,53,x-21,55,x-20,52),"#bbbaff")
    d.rectangle((x-38,53,x-32,58),LEMON)
    d.rectangle((x-40,54,x-38,57),PEACH)
    d.line((x-38,58,x-32,58),ROSE)
    for i in range(8):
        yy=(i+int(t*32))%12
        px=x-35+round(1.8*math.sin(yy*.66+t*TAU*4))
        d.point((px,52-yy),LEMON if yy<5 else PEACH)


def cat(d,x,t):
    # Alternate the two pairs of paws. A springing jump follows a parabola.
    jump=max(0,1-((t-.52)/.079)**2)
    phase=t*TAU*19
    y=84-round(jump*17+max(0,math.sin(2*phase)))
    for z in (0,math.pi):
        for j,direction in ((0,1),(10,-1)):
            swing=(4*math.sin(phase+z)+jump*6)*direction
            px=x+j+round(swing)
            py=y+4-round(max(0,math.cos(phase+z)*3)+jump*3)
            d.line((x+j,y-1,px,py,px+1,py),INK,2)
    tail=[(x-i,y-3-round(5*math.sin(i*.18)+i*.18*math.cos(phase))) for i in range(12)]
    d.line(tail,INK,3)
    d.ellipse((x-3,y-7,x+13,y+1),INK)
    d.line((x-2,y-5,x+1,y-7,x+8,y-7),"#9470a4")
    d.ellipse((x+8,y-12,x+19,y-3),INK)
    d.polygon([(x+8,y-9),(x+9,y-15),(x+13,y-11),
               (x+17,y-14),(x+18,y-8)],INK)
    d.line((x+8,y-9,x+9,y-14,x+12,y-11),"#bb78a2")
    d.line((x+15,y-9,x+16,y-9),LEMON)
    d.line((x+9,y-6,x+13,y-4),ROSE,2)
    d.point((x+13,y-3),LEMON)
    # A passing firefly stays just ahead.
    xx=x+34+round(4*math.cos(TAU*t*5))
    yy=65-round(jump*9+5*math.sin(TAU*t*6))
    for r,c in [(3,"#8b596c"),(2,"#ffc270"),(1,"#fffeaa")]:
        d.ellipse((xx-r,yy-r,xx+r,yy+r),c)
    for i in range(4):
        d.point((xx-i*3,yy+round(2*math.cos(i+t*TAU*6))),LEMON)


def frames(compact=False):
    w=264 if compact else 448
    city,lights=background(w)
    d=ImageDraw.Draw(city)
    cables(d,w)
    station(d)
    shop(d,w)
    rng=random.Random(409)
    raindrops=[(rng.randrange(w),rng.randrange(111),rng.choice([2,3,4])) for _ in range(w//2)]
    ripples=[(rng.randrange(w),rng.randrange(82,100),rng.random()) for _ in range(w//9)]
    land=round((w+66)*.52)-29
    d.rectangle((land-6,74,land+6,86),INK)
    d.rectangle((land-5,75,land+5,84),"#583456")
    d.line((land-5,75,land+5,75),PEACH)
    d.line((land-5,76,land+4,83),ROSE)
    d.line((land+4,76,land-5,83),ROSE)
    for i in range(94):
        t=i/94
        img=city.copy()
        d=ImageDraw.Draw(img)
        for n,(x,y,c) in enumerate(lights):
            if 96<x<w-125 and (n*.22+4*t)%1<.5:d.point((x,y),c)
        coder(d,w,t)
        d.rectangle((58,64,60,65),AQUA if i%24<18 else ROSE)
        for n in range(4):
            d.point((13+2*n,22),LEMON if i//7%4==n else "#287c89")
        for j,(x,y,f) in enumerate(ripples):
            p=(3*t+f)%1
            if p>.4:continue
            r=1+round(11*p)
            c=("#8e6398","#d47e88","#7680bd")[j%3]
            d.line((x-r,y,x-r+2,y),c)
            d.line((x+r,y,x+r+2,y),c)
        cx=-34+round(t*(w+66))
        d.line((cx-4,89,cx+18,89),"#19132c",2)
        cat(d,cx,t)
        for n,(x,y,s) in enumerate(raindrops):
            yy=round((y+t*111*s)%111)-9
            xx=x-(yy//4)
            if xx<0:xx+=w
            if (xx>w-120 and yy<24) or (xx<72 and yy<32):continue
            d.line((xx,yy,xx-1,yy+s),("#795e9e","#575994","#575391")[n%3])
        yield img


if __name__=="__main__":
    export(frames(),"malang",delay=90,still=36)
    export(frames(True),"malang-compact",delay=90,still=36)
