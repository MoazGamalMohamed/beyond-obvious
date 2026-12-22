"""Story sounds of film 2, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB)."""


def g01(T):
    w = T.w
    return ([("cut", T.we(6) - .1, w(7)), ("cut", w(8) - .2, T.dur), ("lift", w(5), T.we(5))],
            [("rumble", .1, -4), ("bubble", .4, -3), ("pour", w(1), -6), ("ding", w(1, 3), -10), ("rumble", w(2) - .2, -2), ("fizz", w(3, 2), -4), ("tick", w(3, 1), -6), ("tick", w(3, 2), -6), ("pour", w(5) + .2, -5),
             ("sting", w(6), -12), ("air", w(7) - .2, 0), ("thud", w(8) - .3, 4), ("boing", w(8), -5)])


def g02(T):
    w = T.w
    return ([("cut", T.we(4) - .05, w(5) - .1), ("lift", w(5) - .1, T.we(5) + .3), ("cut", w(8) - .2, T.we(9))],
            [("rumble", .1, -3), ("stamp", w(1) + .2, -9), ("stamp", w(1) + .9, -9), ("riser", w(2), -9), ("tick", w(3, 4), -6), ("tick", w(3, 5), -5), ("tick", w(3, 6), -4), ("boom", w(5) - .15, 2), ("groan", w(5) + .5, 1),
             ("air", w(7), -3), ("ding", w(7, 5), -7), ("clang", w(8, 1), -2), ("boing", w(8, 1) + .35, -5), ("sting", w(10), -3), ("tick", w(10, 1), -4)])


def g03(T):
    w = T.w
    return ([("muffle", w(4), T.we(5)), ("cut", w(7) - .1, T.we(8)), ("muffle", w(9), T.we(11)), ("cut", w(12) - .2, T.we(12) + .2), ("lift", w(17), T.we(17))],
            [("bubble", .2, -2), ("stamp", w(1, 4), 0), ("boing", w(2) + .3, -6), ("thud", w(2, 1), 0), ("fizz", w(3, 2), -4), ("pump", w(5), -4), ("rumble", w(5, 4), -4), ("fizz", w(7, 2) - .1, 1), ("splash", w(7, 2) + .4, -5),
             ("sting", w(8), -4), ("tick", w(9), -2), ("tick", w(9) + .5, -2), ("groan", w(10), -6), ("dig", w(11, 3), -4), ("sting", w(12, 1), -5), ("bubble", w(13, 1), -3), ("ding", w(14, 3), -9), ("clang", w(16), -7), ("stamp", w(17), -2),
             ("stamp", w(17) + .5, -2)])


def g04(T):
    w = T.w
    return ([("lift", w(1), T.we(1)), ("cut", w(6) - .1, T.dur)],
            [("ding", w(1, 1), -9), ("ding", w(1, 1) + .3, -11), ("ding", w(1, 1) + .6, -12), ("whoosh", w(2), 0), ("thud", w(2, 3), -2), ("rumble", w(3), -1), ("fizz", w(3, 3), -4), ("clang", w(5, 2), -8), ("riser", w(5), -8), ("boing", w(6), -5)])


def g05(T):
    w = T.w
    return ([("cut", w(3) - .3, w(3)), ("lift", w(3), T.we(3)), ("muffle", w(10), T.we(11)), ("cut", w(12) - .25, T.dur)],
            [("boom", .1, -6), ("splash", .3, -4), ("clang", w(1), -8), ("sting", w(2, 1), -6), ("stamp", w(3), -2), ("clang", w(3, 3), -4), ("dig", w(4), -4), ("coins", w(5), -6), ("coins", w(5) + .7, -8), ("bubble", w(7, 2), -2), ("ding", w(8), -9),
             ("clang", w(9, 1), -7), ("clang", w(9, 3), -7), ("rumble", w(11), 1), ("whoosh", w(12, 2), 4), ("sting", w(12, 4), -4)])


