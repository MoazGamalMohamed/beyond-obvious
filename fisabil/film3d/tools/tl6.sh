# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F6W /tmp/film/L$n/plan.json /tmp/film/L$n/final FS-L$n > /tmp/film/L$n/scene.log 2>&1 || echo "L$n FAILED $(tail -1 /tmp/film/L$n/scene.log)"; tail -1 /tmp/film/L$n/scene.log; done
