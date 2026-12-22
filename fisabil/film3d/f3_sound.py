"""Story sounds of film 3, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB)."""


def h01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(4), e(4)), ("cut", e(7) + .2, w(8) - .2), ("cut", w(10) - .1, T.dur)],
            [("splash", max(.05, w(0) - .55), 2), ("boing", w(0) + .1, -6), ("pop", w(2) - .1, -3), ("pop", w(2) + .25, -4), ("pop", w(2) + .6, -4), ("sting", w(3), -9), ("pour", w(4), -3), ("ding", w(5), -8), ("pour", w(6), -4), ("splash", w(7), -3),
             ("ding", e(7) + .3, 0), ("ding", e(7) + .45, 0), ("ding", e(7) + .6, 0), ("clang", w(8) - .25, -8), ("boing", w(9), -7), ("riser", w(10) - .2, -7), ("boom", w(10, 2), 0)])


def h02(T):
    w, e = T.w, T.we
    return ([("cut", w(1) - .1, e(1) + .05), ("muffle", w(6), e(6)), ("cut", w(9) - .1, w(10)), ("lift", w(11), e(11)), ("cut", w(12) - .15, T.dur)],
            [("air", .1, -2), ("boom", w(0, 2), -5), ("pop", w(1, 1), -2), ("groan", w(2) + .2, -5), ("splash", w(3, 1), -4), ("ding", w(4, 1), -8), ("pour", w(4, 5), -5), ("boing", w(5), -5), ("tick", w(6), -2), ("tick", w(6) + .4, -2), ("tick", w(6) + .8, -2),
             ("clang", w(7, 1), -6), ("dig", w(8), -5), ("ding", w(8, 3), -8), ("rumble", w(10), 0), ("groan", w(10) + .3, -1), ("pop", w(11, 1), -2), ("stamp", w(11, 4), -5), ("sting", w(12), -5)])


def h03(T):
    w, e = T.w, T.we
    return ([("cut", e(0) - .05, w(1) - .1), ("cut", w(1, 2) + .3, w(3) - .1), ("lift", w(5), e(5)), ("cut", w(8) - .1, e(8)), ("muffle", w(9), e(9)), ("cut", w(10, 2) - .2, T.dur)],
            [("whoosh", .1, 0), ("thud", .5, 2), ("dig", e(0) + .15, 1), ("groan", e(0) + .3, -3), ("boing", w(2), -5), ("air", w(3), -4), ("dig", w(3, 2), -3), ("bubble", w(5), -3), ("fizz", w(5, 4), -2), ("ding", w(5, 5), -9), ("ding", w(5, 6), -10), ("ding", w(5, 7), -11),
             ("pop", w(6), -3), ("ding", w(7), -6), ("clang", w(8), -6), ("leak", w(8, 1), -3), ("tick", w(9), -2), ("tick", w(9) + .3, -2), ("riser", w(9), -10), ("clang", w(10), -5), ("sting", w(10, 3), -5)])


def h04(T):
    w, e = T.w, T.we
    return ([("cut", w(1) - .05, e(1)), ("lift", e(1), w(2) - .1), ("muffle", w(4), e(8)), ("cut", w(9) - .1, w(9, 2)), ("cut", w(11) - .1, T.dur)],
            [("dig", w(0), -5), ("riser", w(1), -8), ("boing", e(1) + .02, 2), ("whoosh", e(1) + .1, 3), ("air", w(2), -1), ("ding", w(3, 3), -7), ("ding", w(3, 3) + .25, -6), ("ding", w(3, 3) + .5, -5), ("ding", w(3, 3) + .75, -4), ("pop", w(4), -4), ("ding", w(5), -5), ("pop", w(6), -4), ("clang", w(7), -7),
             ("clang", w(8), -5), ("pump", w(8, 1), -5), ("sting", w(9), -5), ("dig", w(9, 3), 1), ("rumble", w(10), -3), ("air", w(10, 6), 0), ("groan", w(11), 0), ("stamp", w(11, 3), -1), ("stamp", w(11, 3) + .5, 0)])


