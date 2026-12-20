"""Generate profile art with Python 3.11+. No packages or browser required.

python art/build.py map                 # Indonesia map variants in assets/
python art/build.py activity OUTPUT     # daily GitHub stats and calendar in OUTPUT
"""
from argparse import ArgumentParser
from pathlib import Path
from xml.etree import ElementTree

import arcade
import data
import metrics
import nusantara


def write_variants(output, name, render):
    output.mkdir(parents=True, exist_ok=True)
    for width, size in ((1024,''), (430,'-compact')):
        for live, motion in ((True,''), (False,'-still')):
            svg = render(width,live).strip()
            root = ElementTree.fromstring(svg)
            ids = [node.attrib['id'] for node in root.iter() if 'id' in node.attrib]
            if len(ids) != len(set(ids)):
                raise ValueError(f'Duplicate SVG id in {name}')
            for node in root.iter():
                ref = node.get('href')
                if ref and (not ref.startswith('#') or ref[1:] not in ids):
                    raise ValueError(f'Invalid SVG reference in {name}')
            if ('@keyframes' in svg or '<animate' in svg) != live:
                raise ValueError(f'Animation mismatch for {name}')
            path = output / f'{name}{size}{motion}.svg'
            path.write_text(svg+'\n', encoding='utf-8', newline='\n')
            print(f'{path.name} ({path.stat().st_size:,} bytes)')


def activity(output, stats):
    days = stats['calendar']
    write_variants(output, 'arcade', lambda w, live: arcade.draw(days,w,live))
    write_variants(output, 'metrics', lambda w, live: metrics.draw(stats,w,live))
    # Keep the precise numbers available as text to visitors using screen readers.
    summary = [
        '# GitHub activity', '',
        f'{days[0][0]} to {days[-1][0]} · {sum(d[1] for d in days):,} public contributions '
        f'on {sum(bool(d[1]) for d in days)} days.', '',
        '| Public repositories | Stars on original projects | Followers |',
        '|---:|---:|---:|',
        f'| {stats["repos"]} | {stats["stars"]} | {stats["followers"]} |', '',
        '## Languages in public projects', '',
        'Each project counts once per language. Forks and the profile repository are excluded.', '',
        '| Language | Projects | Bytes |', '|---|---:|---:|',
    ]
    ranking = sorted(stats['used_in'], key=lambda s: (-stats['used_in'][s], -stats['languages'][s], s))
    summary.extend(f'| {lang} | {stats["used_in"][lang]} | {stats["languages"][lang]:,} |'
                   for lang in ranking)
    summary += ['', '## Active days', '', '| Date | Contributions |', '|---|---:|']
    summary.extend(f'| {day} | {n} |' for day, n, _ in reversed(days) if n)
    (output/'README.md').write_text('\n'.join(summary)+'\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    tasks = parser.add_subparsers(dest='task',required=True)
    tasks.add_parser('map')
    tasks.add_parser('activity').add_argument('output', type=Path)
    args = parser.parse_args()
    if args.task == 'map':
        write_variants(Path(__file__).resolve().parents[1]/'assets','nusantara',nusantara.draw)
    else:
        activity(args.output, data.collect())
