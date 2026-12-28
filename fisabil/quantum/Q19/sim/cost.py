"""cost.py: how long would the search for a key take? Arithmetic only: the number of steps of the longest single run, the time of one use of the black box, and the number of machines that share the keys.
Use: python cost.py OUT.json"""
import json, math, sys

YEAR = 365.25 * 86400


def years(bits, t, machines=1.):
    """each machine searches 2^bits / machines keys; its steps must come one after another"""
    return math.pi / 4 * math.sqrt(2. ** bits / machines) * t / YEAR


def machines(bits, t, T):
    """machines that bring the time down to T years: the time falls only with the square root of their number"""
    m = 1.
    while years(bits, t, m) > T: m *= 1.001
    return m


if __name__ == '__main__':
    R = {'t': 1e-6, 'years128': years(128, 1e-6), 'years256': years(256, 1e-6), 'machines10': machines(128, 1e-6, 10), 'steps128': math.pi / 4 * 2. ** 64, 'million': math.pi / 4 * 1000,
         'classical128': 2. ** 127 / 1e9 / YEAR, 'share': [[m, years(128, 1e-6, m) / years(128, 1e-6)] for m in (1, 4, 100, 10000)]}
    json.dump(R, open(sys.argv[1], 'w')); print(R)
