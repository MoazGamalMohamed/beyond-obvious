# look.sh EN : the last moment of every page, two sheets /tmp/EN.p0.jpg p1
E=$1; cd /home/user/work/eng/tmp$E; export NODE_PATH=$(npm root -g) BUILD=/home/user/work/eng/dist$E TMPD=$PWD
sh ../fisabil/papers/engine/b.sh $E > /dev/null 2>&1; for i in 0 1; do TW=480 COLS=4 node ../fisabil/papers/engine/ends.js /tmp/$E.p$i.jpg $i 2 > /tmp/$E.p$i.log 2>&1; done
