# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F41W /tmp/film/p$n/plan.json /tmp/film/p$n/final FS-Lp$n > /tmp/film/p$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/p$n/scene.log)"; tail -1 /tmp/film/p$n/scene.log; done
