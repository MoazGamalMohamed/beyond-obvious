"""prep.py OUT.json FILE.js ... : every formula M`...` and every piece of Arabic writing A`...` used in the scenes -> outlines of its glyphs.
Formulas: LaTeX with the Euler fonts (eulervm), then dvisvgm; Arabic: HarfBuzz with Aref Ruqaa, whose Latin letters are Euler too, so both look like one hand.
Units: 1 = one em, baseline at y = 0, y grows downwards. Item: {w, u, d, g: [[path, x, y, colour, scale]...] in writing order, r: rules [[x, y, w, h, colour, number of the sign after which it is drawn (Arabic lines only)]...]}
Arabic markup {y|...} colours a part (y yellow, c cyan, r red, g green, s grey, o orange, p purple, t teal)."""
import sys, re, json, os, subprocess, tempfile, hashlib
import xml.etree.ElementTree as ET
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
FONT = os.environ.get('FONTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', ''))
PATHS, PIX = [], {}


def pid(d):
    if d not in PIX: PIX[d] = len(PATHS); PATHS.append(d)
    return PIX[d]


# ---------- formulas ----------
PRE = r'''\documentclass[10pt]{article}\usepackage{amsmath,amssymb,xcolor}\usepackage[euler-digits]{eulervm}\usepackage[T1]{fontenc}\usepackage{euler}
\renewcommand{\rmdefault}{eur}\DeclareSymbolFont{operators}{U}{eur}{m}{n}\AtBeginDocument{\renewcommand{\hbar}{\mathord{\rlap{\kern.02em\raise.53em\hbox{\vrule width.34em height.045em depth0pt}}h}}}
\definecolor{y}{HTML}{FFD24A}\definecolor{c}{HTML}{5CC8EA}\definecolor{r}{HTML}{FF6A5C}\definecolor{g}{HTML}{86D98F}\definecolor{s}{HTML}{8EA3AE}\definecolor{o}{HTML}{FFAB5E}\definecolor{p}{HTML}{C7A2FF}\definecolor{w}{HTML}{F4F1E6}\definecolor{k}{HTML}{FF9FC6}\definecolor{t}{HTML}{1FD1A7}
\newcommand{\Y}[1]{{\color{y}#1}}\newcommand{\Cy}[1]{{\color{c}#1}}\newcommand{\Rd}[1]{{\color{r}#1}}\newcommand{\Gr}[1]{{\color{g}#1}}\newcommand{\Sl}[1]{{\color{s}#1}}\newcommand{\Or}[1]{{\color{o}#1}}\newcommand{\Pu}[1]{{\color{p}#1}}\newcommand{\Pk}[1]{{\color{k}#1}}\newcommand{\Wh}[1]{{\color{w}#1}}\newcommand{\Te}[1]{{\color{t}#1}}
\newcommand{\dd}{\mathrm{d}}\newcommand{\ee}{\mathrm{e}}\newcommand{\ii}{\mathrm{i}}\newcommand{\un}[1]{\,\mathrm{#1}}
\DeclareMathOperator{\sgn}{sgn}\DeclareMathOperator{\Ree}{Re}
\pagestyle{empty}\hoffset=-1in\voffset=-1in\newbox\q\newwrite\W\immediate\openout\W=w.txt
\newcommand{\Z}[1]{\setbox\q\hbox{$\displaystyle #1$}\immediate\write\W{\the\wd\q,\the\ht\q,\the\dp\q}\shipout\hbox{\vrule width0pt height60pt depth30pt\unhbox\q}}
\begin{document}
'''


