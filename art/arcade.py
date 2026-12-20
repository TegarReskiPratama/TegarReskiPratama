"""A calendar-chomping snake. One unit of travel is one day-sized square."""
from datetime import date
from math import ceil

import runner

TILES = ['#323454', '#385e81', '#2d929b', '#3bceb1', '#9ef6c7']
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def weeks(days):
    offset = (date.fromisoformat(days[0][0]).weekday() + 1) % 7
    grid = []
    for idx, item in enumerate(days, offset):
        col, row = divmod(idx, 7)
        if col == len(grid):
            grid.append({})
        grid[col][row] = item
    return grid


def course(grid, wrap):
    """Visit every active square once. Between bites the snake weaves through empty weeks."""
    points = [(-2, 3, 0)]
    hits = {}
    row = 3
    for col, week in enumerate(grid):
        panel, x = divmod(col, wrap)
        if col == wrap:
            points.extend([(wrap + 1, row, 0), (-2, row, 1)])
        points.append((x, row, panel))
        targets = sorted(r for r in week if week[r][1])
        if targets:
            # Approach the cluster from above or below. No food is skipped on the way.
            if row > (targets[0] + targets[-1]) / 2:
                targets.reverse()
        elif col % 4 == 1:
            targets = [[1, 4, 2, 5, 3, 1, 5, 2][(col // 4) % 8]]
        for goal in targets:
            if goal != row:
                points.append((x, goal, panel))
                row = goal
    points.append(((len(grid)-1) % wrap + 3, row, (len(grid)-1)//wrap))
    # Both track lengths match except for the covered hop to the second line on phones.
    step = 0
    logical, physical = [0], [0]
    for (x, y, i), (xx, yy, j) in zip(points, points[1:]):
        travel = abs(xx-x) + abs(yy-y)
        if i == j:
            for n in range(travel):
                step += 1
                pos = (x + (xx-x)*(n+1)//travel, y + (yy-y)*(n+1)//travel, i)
                hits.setdefault(pos, step)
        else:
            step += 1
            travel = ((xx-x)**2 + (yy-y+10)**2)**.5
        logical.append(step)
        physical.append(physical[-1] + travel)
    return points, hits, logical, physical


def draw(days, width, animated=True):
    grid = weeks(days)
    small = width < 600
    wrap = ceil(len(grid)/2) if small else len(grid)
    pitch = (width - (34 if small else 70)) // wrap
    left = (width - (wrap-1)*pitch) // 2
    top = 150 if small else 165
    baseline = top+(17 if small else 7)*pitch + 16
    height = baseline + 23

    def xy(x, y, panel):
        return left + pitch*x, top + pitch*(y + panel*10)

    path, hits, logical, physical = course(grid, wrap)
    length = logical[-1]
    speed = max(8, length / 27)
    duration = length / speed
    start = min((v for (x, y, panel), v in hits.items() if panel == 0 and
                 0 <= x < wrap and grid[x].get(y, ('',0))[1]), default=17)
    phase = max(11, start-3)
    timer = f'dur="{duration:.5f}s" repeatCount="indefinite"'
    begin = f'begin="-{phase/speed:.5f}s"'
    points = ' '.join('%s,%s' % xy(*p) for p in path)
    boxes = ''.join(f'<rect x="{left-pitch}" y="{top-pitch+10*pitch*i}" width="{(wrap+1)*pitch}" height="{8*pitch}"/>'
                    for i in range(2 if small else 1))
    size = pitch-3
    summary = f'{sum(i[1] for i in days):,} contributions from {days[0][0]} to {days[-1][0]}'
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        f'<title>{summary}</title>',
        '<style>text{font-family:Segoe UI,Arial,sans-serif;fill:#ccc9eb;font-weight:500;font-size:16px}</style>',
        '<defs>',
        '<linearGradient id="floor" x2="0" y2="1"><stop stop-color="#251839"/><stop offset="1" stop-color="#131932"/></linearGradient>',
        f'<rect id="cell" x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" rx="2.8"/>',
        f'<path id="course" d="M{points}"/>',
        f'<clipPath id="board">{boxes}</clipPath>',
        '<path id="crunch" d="M-14 0h-5M14 0h5M0 -14v-5M0 14v5M10 10l3 3M-10 10l-3 3M10 -10l3 -3M-10 -10l-3 -3" stroke="#ffe397" stroke-width="2.6"/>',
        '</defs>',
        '<rect width="100%" height="100%" fill="url(#floor)"/>',
        runner.strip(width, animated),
    ]
    cells = []
    bursts = []
    for col, week in enumerate(grid):
        panel, slot = divmod(col, wrap)
        month_start = next((date.fromisoformat(day) for day, _, _ in week.values()
                            if day.endswith('-01')), None)
        if month_start and slot < wrap-1:
            x, y = xy(slot, 0, panel)
            svg.append(f'<text x="{x-size//2}" y="{y-pitch-4}">{MONTHS[month_start.month-1]}</text>')
        for row, (day, count, level) in week.items():
            x, y = xy(slot,row,panel)
            cells.append(f'<use href="#cell" x="{x}" y="{y}" fill="{TILES[0]}"/>')
            if count:
                t = hits[(slot,row,panel)] / length
                eaten = ''
                if animated:
                    eaten = (f'<animate attributeName="opacity" values="1;0;0" keyTimes="0;{t:.7f};1" '
                             f'calcMode="discrete" {timer} {begin}/>')
                    end = min(.999999, t+.29/duration)
                    bursts.append(f'<use href="#crunch" x="{x}" y="{y}" opacity="0">'
                                  f'<animate attributeName="opacity" values="0;0;1;0;0" '
                                  f'keyTimes="0;{t-.0001:.7f};{t:.7f};{end:.7f};1" {timer} {begin}/></use>')
                cells.append(f'<use href="#cell" x="{x}" y="{y}" fill="{TILES[level]}">'
                             f'<title>{day} · {count}</title>{eaten}</use>')
    svg.extend(cells)
    svg.append('<g clip-path="url(#board)">')
    segments = ['#ffca6d','#ffb368','#ff936b','#fc7f85','#f1749f','#d66dc1','#bc76de','#a488f2','#9284df']
    # The head and tail share the same path. On mobile the jump between panels is hidden.
    def fractions(seq):
        return ';'.join(f'{v / seq[-1]:.7f}' for v in seq)
    timing = (f'calcMode="linear" keyTimes="{fractions(logical)}" keyPoints="{fractions(physical)}"'
              if small else 'calcMode="paced"')
    free = max(range(wrap-9), key=lambda c: sum(not grid[i].get(3, ('',0))[1] for i in range(c,c+9)))
    for idx in reversed(range(len(segments))):
        if animated:
            svg.append(f'<g><animateMotion {timer} begin="-{(phase-idx*.85)/speed:.5f}s" '
                       f'rotate="auto" {timing}><mpath href="#course"/></animateMotion>')
        else:
            x,y = xy(free+8-idx,3,0)
            svg.append(f'<g transform="translate({x},{y})">')
        s = pitch/18 * (1 if idx < 5 else 1 - .09*(idx-4))
        svg.append(f'<g transform="scale({s:.3f})">')
        if idx == 0:
            svg.extend([
                '<path d="M8 0H15L18 3M15 0L18 -3" stroke="#ff7587" stroke-width="2" fill="none"/>',
                '<rect x="-10" y="-11" width="21" height="22" rx="6" fill="#ffb153" stroke="#281838" stroke-width="1.8"/>',
                '<rect x="-8" y="-9" width="17" height="16" rx="4" fill="#ffdf81"/>',
                '<path d="M-6 -7H0" stroke="#fff4c3" stroke-width="2"/>',
                '<path d="M4 -7V-3M4 3V7" stroke="#251638" stroke-width="3.8"/>'])
        else:
            svg.append(f'<rect x="-8" y="-8" width="16" height="16" rx="4" fill="{segments[idx]}"/>'
                       '<path d="M-5 -5H4" stroke="white" opacity=".4" stroke-width="2.2"/>')
        svg.append('</g></g>')
    svg.extend(bursts)
    svg.append('</g>')
    first, last = [date.fromisoformat(d[0]) for d in (days[0],days[-1])]
    period = ' – '.join(f'{MONTHS[d.month-1]} {d.year}' for d in (first,last))
    svg.append(f'<text x="{left-size//2}" y="{baseline}">{period}</text>')
    x0 = width-left-126
    svg.append(f'<text x="{x0-19}" text-anchor="end" y="{baseline}">Less</text>')
    for i, c in enumerate(TILES):
        svg.append(f'<use href="#cell" x="{x0+i*18}" y="{baseline-6}" fill="{c}"/>')
    svg.append(f'<text x="{x0+90}" y="{baseline}">More</text></svg>')
    return '\n'.join(svg)
