# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F38W /tmp/film/m$n/plan.json /tmp/film/m$n/final FS-Lc$n > /tmp/film/m$n/scene.log 2>&1 || echo "m$n FAILED $(tail -1 /tmp/film/m$n/scene.log)"; tail -1 /tmp/film/m$n/scene.log; done
