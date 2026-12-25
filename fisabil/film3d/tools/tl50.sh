# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F50W /tmp/film/y$n/plan.json /tmp/film/y$n/final FS-Lv$n > /tmp/film/y$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/y$n/scene.log)"; tail -1 /tmp/film/y$n/scene.log; done
