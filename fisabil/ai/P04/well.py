import numpy as np                                             # problem 6: gradient descent in a double well


def grad(x): return x ** 3 - x                                # the derivative of L = (x^2 - 1)^2 / 4


def orbit(eta, rest=4000, keep=200, x=.5):                     # the values that x takes after the first `rest` steps
    out = []
    for k in range(rest + keep):
        x = x - eta * grad(x)
        if k >= rest: out.append(x)
    return np.array(out)


if __name__ == '__main__':
    import matplotlib.pyplot as plt
    for eta in np.linspace(.7, 2, 600): p = orbit(eta); plt.plot(0 * p + eta, p, 'k,')
    plt.xlabel(r'learning rate $\eta$'); plt.ylabel('values of $x$'); plt.show()
