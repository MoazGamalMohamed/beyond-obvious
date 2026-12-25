# shots where an object's place is tied to a hand/wrist/claw
import re,sys,glob
for f in sorted(glob.glob(f'/home/user/film3d/{sys.argv[1]}*.py')):
    s=open(f).read()
    for m in re.finditer(r'^def (s_\w+)\(.*?(?=^def |\Z)',s,re.M|re.S):
        b=m[0]
        a=[l.strip()[:150] for l in b.split('\n') if re.search(r'b_hand|Wrist|b_claw|hand\(',l)]
        doc=re.search(r'"""(.*?)"""',b,re.S)
        doc=re.sub(r'\s+',' ',doc[1])[:170] if doc else ''
        hold=re.search(r'\b(hold|holds|carr|grab|catch|throw|lift|pour|push|pull|writes|with a |his hand|claw|takes|gives)\w*',doc)
        if a or hold: print('##',f.split('/')[-1][:4],m[1],'|',doc); [print('   ',x) for x in a[:3]]
