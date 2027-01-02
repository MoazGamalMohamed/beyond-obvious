# nw.sh EN : film.txt -> files, then the words of each line with their numbers (no vowels)
cd /home/user/work/eng; E=$1; [ -d tmp$E ] || sh new.sh $E >/dev/null; python3 mkfilm.py $E; (cd tmp$E; python3 ../fisabil/papers/engine/script.py ../fisabil/papers/$E/script.txt full.json | head -3; python3 ../fisabil/papers/engine/tl.py full.json tl.json | tail -1)
python3 - $E <<'P'
import sys,re
for l in open(f'/home/user/work/eng/fisabil/papers/{sys.argv[1]}/script.txt',encoding='utf8'):
    m=re.match(r'^(\d+)\|',l)
    if m and m[1]!='90': print(m[1],' '.join(f'{w}{i+1}' for i,w in enumerate(re.sub('[\u064b-\u0652\u0670+]','',l.split('|')[2]).split())))
P
