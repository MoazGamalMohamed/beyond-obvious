#!/bin/sh
# b.sh LECTURE : outlines + data + scenes -> one bundle in $BUILD. Order: script.py, tl.py (clock), then this.
E=$(cd "$(dirname "$0")" && pwd); L=$E/../$1; W=/home/user/work; B=${BUILD:-$W/eng/dist}; mkdir -p $B
python3 $E/prep.py $W/eng/tmp/glyphs.json $E/*.js $L/scenes/*.js || exit 1
cd $W/eng && printf '<!doctype html><meta charset=utf-8><style>body{margin:0;background:#000}</style><canvas id=c></canvas>' > $B/index.html
TL=${TL:-$W/eng/tmp/tl.json} L=$L E=$E B=$B node -e "
const e=process.env;require('esbuild').buildSync({entryPoints:[e.L+'/scenes/main.js'],bundle:true,outfile:e.B+'/main.js',format:'iife',globalName:'LEC',logLevel:'error',nodePaths:['$W/eng/node_modules'],loader:{'.json':'json','.png':'dataurl','.jpg':'dataurl'},alias:{film:e.E+'/film',board:e.E+'/board.js',glyphs:'$W/eng/tmp/glyphs.json',timeline:e.TL,sim:'$W/eng/tmp/sim.json',cards:'$W/eng/tmp/cards.json'},minify:false})"
