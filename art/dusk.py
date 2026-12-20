"""Draw the night skyline, one pixel at a time. Run with Python 3 and Pillow."""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw

ASSETS = Path(__file__).resolve().parents[1] / "assets"
W, H = 448, 152
TAU = 2 * math.pi
INK = "#100f29"
NAVY = "#201939"
CREAM = "#fff3da"
GOLD = "#ffbe85"
PEACH = "#ff8877"

# Original 7-row bitmap alphabet. Lower-case letters include descenders.
LETTERS = {
    "A": "0e11111f111111", "B": "1e11111e11111e", "C": "0f10101010100f",
    "D": "1e11111111111e", "E": "1f10101e10101f", "F": "1f10101e101010",
    "G": "0f10101711110f", "H": "1111111f111111", "I": "0e04040404040e",
    "J": "0702020202120c", "K": "11121418141211", "L": "1010101010101f",
    "M": "111b1515111111", "N": "11191915131311", "O": "0e11111111110e",
    "P": "1e11111e101010", "Q": "0e11111115120d", "R": "1e11111e141211",
    "S": "0f10100e01011e", "T": "1f040404040404", "U": "1111111111110e",
    "V": "11111111110a04", "W": "1111111515150a", "X": "11110a040a1111",
    "Y": "11110a04040404", "Z": "1f01020408101f", ".": "00000000000606",
    "+": "0004041f040400", "/": "01010204081010", " ": "00000000000000",
}
LOGO = {
    "c": ["011111","110000","110000","110000","110000","011111"],
    "r": ["110111","111100","110000","110000","110000","110000"],
    "y": ["110011","110011","110011","110011","110011","011111","000011","011110"],
    "p": ["111110","110011","110011","110011","110011","111110","110000","110000"],
    "t": ["011000","111111","011000","011000","011000","001111"],
    "x": ["110011","110011","011110","011110","110011","110011"]
}


def lettering(d, x, y, text, fill, scale=1):
    for ch in text:
        mask = bytes.fromhex(LETTERS[ch])
        for row, bits in enumerate(mask):
            for col in range(5):
                if bits & (16 >> col):
                    px, py = x + scale*col, y + scale*row
                    d.rectangle((px, py, px+scale-1, py+scale-1), fill)
        x += (4 if ch in ' .' else 6)*scale


def mark(d, t):
    def write(x, y, palette):
        for ch in "cryptyx":
            for j, line in enumerate(LOGO[ch]):
                for i, c in enumerate(line):
                    if c == '1':
                        px, py = x + 4*i, y + 4*j
                        d.rectangle((px, py, px+3, py+3), palette[min(j, len(palette)-1)])
            if ch == 't':
                d.rectangle((x+4, y-6, x+11, y-1), palette[0])
            x += 28
    write(30, 36, ["#372059"])
    write(28, 34, ["#9c73bc"])
    write(28, 32, [CREAM]*5 + ["#ffe3d6", "#ffd1ce"])
    if (t * 8) % 1 < .66:
        d.rectangle((228, 52, 244, 55), GOLD)
    for dy, color in [(1, "#402154"), (0, "#fff1ce")]:
        lettering(d, 29, 72+dy, "CODE. LEARN. BUILD. REPEAT.", color)


def shade(a, b, f):
    c, e = bytes.fromhex(a[1:]), bytes.fromhex(b[1:])
    return tuple(round(x+(y-x)*f) for x, y in zip(c,e))


def gradient(img, points, steps=2):
    d = ImageDraw.Draw(img)
    for (y0,c0),(y1,c1) in zip(points, points[1:]):
        for y in range(y0,y1,steps):
            d.rectangle((0,y,img.width-1,y+steps-1), shade(c0,c1,(y-y0)/(y1-y0)))


def sparkle(d, x, y, k, color):
    d.point((x, y),color)
    if k:
        d.line((x-k, y, x+k, y),color)
        d.line((x, y-k-1, x, y+k+1),color)
    if k > 1:
        for a in (-1,1):
            for b in (-1,1):
                d.point((x+a,y+b),color)


