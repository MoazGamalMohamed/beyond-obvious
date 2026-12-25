# energy lost at word ends: for each Z word, RMS of its last 120 ms, new vs old, relative to the word's own peak
import json,glob,sys,numpy as np,soundfile as sf
R=[]
for d in sorted(glob.glob(f'/tmp/film/{sys.argv[1]}[01]?/final/')):
    a,s=sf.read(d+'vo_hum.wav');b,_=sf.read(d+'vo.wav')
    for l in json.load(open(d+'timeline.json'))['lines']:
        if l['who']!='Z': continue
        for k,w in enumerate(l['words']):
            i,j=int(w['t0']*s),int(w['t1']*s);r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
            q=[r(a[i:j]),r(a[max(i,j-5760):j]),r(b[max(i,j-5760):j])]
            R.append((round(q[2]-q[1],1),round(q[1]-q[0],1),d.split('/')[3],l['i'],k,w['show'],round(w['t1']-w['t0'],2)))
R=[r for r in R if r[1]>-24];R.sort();print(len(R),R[:14])
