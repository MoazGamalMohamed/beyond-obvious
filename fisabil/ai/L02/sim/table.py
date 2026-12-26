"""table.py CMFS.py OUT.json : cuts the two tables out of the package colour-science 0.4.6 (colour/colorimetry/datasets/cmfs.py, BSD licence)."""
import ast, json, sys

t = open(sys.argv[1]).read()


def table(name): i = t.index('"%s": {' % name); j = t.index('{', i); return ast.literal_eval(t[j:t.index('}', j) + 1])


S, G = table('Stockman & Sharpe 2 Degree Cone Fundamentals'), table('Wright & Guild 1931 2 Degree RGB CMFs'); W = sorted(set(S) & set(G))
json.dump(dict(wavelength=W, cones=[S[w] for w in W], matches=[G[w] for w in W]), open(sys.argv[2], 'w')); print(len(W), 'wavelengths', W[0], 'to', W[-1], 'nm')
