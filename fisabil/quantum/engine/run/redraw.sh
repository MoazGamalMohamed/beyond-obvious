# redraw.sh BLD Q PIECES(comma) : build again, draw these pieces again in a folder of their own (safe while the film is still being drawn), then put them in
Q=$2; . /home/user/work/bld$1.sh; F=/home/user/work/film_$1; X=/home/user/work/redraw_$1; sh engine/b.sh $Q | tail -1; B=/home/user/work/eng/fb_$1r; rm -rf $B $X; mkdir -p $X; cp -r /home/user/work/eng/fb_$1 $B; cp -r $BUILD/. $B/
export BUILD=$B; TAKE=$3 node engine/render.js $X 1 | tail -1; for p in $(echo $3 | tr , ' '); do n=$(printf %04d $p); [ -s $X/p$n.mp4 ] && mv $X/p$n.mp4 $F/p$n.mp4 && echo $n new; done; rm -rf $B $X
