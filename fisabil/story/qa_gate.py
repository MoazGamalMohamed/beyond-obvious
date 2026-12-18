"""Fail a GitHub render if loudness is off: python qa_gate.py qa.txt"""
import re, sys
t = open(sys.argv[1]).read()
i = float(re.search(r'"input_i" : "(-?[\d.]+)"', t).group(1))
tp = float(re.search(r'"input_tp" : "(-?[\d.]+)"', t).group(1))
print("LUFS", i, "TP", tp)
sys.exit(0 if -17.5 < i < -15.0 and tp < -0.9 else 1)
