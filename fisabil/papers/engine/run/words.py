import json,sys
for l in json.load(open(sys.argv[1]))['lines']: print(l[0],' '.join(f'{x}{k+1}' for k,x in enumerate(l[3].split())))
