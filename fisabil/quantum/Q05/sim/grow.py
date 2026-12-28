#!/usr/bin/env python3
"""Lecture 5, test 3: how the cost of a simulation grows with the number of qubits. Try it on your own computer.

A state of n qubits is a list of 2^n complex numbers of 16 bytes. One gate on one qubit mixes these numbers two by two, so it touches the whole list.
      python3 grow.py OUT.json [largest n]      (default 27: the list then takes 2 GiB; about one minute)
Second table: n qubits that are NOT entangled need only 2n numbers, and one gate always costs the same."""
import json, sys, time
import numpy as np

def gate(psi, n, q):
    """Hadamard on qubit q, in place, in blocks that fit into the fast memory of the processor"""
    v = psi.reshape(1 << q, 2, -1); r = np.sqrt(.5)
    a, b = v[:, 0], v[:, 1]; step = 1 << 16
    if v.shape[2] >= step:
        for i in range(v.shape[0]):
            for j in range(0, v.shape[2], step): x, y = a[i, j:j + step], b[i, j:j + step]; s = (x + y) * r; y[:] = (x - y) * r; x[:] = s
    else:
        m = max(1, step // v.shape[2])
        for i in range(0, v.shape[0], m): x, y = a[i:i + m], b[i:i + m]; s = (x + y) * r; y[:] = (x - y) * r; x[:] = s

if __name__ == '__main__':
    top = int(sys.argv[2]) if len(sys.argv) > 2 else 27; rows = []
    print('  n      amplitudes        memory   time of one gate')
    for n in range(10, top + 1):
        psi = np.zeros(1 << n, complex); psi[0] = 1; best = 1e9
        for _ in range(max(1, min(200, (1 << 24) >> n))):
            t = time.perf_counter()
            for q in range(n): gate(psi, n, q)
            best = min(best, (time.perf_counter() - t) / n)
        rows.append(dict(n=n, bytes=psi.nbytes, time=best)); print(f'{n:3d} {1 << n:15,d} {psi.nbytes / 2 ** 20:11.3f} MiB {best * 1e3:12.4f} ms'); del psi
    big = [r for r in rows if r['n'] >= 22]; f = (big[-1]['time'] / big[0]['time']) ** (1 / (big[-1]['n'] - big[0]['n']))
    print(f'from n = {big[0]["n"]} to {big[-1]["n"]}: each new qubit multiplies the memory by 2 and the time by {f:.2f}')
    flat = []
    for n in (10, 50, 300):
        s = np.zeros((n, 2), complex); s[:, 0] = 1; H = np.array([[1, 1], [1, -1]]) / np.sqrt(2); t = time.perf_counter()
        for _ in range(200):
            for q in range(n): s[q] = H @ s[q]
        flat.append(dict(n=n, numbers=2 * n, time=(time.perf_counter() - t) / 200 / n)); print(f'not entangled, n = {n:3d}: {2 * n:4d} amplitudes, one gate {flat[-1]["time"] * 1e6:.1f} microseconds')
    json.dump(dict(rows=rows, factor=f, flat=flat), open(sys.argv[1], 'w'))
