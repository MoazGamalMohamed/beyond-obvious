"""draw.py FOLDER OUT.pt RESULT.json [steps] : trains the network that removes noise (net.py) on the 60 000 handwritten digits. Nobody tells it to draw: its input is a picture with noise, its target the picture without it.
In 15 of 100 training pictures the name of the digit is hidden, so the same network knows the score function of all pictures and that of one digit."""
import json, sys, time, torch
from net import *
folder, out, res = sys.argv[1:4]; steps = int(sys.argv[4]) if len(sys.argv) > 4 else 10000; X, y = pictures(folder); mean, spread = float(X.mean()), float(X.std()); t0 = time.time(); log = []
N = train((X - mean) / spread, y, steps, log=log); torch.save(dict(net=N.state_dict(), mean=mean, spread=spread), out); T, t = pictures(folder, 'test'); T = (T - mean) / spread; g = torch.Generator().manual_seed(5); rows = []
for s in (.1, .25, .5, 1, 2, 3, 4, 6, 8, 12, 20, 40): x = T[:2000] + s * torch.randn((2000, 1, 28, 28), generator=g); d = clean(N, x, s); rows.append((s, float(((d - T[:2000]) ** 2).mean()))); print('noise %5.2f  mean squared error of the clean picture %.4f' % rows[-1], flush=True)
json.dump(dict(steps=steps, log=log, error=rows, parameters=sum(p.numel() for p in N.parameters() if p.requires_grad), pictures=len(X), mean=mean, spread=spread, minutes=(time.time() - t0) / 60), open(res, 'w'))
