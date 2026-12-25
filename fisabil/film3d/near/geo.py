# geometry of named empties in shots: geo.py FILE shot ...  (what hangs on the held thing)
import re,sys,glob
for a in sys.argv[1:]:
    f,sh=a.split('.')
    s=open(glob.glob(f'/home/user/film3d/{f}_*.py')[0]).read()
    m=re.search(r'^def %s\(.*?(?=^def |\Z)'%sh,s,re.M|re.S)[0]
    print('##',f,sh)
    hv=set(re.findall(r'(\w+)(?:\.E|\.R)?\.location(?:, \w+(?:\.E|\.R)?\.\w+)? = .*(?:\bh\b|\bp\b|\bq\b|\bm\b|hn|mid|b_hand|HD|up\.)',m))
    for l in m.split('\n'):
        if 'light(' in l: continue
        if re.match(r'\s+(%s)(, \w+)* = '%('|'.join(hv) or 'zz'),l) or re.search(r'[(,] ?(%s)[,)]'%('|'.join(hv) or 'zz'),l) and re.search('prim|tube|lathe|mesh|empty',l) or re.search(r'\b(k|k_|h0|h1|d|dn|c|fg|up|r|m|mid) = ',l) and 'anim' not in l: print('  ',l.strip()[:190])
