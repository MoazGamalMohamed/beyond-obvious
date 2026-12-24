cd /tmp/w/r2 && node -e "for(const n of ['test','main'])require('esbuild').buildSync({entryPoints:['src/'+n+'.js'],bundle:true,outfile:'dist/'+n+'.js',format:'iife',logLevel:'error'})"
