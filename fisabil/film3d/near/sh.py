import sys,re
s=open('/home/user/film3d/'+sys.argv[1]).read()
for n in sys.argv[2:]:
    m=re.search(r'^def %s\(.*?(?=^def |\Z)'%n,s,re.S|re.M); print('\n'.join(l[:230] for l in m.group(0).rstrip().split('\n') if not re.search(r'K\.light\(|Q\.sway|Q\.lamps|^\s*$|K\.sky|Q\.jungle',l)))
