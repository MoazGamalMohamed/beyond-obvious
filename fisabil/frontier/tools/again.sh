# again.sh K DIR RN : new lines are in DIR/ln -> clock (same length, only word times inside the new lines may move) -> scenes to draw again -> sound
K=$1;D=$2;R=$3;cd /tmp/w/tools;export PYTHONPATH=/tmp/w/tools;[ -f ../r$R/timeline.orig ] || cp ../r$R/timeline.json ../r$R/timeline.orig;cp ../r$R/timeline.orig ../r$R/timeline.keep;[ -f ../$D/final_old.wav ] || cp ../$D/final.wav ../$D/final_old.wav
../v/bin/python tl$K.py > ../$D/tl.log 2>&1 || { tail -3 ../$D/tl.log; exit 1; }
echo "$D scenes: $(python3 redo.py $R 2>&1 | tail -1)" | tee ../$D/redo.txt
RR=/tmp/w/r$R FF=/tmp/w/$D ../v/bin/python mix$K.py > ../$D/mix.log 2>&1 || tail -3 ../$D/mix.log; ffmpeg -nostats -i ../$D/final.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep "I:\|Peak:" | tr -d '\n'; echo " $D mixed"
