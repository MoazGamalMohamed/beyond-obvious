# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F25W /tmp/film/z$n/plan.json /tmp/film/z$n/final FS-Lz$n > /tmp/film/z$n/scene.log 2>&1 || echo "z$n FAILED $(tail -1 /tmp/film/z$n/scene.log)"; tail -1 /tmp/film/z$n/scene.log; done
