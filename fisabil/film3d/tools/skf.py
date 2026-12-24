# every line as it is in the finished scenes of a film: skf.py LETTER
import sys, json, glob
src = open('/home/user/beyond-obvious/fisabil/film3d/tools/skel.py').read()
pre = src[:src.index("N = sys.argv[1]")] + src[src.index("F = {"):src.index("R = []")]
exec(pre)
n = far = 0; IDS = set(map(int, sys.argv[2].split(','))) if len(sys.argv) > 2 else set()
for f in sorted(glob.glob(f'/tmp/film/{sys.argv[1]}*/final/timeline.json')):
    if 'W' in f.split('/')[3]: continue
    for x in json.load(open(f))['lines']:
        p = sorted(glob.glob(f.replace('timeline.json', 'line_*.wav')))
        k = x['i']; q = f.replace('timeline.json', 'line_%02d.wav' % k)
        if (IDS and k not in IDS): continue
        try: h1, h2 = ear.hear(q), ear.hear2(q)
        except Exception as e: print(f, k, 'ERR', e); continue
        g = ear.g2p_line(x['tts']); e = sk([q for y in g for q in y[1]]); a, c = sk(h1), sk(h2)
        s, m = (F_(dist(e, a), dist(e, c)) / max(3, len(e)) for F_ in (min, max)); n += 1
        if s > .22 or m > .5: far += 1; print(f.split('/')[3], k, x['i'], '%.2f %.2f' % (s, m), x['tts'], '\n  ', ''.join(e), '\n   1:', ' '.join(map(str, h1)), '\n   2:', ' '.join(map(str, h2)), flush=True)
        elif 'ة' in x['tts']: print('T', x['i'], x['tts'], '| 2:', ' '.join(map(str, h2)), flush=True)
print('DONE', n, far)