def tex(items):
    if not items: return {}
    d = tempfile.mkdtemp(); open(d + '/a.tex', 'w').write(PRE + '\n'.join('\\Z{' + s + '}' for s in items) + '\n\\end{document}\n')
    r = subprocess.run(['latex', '-interaction=nonstopmode', '-halt-on-error', 'a.tex'], cwd=d, capture_output=True, text=True, errors='replace')
    if r.returncode: print(r.stdout[-1500:]); sys.exit('LaTeX failed')
    subprocess.run(['dvisvgm', '--no-fonts', '--bbox=none', '--exact-bbox', '-p1-', '-o', '%f-%p.svg', '-v0', 'a.dvi'], cwd=d, check=True, capture_output=True)
    ws = [[float(x.strip()[:-2]) for x in l.split(',')] for l in open(d + '/w.txt')]; out = {}; defs = {}
    for i, s in enumerate(items):
        f = next(p for p in (f'{d}/a-{i + 1:0{k}d}.svg' for k in range(1, 6)) if os.path.exists(p)); root = ET.parse(f).getroot(); ns = '{http://www.w3.org/2000/svg}'; xl = '{http://www.w3.org/1999/xlink}href'
        K = 72.27 / 72 / 10; y0 = 60 / 72.27 * 72; g, ru = [], []
        for p in root.iter(ns + 'path'):
            if p.get('id'): defs[p.get('id')] = (p.get('d'), 1.)
        for u in root.iter(ns + 'use'):                                        # the same letter in a second size: dvisvgm writes it as a scaled copy of the first
            if u.get('id'): q, z = defs[u.get(xl)[1:]]; defs[u.get('id')] = (q, z * float(re.fullmatch(r'scale\(([-\d.e]+)\)', u.get('transform').strip())[1]))
        def walk(e, col, dx, dy):
            if e.tag == ns + 'defs': return
            col = e.get('fill') or col; tr = e.get('transform')
            if tr:
                m = re.fullmatch(r'translate\(([-\d.e]+)[ ,]+([-\d.e]+)\)', tr.strip()); assert m, tr; dx += float(m[1]); dy += float(m[2])
            if e.tag == ns + 'use': q, z = defs[e.get(xl)[1:]]; g.append([pid(q), (float(e.get('x', 0)) + dx) * K, (float(e.get('y', 0)) + dy - y0) * K, col, K * z])
            elif e.tag == ns + 'rect': ru.append([(float(e.get('x')) + dx) * K, (float(e.get('y')) + dy - y0) * K, float(e.get('width')) * K, float(e.get('height')) * K, col])
            elif e.tag == ns + 'path' and not e.get('id'): g.append([pid(e.get('d')), dx * K, (dy - y0) * K, col, K])
            for c in e: walk(c, col, dx, dy)
        walk(root, '', 72, 72); R = lambda v: [round(x, 4) if isinstance(x, float) else (x.lower() if isinstance(x, str) else x) for x in v]
        out[s] = {'w': round(ws[i][0] / 10, 4), 'u': round(ws[i][1] / 10, 4), 'd': round(ws[i][2] / 10, 4), 'g': [R(x) for x in g], 'r': [R(x) for x in ru]}
    return out


# ---------- Arabic writing ----------
class Font:
    def __init__(s, f): s.tt = TTFont(FONT + f); s.gs = s.tt.getGlyphSet(); s.o = s.tt.getGlyphOrder(); s.f = hb.Font(hb.Face(hb.Blob.from_file_path(FONT + f))); s.e = s.tt['head'].unitsPerEm; s.c = {}
    def path(s, i):
        if i not in s.c: p = SVGPathPen(s.gs, lambda v: format(round(v, 1), 'g')); s.gs[s.o[i]].draw(p); s.c[i] = p.getCommands()
        return s.c[i]
    def shape(s, t, rtl):
        b = hb.Buffer(); b.add_str(t); b.direction = 'rtl' if rtl else 'ltr'; b.script = 'arab' if rtl else 'latn'; b.language = 'ar' if rtl else 'en'; hb.shape(s.f, b); return b.glyph_infos, b.glyph_positions


def split(body):
    """parts {k|...} of a sentence: k = colour letter, or m for a formula (braces inside may nest)"""
    out, i, a = [], 0, 0
    while i < len(body):
        if re.match(r'\{\w\|', body[i:]):
            d, j = 1, i + 3
            while d: d += {'{': 1, '}': -1}.get(body[j], 0); j += 1
            out += [(body[a:i], ''), (body[i + 3:j - 1], body[i + 1])]; i = a = j
        else: i += 1
    return [p for p in out + [(body[a:], '')] if p[0]]


def bbox(d):
    """box of an outline from its points (absolute commands only)"""
    d = d.lstrip('A'); X, Y = [], []; c = ''; n = []
    for t in re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?', d):
        if t.isalpha(): c = t; n = []; continue
        n.append(float(t))
        if c == 'H': X.append(n[-1])
        elif c == 'V': Y.append(n[-1])
        else: (X if len(n) % 2 else Y).append(n[-1])
    return [round(v, 2) for v in (min(X), min(Y), max(X), max(Y))] if X and Y else [0, 0, 0, 0]


