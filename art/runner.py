"""A little volcanic trail above the contribution calendar. Pure SVG, no fonts."""
import random


def _motion(pitch, period, count):
    # The next shard passes the hips halfway through each period. Cover 128
    # pixels in the air on either layout, with a parabolic 27-pixel jump.
    half = 6400 / pitch
    start, end = 50 - half, 50 + half
    return f"""<style>
@keyframes runner-track{{to{{transform:translateX(-{pitch * count}px)}}}}
@keyframes runner-jump{{
  0%,{start:.3f}%{{transform:translateY(0);animation-timing-function:cubic-bezier(.333,.667,.667,1)}}
  50%{{transform:translateY(-27px);animation-timing-function:cubic-bezier(.333,0,.667,.333)}}
  {end:.3f}%,100%{{transform:translateY(0)}}
}}
@keyframes runner-dust{{from{{transform:translate(0,0);opacity:1}}to{{transform:translate(-31px,-6px);opacity:0}}}}
@keyframes runner-contact{{0%,{end:.3f}%{{opacity:1}}{start:.3f}%{{opacity:0}}}}
@keyframes runner-flight{{0%,{end:.3f}%{{opacity:0}}{start:.3f}%{{opacity:1}}}}
@keyframes runner-step{{0%{{opacity:1}}25%,100%{{opacity:0}}}}
@keyframes runner-bob{{50%{{transform:translateY(-1px)}}}}
@keyframes runner-tail{{50%{{transform:translateY(-1px)}}}}
@keyframes runner-blink{{0%,47%,51%,100%{{opacity:1}}48%,50%{{opacity:0}}}}
@keyframes runner-star{{50%{{opacity:.25}}}}
@media(prefers-reduced-motion:no-preference){{
  .runner-track{{animation:runner-track {period * count:.1f}s linear infinite}}
  .runner-jump{{animation:runner-jump {period}s linear infinite}}
  .runner-contact{{animation:runner-contact {period}s steps(1) infinite}}
  .runner-flight{{animation:runner-flight {period}s steps(1) infinite}}
  .runner-dust{{animation:runner-dust .4s steps(9) infinite}}
  .runner-step{{animation:runner-step .4s steps(1) infinite}}
  .runner-step:nth-child(2){{animation-delay:-.3s}}
  .runner-step:nth-child(3),.runner-dust:nth-child(2){{animation-delay:-.2s}}
  .runner-step:nth-child(4){{animation-delay:-.1s}}
  .runner-bob{{animation:runner-bob .2s steps(2) infinite}}
  .runner-tail{{animation:runner-tail .4s steps(1) infinite}}
  .runner-blink{{animation:runner-blink 4.8s infinite}}
  .runner-star{{animation:runner-star 2.4s ease-in-out infinite}}
  .runner-late{{animation-delay:-1.2s}}
}}
</style>"""


