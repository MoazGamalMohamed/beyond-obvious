"""script.py SCRIPT.txt OUT.json : the lecture script -> lines for the recorder.
Every line becomes [id, "N", text for the voice, text to show, style]; gaps and section starts go to OUT.json too.
ة is written the way it must be SPOKEN (see fisabil rules): before a pause «هْ»; with + the t is kept (owner or counted noun follows); with tanween the t and tanween are kept («قِصَّةٌ»);
otherwise «هْ», so the ending is always heard (moaz Dec 27: «والقصة» must not lose its end, «بقعة ضوء» must keep its t)."""
import sys, re, json
MARK = '\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670'; STOP = '،.!؟:؛'
STYLE = 'university professor, warm, clear, confident'


def voice(t):
    out = []
    for w in t.split():
        stop = w[-1] in STOP; tail = w[-1] if stop else ''; c = w[:-1] if stop else w
        if c.endswith('+'): c = c[:-1]                                   # «شِحْنَةِ+» the t is spoken
        elif re.search('ة[\u064b\u064c\u064d]$', c) and not stop: pass   # «قِصَّةٌ قَصِيرَةْ»: -tun is spoken
        elif re.search('ة[' + MARK + ']*$', c): c = re.sub('ة[' + MARK + ']*$', 'هْ', c)
        if stop and c.endswith('ًا'): c = c[:-2] + 'َا'                   # قَلِيلًا. -> قَلِيلَا
        if stop and c.endswith('ًى'): c = c[:-2] + 'َى'
        out.append(c + tail)
    return ' '.join(out)


def show(t):
    t = t.replace('+', ''); return re.sub('[\u064c-\u0652\u0670]', '', re.sub('\u064b(?![اى])', '', t))


if __name__ == '__main__':
    lines, gaps, secs = [], {}, []
    for r in open(sys.argv[1], encoding='utf-8'):
        r = r.strip()
        if not r or r[0] == '#': continue
        if r[0] == '@': k, n = r[1:].split(' ', 1); secs.append([k, n, None]); continue
        i, g, t = r.split('|'); i = int(i); gaps[i] = float(g)
        if secs[-1][2] is None: secs[-1][2] = i
        if t.startswith('en:'): lines.append([i, 'N', t[3:], t[3:].rstrip('.'), STYLE]); continue
        v, s = voice(t), show(t); assert len(v.split()) == len(s.split()), i
        lines.append([i, 'N', v, s, STYLE])
    json.dump({'lines': lines, 'gaps': gaps, 'sections': secs}, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(lines), 'lines', sum(len(l[2].split()) for l in lines), 'words'); print(lines[-1][2]); print(lines[-1][3])