def h05(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0, 1) - .15), ("lift", w(0, 1), e(0) + .3), ("cut", w(4) - .1, w(4, 1)), ("cut", w(5) - .1, w(5, 1)), ("lift", w(6), e(6)), ("cut", w(7) - .25, T.dur)],
            [("rumble", .1, 1), ("air", .3, 0), ("boom", w(0, 1), 1), ("air", w(0, 1) + .2, 3), ("rumble", w(1, 2), -2), ("clang", w(2), -7), ("whoosh", w(3), 3), ("whoosh", w(3, 3), 2), ("sting", w(4), -7), ("thud", w(4, 2), 1), ("riser", w(5), -7), ("dig", w(5, 1), -2),
             ("boing", w(6) - .1, 0), ("whoosh", w(6), 5), ("air", w(6) + .2, 3), ("ding", w(7), -10), ("thud", w(7, 2) + .4, -4)])


def h06(T):
    w, e = T.w, T.we
    return ([("lift", w(0), e(0)), ("cut", w(1) - .1, w(1, 1)), ("muffle", w(2), e(2)), ("cut", w(3) - .35, w(3, 3)), ("lift", w(4), e(4) + .3), ("cut", w(6) - .1, w(7) - .1), ("cut", w(8, 1) - .1, T.dur)],
            [("whoosh", .1, 3), ("splash", .5, -5), ("fizz", w(1) - .2, -4), ("ding", w(1, 5), -8), ("boing", w(2), -7), ("riser", w(3), -7), ("ding", w(3, 5), -5), ("ding", w(3, 5) + .3, -6), ("ding", w(3, 5) + .6, -7), ("air", w(4), 1), ("boom", w(4, 2), -2), ("pop", w(5), -3), ("tick", w(5, 3), -2),
             ("tick", w(5, 3) + .3, -2), ("tick", w(5, 3) + .6, -2), ("fizz", w(6) - .2, -4), ("clang", w(6), -7), ("sting", w(7), -8), ("tick", w(8), -2), ("ding", w(8, 1), -5), ("whoosh", w(8, 3), 4), ("boing", w(8, 4), -5)])


def h07(T):
    w, e = T.w, T.we
    return ([("cut", w(0) - .05, w(1) - .2), ("muffle", w(1), e(2)), ("cut", w(2, 6) - .1, w(3) - .1), ("cut", w(5, 4) + .3, w(6)), ("cut", w(6) - .05, w(7)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, T.dur)],
            [("tick", w(0), -3), ("groan", w(1), -5), ("dig", w(2), -2), ("thud", w(2, 1), 0), ("air", w(2, 4), 1), ("rumble", w(2, 5), 0), ("boom", w(2, 6), 3), ("boing", w(3), -7), ("ding", w(4), -8), ("riser", w(5), -8), ("sting", w(5, 7), -3), ("air", w(5, 7) + .3, 1),
             ("ding", w(6), -10), ("tick", w(7, 2), -2), ("tick", w(7, 2) + .45, -2), ("tick", w(7, 3) + .3, -2), ("groan", w(7, 5), 1), ("clang", w(8), -5), ("boing", w(8, 1), -6)])


def h08(T):
    w, e = T.w, T.we
    return ([("cut", 0, .7), ("muffle", w(0), e(0)), ("lift", w(1), e(1)), ("cut", w(3) - .1, w(4)), ("cut", w(6) - .1, w(7)), ("cut", w(9) - .1, e(9)), ("lift", w(10), T.dur - .3)],
            [("sting", .1, -5), ("tick", w(0, 5), -3), ("stamp", w(1), -2), ("whoosh", w(1, 2), 3), ("boom", w(1, 2) + .4, -3), ("dig", w(2, 2), -3), ("whoosh", w(3), 2), ("ding", w(3, 4), -7), ("stamp", w(4), 0), ("clang", w(4) + .1, -8), ("riser", w(5), -9), ("fizz", w(5, 1), -3), ("pop", w(6, 3), 0),
             ("boing", w(7), -7), ("ding", w(7, 4), -8), ("pour", w(8), -4), ("groan", w(8, 4), -6), ("stamp", w(9), -2), ("sting", w(10), -4), ("ding", w(10, 2), -7)])


