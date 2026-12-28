"""pack.py square.json zeno.json packets.json OUT.json : one file for the pages of the lecture."""
import json, sys
names = ('square', 'zeno', 'packets'); json.dump({n: json.load(open(f)) for n, f in zip(names, sys.argv[1:4])}, open(sys.argv[4], 'w'))
