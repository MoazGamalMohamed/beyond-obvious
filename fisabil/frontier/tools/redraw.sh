# redraw.sh RN DIR : 4 workers draw the scenes listed in DIR/redo.txt into frRN
R=$1;D=$2;S=$(sed 's/.*scenes: //' /tmp/w/$D/redo.txt);cd /tmp/w/r$R;mkdir -p /tmp/w/fr$R
for k in 1 2 3 4; do OUT=/tmp/w/fr$R nohup setsid node work.js $S > /tmp/w/fr$R.w$k.log 2>&1 </dev/null & done
