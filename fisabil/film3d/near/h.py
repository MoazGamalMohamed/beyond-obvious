import sys,re
# compact: K.empty/prim lines without materials, and the lines of anim that place things
s=open('/home/user/film3d/'+sys.argv[1]).read()
for n in sys.argv[2:]:
    m=re.search(r'^def %s\(.*?(?=^def |\Z)'%n,s,re.S|re.M); b=m.group(0).split('\n'); print('##',b[0][4:16],b[1].strip()[:110])
    a=next((i for i,l in enumerate(b) if 'def anim' in l),0)
    for i,l in enumerate(b[2:],2):
        if a and i>a: ok=re.search(r'\.location|\.rotation|hands\(|act\(|place\(',l) and not re.search(r'J\.pose|V\.R',l)
        else: ok=re.search(r'K\.empty|K\.prim|K\.tube|= \w+\(|ziad|burghi',l) and not re.search('K\.pbr\(.*K\.pbr|light|Smoke',l)
        if ok: print('  '+re.sub(r'K\.pbr\([^()]*(\([^()]*\))?[^()]*(\([^()]*\))?[^()]*\)','M',l.strip())[:210])
