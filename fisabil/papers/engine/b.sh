#!/bin/sh
# b.sh LECTURE : outlines + data + scenes -> one bundle in $BUILD. Order: script.py, tl.py (clock), then this. TMPD = folder with tl.json, sim.json, cards.json of the lecture
E=$(cd "$(dirname "$0")" && pwd); L=$E/../$1; W=/home/user/work; T=${TMPD:-$W/eng/tmp}; B=${BUILD:-$W/eng/dist}; mkdir -p $B
# scenes/also.txt (if there is one): drawings of other lectures whose words this lecture needs as well
AL=; [ -f $L/scenes/also.txt ] && AL=$(sed "s#^#$E/../#" $L/scenes/also.txt)
python3 $E/prep.py $T/glyphs.json $E/*.js $AL $L/scenes/*.js || exit 1
cd $W/eng && printf '<!doctype html><meta charset=utf-8><style>body{margin:0;background:#000}</style><canvas id=c></canvas>' > $B/index.html
TL=${TL:-$T/tl.json} L=$L E=$E B=$B node -e "
const e=process.env;require('esbuild').buildSync({entryPoints:[e.L+'/scenes/main.js'],bundle:true,outfile:e.B+'/main.js',format:'iife',globalName:'LEC',logLevel:'error',nodePaths:['$W/eng/node_modules'],loader:{'.json':'json','.png':'dataurl','.jpg':'dataurl'},alias:{film:e.E+'/film',board:e.E+'/board.js',kit:e.E+'/kit.js',parts:e.E+'/parts.js',card:e.E+'/card.js',space:e.E+'/space.js',room:e.E+'/room.js',world:e.E+'/world.js',arrows:e.E+'/arrows.js',chain:e.E+'/chain.js',honey:e.E+'/honey.js',fair:e.E+'/fair.js',plots:e.E+'/plots.js',qc:e.E+'/qc.js',ball:e.E+'/ball.js',people:e.E+'/people.js',play:e.E+'/play.js',glyphs:'$T/glyphs.json',timeline:e.TL,sim:'$T/sim.json',cards:'$T/cards.json'},minify:false})"
