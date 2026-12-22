# all.sh SCENE CODE [frac]: one still per shot
cd /home/user/film3d; Q=$(python3 - $1 ${3:-.55} <<'P'
import re,sys
s=open(sys.argv[1]).read();b=s[s.index('def shots'):];b=b[:b.index('\n\n\n')];print(' '.join(f'{n[2:]}:{sys.argv[2]}' for n in re.findall(r'live\((\w+)\)',b)))
P
); bash /tmp/tools/some.sh $1 $2 "$Q" z 5
