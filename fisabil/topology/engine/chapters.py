"""chapters.py tl.json PUBLISH.txt : prints the text with the chapter times filled in (YouTube wants the first one at 0:00)"""
import sys, json
T = json.load(open(sys.argv[1])); f = lambda s: '%d:%02d' % divmod(int(s), 60)
C = [f"{'0:00' if k == 0 else f(T['lines'][str(i)]['s'] - .5)} {n}" for k, (_, n, i) in enumerate(T['sections'])]; print(open(sys.argv[2], encoding='utf-8').read().split('\n', 1)[1].replace('{CHAPTERS}', '\n'.join(C)))
