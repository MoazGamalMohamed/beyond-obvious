"""probe.py OUT.json LETTERS.npy WINDOW.pt DOOR.pt : the two trained networks of net.py are asked.
bits    : bits per sign on the 1 000 000 unseen signs; unseen = the same, only at places whose last 8 signs never stood in the first 100 000 000 signs
end     : 'كان/كانت + noun + (more words) + adjective without its last letter': the probability of ة as the next sign. 12 nouns x 6 adjectives for each length.
          right = part of the pairs in which the feminine sentence gets the larger probability of ة
line    : surprise of every sign of a sentence
write   : 300 signs written by the gated network, every sign sampled with its probability; three starts, the first one is kept for the film"""
import json, sys
import numpy as np, torch
from text import ABC, write
from net import Window, Door, bits
torch.set_num_threads(2); L = np.load(sys.argv[2]); T = L[-1_000_020:]; num = {c: i + 2 for i, c in enumerate(ABC)}; num.update({' ': 0, '.': 1}); code = lambda s: [num[c] for c in s]; out = {}; nets = {}
for f, C in ((sys.argv[3], Window), (sys.argv[4], Door)): d = torch.load(f); n = C(); n.load_state_dict(d['net']); n.eval(); nets[d['kind']] = n; out[d['kind']] = dict(weights=d['weights'], log=d['log'])
t = torch.from_numpy(T).long(); s = bits(nets['window'], t); A = L[:100_000_000].astype(np.int64); key = np.zeros(len(A) - 7, np.int64)
for j in range(8): key = key * 38 + A[j:len(A) - 7 + j]
key.sort(); h = np.zeros(1_000_000, np.int64)
for j in range(8, 0, -1): h = h * 38 + T[20 - j:len(T) - j]
new = key[np.minimum(np.searchsorted(key, h), len(key) - 1)] != h; del key, A
out['window'].update(bits=float(s.mean()), unseen=float(s[new].mean())); out['new8'] = float(new.mean())
s = bits(nets['door'], t); n = 64; m = (len(t) - 1) // n; pos = (np.arange(n)[:, None] * m + 1 + np.arange(m)).ravel(); good = pos >= 20; out['door'].update(bits=float(s.mean()), unseen=float(s[good][new[pos[good] - 20]].mean()))


def nextp(name, s):
    a = torch.tensor(code(s), dtype=torch.long)[None]
    with torch.no_grad(): o = nets[name](torch.cat([torch.ones(1, 16, dtype=torch.long), a], 1)[:, -16:])[0] if name == 'window' else nets[name](torch.cat([torch.ones(1, 1, dtype=torch.long), a], 1))[0][0, -1]
    return torch.softmax(o, 0).numpy()


F = 'المدينة السيارة الطائرة الشجرة الجزيرة المدرسة'.split(); G = 'البيت الجبل النهر الكتاب المسجد القصر'.split(); J = 'كبير جميل صغير قديم طويل بعيد'.split(); out['end'] = {}
for more in ('', ' في ذلك الوقت', ' في ذلك الوقت من العام الماضي'):
    r = {}
    for name in nets:
        f = [nextp(name, 'كانت ' + a + more + ' ' + j)[num['ة']] for a in F for j in J]; g = [nextp(name, 'كان ' + a + more + ' ' + j)[num['ة']] for a in G for j in J]; r[name] = dict(fem=float(np.mean(f)), masc=float(np.mean(g)), right=float((np.array(f)[:, None] > np.array(g)[None]).mean()))
    out['end'][str(len(more))] = r
for s in ('عاصمة مصر هي القاهرة وعاصمة فرنسا هي باريس.', 'على الرغم من صعوبة الطريق وصل المسافرون إلى المدينة.', 'ميكانيكا الكم تصف حركة الإلكترونات في الذرة.'): out.setdefault('line', []).append(dict(text=s, s=[float(-np.log2(nextp('door', s[:i])[num[c]])) for i, c in enumerate(s)]))
out['write'] = []
for seed in range(3):
    g = np.random.default_rng(seed); x = torch.tensor([[1]]); h = None; a = []
    with torch.no_grad():
        for _ in range(300): o, h = nets['door'](x, h); p = torch.softmax(o[0, -1].double(), 0).numpy(); c = int(g.choice(38, p=p / p.sum())); a.append(c); x = torch.tensor([[c]])
    out['write'].append(write(a))
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False)
print({k: {a: b for a, b in v.items() if a != 'log'} for k, v in out.items() if k in ('window', 'door')}, out['new8'], json.dumps(out['end'], indent=0)); [print(' '.join('%s%.1f' % (c, v) for c, v in zip(l['text'], l['s']))) for l in out['line']]; print('\n'.join(out['write']))
