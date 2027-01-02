# clk.sh EN : script -> full.json -> clock with the recorded lines -> bundle
E=$1; cd /home/user/work/eng/tmp$E; P=../fisabil/papers; export BUILD=/home/user/work/eng/dist$E TMPD=$PWD
python3 $P/engine/script.py $P/$E/script.txt full.json | head -1; HEAD=.45 python3 $P/engine/tl.py full.json tl.json lines/lines.json; sh $P/engine/b.sh $E
