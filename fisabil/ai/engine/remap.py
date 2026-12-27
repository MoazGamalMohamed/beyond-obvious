"""remap.py L.. : after words were changed inside spoken lines, move the board cues ('ID', 'wN') of those lines to the same word in the new text.
Old text = the script in git HEAD; new text = the working file. A cue on a replaced word goes to the first word of its replacement."""
import re, sys, glob, subprocess, difflib
bare = lambda w: re.sub('[^\u0621-\u064a]', '', w)
def rows(t):
    return {int(m.group(1)): m.group(3).split() for l in t.split('\n') if (m := re.match(r'(\d+)\|([^|]*)\|(.*)', l))}
for L in sys.argv[1:]:
    old = rows(subprocess.run(['git', 'show', f'HEAD:fisabil/ai/{L}/script.txt'], capture_output=True, text=True).stdout); new = rows(open(f'{L}/script.txt').read())
    maps = {}
    for i in new:
        if i in old and [bare(w) for w in old[i]] != [bare(w) for w in new[i]]:
            a, b = [bare(w) for w in old[i]], [bare(w) for w in new[i]]; m = {}
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
                for k in range(i1, i2): m[k + 1] = (j1 + (k - i1) + 1) if tag == 'equal' else j1 + 1
            m[len(a) + 1] = len(b) + 1; maps[i] = m
    for f in glob.glob(f'{L}/scenes/*.js'):
        s = open(f).read(); n = 0
        def sub(mt):
            global n
            i, k = int(mt.group(2)), int(mt.group(4))
            if i not in maps or maps[i].get(k, k) == k: return mt.group(0)
            n += 1; return f"{mt.group(1)}{mt.group(2)}{mt.group(1)}{mt.group(3)}{mt.group(5)}w{maps[i].get(k, min(k, max(maps[i].values())))}{mt.group(5)}"
        s2 = re.sub(r"(['\"])(\d+)\1(\s*,\s*)(?:(['\"])w(\d+)\4)".replace("(?:(['\"])w(\\d+)\\4)", "(['\"])w(\\d+)\\5"), lambda mt: mt.group(0), s)
        out = []; pos = 0
        for mt in re.finditer(r"(['\"])(\d+)\1(\s*,\s*)(['\"])w(\d+)\4", s):
            i, k = int(mt.group(2)), int(mt.group(5)); out.append(s[pos:mt.start()]); pos = mt.end()
            if i in maps and maps[i].get(k, k) != k: out.append(f"{mt.group(1)}{i:03d}{mt.group(1)}{mt.group(3)}{mt.group(4)}w{maps[i][k]}{mt.group(4)}" if len(mt.group(2)) == 3 else f"{mt.group(1)}{mt.group(2)}{mt.group(1)}{mt.group(3)}{mt.group(4)}w{maps[i][k]}{mt.group(4)}"); n += 1
            else: out.append(mt.group(0))
        out.append(s[pos:])
        if n: open(f, 'w').write(''.join(out)); print(f, n, 'cues moved')
    print(L, {i: {k: v for k, v in m.items() if k != v} for i, m in maps.items()})
