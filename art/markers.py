"""Small animated pixel glyphs for native GitHub headings."""
from PIL import Image, ImageDraw
from dusk import ASSETS


def glyph(kind, frame):
    # Index zero is reserved for transparent pixels.
    img=Image.new('P',(24,24),0)
    cols=["000000","19152f","8f75d6","d3b2ff","584987","74efd2","4090b1","fff4ce","efa354","ffda7d","bb5964"]
    img.putpalette([v for c in cols for v in bytes.fromhex(c)])
    d=ImageDraw.Draw(img)
    if kind=="terminal":
        d.rectangle((2,3,21,18),1)
        d.rectangle((3,2,20,18),1)
        d.rectangle((3,3,20,17),2)
        d.rectangle((4,4,19,15),1)
        d.line((4,3,19,3),3)
        d.line((7,7,10,10,7,13),6,2)
        d.line((7,6,10,9,7,12),5)
        if frame%10<6:
            d.line((12,12,16,12),5,2)
        d.rectangle((9,18,14,20),4)
        d.line((6,20,17,20),1,3)
        d.line((7,20,16,20),3)
        d.point((18,16),7)
    elif kind=="activity":
        heights=(5,6,9,12,14,14,12,9,6,5)
        for i,color in enumerate((2,5,9)):
            x=3+i*7
            y=19-heights[(frame-2*i)%10]
            d.rectangle((x-1,y-1,x+5,20),1)
            d.rectangle((x,y,x+4,19),color)
            d.line((x,y,x+4,y),7)
        d.rectangle((1,20,23,21),1)
        d.line((2,20,22,20),3)
    else:
        sheet=[1,1,1,0,-1,-2,-2,-2,-1,0][frame%10]
        d.rectangle((1,6,21,20),1)
        d.rectangle((2,4,9,17),1)
        d.rectangle((2,7,20,19),8)
        d.rectangle((3,5,8,7),9)
        d.rectangle((5,6+sheet,18,15),1)
        d.rectangle((6,7+sheet,17,14),7)
        d.line((8,8+sheet,15,8+sheet),2)
        d.line((8,10+sheet,13,10+sheet),3)
        d.polygon([(1,20),(4,10),(23,10),(21,20)],1)
        d.polygon([(3,19),(5,11),(22,11),(20,19)],8)
        d.polygon([(4,17),(5,11),(21,11),(20,17)],9)
        d.line((5,11,21,11),7)
        d.line((14,16,18,16),10)
    return img.resize((48,48), Image.Resampling.NEAREST)


if __name__=="__main__":
    for kind in ("terminal","folder","activity"):
        seq=[glyph(kind,i) for i in range(10)]
        seq[0].save(ASSETS/(kind+".png"),transparency=0)
        seq[0].save(ASSETS/(kind+".gif"),save_all=True,append_images=seq[1:],
                    loop=0,transparency=0,disposal=2,duration=160,optimize=False)
