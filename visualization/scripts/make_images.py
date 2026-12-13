#!/usr/bin/env python3
"""Generate SVG figures for the Data Visualization exam answers (no dependencies).

Usage:  python3 scripts/make_images.py            # writes to visualization/images/
        python3 scripts/make_images.py OUT_DIR    # writes somewhere else
"""
import math, random, textwrap, os, sys
from html import escape

DEFAULT_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.normpath(DEFAULT_OUT)
os.makedirs(OUT, exist_ok=True)

GREY = '#B8B8B8'; LGREY = '#E3E3E3'; VLGREY = '#F4F4F4'; DARK = '#2F2F2F'; MID = '#767676'
ORANGE = '#E8710A'; BLUE = '#1F6FB4'; PURPLE = '#7B4FA0'; LORANGE = '#FCE6D2'; LBLUE = '#9CC3E6'
TAGBG = '#FFF4EA'
FONT = 'Helvetica, Arial, sans-serif'
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


class SVG:
    def __init__(s, w, h):
        s.w, s.h, s.el = w, h, []

    @staticmethod
    def _d(dash):
        return f' stroke-dasharray="{dash}"' if dash else ''

    def rect(s, x, y, w, h, fill='none', stroke='none', sw=1, rx=0, op=1, dash=None):
        s.el.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" '
                    f'fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{s._d(dash)}/>')

    def line(s, x1, y1, x2, y2, stroke=DARK, sw=1, dash=None, op=1):
        s.el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
                    f'stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="round"{s._d(dash)}/>')

    def poly(s, pts, stroke=DARK, sw=1.5, fill='none', dash=None, op=1, close=False):
        tag = 'polygon' if close else 'polyline'
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        s.el.append(f'<{tag} points="{p}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" '
                    f'stroke-linejoin="round" stroke-linecap="round"{s._d(dash)}/>')

    def path(s, d, stroke=DARK, sw=1.5, fill='none', dash=None, op=1):
        s.el.append(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" '
                    f'stroke-linecap="round"{s._d(dash)}/>')

    def circle(s, cx, cy, r, fill=DARK, stroke='none', sw=1, op=1, dash=None):
        s.el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{op}" '
                    f'stroke="{stroke}" stroke-width="{sw}"{s._d(dash)}/>')

    def text(s, x, y, t, size=13, fill=DARK, anchor='start', weight='normal', italic=False, rotate=None):
        tr = f' transform="rotate({rotate} {x:.1f} {y:.1f})"' if rotate is not None else ''
        st = ' font-style="italic"' if italic else ''
        s.el.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
                    f'font-weight="{weight}"{st}{tr}>{escape(str(t))}</text>')

    def mtext(s, x, y, lines, size=13, lh=1.3, **kw):
        if isinstance(lines, str):
            lines = [lines]
        for i, l in enumerate(lines):
            s.text(x, y + i * size * lh, l, size, **kw)

    def arrow(s, x1, y1, x2, y2, stroke=DARK, sw=1.6, head=9, dash=None):
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        s.line(x1, y1, bx, by, stroke, sw, dash)
        w = head * 0.5
        s.poly([(x2, y2), (bx + w * math.sin(a), by - w * math.cos(a)), (bx - w * math.sin(a), by + w * math.cos(a))],
               stroke='none', fill=stroke, close=True)

    def parrow(s, pts, stroke=DARK, sw=1.6, head=9):
        s.poly(pts[:-1], stroke=stroke, sw=sw)
        s.arrow(*pts[-2], *pts[-1], stroke=stroke, sw=sw, head=head)

    def node_arrow(s, p1, p2, r1, r2, **kw):
        a = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
        s.arrow(p1[0] + r1 * math.cos(a), p1[1] + r1 * math.sin(a),
                p2[0] - r2 * math.cos(a), p2[1] - r2 * math.sin(a), **kw)

    def box(s, x, y, w, h, lines, fill=VLGREY, stroke=GREY, size=13, tcolor=DARK, weight='normal', rx=6, sw=1.2,
            lh=1.3, dash=None):
        s.rect(x, y, w, h, fill, stroke, sw, rx, dash=dash)
        if isinstance(lines, str):
            lines = [lines]
        total = (len(lines) - 1) * size * lh
        y0 = y + h / 2 - total / 2 + size * 0.35
        for i, l in enumerate(lines):
            s.text(x + w / 2, y0 + i * size * lh, l, size, tcolor, 'middle', weight)

    def tag(s, x, y, w, h, lines, size=11):
        s.box(x, y, w, h, lines, fill=TAGBG, stroke=ORANGE, size=size, rx=5, sw=1)

    def save(s, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" '
               f'font-family="{FONT}"><rect width="100%" height="100%" fill="white"/>{"".join(s.el)}</svg>\n')
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(svg)
        print('wrote', name)


def sc(a0, a1, b0, b1):
    return lambda v: b0 + (v - a0) / (a1 - a0) * (b1 - b0)


def wrap(t, n):
    return textwrap.wrap(t, n)


def title_block(s, x, y, title_lines, subtitle=None, size=19):
    if isinstance(title_lines, str):
        title_lines = [title_lines]
    s.mtext(x, y, title_lines, size, 1.25, fill=DARK, weight='bold')
    if subtitle:
        s.text(x, y + len(title_lines) * size * 1.25 + 2, subtitle, 13, MID)