def cloud(d, x, y, size, seed, rim, middle, shade_color):
    rng = random.Random(seed)
    hills = [(rng.uniform(-.45,.45),rng.uniform(.04,.19)) for _ in range(19)]
    for j in range(-size//2,size//2):
        u = j/size
        top = max([0]+[r*max(0,1-((u-center)/r)**2)**.5 for center,r in hills])
        h = int(top*size*(1-4*u*u)**.6) if abs(u)<.5 else 0
        h = int(h*1.12)
        if not h:
            continue
        d.line((x+j,y-h,x+j,y),rim)
        if h > 1:
            d.line((x+j,y-h+1+int(h*.15),x+j,y),middle)
        if h > 4:
            d.line((x+j,y-h//2+int(math.sin(u*12)),x+j,y),shade_color)
    for k in range(9):
        xx,yy = x+rng.randrange(-size//2,size//2),y+rng.choice([1,2,3,5])
        d.line((xx,yy,xx+rng.randrange(3,size//3),yy),rng.choice([rim,middle]))


def sky():
    img = Image.new("RGB",(W,H),INK)
    gradient(img,[(0,"#161537"),(21,"#332162"),(45,"#76439e"),(67,"#ce619b"),
                  (81,"#fc837f"),(97,"#ffc087"),(118,"#ff9473")])
    d = ImageDraw.Draw(img)
    # Bend the horizon down towards the wordmark, using the same sky ramp.
    ramp=[img.getpixel((0,j)) for j in range(100)]
    for x in range(272):
        skew=max(0,min(1,(267-x)/115))
        for y in range(18,100):
            f=max(0,min(1,(y-18)/52,(100-y)/20))
            d.point((x,y),ramp[round(y-43*skew*f)])
    rng=random.Random(91)
    for _ in range(215):
        x,y=rng.randrange(W), rng.randrange(69)
        if 21 < x < 242 and y>21: continue
        d.point((x,y),rng.choice(["#ffdfe4","#a48cdb","#a48cdb","#7758b1","#896fc7"]))
    for y in range(38,94):
        a = int(math.sqrt(max(0,28**2-(y-66)**2)))
        if y not in (71,78,79,84,85):
            d.line((294-a,y,294+a,y),shade("#fff6ac","#ff9a6f",int((y-38)/4)/14))
    cloud(d, -4, 81, 57, 5, "#d486bc", "#bc6bb2", "#a95da2")
    cloud(d, 46, 97, 78, 7, "#ffae88", "#ec7494", "#b45e9e")
    cloud(d, 182, 93, 67, 1, "#ffc18b", "#fb9891", "#eb7894")
    cloud(d, 248, 70, 70, 47, "#ffbc89", "#ff9c86", "#ed728e")
    cloud(d, 389, 61, 136, 33, "#ffb28b", "#ef7f99", "#c464a0")
    cloud(d, 446, 42, 120, 61, "#ffa492", "#d66da4", "#9651a4")
    cloud(d, 89, 7, 52, 39, "#674498", "#553885", "#36226b")
    for _ in range(25):
        x,y=rng.randrange(W),rng.randrange(80,98)
        d.line((x,y,x+rng.randint(5,32),y),"#ffd090")
    return img


def stars(d,t):
    for i, (x,y) in enumerate([(18,17),(140,12),(242,21),(328,8),(272,38),
                                 (348,36),(397,16),(109,64),(219,66),(45,24)]):
        mag=math.sin(TAU*(t*(3+i%3)+i*.31))
        k=2 if mag>.85 else 1 if mag>.2 else 0
        sparkle(d,x,y,k,CREAM if mag>.1 else "#ffc0af")
    for x,y,phase in [(312,1,0),(190,0,.47),(410,4,.78)]:
        p = (t-phase)%1
        if p<.125:
            px,py=x-int(p*328),y+int(p*185)
            for j, c in enumerate(["#fff8c5","#ffcea7","#ffa9ba","#ba8ccb","#8c6fb7"]):
                if p < .023*j or p > .08+j*.01: continue
                d.line((px+j*5,py-j*3,px+(j+1)*5,py-(j+1)*3),c)
    for x,y,w in [(262,54,17),(287,65,21),(317,57,26),(225,59,16),(327,72,25)]:
        x+=round(5*math.sin(TAU*t+y))
        d.line((x,y,x+w,y),"#ffc294")


def mountains(d):
    rng=random.Random(57)
    ridges = [
        ("#cc6690",[(0,89),(84,105),(181,96),(207,91),(230,94),(265,81),(284,88),(307,82),(336,87),(400,64),(448,82)]),
        ("#935096",[(0,75),(34,90),(84,97),(127,89),(170,104),(239,94),(275,101),(319,93),(354,74),(383,85),(434,65),(448,68)]),
        ("#66408c",[(0,92),(53,102),(128,108),(178,96),(202,98),(247,89),(283,107),(330,95),(378,91),(416,76),(448,88)])]
    for color,points in ridges:
        for (x0,y0),(x1,y1) in zip(points,points[1:]):
            off=0
            for x in range(x0,x1):
                off=max(-2,min(2,off+rng.choice([-1,0,0,0,1])))
                y=round(y0+(y1-y0)*(x-x0)/(x1-x0)+off*.5)
                d.line((x,y,x,138),color)


def buildings(d):
    rng = random.Random(277)
    lights=[]
    for layer,(ground,wall,side,window) in enumerate([
        (111,"#6a4087","#8a4b91","#bd729d"),
        (124,"#422e72","#694080","#9d5f98"),
        (143,"#272057","#442e71","#66437d")]):
        x=-2
        while x < W:
            wide=rng.randint(4,10)+layer*4
            height=rng.randint(6+layer*4,22+layer*4)
            height+=int((abs(x-289)/289)**1.5*7)
            if 15 < x < 190:height=min(height,ground-85)
            roof=ground-height
            d.rectangle((x,roof,x+wide,ground),wall)
            d.rectangle((x+wide-3,roof,x+wide,ground),side)
            if wide>=9:
                d.rectangle((x+1,roof-2,x+4,roof),wall)
                if rng.random()<.35:
                    d.line((x+2,roof-6,x+2,roof),wall)
                    lights.append((x+2,roof-6,0,'#ff7a79'))
            for xx in range(x+1,x+wide-2,3+layer):
                for y in range(roof+2,ground,3+layer//2):
                    if rng.random()>.6: continue
                    w=rng.choice([0,1,1,layer])
                    c=rng.choice([window,window,window,GOLD,"#f294a6","#ffcb94"])
                    d.line((xx,y,xx+w,y),c)
                    if rng.random()<.04:
                        lights.append((xx,y,w,wall))
            x+=wide+rng.randint(0,2)
    # Rooftop relay mast
    for x in [106,252]:
        y=90 if x==106 else 79
        d.line((x-4,109,x,y,x+4,109),"#492865")
        d.line((x,y-5,x,106),"#492865")
        for a in range(4):
            d.line((x-2,y+5*a,x+2,y+5*a),"#492865")
        lights.append((x,y-6,0,PEACH))
    return lights


def viaduct(d):
    for i in range(0, W, 52):
        d.rectangle((i,119,i+7,152),INK)
        d.polygon([(i-8,120),(i+4,130),(i+15,120)],NAVY)
    d.rectangle((0,119,W,123),INK)
    d.line((0,119,W,119),"#a66188")
    d.line((0,121,W,121),"#4c3367")
    d.rectangle((0,143,W,H),INK)


def train(d,t):
    ox=round(-277+t*725)
    for car in range(4):
        x=ox+car*69
        if x>W or x< -73:continue
        d.rectangle((x+2,116,x+63,118),INK)
        d.rectangle((x,108,x+66,116),"#322550")
        d.rectangle((x,107,x+63,108),"#aa6992")
        d.line((x,106,x+63,106),"#efa196")
        d.rectangle((x+8,105,x+21,105),"#774080")
        for xx in range(x+3,x+61,7):
            d.rectangle((xx,110,xx+4,112),'#ffc483')
            d.line((xx,110,xx+4,110),"#fff1ae")
            if (xx-ox)%3==0:
                d.line((xx+3,111,xx+3,112),"#a76074")
        d.line((x,114,x+65,114),"#f28288")
        if car==3:
            d.polygon([(x+61,107),(x+66,109),(x+69,116),(x+61,116)],NAVY)
            d.line((x+66,114,x+69,114),CREAM)
            d.point((x+70,114),GOLD)

def cables(d):
    for start, end, sag in [(3,27,19),(-11,18,17),(-24,15,8),(15,36,12)]:
        points=[]
        for x in range(320,449):
            z=(x-320)/90
            y=round(start*(1-z)+end*z+4*sag*z*(1-z)) if x<=410 else round(end-(x-410)*.4)
            points.append((x,y))
        d.line(points, NAVY if start!=15 else "#392451")
    for i in [0,6]:
        d.line([(x,round(12+i+8*math.sin(x/122*math.pi)-x*.28)) for x in range(96)],NAVY)
    d.line((410,9,414,H),INK,5)
    d.line((408,10,411,142),"#5e345e")
    for j in (19,30):
        d.rectangle((395,j,427,j+1),INK)
        d.line((398,j+2,410,j+10,423,j+2),INK)
        for x in (397,402,420,425):
            d.rectangle((x-1,j-3,x+1,j-1),INK)
            d.line((x-1,j-4,x+1,j-4),"#925073")
    d.rectangle((400,37,409,49),INK)
    d.rectangle((399,38,402,48),"#372449")
    d.line((399,38,399,47),"#c5637f")
    d.line((400,50,400,55,412,62),INK)
    for i in [0,3,8]:
        d.line([(x,round(48+i-.25*(x-407)-.015*(x-407)**2)) for x in range(405,449)],INK)
    for a,b in [(322,16),(342,24),(309,29)]:
        d.line((a-3,b-1,a,b+1,a+2,b-1,a+4,b-1),"#432b64")


def rooftop(d):
    # Fence with a thin reflection along the upper edge.
    for x in range(5,448,40):
        d.rectangle((x,124,x+2,H),INK)
        d.line((x,124,x+2,124),"#f38d8b")
    for h in (125,135):
        d.rectangle((0,h,448,h+2),INK)
        d.line((0,h,448,h),"#80416c")
    d.rectangle((0,144,W,H),INK)
    d.rectangle((285,131,W,H),INK)
    d.rectangle((284,130,W,132),"#513558")
    d.line((284,130,448,130),"#f99583")
    d.rectangle((282,133,448,135),NAVY)
    for x in range(286,448,21):
        d.line((x,130,x,132),INK)
    d.rectangle((0,134,85,152),INK)
    d.line((0,134,85,134),"#954c77")
    # Weeds in shadow along the edge of the roof.
    rng = random.Random(29)
    for center,r in ((0,67),(155,24),(220,18),(281,28),(445,40)):
        for _ in range(r*3):
            x = center+rng.randint(-r,r)
            y = 151-rng.randrange(18)+int(abs(x-center)*.25)
            if center==445: y-=rng.randrange(20,47)
            if center==0: y-=rng.randrange(5,22)
            d.line((x,y,x+2,H),INK)
            d.ellipse((x-4,y-2,x+4,y+4),INK)
            if rng.random()<.4:d.line((x-2,y-2,x+1,y-2),"#452652")
    for x,y in [(94,146),(261,146),(423,124),(90,146)]:
        d.line((x,y,x+6,y-15),INK)
        for k in range(4):
            d.polygon([(x+k,y-3*k),(x-4+k,y-7-3*k),(x+3+k,y-3*k-1)],INK)


def figure(d):
    # Headphones, layered hood and the seam of the jacket pick up the sunset.
    edge, glow, lit, fold, cloth = "#ff9679", "#c65b83", "#814478", "#4b3268", "#282045"
    def poly(pts,c=INK):
        d.polygon(pts,c)
    def line(pts,c):
        d.line(pts,c)
    poly([(346,100),(330,97),(322,100),(307,127),(299,132),(302,136),
          (319,136),(325,124),(330,121),(345,131),(361,129),(369,115)])
    line((307,126,322,99,330,97,337,99),glow)
    poly([(308,127),(323,100),(334,100),(324,104),(317,121),(312,125)],fold)
    line((307,128,314,121,327,106),cloth)
    poly([(337,91),(337,81),(342,77),(354,79),(354,89),(365,97),(367,115),
          (373,126),(373,130),(325,130),(329,118),(326,113),(334,93)])
    poly([(338,82),(354,76),(353,88),(343,91),(337,88)],"#492342")
    poly([(334,63),(341,57),(354,56),(363,67),(354,80),(342,84),
          (342,89),(337,85),(337,81),(332,78),(332,74),(330,74),(332,69)],"#f5957c")
    line((332,72,330,74,332,75,332,78,336,81),GOLD)
    # Hair silhouette
    poly([(331,65),(327,65),(331,59),(329,57),(333,57),(337,53),(343,52),
          (341,49),(346,51),(350,48),(350,51),(359,52),(364,57),(367,57),
          (366,60),(371,66),(368,65),(370,74),(367,72),(365,79),(362,78),
          (359,85),(358,82),(354,86),(353,83),(347,85),(342,80),(337,76),
          (336,69),(334,73),(334,67),(331,71)],INK)
    line((328,64,332,59,330,57,333,57,337,53,343,52,342,50,347,52,350,49),edge)
    line((331,65,335,60,340,58,342,56,349,54),lit)
    line((332,69,334,65,339,62),glow)
    line((343,53,354,52,361,55,365,60),fold)
    line((361,79,365,73,364,66,367,69),cloth)
    # Over-ear headphones
    line((339,68,339,62,342,55,346,53,355,52,361,56),fold)
    line((341,68,341,61,344,55,348,53,356,53),lit)
    d.ellipse((337,66,348,79),INK)
    d.ellipse((338,67,347,78),lit)
    d.ellipse((339,68,346,77),cloth)
    d.ellipse((340,69,345,76),fold)
    line((339,69,341,67,344,67),GOLD)
    line((340,73,340,75,343,77),glow)
    # Hoodie
    poly([(334,86),(339,83),(349,87),(359,83),(365,85),(369,92),(366,97),
          (370,103),(372,117),(377,126),(374,130),(323,130),
          (327,121),(325,114),(330,100),(329,93)],INK)
    poly([(336,86),(340,85),(351,89),(363,85),(367,93),(358,99),(349,99),
          (347,101),(339,98),(331,94)],fold)
    poly([(339,89),(343,87),(351,90),(364,86),(362,92),(352,97),(342,94)],cloth)
    line((330,94,334,87,338,85,343,86,351,89),edge)
    line((332,94,339,98,347,100),lit)
    line((339,90,345,92,353,91),lit)
    poly([(336,98),(347,103),(359,100),(366,95),(368,104),
          (368,112),(373,125),(359,122),(352,126),(333,121)],cloth)
    poly([(334,96),(337,99),(338,105),(334,118),(328,122),(326,113)],fold)
    line((334,96,331,99,327,110,326,116,328,118),edge)
    line((330,104,332,102,329,114),glow)
    line((343,105,347,108,354,107),fold)
    line((361,116,366,112,366,108),fold)
    line((347,121,358,117,364,116),fold)
    poly([(334,125),(360,128),(372,126),(371,129),(330,129)],cloth)
    line((340,78,340,83,336,88,334,94,337,103,336,112,330,117),"#17112d")


def cat(d,t):
    # The tail follows a moving tip with a short phase delay along its length.
    prev=(396,128)
    for i in range(1,22):
        f=i/21
        tip=TAU*(2*t-.23*f)
        x=396+round(f*18+math.sin(tip)*f*3)
        y=127-round(3*math.sin(f*math.pi)+f**3*(8+5*math.sin(tip)))
        d.line((prev,(x,y)),INK,3)
        prev=(x,y)
    d.ellipse((381,112,399,130),INK)
    d.ellipse((382,108,394,124),INK)
    d.ellipse((380,102,394,113),INK)
    d.polygon([(380,107),(380,98),(385,104),(389,104),(394,98),(394,107)],INK)
    d.line((380,106,380,98,385,103),GOLD)
    d.line((388,102,394,98,394,101),"#b45f8c")
    d.line((382,112,384,113,381,119,381,126),PEACH)
    d.line((383,113,387,114,393,112),"#d0527b")
    d.point((385,114),GOLD)
    d.line((392,119,395,122,395,126),NAVY)


def render_frames():
    background=sky()
    city=Image.new("RGBA",(W,H))
    drawer=ImageDraw.Draw(city)
    mountains(drawer)
    lights=buildings(drawer)
    viaduct(drawer)
    roof=Image.new("RGBA",(W,H))
    drawer=ImageDraw.Draw(roof)
    cables(drawer)
    rooftop(drawer)
    figure(drawer)
    for i in range(96):
        t=i/96
        screen=background.copy()
        d=ImageDraw.Draw(screen)
        stars(d,t)
        screen.paste(city,mask=city)
        for n,(x,y,w,c) in enumerate(lights):
            if (n*.33+t*(1+n%3))%1 < .27:
                d.line((x,y,x+w,y),c)
        train(d,t)
        screen.paste(roof,mask=roof)
        cat(d,t)
        mark(d,t)
        yield screen


def export(frames, slug, scale=2, delay=100, still=0):
    ASSETS.mkdir(exist_ok=True)
    palette = {}
    result=[]
    for image in frames:
        data=image.convert("RGB")
        for _,rgb in data.getcolors(256) or []:
            palette.setdefault(rgb, len(palette))
        if not 0 < len(palette) <= 256:
            raise ValueError("Too many colors")
        indexed = Image.new("P", image.size)
        indexed.putdata([palette[p] for p in data.get_flattened_data()])
        indexed.putpalette([c for rgb in palette for c in rgb])
        result.append(indexed.resize((image.width*scale,image.height*scale),Image.Resampling.NEAREST))
    colors=[c for rgb in palette for c in rgb]
    for image in result:
        image.putpalette(colors)
    print(slug, len(result), "frames,", len(palette), "colors")
    result[still].save(ASSETS/(slug+".png"),optimize=True)
    result[0].save(ASSETS/(slug+".gif"),save_all=True,append_images=result[1:],
                   duration=delay,loop=0,disposal=1,optimize=True)


if __name__=="__main__":
    export(render_frames(),"dusk",still=49)
