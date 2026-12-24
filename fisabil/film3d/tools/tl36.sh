# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F36W /tmp/film/k$n/plan.json /tmp/film/k$n/final FS-K$n > /tmp/film/k$n/scene.log 2>&1 || echo "k$n FAILED $(tail -1 /tmp/film/k$n/scene.log)"; tail -1 /tmp/film/k$n/scene.log; done
