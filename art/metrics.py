"""Render stats, a repository-count ranking and a height map from a single calendar."""
from datetime import date
from html import escape
from itertools import groupby
from arcade import MONTHS, weeks

ICONS = {
    'Contributions': ('#66e8c6', 'M0 6h4v4H0zM6 6h4v4H6zM12 6h4v4h-4zM6 0h4v4H6zM12 0h4v4h-4zM0 12h4v4H0zM6 12h4v4H6z'),
    'Active days': ('#ba9afa', 'M2 2h2V0h2v2h5V0h2v2h2v1h1v12h-1v1H1v-1H0V3h2zm0 4v8h12V6zm2 2h3v3H4zm5 0h3v3H9z'),
    'Longest streak': ('#ff935f', 'M6 0h3v2h2v3h2v3h2v5h-2v2H3v-2H1V8h2V5h1v3h2zm1 8v2H5v4h6v-3H9V8z'),
    'Public repos': ('#72bbff', 'M2 0h13v13h-2v-1H4V2H2zM2 2H1v12h1v2h3v-2H3V2zm5 0v8h2V8h1v2h2V2zM7 14h8v2H7z'),
    'Stars earned': ('#ffcf76', 'M7 0h2v2h1v3h6v2h-2v2h-2v3h1v4h-2v-1H9v-1H7v1H5v1H3v-4h1V9H2V7H0V5h6V2h1z'),
    'Followers': ('#f58fbd', 'M1 1h5v2h1v1h2V3h1V1h5v2h1v6h-2v2h-2v2h-2v2H6v-2H4v-2H2V9H0V3h1z'),
}

COLORS = {'Jupyter Notebook': '#ffad6d', 'Python': '#65b7ff', 'JavaScript': '#ffe382',
          'C++': '#c699ff', 'CSS': '#f28cb6', 'HTML': '#ff826d', 'Dockerfile': '#5ee2da'}
FONT = 'Segoe UI,Arial,sans-serif'
MUTED = '#c0c3e0'
WHITE = '#fff8ef'


def text(x, y, s, size=18, weight=500, color=WHITE, anchor='start'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}">{escape(str(s))}</text>')


def numbers(stats, small):
    days = stats['calendar']
    active = sum(bool(d[1]) for d in days)
    longest = max((sum(1 for _ in days_on) for on, days_on in
                   groupby(days, key=lambda d: d[1] > 0) if on), default=0)
    values = [sum(d[1] for d in days), active, longest, stats['repos'], stats['stars'], stats['followers']]
    out = [text(24 if small else 32, 42, 'GitHub stats', 23, 700)]
    for i, ((label, (color, icon)), value) in enumerate(zip(ICONS.items(), values)):
        x = (24 if small else 32) + i%2 * (201 if small else 235)
        y = 70 + i//2*80
        value_text = f'{value:,}' + (' days' if i == 2 and value != 1 else ' day' if i == 2 else '')
        out += [f'<path transform="translate({x} {y+1})" fill="{color}" fill-rule="evenodd" d="{icon}"/>',
                text(x+25,y+15,label,17,500,MUTED), text(x,y+52,value_text,32,700)]
    return out


def language_bars(stats, small, animated):
    x, y = (24, 297) if small else (535, 0)
    span = 382 if small else 455
    bar = x + 180
    ranking = sorted(stats['used_in'], key=lambda s: (-stats['used_in'][s], -stats['languages'][s], s))[:7]
    maximum = max(stats['used_in'].values())
    rule = 'M24 304H406' if small else 'M499 28V286'
    out = [f'<path d="{rule}" stroke="#474567"/>',
           text(x, y+42, 'Top languages', 23, 700),
           text(x+span, y+42, 'Projects', 17, 500, MUTED, 'end')]
    for i, name in enumerate(ranking):
        cy = y+76+i*33
        value = stats['used_in'][name]
        color = COLORS.get(name, ['#9caafb','#70e2af','#ffd978'][i%3])
        length = round((x+span-bar-40) * value / maximum, 1)
        label = name if len(name) <= 17 else name[:16]+'…'
        out.extend([
            f'<rect x="{x}" y="{cy-6}" width="12" height="12" fill="{color}" rx="3"/>',
            text(x+21,cy+6,label,17,600),
            f'<rect x="{bar}" y="{cy-5}" width="{x+span-bar-40}" height="10" rx="5" fill="#373959"/>',
            f'<rect x="{bar}" y="{cy-5}" width="{length}" height="10" rx="5" fill="{color}"/>',
            text(x+span,cy+6,value,18,700,color,'end')])
        if animated:
            out.append(f'<rect x="{bar}" y="{cy-5}" width="{length}" height="10" rx="5" fill="url(#scan)"/>')
    out.append(text(x,y+309,'Public projects only, excluding forks and this profile.',16,400,MUTED))
    return out


