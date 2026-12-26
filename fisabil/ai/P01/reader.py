import numpy as np
a, b = np.load('train.npz'), np.load('test.npz')
X = a['X'].reshape(-1, 784) / 255
T = b['X'].reshape(-1, 784) / 255
M = np.array([X[a['y'] == k].mean(0) for k in range(10)])
g = [np.argmin(((M - x)**2).sum(1)) for x in T]
print((g == b['y']).mean())
