# mk.py SET : lines -> SET.json (what the listeners expect) and SET.say.json (what the voice reads: a tanween inside a sentence is written out as a vowel + n, or it gets swallowed)
import sys,json,re,importlib.util as u
n=sys.argv[1];s=u.spec_from_file_location('m',f'L/{n}.py');m=u.module_from_spec(s);s.loader.exec_module(m)
L=[list(x)+([''] if len(x)==4 else []) for x in m.L]
for x in L: assert len(x[2].split())==len(x[3].split()),x
def w(a):
    a=re.sub('ةً','تَنْ',a);a=re.sub('ةٌ','تُنْ',a);a=re.sub('ةٍ','تِنْ',a);a=re.sub('ًا|اً|ًى','َنْ',a);a=a.replace('ً','َنْ').replace('ٌ','ُنْ').replace('ٍ','ِنْ');return a
json.dump({'lines':L},open(f'L/{n}.json','w'),ensure_ascii=False);json.dump({'lines':[[x[0],x[1],w(x[2]),*x[3:]] for x in L]},open(f'L/{n}.say.json','w'),ensure_ascii=False);print(len(L))
