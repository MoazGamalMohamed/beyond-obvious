import sys,json,glob,os
sys.path[:0]=[p for p in ('/home/user/film3d','/tmp/wt/l6/fisabil/howpuzzle') if os.path.isdir(p)]
import sfx as FX, f7_sound as S, numpy as np
print('FX',len(FX.FX))
class T:
    def __init__(s,p): d=json.load(open(p));s.lines,s.k,s.dur=d['lines'],d['knocks'],d['end']
    def w(s,i,k=0): return s.lines[i]['words'][k]['t0']
    def we(s,i,k=-1): return s.lines[i]['words'][k]['t1']
for c in sorted(S.SCENES):
    p=[q for q in glob.glob(f'/tmp/film/{c}/final/timeline.json')+glob.glob(f'/home/user/film3d/jobs/{c}/timeline.json')+glob.glob(f'/tmp/film/{c}/timeline.json')]
    t=T(p[0])
    try: m,x=S.SCENES[c](t)
    except IndexError as e:
        import traceback; tb=traceback.extract_tb(e.__traceback__); f=[q for q in tb if 'f7_sound' in q.filename][0]; print(c,'INDEX',f.line[max(0,f.colno-30):f.end_colno+5] if f.colno else f.line[:80]); continue
    bad=[q for q in x if q[0] not in FX.FX or not 0<=q[1]<t.dur]+[q for q in m if q[2]<=q[1] or q[1]<0]
    print(c,len(t.lines),len(m),len(x),round(t.dur,1),'BAD' if bad else 'ok',bad)
for n in ('drill','fiddle','shriek','smash','chop','timber','gull','waves','drip','squish','chew','teeth','flood'):
    y=FX.FX[n]();print(n,round(len(y)/S.SR,2),round(float(np.abs(y).max()),2),bool(np.isfinite(y).all()),end=' | ')
