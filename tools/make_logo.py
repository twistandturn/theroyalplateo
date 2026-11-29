"""Regenerates the SVG logo files. Wordmark text is converted to vector paths,
so the logo looks the same everywhere without any font installed.
Usage: python3 make_logo.py <folder containing the @fontsource .woff files>
Needs: pip install fonttools"""
import sys, glob, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'logo')
GOLD, BURGUNDY, CREAM = '#C9A45C', '#501C29', '#F8F3EA'

def font(name):
    return TTFont(glob.glob(f'{SRC}/**/{name}.woff', recursive=True)[0])
SERIF = font('cormorant-garamond-latin-600-normal')
SCRIPT = font('great-vibes-latin-400-normal')

def text(f, s, size, x, y, fill, track=0, anchor='middle'):
    gs, cmap, hm = f.getGlyphSet(), f.getBestCmap(), f['hmtx']
    k = size / f['head'].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    width = sum(hm[n][0] * k for n in names) + track * (len(s) - 1)
    cx = x - width / 2 if anchor == 'middle' else x
    out = []
    for n in names:
        pen = SVGPathPen(gs); gs[n].draw(pen); d = pen.getCommands()
        if d:
            out.append(f'<path transform="translate({cx:.2f} {y}) scale({k:.5f} {-k:.5f})" d="{d}"/>')
        cx += hm[n][0] * k + track
    return f'<g fill="{fill}">' + ''.join(out) + '</g>', width

def emblem(c):
    """Crown over a cloche, framed by a plate rim, with fork and spoon. 200 x 168 box."""
    return f'''<g fill="{c}">
<path d="M66 44 57 17q9 9 17 10 8 0 12-10 5 8 8 8-3-9 6-21 9 12 6 21 3 0 8-8 4 10 12 10 8-1 17-10l-9 27z"/>
<circle cx="57" cy="14" r="3.2"/><circle cx="100" cy="2.8" r="2.8"/><circle cx="143" cy="14" r="3.2"/>
<rect x="66" y="48" width="68" height="5" rx="2.5"/>
<path d="M62 123a38 36 0 0 1 76 0z"/><circle cx="100" cy="82.5" r="5"/>
<rect x="52" y="128" width="96" height="4.5" rx="2.25"/>
<path d="M36.2 70h2.600v21h2.900V70h2.600v21h2.900V70h2.600v25c0 6-3.2 9-5.4 10l2 36a3.4 3.4 0 0 1-6.8 0l2-36c-2.200-1-5.4-4-5.400-10V70h2.600v21z"/>
<path d="M159 69c6.500 0 10.5 9 10.5 18.5 0 9-3.500 15-7.4 17l2.300 36.500a3.4 3.4 0 0 1-6.800 0l2.300-36.500c-3.900-2-7.4-8-7.400-17C152.500 78 152.500 69 159 69z"/>
</g>
<g fill="none" stroke="{c}" stroke-linecap="round">
<path stroke-width="3" d="M55 40C26 53 9 80 9 112c0 18 5 33 15 45M145 40c29 13 46 40 46 72 0 18-5 33-15 45"/>
<path stroke-width="1" d="M56 47C32 59 17 84 17 112c0 16 4 30 12 42M144 47c24 12 39 37 39 65 0 16-4 30-12 42"/>
<path stroke-width="2" d="M75 117a26 25 0 0 1 19-22"/>
<path stroke-width="2.400" d="M97 75c-7-5 5-8-1-14M106 73c-5-4 3-6-1-10"/>
<path stroke-width="1.500" d="M14 163h66m40 0h66"/>
</g>
<path fill="{c}" d="m100 155 8 8-8 8-8-8z"/>'''.replace('M97 75', 'M97 75')

def svg(w, h, body, title='The Royal Plate'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')

def save(n, s):
    open(os.path.join(OUT, n), 'w').write(s)

def stacked(c, bg=None):
    b = f'<rect width="520" height="400" fill="{bg}"/>' if bg else ''
    b += f'<g transform="translate(160 22)">{emblem(c)}</g>'
    b += text(SERIF, 'THE', 22, 260, 228, c, 9)[0]
    b += text(SERIF, 'ROYAL PLATE', 62, 260, 288, c, 2)[0]
    b += f'<path stroke="{c}" d="M90 308h340"/>'
    b += text(SCRIPT, 'Where Every Bite Tells a Story.', 33, 260, 352, c)[0]
    return svg(520, 400, b, 'The Royal Plate: Where Every Bite Tells a Story.')

def horizontal(mark, word):
    a, w = text(SERIF, 'THE ROYAL PLATE', 40, 128, 58, word, 2, 'start')
    return svg(int(128 + w + 8), 96, f'<g transform="translate(2 4) scale(.52)">{emblem(mark)}</g>{a}'
               + text(SCRIPT, 'Where Every Bite Tells a Story.', 24, 128 + w / 2, 83, mark)[0])

def compact(mark, word):
    a, w = text(SERIF, 'THE ROYAL PLATE', 40, 118, 61, word, 1.500, 'start')
    return svg(int(118 + w + 6), 96, f'<g transform="translate(2 4) scale(.52)">{emblem(mark)}</g>{a}')

save('logo-stacked-gold.svg', stacked(GOLD))
save('logo-stacked-burgundy.svg', stacked(BURGUNDY))
save('logo-stacked-on-burgundy.svg', stacked(GOLD, BURGUNDY))
save('logo-horizontal-dark-bg.svg', horizontal(GOLD, CREAM))
save('logo-horizontal-light-bg.svg', horizontal('#8A6A2C', BURGUNDY))
save('logo-header-dark-bg.svg', compact(GOLD, CREAM))
save('emblem-gold.svg', svg(200, 174, emblem(GOLD)))
save('favicon.svg', svg(200, 200, f'<rect width="200" height="200" rx="36" fill="{BURGUNDY}"/><g transform="translate(14 21) scale(.86 .9)">{emblem(GOLD)}</g>'))
