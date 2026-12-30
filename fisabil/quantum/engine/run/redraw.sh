# redraw.sh BLD Q PIECES(comma) : build again, draw these pieces again with one process (its own copy of the build)
Q=$2; . /home/user/work/bld$1.sh; F=/home/user/work/film_$1; sh engine/b.sh $Q | tail -1; B=/home/user/work/eng/fb_$1r; rm -rf $B; cp -r /home/user/work/eng/fb_$1 $B; cp -r $BUILD/. $B/
for p in $(echo $3 | tr , ' '); do n=$(printf %04d $p); rm -rf $F/p$n.mp4 $F/lock/$n; done; export BUILD=$B; TAKE=$3 node engine/render.js $F 1 | tail -2; rm -rf $B
