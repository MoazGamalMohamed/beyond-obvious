"""When the heart beats in scenes 7 and 11 of film 23: the pictures and the sounds use the same lists."""


def beats7(T):
    """When the great heart beats (the sound uses the same list): slower and slower, the last one just before line 6."""
    w, e = T.w, T.we
    B, t, d = [], .25, 1.05
    while t < e(5) - .6:
        B.append(t)
        t += d
        d *= 1.075
    B = [b for b in B if b < w(5) - .1]
    return B + [w(5) + .55 * (e(5) - w(5)), e(5) + .25, w(6) - .55]


def beats11(T):
    """The times of the heart beats: one alone, three slow ones, then a quiet rhythm (the sound uses the same list)."""
    a, b = T.we(3) + 2.5, T.we(4) + .30
    L_ = [a, b, b + .85, b + 1.65]
    x = L_[-1] + .95
    while x < T.we(10) + 2.:
        L_.append(x)
        x += .92
    return L_
