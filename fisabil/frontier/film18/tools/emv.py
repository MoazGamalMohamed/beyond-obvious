import numpy as np,sys;from PIL import Image
z=np.load(sys.argv[1]);E=z['E'][:,:,0].T;S=z['S'][:,:,0].T;r=np.random.default_rng(3);n=S.max()+1
import colorsys
P=np.array([colorsys.hsv_to_rgb(r.choice([.08,.12,.15,.45,.5,.55,.58]),.55+.3*r.random(),.9) for _ in range(n)])*255
G=np.stack([E]*3,-1).astype(float);C=G*.45+P[S]*G/255*.75;C[S==0]=G[S==0]*.6
Image.fromarray(np.concatenate([G,C],1).clip(0,255).astype(np.uint8)).save(sys.argv[2],quality=90)