def h09(T):
    w, e = T.w, T.we
    return ([("lift", w(0), e(0)), ("muffle", w(2), e(2)), ("cut", w(2, 5) - .1, w(4) - .1), ("cut", w(6) - .1, w(7) - .1), ("lift", w(7), e(7) + .2), ("cut", w(9) - .1, w(11)), ("lift", w(12), e(12)), ("cut", w(13) - .1, w(13, 1))],
            [("air", .1, -1), ("whoosh", w(0, 4), 2), ("ding", w(0, 5), -9), ("tick", w(1), -3), ("tick", w(2, 5), 0), ("tick", w(2, 5) + .12, 0), ("tick", w(2, 5) + .24, 0), ("groan", w(3), -1), ("boing", w(3) + .3, -5), ("rumble", w(4), -4), ("fizz", w(5, 2), -4), ("riser", w(6), -4), ("sting", w(6, 1), -5),
             ("whoosh", w(7), 3), ("boom", w(7, 2), -3), ("air", w(7, 4), 3), ("splash", w(7, 4) + .2, 0), ("pop", w(8, 3), -2), ("boing", w(8, 4), -6), ("bubble", w(9), -3), ("tick", w(10), -3), ("splash", w(11), -1), ("sting", w(11), -3), ("splash", w(12, 1), -4), ("air", w(12, 2), -2), ("boom", w(13, 1), 0), ("bubble", w(13, 2), -2)])


def h10(T):
    w, e = T.w, T.we
    b = lambda t, n, g: [("thud", t + k * .8, g) for k in range(n)]
    return ([("lift", w(0, 3), e(0)), ("cut", w(1) - .1, e(1)), ("cut", w(3) - .1, w(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(8)), ("cut", w(9) - .1, T.dur)],
            [("air", .1, -4), ("ding", w(0, 3), -4), ("clang", w(0, 3) + .2, -7), ("boing", w(2), -7), ("tick", w(3), -1), ("tick", w(3) + .5, -1), ("tick", w(3) + 1., -1), ("tick", w(3) + 1.5, -1), ("boom", w(4), 1), ("air", w(4) + .1, 4)] + b(w(5), 5, -1) +
            [("air", w(5, 6), -2), ("sting", w(6), -3), ("groan", w(7), -3), ("rumble", w(8), 0), ("boom", w(9), -1), ("boom", w(9, 1), 0), ("boom", w(9, 2), 1), ("ding", w(9, 3), 0), ("ding", w(9, 3) + .15, 0), ("ding", w(9, 3) + .3, 0), ("ding", w(9, 3) + .45, 0)])


def h11(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(2, 3), e(2)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(5, 2)), ("cut", w(7, 2) - .2, w(8)), ("lift", w(8), e(8)), ("muffle", w(10), e(10)), ("cut", w(12) - .1, w(13)), ("lift", w(13), T.dur)],
            [("sting", .1, -2), ("boom", w(0, 1), 0), ("groan", w(1), -5), ("dig", w(1, 5), -2), ("clang", w(1, 6), -7), ("air", w(2, 2), 1), ("splash", w(2, 4), -1), ("splash", w(3, 1), -2), ("dig", w(4), -5), ("fizz", w(4, 4), -3), ("bubble", w(4, 7), -2), ("fizz", w(5), -4), ("tick", w(6), -3), ("ding", w(7, 3), -6),
             ("ding", w(7, 3) + .2, -5), ("ding", w(7, 3) + .4, -4), ("groan", w(8), -7), ("tick", w(9), -3), ("whoosh", w(10, 3), 1), ("air", w(10, 5), 0), ("pop", w(11, 2), -2), ("boing", w(11, 3), -7), ("clang", w(12), -8), ("coins", w(13), -1), ("coins", w(13, 1), 0), ("ding", e(13), -4)])


def h12(T):
    w, e = T.w, T.we
    return ([("cut", w(2) - .1, w(3) - .2), ("cut", w(3, 3) - .1, w(4, 1)), ("muffle", w(4, 1), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(9, 1)), ("cut", w(11) - .1, w(11, 3)), ("cut", w(12) - .15, w(12) + .1), ("lift", w(12) + .1, T.dur - .3)],
            [("dig", w(0), -4), ("groan", w(1), -4), ("boing", w(2), -6), ("whoosh", w(3), 6), ("air", w(3) + .2, 4), ("splash", w(3, 3), 3), ("bubble", w(3, 3) + .3, 2), ("bubble", w(4), -1), ("ding", w(4, 7), -8), ("rumble", w(5), -1), ("bubble", w(5, 5), 0), ("fizz", w(5, 6), 0), ("tick", w(6), -3), ("pop", w(7), -4),
             ("ding", w(7, 1), -8), ("air", w(7, 5), 1), ("bubble", w(8), -2), ("ding", w(8, 5), -8), ("ding", w(8, 5) + .3, -7), ("ding", w(8, 6), -6), ("pop", w(9), 0), ("splash", w(9, 1), -4), ("dig", w(10), -6), ("fizz", w(10, 4) - .1, 1), ("pop", w(10, 5), -3), ("pop", w(10, 6), -3), ("clang", w(11), -5),
             ("bubble", w(11, 2), 0), ("boom", w(12), -3)])


