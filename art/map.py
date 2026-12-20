"""Render the two responsive, self-contained rail maps. No scripts or remote fonts."""
import random
from html import escape
from pathlib import Path
from xml.etree import ElementTree

from symbols import symbols

OUT=Path(__file__).resolve().parents[1] / 'assets'
ROUTES=[
    ('Languages', '& web', '#ffb489', ['Python','C++','JavaScript','SQL','HTML5','CSS3']),
    ('Machine', 'learning', '#bc9bff', ['PyTorch','TensorFlow','scikit-learn','BERT','ONNX','XGBoost']),
    ('Data & apps', '', '#58e0cc', ['NumPy','pandas','DuckDB','FastAPI','Flask','Streamlit']),
    ('Dev tools', '', '#7bbcff', ['VS Code','Git','Jupyter','Colab','Docker','GitHub Actions']),
]
CSS="""
text{font-family:'Segoe UI',Arial,sans-serif;fill:#f9f5ff}
.name{font-size:16px;font-weight:600}
.route{font-weight:700;font-size:19px}
.id{font-family:monospace;font-size:19px;fill:#16142f;font-weight:bold}
@keyframes float{0%,100%{transform:translateY(1px)}50%{transform:translateY(-4px)}}
@keyframes pulse{0%,100%{opacity:1}52%{opacity:.42}}
@keyframes turn{to{transform:rotate(360deg)}}
@keyframes hop{0%,100%{transform:translateY(1px)}50%{transform:translateY(-2px)}}
@keyframes blink{0%,42%,48%,100%{transform:scaleY(1)}45%{transform:scaleY(.08)}}
@keyframes beacon{0%,5%{opacity:.85;transform:scale(1.3)}12%,94%{opacity:0;transform:scale(.65)}100%{opacity:.85;transform:scale(1.3)}}
@keyframes drift{to{transform:translateX(var(--span))}}
@keyframes bolt{0%,10%,100%{opacity:1;transform:translate(0,0)}5%{opacity:.72;transform:translate(-2px,3px)}}
@media(prefers-reduced-motion:no-preference){
  .float{animation:float 3.2s ease-in-out infinite;animation-delay:var(--offset)}
  .glint,.cursor{animation:pulse 2.4s ease-in-out infinite;animation-delay:var(--offset)}
  .late{animation-delay:-1.1s}
  .cursor{animation-timing-function:steps(1,end);animation-duration:1.2s}
  .spin{animation:turn 14s linear infinite;transform-origin:24px 24px}
  .rise{animation:hop 2s ease-in-out infinite}
  .bolt{animation:bolt 3.1s ease-in-out infinite}
  .blink{animation:blink 4s infinite;transform-box:fill-box;transform-origin:center}
  .beacon{animation:beacon 7.2s infinite linear;animation-delay:var(--arrival)}
  .runner{animation:drift 7.2s infinite linear;animation-delay:var(--start)}
}
"""


