"""halves.py train FOLDER DIR N HALF [steps] : one machine that learns from N pictures of one half of the writers (HALF = 0: people 1 to 300, HALF = 1: people 301 to 600).
halves.py compare FOLDER DIR OUT.json [READER.pt] : both machines get the SAME noise and no kicks on the way. Do they draw the same picture? And is it one of the pictures of their lessons?
After Kadkhodaie, Guth, Simoncelli & Mallat, ICLR 2024 (faces); here with handwritten digits of two groups of people that have nobody in common."""
import glob, json, os, sys, time, torch
from net import *


def lessons(N, half):
    """N pictures with every digit equally often, from as many people of the half as possible. The file holds 100 pictures of each person: ten times the ten digits."""
    k = torch.tensor([(half * 300 + p) * 100 + r * 10 + d for r in range(10) for p in range(300) for d in range(10)][:N]); return k[k < 59999]                # the last picture of the last person is missing in the file


if __name__ == '__main__':
    X, y = pictures(sys.argv[2]); mean, spread = float(X.mean()), float(X.std()); X = (X - mean) / spread; folder = sys.argv[3]
    if sys.argv[1] == 'train':
        N, half = int(sys.argv[4]), int(sys.argv[5]); steps = int(sys.argv[6]) if len(sys.argv) > 6 else 4000; k = lessons(N, half); t0 = time.time(); log = []; M = train(X[k], y[k], steps, seed=half, drop=1., log=log); torch.save(M.state_dict(), f'{folder}/half_{N}_{half}.pt'); json.dump(log, open(f'{folder}/half_{N}_{half}.json', 'w')); print('N', N, 'half', half, '%.1f minutes' % ((time.time() - t0) / 60))
    else:
        T, t = pictures(sys.argv[2], 'test'); T = (T - mean) / spread; f0 = lambda x: (lambda v: (v - v.mean(1, keepdim=True)) / (v - v.mean(1, keepdim=True)).norm(dim=1, keepdim=True))(x.flatten(1)); g = torch.Generator().manual_seed(21); snow = 60. * torch.randn((200, 1, 28, 28), generator=g); S = strengths(60)
        show = lambda x: ((x.reshape(-1, 784) * spread + mean).clamp(0, 1) * 255).round().to(torch.uint8).tolist(); r = dict(rows=[], pictures={}); q = f0(T[torch.randperm(len(T), generator=g)[:2000]]); r['strangers'] = float((q[:1000] * q[1000:]).sum(1).mean())
        for N in sorted({int(os.path.basename(p).split('_')[1]) for p in glob.glob(folder + '/half_*_1.pt')}):
            out = []; near = []; own = []
            for half in (0, 1): M = Eraser(); M.load_state_dict(torch.load(f'{folder}/half_{N}_{half}.pt')); M.eval(); x = back(lambda x, s: clean(M, x, s), snow, S); out.append(x); L = f0(X[lessons(N, half)]); near.append((f0(x) @ L.T).max(1).values); own.append((f0(T[:1000]) @ L.T).max(1).values)
            same = (f0(out[0]) * f0(out[1])).sum(1); r['rows'].append((N, float(same.mean()), float(torch.cat(near).mean()), float(torch.cat(own).mean()), float((torch.cat(near) > .95).float().mean()))); r['pictures'][N] = [show(out[0][:10]), show(out[1][:10])]
            print('N %5d  two machines, same noise: %.3f; nearest lesson picture %.3f (a real new picture: %.3f); copies %.3f' % r['rows'][-1], flush=True)
        print('two different real pictures: %.3f' % r['strangers']); json.dump(r, open(sys.argv[4], 'w'))