# =====================================================================  SECTION 3
def s3_gestalt():
    s = SVG(900, 570)
    s.text(20, 32, 'The six Gestalt principles of visual perception', 20, DARK, weight='bold')
    pw, ph = 290, 255

    def proximity(s, x, y):
        for g in range(3):
            for c in range(2):
                for r in range(4):
                    s.circle(x + 45 + g * 75 + c * 22, y + 62 + r * 28, 7, '#666')

    def similarity(s, x, y):
        for r in range(4):
            for c in range(6):
                s.circle(x + 45 + c * 38, y + 62 + r * 28, 7, BLUE if r % 2 == 0 else GREY)

    def enclosure(s, x, y):
        f = sc(0, 9, x + 30, x + 255)
        vals = [3, 4, 3.6, 5, 4.6, 5.6, 6.1, 6.6, 7.2, 7.8]
        g = sc(2, 9, y + 165, y + 50)
        s.rect(f(6.5), y + 45, f(9) - f(6.5) + 10, 125, '#E6E6E6', rx=3)
        s.text(f(6.6) + 4, y + 60, 'Forecast', 11, MID)
        s.poly([(f(i), g(v)) for i, v in enumerate(vals[:7])], DARK, 2.5)
        s.poly([(f(i), g(v)) for i, v in enumerate(vals) if i >= 6], DARK, 2.5, dash='6 5')

    def closure(s, x, y):
        s.circle(x + 135, y + 112, 58, 'none', DARK, 4, dash='34 16')

    def continuity(s, x, y):
        for i, (lab, l) in enumerate(zip('ABCDE', [160, 128, 100, 72, 42])):
            s.rect(x + 80, y + 52 + i * 25, l, 17, GREY)
            s.text(x + 70, y + 65 + i * 25, 'Item ' + lab, 11, MID, 'end')

    def connection(s, x, y):
        random.seed(5)
        pts = [(x + 40 + random.uniform(0, 210), y + 55 + random.uniform(0, 115)) for _ in range(10)]
        for a, b in [(0, 1), (2, 3), (4, 5)]:
            s.line(*pts[a], *pts[b], DARK, 2.5)
        for p in pts:
            s.circle(*p, 7, '#666')

    panels = [
        ('1. Proximity', 'Close together = one group: we see 3 pairs of columns. Use spacing (not borders) to group table columns.', proximity),
        ('2. Similarity', 'Same colour or shape = related: we see rows. Colour a data label like its line.', similarity),
        ('3. Enclosure', 'Things inside a shaded area belong together: shade the forecast period.', enclosure),
        ('4. Closure', 'The eye completes the shape, so a chart needs no border or background box.', closure),
        ('5. Continuity', 'The aligned left edge already works as an axis: no axis line needed.', continuity),
        ('6. Connection', 'Physically linked = one group (stronger than proximity or similarity). Basis of line graphs and slopegraphs.', connection),
    ]
    for i, (title, cap, fn) in enumerate(panels):
        cx = 20 + (i % 3) * pw
        cy = 50 + (i // 3) * ph
        s.rect(cx, cy, pw - 15, ph - 15, 'none', LGREY, 1, 8)
        s.text(cx + 14, cy + 26, title, 15, DARK, weight='bold')
        fn(s, cx, cy)
        s.mtext(cx + 14, cy + ph - 58, wrap(cap, 42), 11.5, fill=MID)
    s.save('s3_q5_gestalt.svg')


Q6 = {
    'Branch A': [1.30, 1.33, 1.31, 1.34, 1.32, 1.35, 1.33, 1.31, 1.34, 1.32, 1.33, 1.32],
    'Branch B': [1.18, 1.20, 1.19, 1.21, 1.20, 1.18, 1.21, 1.19, 1.20, 1.22, 1.20, 1.20],
    'Branch C': [1.01, 1.00, 1.02, 1.01, 0.99, 1.00, 0.93, 0.85, 0.78, 0.71, 0.65, 0.60],
    'Branch D': [1.08, 1.10, 1.09, 1.11, 1.08, 1.10, 1.09, 1.11, 1.10, 1.09, 1.11, 1.10],
    'Branch E': [0.91, 0.93, 0.90, 0.92, 0.91, 0.93, 0.92, 0.90, 0.91, 0.92, 0.90, 0.90],
}


def s3_q6_before():
    s = SVG(800, 450)
    s.rect(4, 4, 792, 442, 'white', '#111', 3.5)
    s.text(400, 38, 'Chart 1', 18, '#000', 'middle')
    x0, x1, y0, y1 = 135, 600, 60, 360
    fx, fy = sc(0, 11, x0 + 15, x1 - 15), sc(0.4, 1.4, y1, y0)
    s.rect(x0, y0, x1 - x0, y1 - y0, 'none', '#555', 1.5)
    v = 0.4
    while v <= 1.401:
        s.line(x0, fy(v), x1, fy(v), '#888', 1.5)
        s.text(x0 - 8, fy(v) + 4, f'{v * 1e6:,.2f}', 11, '#000', 'end')
        v += 0.2
    for i, m in enumerate(MONTHS):
        s.text(fx(i), y1 + 16, m + '-26', 11, '#000', 'end', rotate=-45)
    cols = ['#FF0000', '#00B050', '#0070C0', '#FFC000', '#7030A0']
    for k, (name, vals) in enumerate(Q6.items()):
        pts = [(fx(i), fy(v)) for i, v in enumerate(vals)]
        s.poly(pts, cols[k], 2.2)
        for p in pts:
            if k % 2:
                s.rect(p[0] - 4, p[1] - 4, 8, 8, cols[k])
            else:
                s.circle(*p, 4.5, cols[k])
    s.rect(620, 140, 150, 150, 'white', '#555', 1)
    for k, name in enumerate(Q6):
        yy = 165 + k * 27
        s.line(632, yy, 662, yy, cols[k], 2.2)
        s.circle(647, yy, 4.5, cols[k])
        s.text(672, yy + 4, name, 13, '#000')
    s.save('s3_q6_before.svg')


def s3_q6_after():
    s = SVG(820, 470)
    title_block(s, 30, 38, ['Branch C loan disbursement has fallen 40% since July,',
                            'while the other four branches stayed steady'],
                'Monthly loan disbursement (BDT crore), 2026')
    x0, x1, y0, y1 = 70, 640, 120, 420
    fx, fy = sc(0, 11, x0, x1), sc(0.4, 1.5, y1, y0)
    s.line(x0, y1, x1, y1, LGREY, 1)
    for v in [0.5, 1.0, 1.5]:
        s.text(x0 - 10, fy(v) + 4, f'{v:.1f}', 12, MID, 'end')
    for i, m in enumerate(MONTHS):
        s.text(fx(i), y1 + 20, m, 12, MID, 'middle')
    s.line(fx(6), y0 + 30, fx(6), y1, LGREY, 1, dash='4 4')
    for name, vals in Q6.items():
        if name == 'Branch C':
            continue
        s.poly([(fx(i), fy(v)) for i, v in enumerate(vals)], GREY, 2)
        s.text(fx(11) + 10, fy(vals[-1]) + 4, name, 13, MID)
    c = Q6['Branch C']
    s.poly([(fx(i), fy(v)) for i, v in enumerate(c)], ORANGE, 4)
    s.circle(fx(11), fy(c[-1]), 5.5, ORANGE)
    s.text(fx(11) + 10, fy(c[-1]) + 5, 'Branch C  0.60', 14, ORANGE, weight='bold')
    s.mtext(fx(6) + 8, fy(0.62), ['July: new loan', 'approval policy'], 12.5, fill=ORANGE)
    s.save('s3_q6_after.svg')


# =====================================================================  SECTION 4
def s4_preattentive():
    s = SVG(920, 600)
    s.text(20, 32, 'Preattentive attributes: the odd one out is seen in a fraction of a second', 19, DARK, weight='bold')
    tw, th = 225, 180
    sx, sy = 36, 30

    def grid(x, y, fn):
        for r in range(3):
            for c in range(5):
                fn(x + 40 + c * sx, y + 62 + r * sy, (r, c) == (1, 2))

    def orientation(x, y, sp):
        a = math.radians(45 if sp else 90)
        s.line(x - 9 * math.cos(a), y - 9 * math.sin(a), x + 9 * math.cos(a), y + 9 * math.sin(a), DARK, 3)

    def shape(x, y, sp):
        (s.rect(x - 7, y - 7, 14, 14, '#555') if sp else s.circle(x, y, 7, '#555'))

    def length(x, y, sp):
        h = 14 if sp else 7
        s.line(x, y - h, x, y + h, DARK, 3)

    def width(x, y, sp):
        s.line(x, y - 9, x, y + 9, DARK, 7 if sp else 2)

    def size(x, y, sp):
        s.circle(x, y, 12 if sp else 5, '#555')

    def curvature(x, y, sp):
        if sp:
            s.path(f'M{x - 8},{y + 9} Q{x + 12},{y} {x - 8},{y - 9}', DARK, 3)
        else:
            s.line(x, y - 9, x, y + 9, DARK, 3)

    def marks(x, y, sp):
        s.circle(x, y, 6, '#555')
        if sp:
            s.line(x - 9, y + 11, x + 9, y + 11, ORANGE, 3)

    def enclosure(x, y, sp):
        s.circle(x, y, 6, '#555')
        if sp:
            s.rect(x - 13, y - 13, 26, 26, 'none', DARK, 2)

    def hue(x, y, sp):
        s.circle(x, y, 8, ORANGE if sp else GREY)

    def intensity(x, y, sp):
        s.circle(x, y, 8, '#333' if sp else '#D0D0D0')

    def position(x, y, sp):
        s.circle(x, y - (10 if sp else 0), 6, '#555')

    def motion(x, y, sp):
        s.circle(x, y, 6, '#555')
        if sp:
            for d in (11, 16):
                s.line(x - d, y - 4, x - d, y + 4, MID, 2)

    tiles = [('Orientation', orientation), ('Shape', shape), ('Line length', length), ('Line width', width),
             ('Size', size), ('Curvature', curvature), ('Added marks', marks), ('Enclosure', enclosure),
             ('Hue (colour)', hue), ('Intensity', intensity), ('Spatial position', position), ('Motion', motion)]
    groups = ['Form'] * 8 + ['Colour', 'Colour', 'Position', 'Movement']
    for i, (name, fn) in enumerate(tiles):
        x = 15 + (i % 4) * tw
        y = 50 + (i // 4) * th
        s.rect(x, y, tw - 12, th - 12, 'none', LGREY, 1, 8)
        s.text(x + 12, y + 24, name, 14, DARK, weight='bold')
        s.text(x + tw - 24, y + 24, groups[i], 11, MID, 'end')
        grid(x, y, fn)
    s.save('s4_q7_preattentive.svg')


random.seed(7)
WARD_NAMES = ['Cardiology', 'Orthopedics', 'Neurology', 'Oncology', 'Maternity', 'Surgery', 'Medicine', 'ENT',
              'Nephrology', 'Gastro']
ICU = [85, 86, 88, 87, 89, 90, 91, 93, 96, 97, 97.5, 98.4]
PED = [80, 82, 81, 83, 85, 86, 88, 92, 95.5, 96, 96.5, 95.8]
OTHERS = []
for _ in WARD_NAMES:
    v = random.uniform(62, 82)
    row = []
    for _m in range(12):
        v = min(87, max(58, v + random.uniform(-3.5, 3.5)))
        row.append(v)
    OTHERS.append(row)


def s4_q8_before():
    s = SVG(900, 470)
    s.rect(4, 4, 892, 462, 'white', '#111', 3)
    s.text(380, 36, 'Monthly Bed Occupancy by Ward', 18, '#000', 'middle')
    x0, x1, y0, y1 = 70, 690, 60, 420
    fx, fy = sc(0, 11, x0 + 10, x1 - 10), sc(55, 100, y1, y0)
    for v in range(55, 101, 5):
        s.line(x0, fy(v), x1, fy(v), '#999', 1.2)
        s.text(x0 - 8, fy(v) + 4, f'{v}.0%', 11, '#000', 'end')
    for i, m in enumerate(MONTHS):
        s.text(fx(i), y1 + 18, m, 11, '#000', 'middle')
    allw = [('ICU', ICU), ('Pediatrics', PED)] + list(zip(WARD_NAMES, OTHERS))
    for k, (n, vals) in enumerate(allw):
        col = f'hsl({k * 30},95%,47%)'
        pts = [(fx(i), fy(v)) for i, v in enumerate(vals)]
        s.poly(pts, col, 2)
        for p in pts:
            s.circle(*p, 3.2, col)
    for k, (n, _) in enumerate(allw):
        yy = 80 + k * 28
        col = f'hsl({k * 30},95%,47%)'
        s.line(710, yy, 735, yy, col, 2.5)
        s.circle(722, yy, 3.5, col)
        s.text(745, yy + 4, n, 12, '#000')
    s.save('s4_q8_before.svg')


def draw_occ(s, x0, y0, w, h, ref=True, grey=True, icu=True, ped=True, shade=True, size=13, every=1):
    x1, y1 = x0 + w, y0 + h
    fx, fy = sc(0, 11, x0, x1), sc(55, 100, y1, y0)
    if shade:
        s.rect(fx(7.5), y0 - 6, fx(11) - fx(7.5) + 8, h + 6, '#EFEFEF')
        s.text(fx(7.5) + 6, y0 + 8, 'Last 4 months', size - 2, MID)
    s.line(x0, y1, x1, y1, LGREY, 1)
    for v in [60, 70, 80, 90, 100]:
        s.text(x0 - 8, fy(v) + 4, f'{v}%', size - 2, MID, 'end')
    for i, m in enumerate(MONTHS):
        if i % every == 0:
            s.text(fx(i), y1 + size + 4, m, size - 2, MID, 'middle')
    if ref:
        s.line(x0, fy(95), x1, fy(95), DARK, 1.3, dash='6 5')
        s.text(x0 + 4, fy(95) - 6, '95% safe-capacity limit', size - 2, DARK)
    if grey:
        for vals in OTHERS:
            s.poly([(fx(i), fy(v)) for i, v in enumerate(vals)], GREY, 1.4)
        s.text(x1 + 8, fy(sum(r[-1] for r in OTHERS) / len(OTHERS)) + 4, '10 other wards', size - 1, MID)
    if ped:
        s.poly([(fx(i), fy(v)) for i, v in enumerate(PED)], BLUE, 3.5)
        s.circle(fx(11), fy(PED[-1]), 4.5, BLUE)
        s.text(x1 + 8, fy(PED[-1]) + 12, f'Pediatrics {PED[-1]:.0f}%', size, BLUE, weight='bold')
    if icu:
        s.poly([(fx(i), fy(v)) for i, v in enumerate(ICU)], ORANGE, 3.5)
        s.circle(fx(11), fy(ICU[-1]), 4.5, ORANGE)
        s.text(x1 + 8, fy(ICU[-1]) - 2, f'ICU {ICU[-1]:.0f}%', size, ORANGE, weight='bold')


def s4_q8_after():
    s = SVG(900, 490)
    title_block(s, 30, 38, 'ICU and Pediatrics have been above 95% capacity for 4 straight months',
                'Monthly bed occupancy (%), 12 wards, 2026')
    draw_occ(s, 75, 100, 630, 340)
    s.save('s4_q8_after.svg')


def s4_q8_build():
    s = SVG(960, 700)
    s.text(20, 32, 'Building the chart step by step in a live presentation', 19, DARK, weight='bold')
    steps = [
        ('Step 1: empty axes + 95% limit', '"This is our 95% safe-capacity limit."', dict(grey=False, icu=False, ped=False, shade=False)),
        ('Step 2: all 12 wards in grey', '"Most wards sit between 60% and 85%."', dict(icu=False, ped=False, shade=False)),
        ('Step 3: ICU in orange', '"But ICU has stayed above 95% since September."', dict(ped=False, shade=False)),
        ('Step 4: Pediatrics + shading', '"Pediatrics too: 4 months over the limit. We need beds."', dict()),
    ]
    for i, (t, say, kw) in enumerate(steps):
        x = 20 + (i % 2) * 470
        y = 55 + (i // 2) * 320
        s.rect(x, y, 455, 305, 'none', LGREY, 1, 8)
        s.text(x + 14, y + 26, t, 15, DARK, weight='bold')
        s.text(x + 14, y + 46, say, 12, MID, italic=True)
        draw_occ(s, x + 55, y + 75, 270, 190, size=11, every=2, **kw)
    s.save('s4_q8_build.svg')


# =====================================================================  SECTION 5
def s5_q9_action():
    s = SVG(780, 430)
    title_block(s, 30, 38, 'Complaints fell 35% after the new app launch in June',
                'Monthly customer complaints, 2025')
    vals = [1200, 1180, 1210, 1190, 1205, 1000, 820, 790, 780, 785, 780, 780]
    x0, x1, y0, y1 = 80, 640, 100, 370
    fx, fy = sc(0, 11, x0, x1), sc(0, 1400, y1, y0)
    s.line(x0, y1, x1, y1, LGREY)
    for v in [0, 500, 1000]:
        s.text(x0 - 10, fy(v) + 4, f'{v:,}', 12, MID, 'end')
    for i, m in enumerate(MONTHS):
        s.text(fx(i), y1 + 20, m, 12, MID, 'middle')
    s.poly([(fx(i), fy(v)) for i, v in enumerate(vals[:6])], GREY, 3)
    s.poly([(fx(i), fy(v)) for i, v in enumerate(vals) if i >= 5], BLUE, 3.5)
    s.circle(fx(11), fy(780), 5, BLUE)
    s.text(fx(11) + 10, fy(780) + 5, '780', 14, BLUE, weight='bold')
    s.circle(fx(0), fy(1200), 4, GREY)
    s.text(fx(0) - 2, fy(1200) - 12, '1,200', 13, MID)
    s.line(fx(5), fy(1000) - 8, fx(5), fy(1250), BLUE, 1, dash='3 3')
    s.mtext(fx(5) + 8, fy(1300), ['June: new app launched', '(self-service ticket tracking)'], 12.5, fill=BLUE)
    s.text(x0, 418, 'Action title = the takeaway.  Annotation = the reason, placed next to the data it explains.', 12, MID, italic=True)
    s.save('s5_q9_action_title.svg')


def s5_q10_arc():
    s = SVG(920, 430)
    s.text(20, 30, 'Narrative structure of a data story', 19, DARK, weight='bold')
    for i, (t, d) in enumerate([('Bing', 'tell them what you will tell them'), ('Bang', 'tell them'),
                                ('Bongo', 'tell them what you told them')]):
        s.box(40 + i * 290, 48, 270, 40, f'{t}: {d}', fill=LORANGE if i != 1 else VLGREY,
              stroke=ORANGE if i != 1 else GREY, size=12.5)
    s.path('M60,360 C200,355 260,340 330,300 S520,120 600,115 S760,230 860,300', ORANGE, 4)
    for x in (320, 640):
        s.line(x, 110, x, 380, GREY, 1, dash='5 5')
    s.text(170, 400, 'BEGINNING', 14, DARK, 'middle', 'bold')
    s.text(480, 400, 'MIDDLE', 14, DARK, 'middle', 'bold')
    s.text(770, 400, 'END', 14, DARK, 'middle', 'bold')
    s.mtext(60, 250, ['Setup (plot): context,', 'main character, what', 'the audience knows;', 'conflict introduced'], 12.5, fill=DARK)
    s.mtext(445, 245, ['Rising tension (conflict):', 'evidence, what happens', 'if nothing is done,', 'options'], 12.5, fill=DARK)
    s.circle(600, 115, 6, ORANGE)
    s.text(610, 108, 'Climax', 12, ORANGE, weight='bold')
    s.mtext(665, 305, ['Resolution +', 'CALL TO ACTION:', 'what must the audience', 'do or decide?'], 12.5, fill=DARK)
    s.save('s5_q10_story_arc.svg')


def s5_q11_visuals():
    s = SVG(1070, 420)
    # panel 1
    s.mtext(20, 32, ['Fraud losses have more than tripled', 'in four years'], 15, 1.25, fill=DARK, weight='bold')
    s.text(20, 75, 'Annual fraud losses (BDT crore)', 12, MID)
    yrs, vals = ['2022', '2023', '2024', '2025'], [2.1, 3.4, 5.0, 7.2]
    base, top = 370, 120
    fy = sc(0, 8, base, top)
    for i, (y, v) in enumerate(zip(yrs, vals)):
        x = 40 + i * 72
        col = ORANGE if i == 3 else GREY
        s.rect(x, fy(v), 50, base - fy(v), col)
        s.text(x + 25, fy(v) - 7, f'{v}', 13, ORANGE if i == 3 else MID, 'middle', 'bold' if i == 3 else 'normal')
        s.text(x + 25, base + 18, y, 12, MID, 'middle')
    s.line(30, base, 330, base, MID)
    # panel 2
    ox = 370
    s.mtext(ox, 32, ['We now lose more to fraud than', 'all three peer banks'], 15, 1.25, fill=DARK, weight='bold')
    s.text(ox, 75, 'Fraud loss as % of transaction value, 2025', 12, MID)
    peers = [('Our bank', 0.42), ('Peer A', 0.25), ('Peer B', 0.21), ('Peer C', 0.18)]
    fx = sc(0, 0.45, ox + 80, ox + 290)
    for i, (n, v) in enumerate(peers):
        y = 110 + i * 60
        col = ORANGE if i == 0 else GREY
        s.text(ox + 72, y + 22, n, 13, ORANGE if i == 0 else MID, 'end', 'bold' if i == 0 else 'normal')
        s.rect(ox + 80, y, fx(v) - (ox + 80), 34, col)
        s.text(fx(v) + 6, y + 22, f'{v:.2f}%', 13, ORANGE if i == 0 else MID, weight='bold' if i == 0 else 'normal')
    s.line(ox + 80, 100, ox + 80, 360, MID)
    # panel 3
    ox = 720
    s.mtext(ox, 32, ['A 3-month pilot cut fraud losses', 'by 40% in two branches'], 15, 1.25, fill=DARK, weight='bold')
    s.text(ox, 140, '40%', 64, ORANGE, weight='bold')
    s.mtext(ox, 168, ['lower fraud losses in pilot', 'branches (Jun to Aug)'], 13, fill=DARK)
    s.text(ox, 225, 'Fraud losses (BDT lakh): before vs during pilot', 11.5, MID)
    fx = sc(0, 55, ox + 90, ox + 220)
    rows = [('Non-pilot', 50, 49, GREY), ('Pilot', 50, 30, ORANGE)]
    for i, (n, b, a, col) in enumerate(rows):
        y = 245 + i * 70
        s.text(ox + 82, y + 26, n, 13, col if col == ORANGE else MID, 'end', 'bold' if col == ORANGE else 'normal')
        s.rect(ox + 90, y, fx(b) - (ox + 90), 20, LGREY)
        s.text(fx(b) + 5, y + 15, f'{b} before', 11, MID)
        s.rect(ox + 90, y + 24, fx(a) - (ox + 90), 20, col)
        s.text(fx(a) + 5, y + 39, f'{a} during' + ('  (down 40%)' if col == ORANGE else ''), 11,
               ORANGE if col == ORANGE else MID, weight='bold' if col == ORANGE else 'normal')
    s.save('s5_q11_visuals.svg')


def s5_q11_slide():
    s = SVG(900, 520)
    s.rect(10, 10, 880, 500, 'white', '#999', 1.5, 6)
    s.text(40, 55, 'A 3-month pilot cut fraud losses by 40% in two branches', 22, DARK, weight='bold')
    s.line(40, 70, 860, 70, LGREY)
    s.text(40, 175, '40%', 84, ORANGE, weight='bold')
    s.mtext(40, 210, ['lower fraud losses', 'in the pilot branches'], 15, fill=DARK)
    s.rect(330, 95, 530, 240, 'none', LGREY, 1, 6)
    s.text(350, 122, 'Fraud losses (BDT lakh), Jun to Aug, pilot vs comparable non-pilot branches', 12, MID)
    fx = sc(0, 55, 470, 820)
    for i, (n, b, a, col) in enumerate([('Non-pilot', 50, 49, GREY), ('Pilot', 50, 30, ORANGE)]):
        y = 150 + i * 85
        s.text(458, y + 28, n, 14, ORANGE if col == ORANGE else MID, 'end', 'bold' if col == ORANGE else 'normal')
        s.rect(470, y, fx(b) - 470, 24, LGREY)
        s.text(fx(b) + 6, y + 17, f'{b} before', 12, MID)
        s.rect(470, y + 28, fx(a) - 470, 24, col)
        s.text(fx(a) + 6, y + 45, f'{a} during' + ('   down 40%' if col == ORANGE else ''), 12,
               ORANGE if col == ORANGE else MID, weight='bold' if col == ORANGE else 'normal')
    s.mtext(40, 385, ['- Same period, comparable branches: the drop comes from the system, not from seasonality',
                      '- 85% of fraud attempts were flagged before money left the account'], 15, 1.5, fill=DARK)
    s.text(40, 480, 'Source: Pilot report, Jun to Aug 2026', 12, MID)
    s.mtext(620, 455, ['Vertical logic: title -> big number', '-> chart -> bullets all prove ONE claim'], 12, fill=ORANGE, italic=True)
    s.save('s5_q11_key_slide.svg')


# =====================================================================  SECTION 6
def s6_q12_compare():
    s = SVG(820, 340)
    s.text(20, 30, 'Same network, two representations', 18, DARK, weight='bold')
    s.text(200, 60, 'Node-link diagram', 14, DARK, 'middle', 'bold')
    pos = {'A': (90, 110), 'B': (250, 110), 'C': (250, 260), 'D': (90, 260), 'E': (360, 260)}
    edges = [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('C', 'D'), ('C', 'E')]
    for a, b in edges:
        s.line(*pos[a], *pos[b], MID, 2)
    for n, p in pos.items():
        s.circle(*p, 18, BLUE)
        s.text(p[0], p[1] + 5, n, 14, 'white', 'middle', 'bold')
    s.text(610, 60, 'Adjacency matrix', 14, DARK, 'middle', 'bold')
    names = list('ABCDE')
    E = set(edges) | {(b, a) for a, b in edges}
    cx, cy, c = 500, 90, 42
    for i, n in enumerate(names):
        s.text(cx + i * c + c / 2, cy - 8, n, 14, DARK, 'middle', 'bold')
        s.text(cx - 12, cy + i * c + c / 2 + 5, n, 14, DARK, 'end', 'bold')
        for j, m in enumerate(names):
            s.rect(cx + j * c, cy + i * c, c, c, BLUE if (n, m) in E else 'white', LGREY, 1)
    s.text(610, 320, 'Filled cell (row i, column j) = edge between i and j', 12, MID, 'middle')
    s.save('s6_q12_nodelink_vs_matrix.svg')


def s6_q12_ordering():
    s = SVG(840, 420)
    s.text(20, 30, 'Row ordering changes what a matrix reveals (same data in both)', 18, DARK, weight='bold')
    clusters = [[1, 3, 6], [2, 5, 8], [4, 7]]
    cl = {n: k for k, g in enumerate(clusters) for n in g}
    cols = [BLUE, ORANGE, PURPLE]
    E = set()
    for g in clusters:
        for a in g:
            for b in g:
                if a != b:
                    E.add((a, b))
    E |= {(6, 2), (2, 6)}

    def mat(x, y, order, colour, label):
        c = 34
        s.text(x + 4 * c, y - 30, label, 14, DARK, 'middle', 'bold')
        for i, a in enumerate(order):
            s.text(x + i * c + c / 2, y - 8, str(a), 12, DARK, 'middle')
            s.text(x - 8, y + i * c + c / 2 + 4, str(a), 12, DARK, 'end')
            for j, b in enumerate(order):
                fill = 'white'
                if (a, b) in E:
                    fill = (cols[cl[a]] if cl[a] == cl[b] else DARK) if colour else '#555'
                s.rect(x + j * c, y + i * c, c, c, fill, LGREY, 1)
        if colour:
            k = 0
            for g in clusters:
                s.rect(x + k * c, y + k * c, len(g) * c, len(g) * c, 'none', DARK, 2.5)
                k += len(g)

    mat(60, 90, [1, 2, 3, 4, 5, 6, 7, 8], False, 'Numeric / random order: looks like noise')
    mat(480, 90, [1, 3, 6, 2, 5, 8, 4, 7], True, 'Ordered by community: 3 clear blocks')
    s.text(480, 395, 'Diagonal blocks = clusters.  Dark off-diagonal cell = bridge (6-2).', 12, MID)
    s.save('s6_q12_matrix_ordering.svg')


def s6_q13_force():
    s = SVG(960, 480)
    s.text(20, 30, 'Force-directed layout and visual encoding of centrality and communities', 18, DARK, weight='bold')
    s.rect(15, 50, 340, 415, 'none', LGREY, 1, 8)
    s.text(30, 75, 'How the forces work', 14, DARK, weight='bold')
    a, b = (90, 150), (280, 150)
    zig = [(a[0] + 20, a[1])]
    for k in range(9):
        zig.append((a[0] + 35 + k * 15, a[1] + (-9 if k % 2 == 0 else 9)))
    zig.append((b[0] - 20, b[1]))
    s.poly([a] + zig + [b], MID, 1.6)
    for p in (a, b):
        s.circle(*p, 16, BLUE)
    s.arrow(115, 120, 160, 120, ORANGE, 2.2)
    s.arrow(255, 120, 210, 120, ORANGE, 2.2)
    s.mtext(30, 200, ['Edge = spring: connected nodes', 'ATTRACT each other'], 12.5, fill=DARK)
    c, d = (120, 300), (240, 300)
    for p in (c, d):
        s.circle(*p, 16, BLUE)
    s.arrow(100, 300, 50, 300, ORANGE, 2.2)
    s.arrow(260, 300, 310, 300, ORANGE, 2.2)
    s.mtext(30, 352, ['All node pairs = charges: nodes REPEL,', 'so they spread out. Repeat until stable', '(equilibrium = minimum energy).'], 12.5, fill=DARK)

    random.seed(3)
    cents = [(530, 170, BLUE), (830, 160, ORANGE), (690, 330, PURPLE)]
    nodes, edges, hubs = [], [], []
    for cx, cy, col in cents:
        ids = []
        for k in range(7):
            ang = 2 * math.pi * k / 7 + random.uniform(-.25, .25)
            r = random.uniform(42, 66)
            nodes.append([cx + r * math.cos(ang), cy + r * math.sin(ang), col, 6])
            ids.append(len(nodes) - 1)
        nodes.append([cx, cy, col, 11])
        h = len(nodes) - 1
        hubs.append(h)
        edges += [(h, i) for i in ids]
        edges += [(ids[k], ids[(k + 1) % 7]) for k in range(7) if random.random() < .6]
    nodes.append([690, 225, DARK, 17])
    br = len(nodes) - 1
    for h in hubs:
        edges.append((br, h))
    for i, j in edges:
        s.line(nodes[i][0], nodes[i][1], nodes[j][0], nodes[j][1], '#CCCCCC', 1.4)
    for x, y, col, r in nodes:
        s.circle(x, y, r, col, 'white', 1.5)
    s.circle(690, 225, 21, 'none', DARK, 2)
    s.text(718, 222, 'Broker / bridge', 12, DARK, weight='bold')
    s.text(718, 237, '(highest betweenness)', 11, MID)
    s.mtext(380, 448, ['Colour = community (Louvain)    Size = centrality (degree / betweenness)',
                       'Position = force layout pulls each community together'], 12, fill=MID)
    s.save('s6_q13_force_layout.svg')


def s6_q14_patterns():
    s = SVG(1000, 470)
    s.text(20, 30, 'Making a cycle and a mule ring stand out to an investigator', 18, DARK, weight='bold')
    # left panel: cycle
    s.rect(15, 45, 470, 410, 'none', LGREY, 1, 8)
    s.text(30, 70, 'Circular flow: BDT 10L back to origin in 3 days', 14, DARK, weight='bold')
    random.seed(11)
    C = (250, 265)
    bg = []
    while len(bg) < 18:
        p = (random.uniform(35, 465), random.uniform(95, 440))
        if not (abs(p[1] - C[1]) < 140):
            bg.append(p)
    for i, p in enumerate(bg):
        near = sorted(bg, key=lambda q: math.dist(p, q))[1:3]
        for q in near:
            s.line(*p, *q, '#DDDDDD', 1.2)
    for p in bg:
        s.circle(*p, 6, '#CFCFCF')
    names = ['A (origin)', 'B', 'C', 'D']
    angs = [-135, -45, 45, 135]
    pts = [(C[0] + 110 * math.cos(math.radians(a)), C[1] + 110 * math.sin(math.radians(a))) for a in angs]
    labels = ['1. 12 Mar  BDT 10.0L', '2. 13 Mar  BDT 9.8L', '3. 14 Mar  BDT 9.6L', '4. 15 Mar  BDT 9.5L']
    for k in range(4):
        p1, p2 = pts[k], pts[(k + 1) % 4]
        s.node_arrow(p1, p2, 18, 22, stroke=ORANGE, sw=4, head=13)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        lx, ly, an = [(mx, my - 14, 'middle'), (mx + 14, my + 4, 'start'), (mx, my + 24, 'middle'),
                      (mx - 14, my + 4, 'end')][k]
        s.text(lx, ly, labels[k], 12, ORANGE, an, 'bold')
    for p, n in zip(pts, names):
        s.circle(*p, 17, ORANGE, 'white', 2)
        s.text(p[0], p[1] + 5, n[0], 13, 'white', 'middle', 'bold')
    s.text(pts[0][0] - 22, pts[0][1] + 4, 'origin', 12, ORANGE, 'end', 'bold')
    # right panel: mule ring
    ox = 500
    s.rect(ox, 45, 485, 410, 'none', LGREY, 1, 8)
    s.text(ox + 15, 70, 'Mule ring: 6 new accounts -> 1 collector -> cash-out', 14, DARK, weight='bold')
    dev = (ox + 55, 260)
    feeders = [(ox + 165, 120 + k * 56) for k in range(6)]
    col = (ox + 315, 260)
    atms = [(ox + 435, 200), (ox + 435, 320)]
    for f in feeders:
        s.line(dev[0] + 16, dev[1], f[0] - 12, f[1], MID, 1.3, dash='4 4')
    s.rect(dev[0] - 16, dev[1] - 16, 32, 32, '#555')
    s.mtext(dev[0] - 40, dev[1] + 38, ['same device', '/ phone no.'], 11, fill=DARK)
    for f in feeders:
        s.node_arrow(f, col, 12, 26, stroke=ORANGE, sw=2.5, head=10)
        s.circle(*f, 12, LORANGE, ORANGE, 2)
    s.text(feeders[0][0], feeders[0][1] - 20, 'new accounts (< 30 days)', 11, DARK, 'middle')
    s.mtext(ox + 300, 132, ['BDT 4.9L each,', 'within 24h'], 11.5, fill=ORANGE, weight='bold')
    s.circle(*col, 26, ORANGE, 'white', 2)
    s.text(col[0], col[1] + 45, 'collector', 12, ORANGE, 'middle', 'bold')
    for a in atms:
        s.node_arrow(col, a, 26, 16, stroke=ORANGE, sw=4, head=12)
        s.rect(a[0] - 15, a[1] - 15, 30, 30, '#555')
    s.mtext(ox + 410, 365, ['ATM / agent', 'cash-out'], 11, fill=DARK)
    s.mtext(ox + 15, 425, ['Arrows = direction, width = amount, numbers = time order. Suspects in orange,',
                           'everything else grey. Squares = devices / cash-out points.'], 11, fill=MID)
    s.save('s6_q14_cycle_and_mule_ring.svg')


def s6_q14_funnel():
    s = SVG(920, 430)
    s.text(20, 30, 'Reducing the hairball: never draw all 2 million edges', 18, DARK, weight='bold')
    levels = [
        ('Full network: 50,000 accounts, 2 million transfers  ->  unreadable hairball', '#9A9A9A', 'white'),
        ('Filter by amount (>= threshold, keep structuring) + short time windows (72h / 7 days)', '#B3B3B3', DARK),
        ('Remove legitimate hubs: salary, billers, merchants, bank GL accounts', '#CCCCCC', DARK),
        ('Detect time-ordered directed cycles + Louvain communities; aggregate to super-nodes', LORANGE, DARK),
        ('Investigator view: ego network / one cycle / one ring (10-50 nodes)', ORANGE, 'white'),
    ]
    for i, (t, fill, tc) in enumerate(levels):
        w = 880 - i * 110
        x = 460 - w / 2
        y = 55 + i * 72
        s.box(x, y, w, 56, t if len(t) < w / 6.4 else wrap(t, int(w / 6.6)), fill=fill, stroke='none', size=13,
              tcolor=tc, weight='bold' if i in (0, 4) else 'normal')
        if i < 4:
            s.arrow(460, y + 56, 460, y + 70, MID, 1.5, 7)
    s.save('s6_q14_hairball_funnel.svg')


# =====================================================================  SECTION 7
def s7_q15_disclosure():
    s = SVG(920, 400)
    s.text(20, 30, 'Progressive disclosure: a skill is loaded only when relevant', 18, DARK, weight='bold')
    rows = [
        ('Level 1: always in context', 'Only the NAME + one-line DESCRIPTION of every skill (a few words each)', 640, VLGREY),
        ('Level 2: when the request matches', 'The full SKILL.md: rules, chart-selection table, workflow', 520, LORANGE),
        ('Level 3: only when a step needs it', 'references/palette.md, chart-guide.md, scripts/validate_chart.py', 400, '#F7C9A0'),
    ]
    for i, (h, d, w, fill) in enumerate(rows):
        y = 60 + i * 100
        x = 260
        s.rect(x, y, w, 80, fill, GREY, 1, 8)
        s.text(x + 15, y + 30, h, 14, DARK, weight='bold')
        s.text(x + 15, y + 55, d, 12.5, DARK)
    s.box(20, 160, 200, 70, ['User: "Show region-wise', 'revenue vs last year"'], fill='white', stroke=DARK, size=12.5)
    s.arrow(220, 195, 258, 195, DARK, 1.6)
    s.mtext(20, 300, ['Why?', '- small context = more accurate', '- lower cost and latency',
                      '- many skills installed without', '  interfering with each other'], 12.5, fill=MID)
    s.save('s7_q15_progressive_disclosure.svg')


def s7_q16_pipeline():
    s = SVG(1000, 380)
    s.text(20, 26, 'NL -> SQL -> chart agent pipeline, with one guardrail per risk', 17, DARK, weight='bold')
    w, h = 200, 62
    xs = [20, 270, 520, 770]
    row1 = ['1. Understand intent', '2. Discover schema', '3. Generate SQL', '4. Validate + run SQL']
    sub1 = ['metric, period, task', 'via MCP connector', 'joins, filters, YTD', 'read-only via MCP']
    row2 = ['5. Choose chart', '6. Render + self-check', '7. Write narrative', '8. Deliver + provenance']
    sub2 = ['dataviz skill rules', 'validation script', 'answer first', 'chart + SQL + sources']
    y1, y2 = 110, 240
    for i in range(4):
        s.box(xs[i], y1, w, h, [row1[i], sub1[i]], fill=LBLUE if i != 3 else '#BFD7EE', stroke=BLUE, size=12.5)
        if i < 3:
            s.arrow(xs[i] + w, y1 + h / 2, xs[i + 1] - 2, y1 + h / 2, DARK)
    for i in range(4):
        x = xs[3 - i]
        s.box(x, y2, w, h, [row2[i], sub2[i]], fill=LBLUE, stroke=BLUE, size=12.5)
        if i < 3:
            s.arrow(x, y2 + h / 2, xs[2 - i] + w + 2, y2 + h / 2, DARK)
    s.arrow(xs[3] + w / 2, y1 + h, xs[3] + w / 2, y2 - 2, DARK)
    s.tag(xs[0], 45, w, 44, ['Clarify ambiguity; state', 'assumptions (YTD vs YTD)'])
    s.tag(xs[2], 45, w, 44, ['Certified metric definitions', '(semantic layer / glossary)'])
    s.tag(xs[3], 45, w, 44, ['RISK 1 + 3: SQL validation,', 'least privilege, row-level security'])
    s.tag(xs[2], 318, w, 44, ['RISK 2: chart rules enforced', '(zero baseline, no 3D / dual axis)'])
    s.tag(xs[1], 318, w, 44, ['Numbers must match query;', 'no invented causes'])
    s.tag(xs[0], 318, w, 44, ['RISK 1: reconcile totals; show', 'SQL; human review if high stakes'])
    s.save('s7_q16_agent_pipeline.svg')


def s7_q16_chart():
    s = SVG(780, 380)
    title_block(s, 30, 38, 'North is the only region behind last year: revenue down 12% YTD',
                'Revenue change, Jan to Nov 2026 vs Jan to Nov 2025')
    data = [('South', 15), ('East', 10), ('West', 5), ('Central', 2), ('North', -12)]
    fx = sc(-15, 18, 180, 700)
    for i, (n, v) in enumerate(data):
        y = 105 + i * 50
        col = ORANGE if v < 0 else GREY
        x0, x1 = sorted([fx(0), fx(v)])
        s.rect(x0, y, x1 - x0, 32, col)
        s.text(fx(0) - 10 if v >= 0 else fx(v) - 10, y + 21, n, 14, ORANGE if v < 0 else DARK, 'end',
               'bold' if v < 0 else 'normal')
        lab = f'+{v}%' if v > 0 else f'{v}%  (BDT -4.2 cr)'
        s.text(fx(v) + 8 if v > 0 else fx(0) + 8, y + 21, lab, 13, ORANGE if v < 0 else MID,
               weight='bold' if v < 0 else 'normal')
    s.line(fx(0), 95, fx(0), 355, DARK, 1.5)
    s.text(fx(0), 372, '0%', 12, MID, 'middle')
    s.save('s7_q16_region_chart.svg')


def kpi_tile(s, x, y, w, h, label, value, delta, dcol, spark=None):
    s.rect(x, y, w, h, 'white', GREY, 1, 6)
    s.text(x + 12, y + 22, label, 12, MID)
    s.text(x + 12, y + 56, value, 26, DARK, weight='bold')
    s.text(x + 12, y + h - 12, delta, 12, dcol, weight='bold')
    if spark:
        fx = sc(0, len(spark) - 1, x + w - 70, x + w - 14)
        fy = sc(min(spark), max(spark), y + h - 10, y + h - 32)
        s.poly([(fx(i), fy(v)) for i, v in enumerate(spark)], dcol, 1.8)


def s7_q17_layout():
    s = SVG(920, 620)
    s.text(30, 28, 'Executive Dashboard Builder: 12-column layout grid (Z-pattern reading order)', 16, DARK, weight='bold')
    L, R, g = 30, 890, 10
    cw = (R - L - 11 * g) / 12
    colx = lambda c: L + c * (cw + g)
    span = lambda c, n: n * cw + (n - 1) * g
    for c in range(12):
        s.rect(colx(c), 42, cw, 545, '#EAF2FB', op=0.6)
    s.rect(L, 50, R - L, 50, 'white', DARK, 1.2, 6)
    s.text(L + 44, 81, 'Headline (Big Idea): Revenue is 6% ahead of plan; North is the only region off-track', 15, DARK, weight='bold')
    tiles = [('Revenue YTD', 'BDT 128 cr', '+6% vs plan', BLUE, [3, 4, 4, 5, 6, 7]),
             ('Gross margin', '31.4%', '+0.8 pts', BLUE, [5, 5, 6, 6, 6, 7]),
             ('New customers', '18,240', '+12% vs LY', BLUE, [2, 3, 3, 4, 5, 6]),
             ('North revenue (off-track)', 'BDT 31 cr', '-12% vs LY', ORANGE, [7, 6, 6, 5, 4, 3])]
    for k, t in enumerate(tiles):
        kpi_tile(s, colx(k * 3), 115, span(0, 3), 95, *t)
    # main chart
    x, y, w, h = colx(0), 225, span(0, 8), 205
    s.rect(x, y, w, h, 'white', GREY, 1, 6)
    s.text(x + 14, y + 24, 'Revenue has been above plan every month since March', 13, DARK, weight='bold')
    fx, fy = sc(0, 10, x + 30, x + w - 90), sc(0, 10, y + h - 25, y + 45)
    plan = [4, 4.3, 4.6, 4.9, 5.2, 5.5, 5.8, 6.1, 6.4, 6.7, 7]
    act = [3.8, 4.4, 5.0, 5.4, 5.8, 6.0, 6.5, 6.9, 7.1, 7.4, 7.8]
    s.poly([(fx(i), fy(v)) for i, v in enumerate(plan)], GREY, 2, dash='5 4')
    s.poly([(fx(i), fy(v)) for i, v in enumerate(act)], BLUE, 3)
    s.text(fx(10) + 8, fy(7.8) + 4, 'Actual', 12, BLUE, weight='bold')
    s.text(fx(10) + 8, fy(7) + 10, 'Plan', 12, MID)
    # side chart
    x, w = colx(8), span(0, 4)
    s.rect(x, y, w, h, 'white', GREY, 1, 6)
    s.text(x + 14, y + 24, 'Only North is below last year', 13, DARK, weight='bold')
    fxx = sc(-15, 18, x + 70, x + w - 30)
    for i, (n, v) in enumerate([('South', 15), ('East', 10), ('West', 5), ('Central', 2), ('North', -12)]):
        yy = y + 45 + i * 30
        x0, x1 = sorted([fxx(0), fxx(v)])
        s.rect(x0, yy, x1 - x0, 20, ORANGE if v < 0 else GREY)
        s.text(x + 60, yy + 15, n, 11, ORANGE if v < 0 else MID, 'end')
    # supporting
    for k, t in enumerate(['Supporting: margin trend by product line', 'Supporting: top 5 products vs target',
                           'Drill-down links + notes / annotations']):
        s.box(colx(k * 4), 445, span(0, 4), 95, wrap(t, 28), fill='white', stroke=GREY, size=12.5, tcolor=MID)
    s.text(L, 570, 'Source: Sales data warehouse (certified metrics)  |  Refreshed 13 Dec 2026, 08:00  |  Definitions', 11.5, MID)
    for k, (bx, by) in enumerate([(L + 18, 75), (colx(0) - 2, 113), (colx(0) - 2, 223), (colx(0) - 2, 443)]):
        s.circle(bx, by, 11, ORANGE)
        s.text(bx, by + 4, str(k + 1), 12, 'white', 'middle', 'bold')
    s.save('s7_q17_dashboard_layout.svg')


# =====================================================================  SECTION 8
def s8_dashboard():
    s = SVG(1000, 740)
    s.text(20, 38, 'Dengue cases are rising in Dhaka after heavy rain: protect your home today', 21, DARK, weight='bold')
    s.text(20, 62, 'Updated 13 Dec 2026, 8:00 AM   |   Bangla / English   |   Search your ward  v', 13, MID)
    tiles = [('New cases this week', '1,240', 'up 35% vs last week', ORANGE, [3, 3, 4, 4, 5, 7]),
             ('Cases per 100k (7 days)', '18.6', 'up from 13.8', ORANGE, None),
             ('Hospital beds available', '312', 'see hospitals below', MID, None),
             ('Your ward: Ward 17', 'HIGH RISK', 'empty standing water today', ORANGE, None)]
    for k, t in enumerate(tiles):
        kpi_tile(s, 20 + k * 245, 80, 230, 95, *t)
    # map
    x, y = 20, 192
    s.rect(x, y, 475, 300, 'white', GREY, 1, 6)
    s.text(x + 14, y + 24, 'Ward 17 and nearby wards have the highest rates', 13.5, DARK, weight='bold')
    s.text(x + 14, y + 42, 'Cases per 100k, last 7 days (schematic ward map)', 11.5, MID)
    shades = ['#FEF0E1', '#FCD3AC', '#F9A866', '#EC7A2B', '#B9520A']
    random.seed(21)
    hot = {(3, 2), (4, 2), (3, 3), (4, 3), (5, 2)}
    for r in range(6):
        for c in range(9):
            if (r, c) in [(0, 0), (0, 8), (5, 0), (5, 8), (0, 7)]:
                continue
            lvl = 4 if (r, c) in hot else (3 if any(abs(r - a) + abs(c - b) == 1 for a, b in hot) else random.choice([0, 0, 1, 1, 2]))
            s.rect(x + 25 + c * 38, y + 58 + r * 34, 35, 31, shades[lvl], 'white', 1, 3)
    sx, sy = x + 25 + 3 * 38 + 17, y + 58 + 3 * 34 + 16
    s.text(sx, sy + 6, '*', 22, 'white', 'middle', 'bold')
    for k, (lab, col) in enumerate(zip(['<5', '5-10', '10-20', '20-40', '40+'], shades)):
        s.rect(x + 25 + k * 72, y + 272, 26, 14, col)
        s.text(x + 56 + k * 72, y + 284, lab, 11, MID)
    s.text(x + 395, y + 284, '* = your ward', 11, DARK, weight='bold')
    # trend
    x = 505
    s.rect(x, y, 475, 300, 'white', GREY, 1, 6)
    s.text(x + 14, y + 24, 'Cases have risen for 3 weeks after heavy rain', 13.5, DARK, weight='bold')
    s.text(x + 14, y + 42, 'Daily cases, 7-day average (last 2 weeks provisional)', 11.5, MID)
    wk = [60, 58, 62, 61, 66, 70, 74, 92, 118, 150, 168, 178]
    fx, fy = sc(0, 11, x + 45, x + 420), sc(0, 200, y + 190, y + 60)
    s.poly([(fx(i), fy(v)) for i, v in enumerate(wk[:10])], ORANGE, 3)
    s.poly([(fx(i), fy(v)) for i, v in enumerate(wk) if i >= 9], ORANGE, 3, dash='5 4', op=0.6)
    s.text(fx(11) + 8, fy(178) + 4, '178', 13, ORANGE, weight='bold')
    s.line(fx(0), fy(0), fx(11), fy(0), LGREY)
    rain = [5, 8, 4, 10, 30, 85, 95, 60, 25, 15, 10, 8]
    gy = sc(0, 100, y + 280, y + 215)
    s.text(x + 14, y + 210, 'Weekly rainfall (mm), same weeks', 11, MID)
    for i, v in enumerate(rain):
        s.rect(fx(i) - 9, gy(v), 18, y + 280 - gy(v), LBLUE)
    s.mtext(fx(5) - 30, y + 95, ['heavy rain', '-> cases rise', '2-3 weeks later'], 11, fill=BLUE)
    # hospitals
    x, y = 20, 508
    s.rect(x, y, 475, 190, 'white', GREY, 1, 6)
    s.text(x + 14, y + 24, '2 hospitals are nearly full', 13.5, DARK, weight='bold')
    fxh = sc(0, 100, x + 110, x + 330)
    for i, (n, v, left) in enumerate([('DMCH', 96, 12), ('Mugda', 93, 18), ('Kurmitola', 78, 95), ('Salimullah', 72, 120)]):
        yy = y + 42 + i * 34
        s.text(x + 100, yy + 16, n, 12, ORANGE if v > 90 else MID, 'end', 'bold' if v > 90 else 'normal')
        s.rect(x + 110, yy, fxh(v) - (x + 110), 22, ORANGE if v > 90 else GREY)
        s.text(fxh(v) + 6, yy + 16, f'{v}%  ({left} beds left)', 11, ORANGE if v > 90 else MID)
    s.line(fxh(90), y + 36, fxh(90), y + 180, DARK, 1.2, dash='5 4')
    s.text(fxh(90) - 4, y + 186, '90%', 11, DARK, 'end')
    # actions
    x = 505
    s.rect(x, y, 475, 190, '#FFF8F1', ORANGE, 1.2, 6)
    s.text(x + 14, y + 26, 'What you should do', 15, ORANGE, weight='bold')
    s.mtext(x + 20, y + 58, ['1. Empty standing water around your home every 3 days',
                             '2. Use mosquito nets and repellent, especially at dawn and dusk',
                             '3. Fever for more than 2 days? Go to the nearest hospital',
                             '4. Call the dengue hotline: 16263'], 13, 1.7, fill=DARK)
    s.text(20, 724, 'Source: DGHS + City Corporation; cases by ward of residence; small numbers (< 5) suppressed; definitions', 11.5, MID)
    s.save('s8_q18_public_dashboard.svg')


def s8_pipeline():
    s = SVG(1000, 430)
    s.text(20, 26, 'Agentic pipeline for the dengue dashboard and the weekly briefing', 17, DARK, weight='bold')
    steps = [('1. Ingest', 'daily, scheduled'), ('2. Validate + clean', 'dups, missing, late data'),
             ('3. Analyse', 'rates, trend, clusters'), ('4. Visualise', 'dashboard + slides'),
             ('5. Verify', 'self-check, reconcile')]
    skills = [['MCP connectors', '(read-only)'], ['data-quality /', 'epi-metrics skill'], ['epi-metrics +', 'graph-viz skill'],
              ['dataviz + geo-map', 'skill'], ['validation script', '+ privacy skill']]
    for i, ((t, d), sk) in enumerate(zip(steps, skills)):
        x = 20 + i * 196
        s.box(x, 45, 175, 70, [t, d], fill=LBLUE, stroke=BLUE, size=13)
        if i < 4:
            s.arrow(x + 175, 80, x + 194, 80, DARK)
        s.tag(x + 10, 125, 155, 40, sk, size=11)
    s.parrow([(20 + 4 * 196 + 87, 165), (20 + 4 * 196 + 87, 215), (612, 215)], DARK)
    s.box(388, 192, 222, 46, 'All checks passed?', fill='white', stroke=DARK, size=13, weight='bold')
    s.parrow([(388, 215), (200, 215), (200, 268)], DARK)
    s.text(300, 208, 'yes (daily)', 11, MID, 'middle')
    s.parrow([(499, 238), (499, 268)], DARK)
    s.text(505, 258, 'weekly', 11, MID)
    s.box(20, 270, 360, 80, ['6a. DAILY: auto-publish the public dashboard', '(refresh time + sources shown)'],
          fill=LORANGE, stroke=ORANGE, size=13)
    s.box(400, 270, 580, 80, ['6b. WEEKLY: agent drafts the Mayor briefing (storytelling skill)',
                              '-> HUMAN REVIEW: epidemiologist + comms officer -> Mayor'],
          fill=LORANGE, stroke=ORANGE, size=13)
    s.box(400, 370, 580, 44, 'If any check fails: HOLD publication + alert the data team (human-in-the-loop)',
          fill='white', stroke=MID, size=12.5, dash='5 4')
    s.save('s8_q18_agent_pipeline.svg')


def s8_cluster():
    s = SVG(920, 530)
    title_block(s, 20, 34, 'Two linked clusters (market and school, Ward 17) are still growing',
                'Locations linked by shared cases, last 14 days (anonymised; internal view only)', size=17)
    random.seed(4)
    locs = [('Market, W17', (240, 245), ORANGE, 12, '+9 cases in 7 days'),
            ('School, W17', (490, 275), ORANGE, 9, '+6 cases in 7 days'),
            ('Mosque, W5', (750, 190), GREY, 5, 'stable'),
            ('Office, W9', (760, 380), GREY, 4, 'stable'),
            ('Bazar, W30', (110, 410), GREY, 3, 'stable')]
    cases = []
    for name, (x, y), col, n, note in locs:
        r0, r1 = (55, 78) if col == ORANGE else (38, 48)
        for k in range(n):
            a = 2 * math.pi * k / n + random.uniform(-.2, .2)
            r = random.uniform(r0, r1)
            cases.append(((x + r * math.cos(a), y + r * math.sin(a)), (x, y), col))
    shared = [(365, 240), (370, 285), (360, 330)]
    for p, loc, col in cases:
        s.line(*p, *loc, col if col == ORANGE else '#D5D5D5', 1.4, op=0.7 if col == ORANGE else 1)
    for p in shared:
        for l in [(240, 245), (490, 275)]:
            s.line(*p, *l, ORANGE, 1.8)
    for p, loc, col in cases:
        s.circle(*p, 5, col if col == ORANGE else '#C8C8C8')
    for p in shared:
        s.circle(*p, 6, ORANGE, DARK, 1.5)
    for name, (x, y), col, n, note in locs:
        size = 14 + n * 1.6
        rr = 92 if col == ORANGE else 60
        s.rect(x - size / 2, y - size / 2, size, size, DARK if col == ORANGE else '#9A9A9A', 'white', 2, 3)
        s.text(x, y - rr, name, 13, DARK if col == ORANGE else MID, 'middle', 'bold' if col == ORANGE else 'normal')
        s.text(x, y + rr + 8, note, 12, ORANGE if col == ORANGE else MID, 'middle', 'bold' if col == ORANGE else 'normal')
    s.text(300, 398, 'cases linked to both locations', 11.5, DARK)
    s.text(300, 413, '-> the two clusters are joining', 11.5, DARK)
    s.mtext(20, 500, ['Square = location (size = cases).  Dot = anonymised case.  Orange = growing cluster; grey = stable.',
                      'Public view shows only aggregated hotspot names, never person-level links.'], 11.5, fill=MID)
    s.save('s8_q18_case_clusters.svg')


def s8_storyboard():
    s = SVG(1000, 500)
    s.text(20, 28, 'Weekly Mayor briefing: storyboard (read the titles alone = the whole story)', 17, DARK, weight='bold')
    slides = [
        ('Cases rose 35% this week; acting now in 4 wards can stop the surge', 'kpi'),
        ('Cases have risen for 3 straight weeks, following heavy rain in late July', 'line'),
        ('Four wards (12, 17, 23, 34) account for 40% of new cases', 'map'),
        ('These same wards have the highest larva density in the city', 'scatter'),
        ('Two linked clusters around a market and a school in Ward 17 are still growing', 'net'),
        ('Two hospitals are above 90% bed capacity and may be full within a week', 'bars'),
        ('Decisions today: redirect field teams, add 80 beds, launch ward-level alerts', 'check'),
    ]
    stage = ['Setup + ask', 'Conflict', 'Conflict', 'Why', 'Why', 'Stakes', 'Call to action']
    for i, (t, g) in enumerate(slides):
        if i < 4:
            x, y = 20 + i * 245, 45
        else:
            x, y = 20 + (i - 4) * 245 + 122, 270
        w, h = 228, 205
        s.rect(x, y, w, h, 'white', GREY, 1.2, 6)
        s.circle(x + 16, y + 16, 11, ORANGE)
        s.text(x + 16, y + 20, str(i + 1), 12, 'white', 'middle', 'bold')
        s.text(x + 34, y + 21, stage[i], 11, MID)
        s.mtext(x + 10, y + 45, wrap(t, 32), 11.5, 1.25, fill=DARK, weight='bold')
        gx, gy, gw, gh = x + 15, y + 110, w - 30, 80
        if g == 'kpi':
            for k, (v, c) in enumerate([('+35%', ORANGE), ('4', ORANGE), ('2', DARK)]):
                s.rect(gx + k * 68, gy + 10, 60, 55, VLGREY, GREY, 1, 4)
                s.text(gx + k * 68 + 30, gy + 45, v, 18, c, 'middle', 'bold')
        elif g == 'line':
            v = [2, 2, 2.2, 2.1, 2.5, 3, 4, 5.5, 7]
            fx, fy = sc(0, 8, gx, gx + gw), sc(0, 8, gy + 50, gy)
            s.poly([(fx(i2), fy(a)) for i2, a in enumerate(v)], ORANGE, 2.5)
            for i2, r in enumerate([1, 1, 2, 6, 7, 3, 1, 1, 1]):
                s.rect(fx(i2) - 5, gy + 80 - r * 3.5, 10, r * 3.5, LBLUE)
        elif g == 'map':
            for r in range(4):
                for c in range(7):
                    hotc = (r, c) in [(1, 2), (1, 3), (2, 3), (2, 4)]
                    s.rect(gx + c * 28, gy + r * 20, 25, 17, ORANGE if hotc else LGREY, rx=2)
        elif g == 'scatter':
            random.seed(9)
            for _ in range(18):
                s.circle(gx + random.uniform(5, gw * 0.65), gy + random.uniform(30, 75), 4, GREY)
            for k in range(4):
                s.circle(gx + gw * 0.75 + k * 10, gy + 20 - k * 4 + (k % 2) * 8, 5, ORANGE)
        elif g == 'net':
            for cx0, col in [(gx + 50, ORANGE), (gx + 125, ORANGE), (gx + 185, GREY)]:
                for k in range(6):
                    a = k * math.pi / 3
                    p = (cx0 + 22 * math.cos(a), gy + 40 + 22 * math.sin(a))
                    s.line(cx0, gy + 40, *p, col, 1.2)
                    s.circle(*p, 3.5, col)
                s.rect(cx0 - 6, gy + 34, 12, 12, DARK if col == ORANGE else MID)
            s.line(gx + 72, gy + 40, gx + 103, gy + 40, ORANGE, 2)
        elif g == 'bars':
            for k, v in enumerate([96, 93, 78, 72]):
                s.rect(gx, gy + k * 19, v * 1.7, 14, ORANGE if v > 90 else GREY)
            s.line(gx + 153, gy - 4, gx + 153, gy + 76, DARK, 1, dash='3 3')
        elif g == 'check':
            for k, t2 in enumerate(['Redirect teams', 'Add 80 beds', 'Ward alerts']):
                s.rect(gx, gy + k * 25, 15, 15, 'none', ORANGE, 2)
                s.text(gx + 24, gy + k * 25 + 13, t2, 12, DARK)
    s.save('s8_q18_briefing_storyboard.svg')


if __name__ == '__main__':
    for fn in [s3_gestalt, s3_q6_before, s3_q6_after, s4_preattentive, s4_q8_before, s4_q8_after, s4_q8_build,
               s5_q9_action, s5_q10_arc, s5_q11_visuals, s5_q11_slide, s6_q12_compare, s6_q12_ordering,
               s6_q13_force, s6_q14_patterns, s6_q14_funnel, s7_q15_disclosure, s7_q16_pipeline, s7_q16_chart,
               s7_q17_layout, s8_dashboard, s8_pipeline, s8_cluster, s8_storyboard]:
        fn()
