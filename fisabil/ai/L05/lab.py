import numpy as np
def flow(s):
    x, y, z = s
    return np.array([10*(y - x), x*(28 - z) - y, x*y - 8/3*z])
def step(s, h=0.01):
    a = s + h*flow(s)
    b = a + h*flow(a)
    return (s + b)/2
s = np.array([0., 1., 0.])
for n in range(1, 161): s = step(s); n % 5 or print(n, np.trunc(10*s).astype(int))
