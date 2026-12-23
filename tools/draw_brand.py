"""Draw the brand files in brand/ from the site's own fonts.

Text becomes outlines, so the pictures look the same on GitHub, where images
cannot load fonts. Run it only when the drawing changes:

    pip install -r tools/requirements-brand.txt
    python tools/draw_brand.py

The social picture must be a PNG, 1280 x 640. Upload the same file under
Settings > General > Social preview.
"""

from io import BytesIO
from pathlib import Path

import resvg_py
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / 'site/fonts'
OUT = ROOT / 'brand'

LIGHT = dict(field='#F0A3A0', ink='#1C1315', paper='#FFFFFF', shade='#DB8685', red='#B0122B',
             frame='#1C1315', rule='#EFE7E6', soft='#5E4A4C')
DARK = dict(field='#4B0F1D', ink='#F8ECEA', paper='#1D1416', shade='#35070F', red='#FF8F88',
            frame='#F8ECEA', rule='#2B2022', soft='#CDB6B4')

# (line of code, number of the note that corrects it)
CODE = [
    ('<div onClick={pay}>', 1),
    ('  Pay 1.50 OMR', 2),
    ('</div>', None),
    ('', None),
    ('async function pay() {', None),
    ('  setBusy(true)', None),
    ("  await fetch('/orders', {", 3),
    ("    method: 'POST', body })", 4),
    ('  setBusy(false)', 5),
    ('}', None),
]

# number -> the note, first line in red
NOTES = {
    1: ['A div takes no', 'keyboard. Use', 'a button.'],
    2: ['Rials have three', 'decimals: 1.500'],
    3: ['fetch sets no', 'time limit.', 'Give it one.'],
    4: ['Pressed twice, paid', 'twice. Send a key.'],
    5: ['If fetch throws,', 'this never runs.'],
}


class Face:
    def __init__(self, file):
        font = TTFont(FONTS / file)
        font.flavor = None
        data = BytesIO()
        font.save(data)
        self.face = hb.Face(data.getvalue())

    def path(self, text, x, y, size, weight=400, anchor='start', tracking=0):
        """Return (svg path data, advance) for text with its baseline at x, y."""
        font = hb.Font(self.face)
        font.set_variations({'wght': weight})
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(font, buf)
        k = size / self.face.upem
        width = sum(p.x_advance * k + tracking for p in buf.glyph_positions)
        x -= {'start': 0, 'middle': width / 2, 'end': width}[anchor]
        pen = SVGPathPen(None, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            at = (k, 0, 0, -k, x + pos.x_offset * k, y - pos.y_offset * k)
            font.draw_glyph_with_pen(info.codepoint, TransformPen(pen, at))
            x += pos.x_advance * k + tracking
        return pen.getCommands(), width


DISPLAY = Face('markazi-text-latin.woff2')
ARABIC = Face('markazi-text-arabic.woff2')
TEXT = Face('atkinson-next-latin.woff2')
MONO = Face('atkinson-mono-latin.woff2')


def words(face, text, x, y, size, fill, **how):
    return f'<path fill="{fill}" d="{face.path(text, x, y, size, **how)[0]}"/>'


def sheet(c):
    """A manuscript page: code in the ruled frame, notes slanting in the margin.

    Drawn at 760 x 700 with the frame's corner at 220, 178.
    """
    fx, fy, fw, row = 220, 178, 440, 33
    fh = row * len(CODE) + 24
    out = [f'<path fill="{c["shade"]}" d="M-14 14H746v900H-14z"/>',
           f'<path fill="{c["paper"]}" d="M0 0H760v900H0z"/>']
    rules = ''.join(f'M{fx} {fy + 40 + i * row}h{fw}' for i in range(len(CODE)))
    out.append(f'<path d="{rules}" stroke="{c["rule"]}" stroke-width="1.5" fill="none"/>')
    out.append(f'<path d="M{fx-8} {fy-8}h{fw+16}v{fh+16}h-{fw+16}z" fill="none" stroke="{c["red"]}" stroke-width="2.5"/>'
               f'<path d="M{fx-14} {fy-14}h{fw+28}v{fh+28}h-{fw+28}z" fill="none" stroke="{c["frame"]}"/>')
    for i, (line, note) in enumerate(CODE):
        y = fy + 34 + i * row
        if line:
            d, width = MONO.path(line, fx + 18, y, 20, weight=450)
            out.append(f'<path fill="{c["ink"]}" d="{d}"/>')
            if note:
                out.append(words(DISPLAY, str(note), fx + 24 + width, y - 7, 21, c['red'], weight=700))
    places = {1: (46, 270), 2: (262, 132), 3: (46, 420), 4: (474, 138), 5: (46, 566)}
    for n, (x, y) in places.items():
        rows = words(DISPLAY, str(n), -17, -8, 21, c['red'], weight=700)
        rows += ''.join(words(DISPLAY, t, 0, i * 24, 27, c['red'] if i == 0 else c['ink'], weight=600 if i == 0 else 480)
                        for i, t in enumerate(NOTES[n]))
        out.append(f'<g transform="translate({x} {y}) rotate(-32)">{rows}</g>')
    return ''.join(out)


def svg(w, h, body, title, desc=''):
    label = f'<title>{title}</title>' + (f'<desc>{desc}</desc>' if desc else '')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">{label}{body}</svg>\n'


def mark(c):
    """The page in small: three straight lines of text, three slanted notes."""
    return (f'<path fill="{c["field"]}" d="M0 0h16v16H0z"/>'
            f'<path fill="{c["ink"]}" d="M7 3h7v2H7zM7 7h7v2H7zM7 11h7v2H7z"/>'
            f'<path stroke="{c["red"]}" stroke-width="1.7" d="M1.6 6.4 5.4 2.6M1.6 10.4 5.4 6.6M1.6 14.4 5.4 10.6"/>')


def banner(c, w, h):
    body = f'<path fill="{c["field"]}" d="M0 0h{w}v{h}H0z"/>'
    body += f'<g transform="translate({w-716} {(h-640)/2:.0f})">{sheet(c)}</g>'
    y = h / 2
    body += words(DISPLAY, 'Hashiya', 58, y - 26, 158, c['ink'], weight=600)
    body += words(ARABIC, 'حاشية', 64, y + 54, 76, c['red'], weight=600)
    for i, line in enumerate(['Interface and engineering', 'conventions for coding agents,', 'each with a way to check it']):
        body += words(TEXT, line, 64, y + 120 + i * 33, 24.5, c['ink'], weight=430)
    return svg(w, h, body, 'Hashiya: interface and engineering conventions for coding agents',
               'A manuscript page with code in the centre and correcting notes slanting in the margin.')


def main():
    OUT.mkdir(exist_ok=True)
    files = {
        'readme-light.svg': banner(LIGHT, 1280, 600),
        'readme-dark.svg': banner(DARK, 1280, 600),
        'mark.svg': svg(16, 16, mark(LIGHT), 'Hashiya'),
        'mark-dark.svg': svg(16, 16, mark(DARK), 'Hashiya'),
    }
    for name, text in files.items():
        (OUT / name).write_text(text, encoding='utf-8')
    (OUT / 'social.png').write_bytes(resvg_py.svg_to_bytes(svg_string=banner(LIGHT, 1280, 640), width=1280))


if __name__ == '__main__':
    main()
