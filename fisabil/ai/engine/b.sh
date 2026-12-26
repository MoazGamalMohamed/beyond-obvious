#!/bin/sh
# b.sh LECTURE : outlines + data + scenes -> one bundle in $BUILD. Order: script.py, tl.py (clock), then this. TMPD = folder with tl.json, sim.json, cards.json of the lecture
E=$(cd "$(dirname "$0")" && pwd); L=$E/../$1; W=/home/user/work; T=${TMPD:-$W/eng/tmp}; B=${BUILD:-$W/eng/dist}; mkdir -p $B
# a problem video borrows the drawings of its lectures: USES names their kits
USES=$(sed -n "s/.*from '\.\.\/\.\.\/\(L[0-9]*\)\/scenes\/kit\.js'.*/\1/p" $L/scenes/kit.js | sort -u | sed "s|.*|$E/../&/scenes/kit.js|")
python3 $E/prep.py $T/glyphs.json $E/*.js $L/scenes/*.js $USES || exit 1
cd $W/eng && printf '<!doctype html><meta charset=utf-8><style>body{margin:0;background:#000}</style><canvas id=c></canvas>' > $B/index.html
TL=${TL:-$T/tl.json} L=$L E=$E B=$B node -e "
const e=process.env;require('esbuild').buildSync({entryPoints:[e.L+'/scenes/main.js'],bundle:true,outfile:e.B+'/main.js',format:'iife',globalName:'LEC',logLevel:'error',nodePaths:['$W/eng/node_modules'],loader:{'.json':'json','.png':'dataurl','.jpg':'dataurl'},alias:{film:e.E+'/film',board:e.E+'/board.js',kit:e.E+'/kit.js',parts:e.E+'/parts.js',card:e.E+'/card.js',space:e.E+'/space.js',room:e.E+'/room.js',world:e.E+'/world.js',arrows:e.E+'/arrows.js',play:e.E+'/play.js',glyphs:'$T/glyphs.json',timeline:e.TL,sim:'$T/sim.json',cards:'$T/cards.json'},minify:false})"
