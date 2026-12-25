# loud moments of the narrator that lost more than 5 dB (0.9-6 kHz): a letter was taken for the tone
import json,glob,sys,numpy as np,soundfile as sf
sys.path.insert(0,'/mnt/project-files/studio/tools/voice_hum');import clean as C
R=[]
for d in sorted(glob.glob(f'/tmp/film/{sys.argv[1]}[01]?/final/')):
    a,s=sf.read(d+'vo_hum.wav');b,_=sf.read(d+'vo.wav')
    for l in json.load(open(d+'timeline.json'))['lines']:
        if l['who']!='Z': continue
        i,j=int(l['t0']*s),int(l['t1']*s);n=(j-i)//480;x,y=(C.level(q[i:j],s,480,n,900,6000) for q in (a,b));m=(x>np.percentile(x,85)-7)&(x-y>5)
        for p,q in C.runs(m):
            if q-p>=4: R.append((q-p,d.split('/')[3],l['i'],round(p*.01,2),round(float((x-y)[p:q].mean()),1),[w['show'] for w in l['words'] if w['t0']-l['t0']<=q*.01 and w['t1']-l['t0']>=p*.01]))
R.sort(key=lambda r:-r[0]);print(sys.argv[1],len(R),R[:9])