def _sky(width, sun):
    rng = random.Random(615)
    sky = [
        '<defs><linearGradient id="runner-dusk" x2="0" y2="1">'
        '<stop stop-color="#191843"/><stop offset=".35" stop-color="#623992"/>'
        '<stop offset=".62" stop-color="#d169a1"/><stop offset="1" stop-color="#ffb87e"/>'
        '</linearGradient><linearGradient id="runner-sun" x2="0" y2="1">'
        '<stop stop-color="#fff6b8"/><stop offset="1" stop-color="#ffa069"/></linearGradient>'
        '<path id="runner-spark" d="M-1-5h2v4h3v2h-3v4h-2v-4h-3v-2h3Z"/>'
        '<g id="runner-cloud"><path fill="#ffb48c" d="M0 13h11v-3h6V8h12V5h6V2h9V0h14v3h5v3h5v3h11v2h6v2h19v2H0Z"/>'
        '<path fill="#df739c" d="M5 14h13v-2h14V8h5V5h8V2h11v3h6v3h4v3h11v2h6v2H5Z"/>'
        '<path fill="#b15da1" d="M21 15h15v-3h6v-2h5V7h9v3h6v2h8v3Z"/></g></defs>',
        f'<path fill="url(#runner-dusk)" d="M0 0H{width}V74H0Z"/>',
    ]
    for color in ("#8466b2", "#bf9ada", "#ffdac4"):
        points = ''.join(f'M{rng.randrange(width)} {rng.randrange(3,43)}h2v2h-2Z'
                         for _ in range(width // 35))
        sky.append(f'<path fill="{color}" d="{points}"/>')
    for i in range(width // 82):
        x, y = i * 82 + rng.randrange(16, 72), rng.randrange(6, 29)
        late = " runner-late" if i % 2 else ""
        sky.append(f'<use href="#runner-spark" x="{x}" y="{y}" fill="#ffe8bc" class="runner-star{late}"/>')
    sky.append(f'<g transform="translate({sun} 19)">'
               '<path fill="#ffac8a" opacity=".18" d="M-12-4H12V0H19V5H24V13H28V34H-28V13H-24V5H-19V0H-12Z"/>'
               '<path fill="url(#runner-sun)" d="M-8 0H8V2H13V5H16V8H19V12H21V17H23V24H-23V17H-21V12H-19V8H-16V5H-13V2H-8Z'
               'M-23 26H23V30H-23ZM-21 32H21V35H-21ZM-18 38H18V40H-18ZM-14 43H14V45H-14Z"/></g>')
    clouds = [(-31, 30), (sun + 15, 30), (sun - 93, 40)]
    if width > 600:
        clouds.extend([(190, 28), (350, 42), (width - 66, 23)])
    for x, y in clouds:
        sky.append(f'<use href="#runner-cloud" x="{x}" y="{y}"/>')
    return ''.join(sky)


def _hills(width, peak, sun):
    # Successive folds in the volcanic ridge catch the light from the right.
    horizon = []
    for layer, color in enumerate(("#a95289", "#71418a")):
        rng = random.Random(408 + layer)
        commands = ["M0 76"]
        y = 48 + layer * 10
        x = 0
        while x < width:
            x += rng.randint(7, 18)
            y = max(44, min(61, y + rng.randrange(-5, 6)))
            valley = max(0, 65 - abs(x - sun) // 3)
            commands.append(f'V{max(y + layer * 10, valley)}H{x}')
        horizon.append(f'<path fill="{color}" d="{"".join(commands)}V77H0Z"/>')
    volcano = f"""<g transform="translate({peak} 29)">
<path fill="#563680" d="M-144 47V43H-119V39H-103V37H-91V35H-80V31H-66V28H-56V24H-45V20H-38V17H-33V14H-28V11H-22V8H-18V4H-14V1H-7V3H2V0H10V4H15V7H21V11H25V14H32V18H37V21H47V24H55V27H65V31H75V35H93V38H115V42H136V47Z"/>
<path fill="#944e90" d="M-14 1H-7V3H2V0H10V4H15V7H21V11H25V14H32V18H37V21H47V24H55V27H65V31H75V35H93V38H115V42H76V39H60V35H51V32H41V29H34V26H27V22H21V19H16V15H11V12H7V9H4V12H1V16H-2V22H-6V28H-11V30H-15V27H-12V21H-9V15H-6V10H-4V7H-14Z"/>
<path fill="#ef8594" d="M-10 3H3V0H10V4H15V7H21V11H25V14H32V17H23V14H17V11H12V8H7V5H-10Z"/>
<path fill="#764091" d="M-18 10h5v4h-4v4h-5v4h-6v4h-6v-3h4v-4h7v-4h5ZM10 18h4v5h4v4h5v4h-7v-4h-4v-4h-2Z"/>
</g>"""
    return horizon[0] + volcano + horizon[1]


def _city(width):
    rng = random.Random(87)
    walls, edges, windows = [], [], [[], [], []]
    x = -4
    while x < width:
        w = rng.randint(11, 23)
        y = rng.randint(59, 81)
        walls.append(f'M{x} 95V{y}h4v-3h6v3h{w-10}V95Z')
        edges.append(f'M{x+w-4} {y}h4V94h-4Z')
        if rng.random() < .26:
            walls.append(f'M{x+5} {y}v-11h2v11Z')
            windows[0].append(f'M{x+5} {y-12}h2v2h-2Z')
        for xx in range(x + 2, x + w - 5, 5):
            for yy in range(y + 3, 89, 6):
                if rng.random() < .4:
                    windows[rng.randrange(3)].append(f'M{xx} {yy}h3v2h-3Z')
        x += w + rng.randint(1, 4)
    layers = zip(("#2a2057", "#4c306c", "#ffb787", "#a66091", "#79549d"),
                 (walls, edges, *windows))
    return (f'<path fill="#422a68" d="M0 73H{width}V95H0Z"/>'
            + ''.join(f'<path fill="{color}" d="{"".join(paths)}"/>' for color, paths in layers)
            + f'<path fill="#181737" d="M0 89H{width}V95H0Z"/>')


def _track(width, center, pitch, count):
    # One complete period of the terrain, plus a second copy for a seamless loop.
    colors = (("#ff965b", "#e85169", "#fff099"), ("#b777ff", "#6c50d9", "#ffcaff"),
              ("#ff77ac", "#c93b85", "#ffdc97"))
    tiles = []
    for i in range(count):
        x = center + pitch // 2 + i * pitch
        mid, shadow, light = colors[i]
        tiles.append(f"""<g transform="translate({x} 95)">
<path fill="#15122e" d="M-14 0V-12H-8V-9H-6V-17H-4V-21H-2V-23H2V-21H4V-17H6V-10H9V-13H14V0Z"/>
<path fill="{mid}" d="M-5-2V-15L0-21L5-15V-2ZM-12-10L-7-7V-2H-10ZM7-7L12-11L11-2H7Z"/>
<path fill="{shadow}" d="M0-20L5-15V-2H0ZM-12-10L-9-5V-2H-11ZM12-11L11-2H8Z"/>
<path fill="{light}" d="M-5-15L0-21L3-17L0-18L-3-14V-9H-5ZM-12-10L-7-7V-5ZM7-7L12-11L8-5Z"/>
<use href="#runner-spark" x="8" y="-21" class="runner-star" fill="#ffeabe"/></g>""")
    return f"""<defs>
<pattern id="runner-stone" width="{pitch // 2}" height="17" patternUnits="userSpaceOnUse" y="95">
<path fill="#201939" d="M0 0H{pitch // 2}V17H0Z"/>
<path fill="#855294" d="M0 0H{pitch // 2}V5H86V8H70V5H53V9H44V5H16V7H10V5H0Z"/>
<path fill="#ffae88" d="M0 0H{pitch // 2}V2H0Z"/>
<path fill="#54397b" d="M3 9h4v3H3ZM28 7h9v3h-9ZM58 13h5v3h-5ZM92 8h13v3H92ZM128 9h6v4h-6ZM148 6h12v3h-12Z"/>
<path fill="#ffdf9a" d="M8 0h22v2H8ZM42 0h9v2h-9ZM89 0h15v2H89Z"/>
</pattern>
<g id="runner-shards">{''.join(tiles)}</g></defs>
<g class="runner-track"><path fill="url(#runner-stone)" d="M0 95H{width+pitch*count}V112H0Z"/>
<use href="#runner-shards"/><use href="#runner-shards" x="{pitch*count}"/></g>"""


def _legs():
    # Four phases of the stride, painted one pixel at a time at the final scale.
    poses = {
        "reach": "M14 14h4v1h1v2h-1v1h2v2h-5v-3h-1Z",
        "plant": "M13 13h4v3h-1v2h1v2h-5v-2h1Z",
        "push": "M13 13h4v4h-3v1h-2v1H8v-3h2v1h1v-1h2Z",
        "fold": "M13 13h5v4h-2v1h-3v-1h-2v-2h2Z",
    }
    shapes = ''.join(f'<path id="runner-{name}" d="{d}" stroke="#10182f" stroke-width="1.6" '
                     f'paint-order="stroke" fill="currentColor"/>' for name,d in poses.items())

    def step(i):
        names = tuple(poses)
        return (f'<use href="#runner-{names[(i+2)%4]}" x="2" color="#18798a"/>'
                f'<use href="#runner-{names[i]}" color="#36b8ad"/>')

    frames = ''.join(f'<g class="runner-step" opacity="{int(i==2)}">{step(i)}</g>'
                     for i in (2, 3, 0, 1))
    return (f'<defs>{shapes}</defs><g class="runner-contact">{frames}</g>'
            '<g class="runner-flight" opacity="0">'
            '<use href="#runner-reach" x="1" y="-1" color="#18798a"/>'
            '<use href="#runner-push" color="#36b8ad"/></g>')


def _dinosaur(center):
    return f"""<g transform="translate({center} 95)">
<path fill="#160f2d" opacity=".7" d="M-23-1h46v3h-46Z"/>
<g class="runner-contact" fill="#ffca99">
<path class="runner-dust" d="M-20-5h6v3h-6ZM-26-8h3v3h-3Z"/>
<path class="runner-dust" d="M-22-3h5v2h-5ZM-18-6h3v2h-3Z"/>
</g>
<g class="runner-jump"><g transform="translate(-45 -63) scale(3)">
{_legs()}
<g class="runner-bob">
<g class="runner-tail">
<path fill="#10182f" d="M0 8h2v1h2v1h2v1h6v6H8v-1H6v-1H4v-1H3v-1H2v-1H1v-2H0Z"/>
<path fill="#5cdec1" d="M2 10h2v1h2v1h6v4H8v-1H6v-1H4v-1H3v-1H2Z"/>
<path fill="#289b9b" d="M4 13h3v1h5v2H8v-1H6v-1H4Z"/>
</g>
<path fill="#10182f" d="M7 12V9h2V7h2V6h2V4h3V2h2V1h2V0h6v1h2v2h3v1h1v1h1v4h-1v1h-2v1h-7v1h2v2h-2v-1h-1v2h-1v1h-1v1h-2v1h-6v-1H9v-1H8v-2H7Z"/>
<path fill="#ff876a" d="M8 11v-1h2V8h2V7h2V5h2v6Z"/>
<path fill="#ffe596" d="M8 10h1v1H8Zm3-2h1v1h-1Zm3-3h1v1h-1Z"/>
<path fill="#45ceb4" d="M8 12h2v-2h2V9h2V7h2V5h1V3h2V2h2V1h5v1h1v2h4v1h1v4h-2v1h-8v2h-1v3h-1v1h-2v1h-6v-1H9v-1H8Z"/>
<path fill="#89fbd3" d="M9 12h1v-2h2V9h2V7h2V5h1V3h2V2h2V1h5v1h1v2h4v1h1v3H21v1h-3v2h-2v2H9Z"/>
<path fill="#ddffde" d="M17 4h2V3h2V2h4v1h-4v1h-2v1h-2Zm10 0h3v1h-3Z"/>
<path fill="#26a7a6" d="M10 12h2v1h-2Zm3-2h2v1h-2Zm2-2h1v1h-1Zm-6 7h3v1h3v1h-3v-1H9Z"/>
<path fill="#ffdf9c" d="M15 16h2v-1h1v-2h1v-2h1v-1h2V9h8v1h-8v2h-1v3h-1v1h-2v1h-3Z"/>
<path fill="#fff6c9" d="M18 15v-2h1v-2h2v2h-1v2Z"/>
<path fill="#10182f" d="M20 6h4v1h-4Zm5 1h1v1h6v1h-6V8h-1Zm5-2h1v1h-1Z"/>
<g class="runner-blink">
<path fill="#f4fff0" d="M19 4h1V3h3v1h1v3h-1v1h-3V7h-1Z"/>
<path fill="#10213c" d="M20 4h3v1h1v2h-1v1h-2V7h-1Z"/>
<path fill="#ffffff" d="M21 5h1v1h-1Z"/>
<path fill="#3dbec5" d="M22 7h1v1h-1Z"/></g>
<path fill="#ff9581" d="M18 8h3v1h-3Z"/>
<path fill="#fffce5" d="M27 9h1v1h-1Z"/>
<path fill="#117785" d="M18 11h1v1h2v1h2v1h-3v-1h-2Z"/>
<path fill="#68e7bd" d="M19 11h2v1h2v1h-2v-1h-2Z"/>
</g></g></g></g>"""


def strip(width, animated=True):
    """Return a 112-unit-high fragment, clipped to the calendar width."""
    small = width < 600
    center, pitch, period, count = (76, 224, 1.6, 2) if small else (136, 344, 2.4, 3)
    sun = round(width * .66)
    return ''.join((
        '<g shape-rendering="crispEdges">',
        _motion(pitch, period, count) if animated else '',
        f'<defs><clipPath id="runner-clip"><rect width="{width}" height="112"/></clipPath></defs>',
        '<g clip-path="url(#runner-clip)">',
        _sky(width, sun), _hills(width, round(width * .49), sun), _city(width),
        _track(width, center, pitch, count), _dinosaur(center),
        '</g></g>',
    ))
