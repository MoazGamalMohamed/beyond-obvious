# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F7W /tmp/film/N$n/plan.json /tmp/film/N$n/final FS-N$n > /tmp/film/N$n/scene.log 2>&1 || echo "N$n FAILED $(tail -1 /tmp/film/N$n/scene.log)"; tail -1 /tmp/film/N$n/scene.log; done