def g06(T):
    w = T.w
    beat = [("pop", w(1) + k * .42, -7) for k in range(5)] + [("pop", w(3) + k * .42, -8) for k in range(3)]
    return ([("muffle", 0, w(1) - .15), ("lift", w(1) - .1, T.we(1) + .3), ("lift", w(3), T.we(3)), ("cut", w(4) - .1, w(4, 3)), ("cut", w(12, 5) - .1, T.dur)],
            beat + [("ding", w(2, 1), -8), ("whoosh", w(4), 2), ("pump", w(4, 3), -3), ("sting", w(6), -8), ("dig", w(8, 1), -5), ("bubble", w(8, 2), -2), ("boing", w(9), -4), ("boing", w(11), -7), ("boing", w(11) + .6, -7), ("clang", w(12, 5), -3)])


def g07(T):
    w = T.w
    return ([("cut", 0, w(0, 1) - .1), ("lift", w(4), T.we(4)), ("cut", w(6) - .15, w(7))],
            [("boing", .15, -4), ("laugh", w(0, 3), -7), ("splash", w(1, 2), -6), ("pop", w(2, 2), 0), ("air", w(3), -5), ("fizz", w(3, 4), -3), ("ding", w(4), -9), ("fizz", w(4, 3), -4), ("sting", w(5), -9), ("tick", w(6), -3),
             ("boing", w(7), -5), ("tick", w(8, 2), -2), ("tick", w(8, 2) + .25, -2), ("tick", w(8, 2) + .5, -2)])


def g08(T):
    w = T.w
    return ([("cut", w(1, 2) - .1, w(1, 3)), ("lift", w(4), T.we(4) + .3), ("cut", w(5) - .1, T.we(5)), ("muffle", w(9), T.we(10)), ("cut", w(11) - .15, T.we(11) + .2), ("lift", w(13), T.we(14))],
            [("air", .1, -2), ("groan", w(0) + .2, -4), ("splash", w(1, 1), -5), ("leak", w(1, 3), 0), ("ding", w(3), -8), ("riser", w(4) - .3, -9), ("pop", w(5), 0), ("boing", w(5) + .5, -5), ("whoosh", w(6), 0), ("boing", w(7), -8),
             ("clang", w(8), -9), ("ding", w(8, 6), -7), ("tick", w(9, 5), -3), ("pour", w(11), -2), ("clang", w(12), -8), ("fizz", w(13), -6), ("boing", w(14), -7)])


def g09(T):
    w = T.w
    return ([("cut", 0, w(1) - .1), ("muffle", w(2), w(3) - .1), ("cut", w(6) + .05, w(6, 3) - .1), ("lift", w(8), T.we(8)), ("cut", w(9, 4) - .1, w(10)), ("cut", w(15) - .15, T.dur)],
            [("tick", .15, 4), ("clang", w(1, 1), 0), ("thud", w(1, 1) + .2, 2), ("bubble", w(3), -3), ("tick", w(5), -3), ("sting", w(6, 3), -1), ("air", w(8), -4), ("ding", w(8, 3), -7), ("stamp", w(9), -4), ("sting", w(9, 5), -3),
             ("bubble", w(10, 3), 0), ("boing", w(11), -5), ("tick", w(12), -3), ("dig", w(13), -2), ("clang", w(14) - .1, -3), ("boing", w(15), -3)])


def g10(T):
    w = T.w
    return ([("cut", w(1) - .1, w(3)), ("lift", w(6), T.we(7) + .2), ("cut", w(9) - .1, w(10)), ("lift", w(11, 3), T.we(12))],
            [("rumble", .05, 5), ("thud", .5, 4), ("boom", w(1) - .1, 0), ("whoosh", w(2) - .2, 5), ("splash", w(2) + .3, 0), ("tick", w(3), -4), ("groan", w(5, 5), -2), ("clang", w(5, 4), -6), ("pop", w(6), -2), ("pop", w(6, 1), -2),
             ("riser", w(7), -8), ("ding", w(7, 2), -5), ("pour", w(8, 3), -2), ("sting", w(9), -5), ("pour", w(10, 1), -4), ("fizz", w(10, 4), -3), ("coins", w(11, 4), -4), ("coins", w(11, 6), -3), ("ding", w(12), -5)])


