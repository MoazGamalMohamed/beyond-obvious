import sys,json,numpy as np,soundfile as sf
from scipy.signal import stft
from PIL import Image,ImageDraw
out=sys.argv[1];ims=[]
for a in sys.argv[2:]:
    e,i=a.split(':');i=int(i);e=int(e);v,t_={1:('finalF','tlF2.json'),2:('final2','tl.json'),3:('final2','tl2.json'),4:('final2','tl.json')}.get(e,('final','tl.json'));T={l['i']:l for l in json.load(open(f'/home/user/anim/ep{e}/{t_}'))['lines']}[i]
    for F in (f'/home/user/anim/ep{e}/{v}/{i:02d}.wav',):
        y,s=sf.read(F,dtype='float32');f,t,Z=stft(y,s,nperseg=2048,noverlap=1536);k=f<6000;D=20*np.log10(np.abs(Z[k])+1e-7);D-=D.max();g=np.clip((D+75)/75*255,0,255).astype('uint8')[::-1]
        im=Image.fromarray(g).resize((620,170)).convert('RGB');d=ImageDraw.Draw(im);L=len(y)/s
        for p,q in T['words']:
            x0,x1=(p-T['t0'])/L*620,(q-T['t0'])/L*620;d.line([x0,166,x1,166],fill=(255,200,0),width=4);d.line([x0,150,x0,170],fill=(255,80,0))
        d.text((4,2),f'{e}:{i} {L:.2f}s',fill=(0,255,120));ims.append(im)
W=Image.new('RGB',(1250,175*((len(ims)+1)//2)))
for k,im in enumerate(ims): W.paste(im,((k%2)*628,(k//2)*175))
W.save(out,quality=85)
