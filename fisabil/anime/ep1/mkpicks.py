# picksF.json: chosen take per line and the pause before each line
import json,os,sys
import soundfile as sf
J=json.load(open('full.json'));SC=J['scene'];o=J['order'];tk={}
for i in (0,15,19,23,27,28,29,30,43,53,56,60,71,82,92): tk[i]=1
for i in (26,31,37,45,50,67,80,88,90): tk[i]=2
for i in (1,2,6,17,22,38,44,46,73): tk[i]=4
for i,k in json.loads(sys.argv[1] if len(sys.argv)>1 else '{}').items(): tk[int(i)]=k
gap={};prev=None
for i in o:
    if prev is not None and SC[i]!=SC[prev]: gap[i]=.55
    prev=i
gap.update({95:.45,96:.2,98:.3,101:.35,106:.35,107:.3, 3:.35,4:.4,6:.5,9:.4,14:.45,15:.35,19:.2,21:.55,22:.6,24:.3,27:.3,30:.5,31:.3,34:.45,37:.45,38:.6,44:.3,45:.85,46:.45,48:.5,50:.4,52:.35,54:.7,55:.35,57:.5,61:.6,62:.6,63:.6,64:.7,109:.35,111:.35,116:.5,67:.35,69:.5,118:.35,120:.45,122:.35,72:.3,74:.65,75:.45,124:.4,128:.45,129:.35,131:.4,77:.45,78:.4,82:.6,83:.45,86:.4,135:.4,137:.45,88:.45,89:.5,90:.4,91:.45,93:.4})
gap.update({45:1.05,54:1.0,58:.7,62:.9,63:.8,82:.9,113:.8,66:.8,117:.8,122:.6,132:.5,107:.45,41:.8,39:.45,105:.5,106:.5,112:.45,127:.5,130:.5,79:.6,81:.5})
t0=json.load(open('tl.json'));m0=t0['end']-(t0['lines'][18]['t1']+.12)
P=dict(take={str(k):v for k,v in tk.items() if v},lead=.55,g=.36,gap={str(k):v for k,v in gap.items()},tail=9.0,mus0=round(m0,3));json.dump(P,open('picksF.json','w'))
d=sum(sf.info(f'wf{tk.get(i,0)}/raw_{i:02d}.wav').duration for i in o if os.path.exists(f'wf{tk.get(i,0)}/raw_{i:02d}.wav'));G=sum(gap.get(i,.36) for i in o)
print('voices',round(d,1),'pauses',round(G,1),'film part',round((d+G+9.5)/60,2),'min, with opening',round((d+G+9.5+t0['end'])/60,2),'mus0',P['mus0'])