def g11(T):
    w = T.w
    return ([("cut", w(3, 4) - .1, w(4)), ("cut", w(6) - .15, w(8)), ("lift", w(9), T.we(10) + .2), ("cut", w(14) - .1, w(15)), ("lift", w(15, 2), T.we(15) + .3), ("cut", w(18) - .15, w(19)), ("lift", w(19), T.dur)],
            [("bubble", w(0), 0), ("ding", w(1, 5), -8), ("rumble", w(3), 0), ("fizz", w(3, 4), 1), ("dig", w(5), -3), ("coins", w(5, 3), -4), ("coins", w(5, 5), -4), ("tick", w(7), -2), ("ding", w(8), -4), ("ding", w(9), -2), ("coins", w(10), -2),
             ("whoosh", w(11), 6), ("riser", w(11), -6), ("clang", w(13, 2), -2), ("coins", w(13, 4), -1), ("coins", w(13, 5), -3), ("boom", w(15, 2), 0), ("fizz", w(17, 3), 0), ("boing", w(18), -4), ("groan", w(18, 1), -4), ("riser", w(19), -5)])


def g12(T):
    w = T.w
    return ([("cut", T.we(0) - .1, w(3) + .2), ("lift", w(3) + .2, T.we(9)), ("cut", w(10) - .4, w(11)), ("muffle", w(12), T.we(12))],
            [("ding", w(0), -4), ("tick", w(2), 6), ("groan", T.we(2) + .02, 5), ("rumble", T.we(2) + .05, 5), ("rumble", w(3, 1), 5), ("stamp", w(3, 2), 0), ("stamp", w(3, 2) + .3, 0), ("boing", w(4), -5), ("dig", w(5, 1), 0),
             ("boom", w(6), -3), ("boing", w(6, 3), -6), ("whoosh", w(7), 4), ("thud", w(7, 1), 4), ("whoosh", w(7, 3), 4), ("fizz", w(8, 1), 1), ("rumble", w(9), 4), ("boom", T.we(9) - .1, 5), ("ding", w(10) - .1, -4), ("air", w(12, 2), -3),
             ("bubble", w(13), -3)])


def g13(T):
    w = T.w
    return ([("cut", w(1) - .15, w(1, 3)), ("lift", w(1, 3), T.we(1) + .2), ("muffle", w(4), T.we(4)), ("lift", w(5), T.we(5)), ("cut", w(6) - .1, w(7)), ("lift", w(8), T.dur)],
            [("bubble", w(0), -3), ("clang", w(0, 4), -3), ("splash", w(0, 6), 0), ("ding", w(1, 3), -4), ("ding", w(2, 3), -8), ("clang", w(2, 3) + .1, -9), ("rumble", w(3), 0), ("bubble", w(3, 5), -2), ("pop", w(3, 9), 0), ("fizz", w(4, 2), -5),
             ("pop", w(5, 1), -1), ("thud", w(5, 2), 0), ("splash", w(5, 3), -5), ("sting", w(5, 4), -9), ("boom", w(7), -4), ("ding", w(7, 5), -8), ("pop", T.we(8) + .1, 5), ("ding", T.we(8) + .15, -8)])


def g14(T):
    w = T.w
    return ([("lift", w(0, 5), T.we(0)), ("cut", w(2) - .1, w(4)), ("lift", w(4), T.we(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6, 4), T.we(6) + .2), ("cut", w(9) - .3, T.we(9) + .3)],
            [("splash", .1, -4), ("dig", w(0, 1), -4), ("ding", w(0, 4), -6), ("whoosh", w(1), 0), ("riser", w(2) - .2, -6), ("ding", w(4, 1), -5), ("tick", w(4, 5), 0), ("dig", w(4, 6), 0), ("bubble", w(4, 8), 0), ("splash", w(5, 1), -3),
             ("bubble", w(6), -2), ("air", w(6, 5), 4), ("fizz", w(6, 6), 0), ("stamp", w(7), -1), ("boing", w(7, 1), -5), ("bubble", w(8, 2), -2), ("pop", w(8, 5), -1), ("pop", w(8, 6), -1), ("pop", w(8, 7), -1), ("sting", w(9, 1), -6),
             ("boing", T.we(9) + .4, -3)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "g" and k[1:].isdigit()}
