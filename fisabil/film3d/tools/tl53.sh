# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F53W /tmp/film/3$n/plan.json /tmp/film/3$n/final FS-L3$n > /tmp/film/3$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/3$n/scene.log)"; tail -1 /tmp/film/3$n/scene.log; done
