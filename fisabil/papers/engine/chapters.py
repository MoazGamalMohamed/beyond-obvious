"""chapters.py tl.json LNN/publish.txt : prints the texts for YouTube with the chapter times filled in (YouTube wants the first one at 0:00).
{CHAPTERS} = Arabic names from the script; {CHAPTERS_EN} = the English names, rows "chapter | Arabic | English" of LNN/page.txt in the same order"""
import json, os, sys
T, P = json.load(open(sys.argv[1])), sys.argv[2]; f = lambda s: '%d:%02d' % divmod(int(s), 60); t = ['0:00' if k == 0 else f(T['lines'][str(i)]['s'] - .5) for k, (_, _, i) in enumerate(T['sections'])]
E = [r.split('|')[2].strip() for r in open(os.path.join(os.path.dirname(P), 'page.txt'), encoding='utf-8') if r.startswith('chapter')]; assert len(E) == len(t), (len(E), len(t))
print(open(P, encoding='utf-8').read().split('\n', 1)[1].replace('{CHAPTERS}', '\n'.join(f'{a} {n}' for a, (_, n, _) in zip(t, T['sections']))).replace('{CHAPTERS_EN}', '\n'.join(f'{a} {n}' for a, n in zip(t, E))))
