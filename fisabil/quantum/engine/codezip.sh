#!/bin/sh
# codezip.sh LNN FIGURES_DIR FONTS_DIR OUT.zip [RESULTS_DIR] : the code package of one lecture: README, run_all.py, simulations, notes with their font (Amiri), the figures, and the saved results if they are given
set -e; L=$1; H=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d); N=$(echo $L | tr Q L); P=$T/${N}_code; mkdir -p $P/sim $P/notes/fonts $P/figures
cp $H/$L/CODE_README.md $P/README.md; cp $H/$L/run_all.py $P/; cp $H/$L/sim/*.py $P/sim/; rm -f $P/sim/pack.py $P/sim/pages.py      # these two only prepare the numbers for the pages of the film
if [ ${L#P} != $L ]; then cp $H/$L/figs.py $P/; for f in $H/$L/sim/*.json; do [ -f "$f" ] && cp "$f" $P/sim/ || true; done; grep -q 'from sphere' $P/sim/check.py && cp $H/Q02/sim/sphere.py $P/sim/; cp $2/answers.* $P/figures/; rm -rf $P/notes; rm -f "$4"; (cd $T && zip -qr -9 out.zip ${N}_code); cp $T/out.zip "$4"; unzip -l "$4" | tail -1; rm -rf $T; exit 0; fi      # a problem session: no notes, one figure
for f in $H/$L/sim/*.json $H/$L/sim/*.txt; do [ -f "$f" ] && cp "$f" $P/sim/ || true; done; cp $H/$L/notes/figs.py $H/$L/notes/*.tex $P/notes/; cp $3/Amiri-Bold.ttf $3/Amiri-Regular.ttf $3/Amiri-Italic.ttf $3/OFL.txt $P/notes/fonts/
for f in $(grep -o '\\fig{[^}]*}{[^}]*}' $H/$L/notes/notes.tex | sed 's/.*{\([^}]*\)}$/\1/; s/\.pdf$//'); do cp $2/$f.pdf $P/figures/; [ -f $2/$f.png ] && cp $2/$f.png $P/figures/ || true; done
[ -n "$5" ] && mkdir -p $P/results && cp -r $5/. $P/results/ || true
rm -f "$4"; (cd $T && zip -qr -9 out.zip ${N}_code); cp $T/out.zip "$4"; unzip -l "$4" | tail -1; rm -rf $T
