"""sound.py CLOCK.json LINES_DIR MUSIC.mp3 OUT.wav : the sound of the trailer.
Voice in the middle and always on top; every effect is made here from sines and noise, except the signal of 14 September 2015 (LIGO Hanford, published data, gwosc.org);
music: "Darkest Child" by Kevin MacLeod (incompetech.com), CC BY 4.0. Its layers enter every 22.3 s: one of them enters with the question «كيف عرفنا؟»."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, hilbert
from scipy.ndimage import uniform_filter1d
HERE = os.path.dirname(os.path.abspath(__file__))
CK, LN, MUS, OUT = sys.argv[1:5]; S = 48000; C = json.load(open(CK)); N = int(C["dur"] * S)
L = {int(k): v for k, v in C["lines"].items()}; s = lambda i: L[i]["s"]; e = lambda i: L[i]["e"]; w = lambda i, k: L[i]["w"][k][0]
R = np.random.default_rng(5); dry = np.zeros((N + 8 * S, 2), np.float32); wet = np.zeros_like(dry)
ar = lambda d: np.arange(int(d * S)) / S
db = lambda g: 10 ** (g / 20); rms = lambda x: float(np.sqrt((x ** 2).mean()) + 1e-9)
fil = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=S, output="sos"), x)
nz = lambda d: R.standard_normal(int(d * S))
env = lambda t, a, d: np.minimum(1, t / a) * np.exp(-np.maximum(0, t - a) / d)


def put(t, x, g=1., pan=0., rv=.15):
    a = int(t * S)
    if a < 0: x = x[-a:]; a = 0
    x = x[:max(0, len(dry) - a)].astype(np.float32); p = np.clip(np.broadcast_to(np.asarray(pan, np.float32)[:len(x)] if np.ndim(pan) else pan, x.shape), -1, 1)
    q = np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * g * 1.414; dry[a:a + len(x)] += q; wet[a:a + len(x)] += q * rv


def moving(d, f0, f1, bw=.5):                             # noise whose colour slides from f0 to f1
    x = nz(d); n = 1024; h = 256; v = np.hanning(n); y = np.zeros(len(x) + n); fr = np.fft.rfftfreq(n, 1 / S)
    for i in range(0, len(x) - n, h):
        c = f0 * (f1 / f0) ** (i / len(x)); y[i:i + n] += np.fft.irfft(np.fft.rfft(x[i:i + n] * v) * np.exp(-(np.log2(np.maximum(fr, 20) / c) / bw) ** 2), n) * v
    return y[:len(x)] / (np.abs(y).max() + 1e-9)


def whoosh(t, d, f0, f1, g=.3, pan=(-.6, .6), pk=.6, rv=.25):
    x = moving(d, f0, f1); u = np.linspace(0, 1, len(x)); put(t, x * np.where(u < pk, (u / pk) ** 2, ((1 - u) / (1 - pk)) ** 1.5), g, np.linspace(*pan, len(x)), rv)


def boom(t, g=.8, f=46, d=.7, rv=.4):                     # a deep drum: also heard on a telephone, because of the skin above it
    q = ar(3.); x = np.sin(2 * np.pi * np.cumsum(f * (1 + 1.7 * np.exp(-q / .045))) / S) * env(q, .004, d) + fil(nz(3.), 260, "low") * env(q, .003, .15) * 1.5 + .22 * np.sin(2 * np.pi * np.cumsum(3.1 * f * (1 + .8 * np.exp(-q / .03))) / S) * env(q, .003, .22)
    put(t, np.tanh(x * 1.3) * .8, g, 0, rv)


def horn(t, d, g=.2, f=65.41):                            # the low brass of a trailer: many slightly different saws, opened by a filter
    q = ar(d); x = np.zeros(len(q))
    for m, a in ((1, 1.), (1.5, .55), (2, .6), (.5, .8)):
        for k in range(5):
            p = f * m * (1 + R.normal(0, .0022)) * q + R.random(); x += a * (2 * (p % 1) - 1) / 5
    lo, hi = fil(x, 320, "low"), fil(x, 1300, "low"); u = np.exp(-q / (d * .22)); y = lo * (1 - u) + hi * u
    put(t, np.tanh(y * .9) * np.minimum(1, q / .03) * np.minimum(1, (d - q) / (d * .6)) ** 1.2, g, 0, .5)


def bell(t, f, g=.15, d=.7, pan=0, rv=.6): q = ar(d * 4); put(t, sum(a * np.sin(2 * np.pi * f * m * q) * env(q, .004, d / k) for m, a, k in ((1, 1, 1), (2.01, .3, 1.8), (3.02, .1, 3))), g, pan, rv)
def tick(t, f=900, g=.12, pan=0): q = ar(.05); put(t, np.sin(2 * np.pi * f * q) * env(q, .001, .009) + fil(nz(.05), [900, 3000], "band") * env(q, .0006, .004) * .5, g, pan, .25)
def rubble(t, d, g=.3, n=60):
    for _ in range(n): u = R.random() ** 1.6 * d; f = R.uniform(120, 700); q = ar(.12); put(t + u, (fil(nz(.12), [f * .7, f * 2.4], "band") * 1.6 + np.sin(2 * np.pi * f * q) * .4) * env(q, .002, R.uniform(.012, .035)), g * R.uniform(.25, 1) * (1 - u / d * .7), R.uniform(-.8, .8), .3)
def riser(t, d, f0, f1, g=.2):
    q = ar(d); x = np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** ((q / d) ** 1.8)) / S) * .5 + moving(d, 260, 2400, .8)[:len(q)] * .8; put(t, x * (q / d) ** 2.2, g, 0, .35)
def rumble(t, d, g=.3, f=90, a=.4, b=.6): q = ar(d); put(t, fil(nz(d), f, "low", 3) * 3.2 * np.minimum(1, q / a) * np.minimum(1, (d - q) / b), g, 0, .2)
def paper(t, g=.14): q = ar(.34); put(t, fil(nz(.34), [1400, 5200], "band") * np.abs(np.sin(np.pi * q / .34)) ** 1.2 * (.5 + .5 * np.sin(2 * np.pi * 21 * q + 3 * np.sin(9 * q))), g, np.linspace(-.3, .4, len(q)), .15)


CU, GU = 523.25, 392.0                                    # C and G, the two notes that stand under the whole piece of music
# ---- 1, 2: the two black holes, their sound
rumble(0, s(2) + .4, .42, 80, .02, .5)
for i in range(7):                                        # they pass each other faster and faster
    t = (s(2) - .35) * (1 - (1 - i / 7) ** 1.0) ** .80; whoosh(t, .95 - .10 * i, 110 + 14 * i, 210 + 34 * i, .20 + .02 * i, (-.7, .7) if i % 2 else (.7, -.7), .5, .4)
boom(0., .55, 40, .9); k = s(2) - .30; boom(k, .85, 36, 1.3); whoosh(k, 1.7, 900, 110, .34, (-.3, .3), .12, .6); horn(k, 2.4, .16)
g = json.load(open(HERE + "/gw.json")); h = np.asarray(g["h"], float); n0 = len(h); pk = int(np.argmax(np.abs(np.convolve(h, np.hanning(21) / np.hanning(21).sum(), "same"))))
T1 = C["hit"] - C["chirp"]; k = T1 / (pk * g["dt"])       # the signal is drawn and sounds k times slower; its pitch is lifted by 2.6, as in our film about it
u = np.arange(0, (n0 - 1) * g["dt"], 1 / S); x = np.interp(u, np.arange(n0) * g["dt"], h); x /= np.abs(x).max(); z = hilbert(x)
am, ph = uniform_filter1d(np.abs(z), int(.004 * S)), uniform_filter1d(np.unwrap(np.angle(z)), int(.003 * S)); v = np.arange(int(len(x) * k)) / k; A = np.interp(v, np.arange(len(x)), am); P = np.interp(v, np.arange(len(x)), ph) * k * 2.6
y = (np.sin(P) + .30 * np.sin(2 * P) + .10 * np.sin(3 * P)) * A; q = np.arange(len(y)) / S; y *= np.minimum(1, q / .05) * np.where(q > T1, np.exp(-np.maximum(0, q - T1) / .12), 1); put(C["chirp"], fil(y, 2600, "low"), .62, 0, .35)
print("signal: %.1f times slower, collision %.2f s after it starts" % (k, T1))
t = C["hit"]; boom(t, 1.0, 34, 1.5, .55); whoosh(t, 2.0, 1400, 100, .34, (0, 0), .08, .6)
# ---- 3 to 5: the question
whoosh(s(4) - .35, .6, 240, 700, .14); tick(s(5) - .1, 700, .12); riser(w(5, 1) - 1.15, 1.1, 70, 300, .16)
T5 = w(5, 1) - .06; boom(T5, .95, 41, 1.3); horn(T5, 3.0, .24); bell(T5 + .02, GU, .07, 1.2, -.2); bell(T5 + .02, CU, .07, 1.2, .2)
# ---- 6 to 11: what there is
for i, (t, nm) in enumerate(((s(6) - .14, w(6, 4)), (s(7) - .12, w(7, 3)), (s(8) - .12, w(8, 3)), (s(9) - .12, w(9, 3) - .15), (s(10) - .12, w(10, 4)))):
    boom(t, .50, 48, .5); whoosh(t - .30, .55, 300, 1100, .15, (.6, -.6) if i % 2 else (-.6, .6), .6); bell(nm + .05, [CU, GU][i % 2], .06, .9, .3, .8)
q = w(6, 4); [tick(q + .10 + .085 * i, 1250, .05, .2) for i in range(7)]
paper(s(7) - .08); paper(w(7, 3) - .15, .09)
[tick(t, 520, .12) for t in (w(8, 1) - .05, w(8, 3) - .05, w(8, 4) - .02)]
t = s(9) + .05; rumble(t, 1.3, .55, 170, .05, .9); whoosh(t, 1.1, 1500, 260, .10, (-.5, .5), .1, .6)                              # thunder over the boat
t = w(9, 3) + .02; boom(t, .8, 38, 1.0); rubble(t, 1.5, .22, 70); whoosh(t, 1.6, 900, 130, .26, (0, 0), .15, .5)                # the wall falls
b = w(10, 4); [put(b + .1 + i * .16 + .05 * R.random(), (lambda q, f: np.sin(2 * np.pi * np.cumsum(f * (1 + 1.1 * np.minimum(1, q / .07))) / S) * env(q, .004, .03))(ar(.16), R.uniform(260, 520)), .10, R.uniform(-.5, .5), .4) for i in range(6)]
whoosh(w(10, 7) - .10, 1.5, 700, 2600, .05, (-.6, .5), .25, .6)
d = s(12) - .16 - (s(11) - .12); on = [s(11) - .12 + .02 + i * min(.30, (d - 1.5) / 6) for i in range(6)]; boom(on[0], .45, 50, .4)
for i, t in enumerate(on): tick(t + .06, [523, 587, 698, 784, 932, 1046][i], .17, .6 - .24 * i); whoosh(t - .08, .28, 500, 1600, .09, (.5 - .2 * i,) * 2, .5)
# ---- 12 to 19: the courses
t = s(12) - .16; boom(t, .8, 40, 1.1); whoosh(t, 2.2, 900, 120, .22, (-.4, .4), .1, .6); horn(t, 2.6, .15); whoosh(w(12, 4) - .4, .6, 260, 800, .12)
for i, c in enumerate(json.load(open(HERE + "/courses.json"))["courses"]):
    t = s(c["line"]) - .12; boom(t, .72, 44, .7); whoosh(t - .28, .5, 260, 1200, .15, (.6, -.6) if i % 2 else (-.6, .6), .62); bell(t + .05, [523.25, 622.25, 698.46, 783.99, 932.33, 1046.5][i % 6], .085, 1.1, [-.3, .3][i % 2], .9); bell(t + .05, [523.25, 622.25, 698.46, 783.99, 932.33, 1046.5][i % 6] / 2, .07, 1.3, 0, .9)
boom(s(18) - .14, .45, 46, .6); [bell(w(18, k) + .05, f, .06, .8, p, .8) for k, f, p in ((3, GU, -.3), (4, CU, .3))]
t = s(19) - .55; whoosh(t - .2, .6, 240, 900, .15); [tick(t + .12 + .09 * i, 620 + 60 * i, .10, .5 - .2 * i) for i in range(5)]
t = w(19, 0); boom(t, .6, 42, .9); [bell(t + .05 + .09 * i, f, .07, 1.2, -.3 + .2 * i, .9) for i, f in enumerate((523.25, 783.99, 1046.5))]
# ---- 20, 21: come and ask
a, b = s(20) - .14, w(20, 3) - .06; [boom(a + (b - a) * i / 5, .38, 50, .3) for i in range(5)]; riser(b - 1.3, 1.25, 80, 420, .17)
boom(b, 1.0, 40, 1.4); horn(b, 2.6, .24); bell(b + .02, GU, .07, 1.2, -.2); bell(b + .02, CU, .07, 1.2, .2)
t = s(21) - .30; boom(t, .8, 37, 1.5); whoosh(t, 2.4, 800, 110, .22, (-.4, .4), .1, .7); horn(t, 4.2, .15); [bell(t + .1 + .10 * i, f, .06, 1.8, -.4 + .2 * i, 1.) for i, f in enumerate((261.63, 392., 523.25, 783.99, 1046.5))]
# ---- room
ir = np.stack([fil(fil(R.standard_normal(int(2.6 * S)), 4000, "low"), 180, "high") * np.exp(-ar(2.6) / .55) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); fx = (dry + .9 * np.stack([fftconvolve(wet[:, c], ir[:, c])[:len(dry)] for c in (0, 1)], 1))[:N]
fx = np.stack([fil(fx[:, c], 32, "high") for c in (0, 1)], 1)
# ---- music: its third layer (44.65 s in the track) enters with the question
M0 = 44.69 - T5; a = C["hit"] + .2; raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{M0 + a:.3f}", "-t", f"{C['dur'] - a:.3f}", "-i", MUS, "-f", "f32le", "-ac", "2", "-ar", str(S), "-"], capture_output=True, check=True).stdout
m = np.frombuffer(raw, np.float32).reshape(-1, 2); mu = np.zeros((N, 2), np.float32); i = int(a * S); mu[i:i + len(m)] = m[:N - i]; mu /= rms(mu[int(T5 * S):int(s(20) * S)])
t = np.arange(N) / S; lev = np.interp(t, [0, a, a + 1.6, T5 - .25, T5 - .05, T5, s(12) - .3, s(12), s(21) - .4, s(21) + .2, C["dur"] - 3.2, C["dur"] - .1], [0, 0, .45, .55, .25, 1., 1., 1., 1.1, .80, .62, 0]); mu *= lev[:, None]
# ---- voice, levels, master
V = np.zeros(N, np.float32); used = []
for i, l in L.items():
    x, sr = sf.read(f"{LN}/{i}.wav", dtype="float32"); assert sr == S; a = int(l["s"] * S); V[a:a + len(x)] += x[:N - a]; used.append(rms(x))
v0 = float(np.median(used)); k = np.zeros(N, np.float32)
for l in L.values(): k[max(0, int((l["s"] - .12) * S)):int((l["e"] + .10) * S)] = 1
k = uniform_filter1d(uniform_filter1d(k, int(.24 * S)), int(.12 * S)); vr = np.stack([fftconvolve(V, ir[:, c])[:N] for c in (0, 1)], 1) * .035
fx *= v0 / rms(fx[np.abs(fx).max(1) > .01]) * db(1.5); voice = np.stack([V, V], 1)
mix = voice + vr + mu * v0 * (10 ** ((-7.5 - 8.5 * k) / 20))[:, None] + fx * (10 ** ((0. - 11.5 * k) / 20))[:, None]
sf.write(OUT + ".t.wav", mix * .6, S, subtype="FLOAT")
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", OUT + ".t.wav", "-af", "ebur128=framelog=verbose", "-f", "null", "-"], capture_output=True, text=True).stderr; gain = -14.0 - float(re.findall(r"I:\s+(-[\d.]+)", r)[-1])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + ".t.wav", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:level=false:attack=4:release=90", "-ar", str(S), "-c:a", "pcm_s16le", OUT], check=True); os.remove(OUT + ".t.wav")
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", OUT, "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-"], capture_output=True, text=True).stderr; print("loudness", re.findall(r"I:\s+(-[\d.]+)", r)[-1], "peak", re.findall(r"Peak:\s+(-?[\d.]+)", r)[-1])
dv = lambda x: 20 * np.log10(rms(x) / v0)
for i, l in L.items(): a, b = int(l["s"] * S), int(l["e"] * S); print("%d: voice %.1f music %.1f effects %.1f" % (i, dv(V[a:b]), dv((mu * v0 * (10 ** ((-7.5 - 8.5 * k) / 20))[:, None])[a:b]), dv((fx * (10 ** ((0. - 11.5 * k) / 20))[:, None])[a:b])), end="; ")
print()
