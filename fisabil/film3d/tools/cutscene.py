"""take a stretch out of a scene whose picture is already being drawn (a stray sound in a take).
cutscene.py CODE A B        cut frames A..B-1 out of the voice and the timeline (kept beside as *.uncut), note it in jobs/CODE/cut.json
cutscene.py CODE frames DIR take the same frames out of the drawn pictures (after tween.py, once)"""
import glob, json, os, shutil, sys
import soundfile as sf, numpy as np
C = sys.argv[1]; J = f'/home/user/beyond-obvious/fisabil/film3d/jobs/{C}/cut.json'; F = 24
if sys.argv[2] == 'frames':
    D = sys.argv[3]; k = json.load(open(J)); a, b = k['a'], k['b']; fs = sorted(glob.glob(D + '/*.png') + glob.glob(D + '/*.jpg'))
    assert len(fs) == k['frames'], (len(fs), k['frames'])       # refuses a second run
    os.makedirs(D + '_cut', exist_ok=True)
    for i, p in enumerate(fs):
        if a <= i < b: shutil.move(p, D + '_cut/')
        elif i >= b: os.rename(p, fs[i - b + a])
    print('left', len(fs) - b + a); sys.exit()
a, b = int(sys.argv[2]), int(sys.argv[3]); W = f'/tmp/film/{C}/final/'
for n in ('timeline.json', 'vo.wav'):
    assert not os.path.exists(W + n + '.uncut'); shutil.copy(W + n, W + n + '.uncut')
t = json.load(open(W + 'timeline.json')); A, B = a / F, b / F; d = B - A
N = round(t['end'] * F) if t.get('end') else 0
def m(x): return x if x <= A else (round(x - d, 3) if x >= B else round(A, 3))
for l in t['lines']:
    l['t0'], l['t1'] = m(l['t0']), m(l['t1'])
    for w in l['words']: w['t0'], w['t1'] = m(w['t0']), m(w['t1'])
for k in ('dur', 'end'):
    if t.get(k): t[k] = round(t[k] - d, 3)
t['knocks'] = [m(x) if isinstance(x, (int, float)) else x for x in t['knocks']]
t['env'] = {k: v[:a] + v[b:] for k, v in t['env'].items()}
json.dump(t, open(W + 'timeline.json', 'w'), ensure_ascii=False)
x, s = sf.read(W + 'vo.wav'); i, j = int(A * s), int(B * s); f = int(.02 * s); w = np.linspace(0, 1, f).reshape((-1,) + (1,) * (x.ndim - 1))
y = np.concatenate([x[:i - f], x[i - f:i] * (1 - w) + x[j - f:j] * w, x[j:]]); sf.write(W + 'vo.wav', y, s)
json.dump(dict(a=a, b=b, frames=N), open(J, 'w')); print('cut %.2f s, end %.3f' % (d, t['end']))
