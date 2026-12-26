"""data.py: the pictures of handwritten Arabic digits (MADBase): columns of 784 numbers between 0 and 1.
The last 10000 pictures of the training file (100 people out of 600) are kept for validation; the test file comes from 100 other people."""
import numpy as np


def load(folder):
    f = lambda d: (d['X'].reshape(-1, 784).T.astype(np.float32) / 255, d['y'].astype(int)); X, y = f(np.load(folder + '/train.npz')); Z, t = f(np.load(folder + '/test.npz')); return X[:, :50000], y[:50000], X[:, 50000:], y[50000:], Z, t