def lift(f, t, inf, pos):
    """In this hand a long chain of joined letters begins high and comes down to the line. The font leaves the alef in front of it on the line, so that it looks lost (الضجيج, المجموع).
    Here such an alef goes up with the chain: before lam the two tops are level, before another letter it takes the height of that letter. Returns {place in the text: units}."""
    at, out, mark = {}, {}, lambda ch: '\u064b' <= ch <= '\u0655' or ch == '\u0670'
    for a, p in zip(inf, pos):
        if a.cluster not in at or p.x_advance > at[a.cluster][1]: at[a.cluster] = (a.codepoint, p.x_advance, p.y_offset)          # the letter itself, not its marks
    top = lambda i: bbox(f.path(i))[3]
    for k, ch in enumerate(t):
        if ch not in 'اأإآ' or k not in at or (k and t[k - 1] not in ' «(' and not (t[k - 1] in 'وف' and (k == 1 or t[k - 2] in ' «('))): continue      # the first alef of a word, also after «و» and «ف»
        n = k + 1
        while n < len(t) and mark(t[n]): n += 1
        if n not in at or not 'ء' <= t[n] <= 'ي' or t[n] in 'ءاأإآدذرزو': continue
        h = top(at[n][0]) + at[n][2] - top(at[k][0]) if t[n] == 'ل' else at[n][2]
        if h > 60: out[k] = h
    return out


def air(f, inf, pos, t):
    """The arm of a kaf that begins a word reaches back over the word before it («يقيس كم» looks like one word). The space in front of such a letter grows by three quarters of that reach. Returns {place of the space in the text: em}."""
    over = {}
    for a, p in zip(inf, pos):
        d = f.path(a.codepoint)
        if d and p.x_advance: over[a.cluster] = max(over.get(a.cluster, 0), (p.x_offset + bbox(d)[2] - p.x_advance) / f.e)
    return {k: .75 * over[k + 1] for k, ch in enumerate(t) if ch == ' ' and over.get(k + 1, 0) > .1}


F, MATH = None, {}
def arabic(s):
    global F
    F = F or [Font('ArefRuqaa-1.ttf'), Font('ArefRuqaa-2.ttf')]; f = F[1] if s.startswith('*') else F[0]; body = s.lstrip('*'); COL = dict(y='#ffd24a', c='#5cc8ea', r='#ff6a5c', g='#86d98f', s='#8ea3ae', o='#ffab5e', p='#c7a2ff', w='#f4f1e6', t='#1fd1a7')
    runs = []
    for t, c in split(body):
        if c == 'm': runs.append((t, c, False)); continue
        c = COL.get(c, '')
        for m in re.finditer(r'[A-Za-z0-9][A-Za-z0-9 .,:/+%\'’()–-]*[A-Za-z0-9%)]|[A-Za-z0-9]|[^A-Za-z0-9]+', t): runs.append((m[0], c, not re.match('[A-Za-z0-9]', m[0])))
    x, g, ru = 0.0, [], []                                                  # pen moves to the left: x goes from 0 to -width; ru = the bars of fractions and roots
    for t, c, rtl in runs:
        if c == 'm':                                                        # a formula inside the sentence
            it = MATH[t]; x -= it['w'] + .06; n0 = len(g); g += [[a, round(x + b, 4), y, col, k] for a, b, y, col, k in it['g']]
            ru += [[x + a, y, w, h, col, n0 + max([i for i, q in enumerate(it['g']) if q[1] < a + .02], default=0)] for a, y, w, h, col in it['r']]; x -= .06; continue      # a bar is drawn right after the sign on its left
        inf, pos = f.shape(t, rtl); more = air(f, inf, pos, t) if rtl else {}; w = sum(p.x_advance for p in pos) / f.e + sum(more.values()); px = x - w; gl = []; up = lift(f, t, inf, pos) if rtl else {}
        for a, p in zip(inf, pos):
            d = f.path(a.codepoint)
            if d: gl.append([pid('A' + d), round(px + p.x_offset / f.e, 4), round(-(p.y_offset + up.get(a.cluster, 0)) / f.e, 4), c, round(1 / f.e, 6)])
            px += p.x_advance / f.e + more.get(a.cluster, 0)
        g += gl[::-1] if rtl else gl; x -= w
    return {'w': round(-x, 4), 'u': .8, 'd': .35, 'g': [[a, round(b - x, 4), y, c, k] for a, b, y, c, k in g], 'r': [[round(a - x, 4), y, w, h, c, k] for a, y, w, h, c, k in ru], 'rtl': 1}


if __name__ == '__main__':
    src = '\n'.join(open(f, encoding='utf-8').read() for f in sys.argv[2:]); ms = sorted(set(re.findall(r'\bM`([^`]*)`', src))); As = sorted(set(re.findall(r'\bA`([^`]*)`', src)))
    inl = sorted({t for a in As for t, c in split(a) if c == 'm'} - set(ms)); MATH.update(tex(ms + inl))
    out = {'M': MATH, 'A': {s: arabic(s) for s in As}, 'P': PATHS, 'B': [bbox(p) for p in PATHS]}; json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, separators=(',', ':')); print(len(ms), 'formulas', len(As), 'writings', len(PATHS), 'outlines', os.path.getsize(sys.argv[1]) // 1024, 'kB')
