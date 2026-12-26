import numpy as np                                             # problem 6: gradient descent on a mountain with two valleys


def slope(x): return x ** 3 - x                                # the derivative of L = (x^2 - 1)^2 / 4


def orbit(eta, rest=4000, keep=200, x=.5):                     # the places the walker visits after it has settled
    out = []
    for k in range(rest + keep):
        x = x - eta * slope(x)
        if k >= rest: out.append(x)
    return np.array(out)


if __name__ == '__main__':
    import matplotlib.pyplot as plt
    for eta in np.linspace(.7, 2, 600): p = orbit(eta); plt.plot(0 * p + eta, p, 'k,')
    plt.xlabel(r'learning rate $\eta$'); plt.ylabel('places visited $x$'); plt.show()
