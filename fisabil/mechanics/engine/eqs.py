"""eqs.py LNN [FROM-TO] : every line of a script with the formulas that the pages write while it is spoken. For the check that each formula of a lecture is read out,
that each of its letters is explained, and that its physical meaning is said."""
import glob, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L = sys.argv[1]; a, b = (int(x) for x in sys.argv[2].split('-')) if len(sys.argv) > 2 else (0, 9999)
plain = lambda t: re.sub('[\u064b-\u0652\u0670\u0640+]', '', t).strip(); short = lambda m: re.sub(r'\\(Y|Cy|Rd|Gr|Sl|Or|Pu|Pk|Wh|Te|mathbold|mathrm|boldsymbol)\b|[{}]|\\[,;!]', '', m).strip()
F = {}
for p in sorted(glob.glob(f'{R}/{L}/scenes/*.js')):
    T = open(p, encoding='utf-8').read(); names = dict(re.findall(r'(\w+)\s*=\s*M`([^`]*)`', T)); last = None
    for s in re.split(r';|\n', T):
        ids = re.findall(r"'(\d{3,5})'", s)
        for m in list(re.finditer(r'M`([^`]*)`', s)) + [x for x in re.finditer(r'\bwr\((\w+),', s) if x[1] in names]:
            after = re.search(r"'(\d{3,5})'", s[m.end():]); k = after[1] if after else ids[-1] if ids else last
            if k: F.setdefault(int(k), []).append(short(names.get(m[1], m[1])))
        last = ids[-1] if ids else last
seen = set()
for l in open(f'{R}/{L}/script.txt', encoding='utf-8'):
    m = re.match(r'(\d+)\|([^|]*)\|(.*)', l)
    if l.startswith('@'): print(l.strip())
    if not m: continue
    i = int(m[1])
    if not a <= i % 10000 <= b: continue
    f = [x for x in dict.fromkeys(F.get(i, [])) if re.search(r'[=<>\\^_/+]|to', x) and len(x) > 3]; print(i, plain(m[3]), ('   ◆ ' + '  ◆ '.join(f)) if f else '')