def draw(width, animated=True):
    small = width < 600
    columns, left, line_width = (3,11,390) if small else (6,195,815)
    full_line_height = 92 if small else 111
    block = full_line_height*2+48 if small else full_line_height
    height = 4*block + (18 if small else 28)
    pitch = line_width/columns
    # Each vehicle starts off the left edge. The pulse at every station is
    # phase-locked to the head of its train.
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<title>Languages, machine learning, data and development tools</title>',
        f'<style>{CSS if animated else CSS.split("@keyframes")[0]}</style>',
        '<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2=".68">',
        '<stop stop-color="#2c1d4e"/><stop offset=".48" stop-color="#191732"/><stop offset="1" stop-color="#11243f"/>',
        '</linearGradient>',
        '<pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M0 1H2" stroke="#c1aff3" opacity=".115" stroke-width="2"/></pattern>',
        f'<clipPath id="track"><rect width="{line_width}" height="14" y="-7"/></clipPath>',
        '<path id="star" d="M-4 0H4M0 -4V4" stroke="#ffe2ae" stroke-width="1.5"/>',
        '</defs>',
        '<rect width="100%" height="100%" fill="url(#sky)"/>',
        '<rect width="100%" height="100%" fill="url(#grid)"/>',
    ]
    rng=random.Random(817)
    logos=symbols()
    assert set(logos)=={key for *_,keys in ROUTES for key in keys}
    for i,(label,second,color,tech) in enumerate(ROUTES):
        y=(7 if small else 14)+i*block
        if i:
            svg.append(f'<path d="M16 {y}H{width-16}" stroke="#bcaee2" opacity=".13"/>')
        cy = y+(26 if small else 55)
        cx = 29 if small else 36
        svg.extend([
            f'<rect x="{cx-16}" y="{cy-16}" rx="8" width="32" height="32" fill="{color}"/>',
            f'<text x="{cx}" y="{cy+6}" class="id" text-anchor="middle">{chr(65+i)}</text>'])
        if small:
            svg.extend([
                f'<text x="57" y="{cy+6}" class="route" style="fill:{color}">{escape(label+" "+second)}</text>',
                f'<path stroke="{color}" opacity=".6" d="M{width-47} {cy-7}l-9 14m18-14l-9 14m18-14l-9 14"/>'])
        else:
            svg.append(f'<text x="65" y="{cy+(-3 if second else 6)}" class="route" style="fill:{color}">{escape(label)}</text>')
            if second:
                svg.append(f'<text x="65" y="{cy+20}" class="route" style="fill:{color}">{escape(second)}</text>')
        for row in range(6//columns):
            ty=y+((107+row*full_line_height) if small else 73)
            shift=-(i*1.84+row*2.2+.61)
            back=(i+row)%2
            direction = f'translate({line_width},0) scale(-1,1)' if back else ''
            span = line_width+60
            svg.extend([
                f'<g transform="translate({left} {ty})" fill="{color}">',
                f'<path d="M0 0H{line_width}" stroke="{color}" stroke-width="3" opacity=".35"/>',
                f'<g clip-path="url(#track)"><g transform="{direction}">',
                f'<g class="runner" style="--start:{shift}s;--span:{span}px">',
                f'<path d="M-59 0H-37" stroke="{color}" opacity=".25" stroke-width="3"/>',
                '<rect x="-34" y="-2" width="22" height="4" opacity=".68"/>',
                '<rect x="-10" y="-3" width="19" height="6" rx="2"/>',
                '<rect x="1" y="-2" width="7" height="4" fill="#fff6d8"/>',
                '</g></g></g></g>'])
            for j in range(columns):
                name=tech[row*columns+j]
                x=left+round((j+.5)*pitch)
                delay=shift+7.2*((left+line_width-x if back else x-left)/span)-7.2
                top=ty-(55 if small else 60)
                twinkle=round(rng.uniform(-3.2,0),2)
                label_size=15 if name=='GitHub Actions' else 16
                svg.extend([
                    f'<g transform="translate({x} {ty})" style="--arrival:{delay:.2f}s;--offset:{twinkle}s">',
                    f'<circle r="6" fill="#191730" stroke="{color}" stroke-width="2.6"/>',
                    f'<circle r="2" fill="{color}"/>',
                    f'<g class="beacon" opacity="0"><circle r="12" fill="{color}" opacity=".28"/><circle r="5" fill="#fff5dd"/></g>',
                    f'<text text-anchor="middle" y="24" class="name" style="font-size:{label_size}px">{escape(name)}</text>',
                    f'<g transform="translate(-24 {top-ty})"><g class="float">{logos[name]}</g></g>',
                    '</g>'])
                if (i+j+row)%2==1:
                    svg.append(f'<use href="#star" class="glint" style="--offset:{twinkle}s" x="{x+40}" y="{top+12}"/>')
    svg.append('</svg>')
    source='\n'.join(svg)
    ElementTree.fromstring(source)
    return source


if __name__=="__main__":
    for width,name in [(1024,'stack'),(412,'stack-compact')]:
        for animated in (True,False):
            suffix='.svg' if animated else '-still.svg'
            (OUT/(name+suffix)).write_text(draw(width,animated)+'\n',encoding='utf8')