def terrain(days, width, base, animated):
    """One prism per calendar day. X moves across weeks and Y moves from Sunday to Saturday."""
    small = width < 600
    grid = weeks(days)
    peak_date, peak, _ = max(days, key=lambda d: d[1])
    d = date.fromisoformat(peak_date)
    subtitle = f'{d.day} {MONTHS[d.month-1]} {d.year}    ·    {peak:,} contributions'
    if small:
        pad, rise, slant, depth, slope, tower, bottom = 18, 58, 8, 5, 6, 48, 9
    else:
        pad, rise, slant, depth, slope, tower, bottom = 32, 116, 19, 11, 3, 96, 15
    dx = (width-2*pad-slant*7)/len(grid)
    dy = rise/len(grid)
    horizon = base + (136 if small else 121)
    near = horizon+rise+depth*7
    left = pad+7*slant
    right = width-pad
    # A dark base, lit tile tops and two shadow faces for each active day.
    out = [f'<rect y="{base}" width="{width}" height="500" fill="url(#night)"/>',
           text(pad,base+39,'Contribution map',22,700),
           text(pad,base+69,'Peak day',16,600,'#ffcd87'),
           text(pad+83,base+69,subtitle if peak else '—',16,500,MUTED),
           f'<path fill="#181832" d="M{pad} {horizon+rise}l{slant*7} {depth*7}L{right} {near-rise}v{bottom}'
           f'L{left} {near+bottom}l{-slant*7} {-depth*7}z"/>',
           f'<path fill="#2c2c59" d="M{left} {near}L{right} {near-rise}v{bottom}L{left} {near+bottom}z"/>']
    tiles, towers, beacon = [], [], []
    for col, week in enumerate(grid):
        for row, (day, count, level) in week.items():
            x = pad + col*dx + row*slant
            y = horizon + rise - col*dy + row*depth
            shape = f'l{dx:.2f} {-dy:.2f} {slant} {depth} {-dx:.2f} {dy:.2f}z'
            tiles.append(f'M{x:.2f} {y:.2f}{shape}')
            if not count:
                continue
            h = slope+round(tower*count/peak, 1)
            if day == peak_date:
                mx, my = round(x+(slant+dx)/2,2), round(y-h+(depth-dy)/2,2)
                pulse = ('<animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/>'
                         if animated else '')
                beacon = [f'<g transform="translate({mx} {my}) scale({.7 if small else 1})">',
                          '<path d="M0 -3V-18" stroke="#ffb26a" stroke-width="2"/>',
                          '<g><circle cy="-25" r="12" fill="#ffbb69" opacity=".16"/>',
                          '<path fill="#ffdb8f" d="M-2 -33H2V-29H4V-27H8V-23H4V-21H2V-17H-2V-21H-4V-23H-8V-27H-4V-29H-2Z"/>',
                          '<rect x="-2" y="-27" width="4" height="4" fill="#fff9e5"/>',pulse,'</g></g>']
            crown, face, side = (
                ('#ffda90','#f08865','#b45970') if count == peak else
                ('#78ffe3','#27b9b0','#187985') if level==4 else
                ('#83bbff','#477ed4','#4051a9') if level==3 else
                ('#c5a9ff','#8968e0','#6053bf'))
            # Paint from back to front, keeping the front edges of dense weeks readable.
            towers.append((row-col, row, f'<g><title>{day} · {count}</title>'
                           f'<path fill="{side}" d="M{x:.1f} {y-h:.1f}l{slant} {depth}v{h}l{-slant} {-depth}z"/>'
                           f'<path fill="{face}" d="M{x+slant:.1f} {y+depth-h:.1f}l{dx:.2f} {-dy:.2f}v{h}l{-dx:.2f} {dy:.2f}z"/>'
                           f'<path fill="{crown}" d="M{x:.1f} {y-h:.1f}{shape}"/></g>'))
        start = next((date.fromisoformat(day) for day,_,_ in week.values() if day.endswith('-01')),None)
        if start and (not small or start.month%2 == 0) and col < len(grid)-1:
            out.append(text(round(left+col*dx),round(near+bottom+23-dy*col),MONTHS[start.month-1],
                            14 if small else 16,500,MUTED,'middle'))
    out.append('<path fill="url(#land)" stroke="#161c3a" stroke-width=".95" d="' + ''.join(tiles) + '"/>')
    if animated:
        out.append('<path fill="url(#scan)" d="' + ''.join(tiles) + '"/>')
    out.extend(t for _,_,t in sorted(towers))
    out.extend(beacon)
    return out, near+bottom+42


def draw(stats, width, animated=True):
    small = width < 600
    body = numbers(stats,small)+language_bars(stats,small,animated)
    terrain_svg, height = terrain(stats['calendar'],width,633 if small else 337,animated)
    moving = ''.join(f'<animate attributeName="{k}" values="{v}" keyTimes="0;.8;1" dur="5.6s" repeatCount="indefinite"/>'
                     for k,v in [('x1','-.27;1.05;1.05'),('x2','0;1.32;1.32')]) if animated else ''
    return '\n'.join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        f'<title>GitHub activity and language use in public projects, as of {stats["calendar"][-1][0]}</title>',
        f'<style>text{{font-family:{FONT};font-variant-numeric:tabular-nums}}</style>',
        '<defs><linearGradient id="back" x2=".92" y2="1"><stop stop-color="#241c40"/><stop offset="1" stop-color="#152342"/></linearGradient>',
        '<linearGradient id="night" x2=".8" y2=".85"><stop stop-color="#14152f"/><stop offset="1" stop-color="#221a42"/></linearGradient>',
        '<linearGradient id="land" x2="1" y2=".2"><stop stop-color="#684f9a"/><stop offset=".5" stop-color="#414880"/>'
        '<stop offset="1" stop-color="#306683"/></linearGradient>',
        '<linearGradient id="scan" x1="0" x2=".25"><stop stop-color="#d0fbff" stop-opacity="0"/>'
        '<stop offset=".6" stop-color="#d0fbff" stop-opacity=".37"/><stop offset="1" stop-color="#d0fbff" stop-opacity="0"/>'
        +moving+'</linearGradient></defs>',
        '<rect width="100%" height="100%" fill="url(#back)"/>',
        *body, *terrain_svg, '</svg>'])
