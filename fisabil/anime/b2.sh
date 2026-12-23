#!/bin/bash
# b2.sh SCALE OUT times...  (pictures from scenes 2-12)
cd /home/user/anim; export NODE_PATH=$(npm root -g); npx esbuild src/main2.js --bundle --outfile=out/main2.js --log-level=error || exit 1
s=$1;o=$2;shift 2; rm -rf $o; timeout 170 node stills2.js ${TL:-tlf2.json} $s $o "$@" 2>&1 | grep -v "^shots" | head -20; ls $o | wc -l
