# words.py LNN FROM TO : the lines of the script between two cues, every word with its number (for the cues of the pictures)
import os, re, sys
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', sys.argv[1], 'script.txt'); a, b = int(sys.argv[2]), int(sys.argv[3]); key = lambda s: int(s[:3]) if len(s) < 4 else int(s[1:4])
for l in open(f, encoding='utf-8'):
    p = l.rstrip('\n').split('|')
    if len(p) > 2 and p[0].isdigit() and a <= key(p[0]) <= b: print(p[0], p[1], ' '.join('%s(%d)' % (w, i + 1) for i, w in enumerate(re.sub('[\u064b-\u0652\u0670]', '', p[2]).split())))