def h13(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(1)), ("cut", w(2) - .1, w(3) - .1), ("muffle", w(3), e(3)), ("cut", w(5) - .1, w(6)), ("cut", w(7, 2) - .1, w(7, 8)), ("muffle", w(8), e(8)), ("cut", w(9) - .3, T.dur)],
            [("bubble", .1, -2), ("air", .2, -3), ("ding", w(2), -8), ("ding", w(2, 1), -11), ("ding", w(2, 1) + .5, -14), ("bubble", w(3), -5), ("pop", w(3, 4), -2), ("boing", w(4, 2), -6), ("sting", w(5), -1), ("whoosh", w(5) + .1, 5), ("bubble", w(5) + .3, 2), ("boing", w(6), -7), ("pop", w(7), -2), ("pop", w(7) + .3, -2),
             ("pop", w(7) + .6, -2), ("splash", w(7, 3), 0), ("bubble", w(7, 3) + .3, 1), ("riser", w(7, 4), -6), ("sting", w(7, 8), -6), ("groan", w(8), -7), ("boom", w(9), -4)])


def h14(T):
    """The quiet scene: the music stays behind a wall and comes back only for the last line."""
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .2), ("muffle", w(1) - .2, w(2, 3) - .1), ("cut", w(2, 3) - .1, w(5) - .1), ("muffle", w(5) - .1, w(5, 5)), ("cut", w(5, 5), w(7) - .1), ("muffle", w(7) - .1, w(7, 5)), ("cut", w(7, 5), w(10) - .2), ("muffle", w(10) - .2, T.dur)],
            [("air", .1, -4), ("bubble", w(1, 1), -6), ("tick", w(1, 2), -4), ("air", w(2), -2), ("whoosh", w(2, 3), 3), ("rumble", w(2, 3), -3), ("rumble", w(5), -2), ("ding", w(5, 3), -8), ("ding", w(5, 3) + .75, -8), ("ding", w(5, 5), -9), ("air", w(7), 0), ("fizz", w(7, 5), -2), ("ding", w(8, 3), -12), ("pop", w(9) + .5, -7)])


def h15(T):
    w, e = T.w, T.we
    return ([("cut", w(1) - .1, w(1, 1)), ("lift", w(1, 4), e(1)), ("cut", w(2, 2) + .5, w(2, 4)), ("lift", w(2, 4), e(2) + .3), ("cut", w(3, 3) - .1, w(4) - .1), ("cut", w(5) - .5, w(6)), ("lift", w(6), e(6)), ("cut", w(7) - .1, e(7)), ("lift", w(8), w(8, 1)), ("cut", w(9) - .2, T.dur)],
            [("boing", .2, -6), ("dig", w(0, 3), -4), ("tick", w(1), -3), ("pop", w(1, 4), 2), ("air", w(1, 4) + .1, 3), ("splash", w(1, 7), -3), ("whoosh", w(2, 1), 2), ("ding", w(2, 4), -5), ("ding", w(2, 4) + .3, -4), ("stamp", w(3, 3) - .02, 5), ("thud", w(3, 3), 2), ("ding", w(4, 3), -9), ("tick", w(4, 7), -4),
             ("ding", w(5) - .45, 0), ("ding", w(5) - .3, 0), ("riser", w(6), -4), ("tick", w(6) + .2, -1), ("tick", w(6) + .4, -1), ("tick", w(6) + .6, -1), ("boing", w(6, 3), 0), ("clang", w(6, 3) + .1, -2), ("pop", w(7), -4), ("groan", w(8), 2), ("boom", w(8) + .3, 0), ("groan", w(8, 5), -4),
             ("rumble", w(9), 0), ("groan", e(9) + .35, 4), ("sting", e(9) + 1.2, 0)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "h" and k[1:].isdigit()}
