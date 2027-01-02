# ts.py X10 '1:.1 304:.8': the seconds of the film at those fractions of the lines
import json,sys,os
W=os.environ.get('WORK','/home/user/work/eng')+'/tmp'+sys.argv[1]; p=W+'/tl.json'; d=json.load(open(p if os.path.exists(p) else W+'/tl0.json'))['lines']
print(','.join('%.2f'%(d[a]['s']+float(f)*(d[a]['e']-d[a]['s'])) for a,f in (x.split(':') for x in sys.argv[2].split())))
