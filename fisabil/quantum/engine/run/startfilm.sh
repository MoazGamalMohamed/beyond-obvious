# startfilm.sh BLD : copy the build and start 4 drawing processes into work/film_BLD
. /home/user/work/bld$1.sh; F=/home/user/work/film_$1; B=/home/user/work/eng/fb_$1
# an earlier start of the same film (older clock) must stop first, or its pieces mix with the new ones
for p in $(pgrep -f "^node engine/render.js $F 1"); do kill -- -$p 2>/dev/null; done; sleep 2; rm -rf $F
rm -rf $B; cp -r $BUILD $B; mkdir -p $F; export BUILD=$B
for i in 1 2 3 4; do setsid nohup node engine/render.js $F 1 > /tmp/f$1_$i.log 2>&1 < /dev/null & done
