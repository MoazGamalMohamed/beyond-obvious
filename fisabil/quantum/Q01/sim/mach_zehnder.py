#!/usr/bin/env python3
"""
Lecture 1 simulation — the single-photon Mach-Zehnder interferometer.
Free stack: NumPy + Matplotlib only. Independent numerical check of the
board derivation (Beat 3, Board 6): amplitudes add, then we square.

Runs:
  1) one beam splitter                 -> 50/50 (indivisible photon)
  2) two beam splitters, coherent      -> always port 0 (interference)
  3) which-path recorded (classical)   -> 50/50 for every phase
  4) fringe scan P(0) vs phase         -> lands on cos^2(phi/2)

Outputs fig_mach_zehnder.png next to this file and prints a pass/fail table.
"""
import numpy as np
import matplotlib.pyplot as plt

# ---- the qubit and the balanced beam splitter (Hadamard convention) ----
KET0 = np.array([1.0, 0.0], dtype=complex)
H = (1/np.sqrt(2)) * np.array([[1, 1],
                               [1, -1]], dtype=complex)

def phase_shift(phi):
    """Phase shifter phi on arm 1 (the |1> path)."""
    return np.array([[1, 0],
                     [0, np.exp(1j*phi)]], dtype=complex)

def born(state):
    """Born rule: probabilities of outcomes 0 and 1."""
    p = np.abs(state)**2
    return p / p.sum()

def sample(state, rng, shots):
    """Photon-by-photon measurement in the {0,1} basis."""
    p0 = born(state)[0]
    clicks = rng.random(shots) > p0          # True -> detector 1
    return np.array([np.sum(~clicks), np.sum(clicks)]) / shots

# ---- exact amplitude predictions ----
def mz_coherent(phi):
    """Two beam splitters with phase phi between them, fully coherent."""
    return H @ phase_shift(phi) @ H @ KET0

def main():
    rng = np.random.default_rng(1)
    shots = 200_000
    phi0 = 0.0

    # --- the three configurations at phi = 0 ---
    one_bs = sample(H @ KET0, rng, shots)
    two_bs = sample(mz_coherent(phi0), rng, shots)

    # classical mixture, photon by photon: recording the path collapses it
    # after the first splitter, so each photon enters splitter 2 in |0> or |1>.
    collapsed_to_1 = rng.random(shots) > 0.5
    n1 = int(np.sum(collapsed_to_1)); n0 = shots - n1
    KET1 = np.array([0, 1], dtype=complex)
    s0 = sample(H @ phase_shift(phi0) @ KET0, rng, n0) * n0
    s1 = sample(H @ phase_shift(phi0) @ KET1, rng, n1) * n1
    classic_mc = (s0 + s1) / shots

    print(f"{'configuration':<34}{'P(0)':>8}{'P(1)':>8}")
    print(f"{'1 beam splitter':<34}{one_bs[0]:>8.3f}{one_bs[1]:>8.3f}  (theory 0.500/0.500)")
    print(f"{'2 beam splitters, coherent':<34}{two_bs[0]:>8.3f}{two_bs[1]:>8.3f}  (theory 1.000/0.000)")
    print(f"{'which-path recorded (classical)':<34}{classic_mc[0]:>8.3f}{classic_mc[1]:>8.3f}  (theory 0.500/0.500)")

    # --- fringe scan ---
    phis = np.linspace(0, 2*np.pi, 25)
    mc = np.array([sample(mz_coherent(p), rng, 40_000)[0] for p in phis])
    theory = np.cos(phis/2)**2
    max_err = np.max(np.abs(mc - theory))
    print(f"\nfringe scan max |MC - cos^2(phi/2)| = {max_err:.3e}  ->  {'PASS' if max_err < 0.02 else 'FAIL'}")

    # ---- board data: the film's P(0)-vs-phase overlay reads its measured points from here ----
    import json, sys
    bphi = np.linspace(0, 2*np.pi, 17)
    bmc = np.array([sample(mz_coherent(p), rng, 40_000)[0] for p in bphi])
    data = {'one_bs': round(float(one_bs[0]), 4),      # 1 splitter -> P(0)
            'two_bs': round(float(two_bs[0]), 4),      # 2 splitters, coherent -> P(0)
            'which':  round(float(classic_mc[0]), 4),  # which-path recorded -> P(0)
            'pts':    [[round(float(p), 4), round(float(m), 4)] for p, m in zip(bphi, bmc)],
            'max_err': round(float(max_err), 6)}
    jpath = sys.argv[1] if len(sys.argv) > 1 else __file__.rsplit('/', 1)[0] + '/sim.json'
    json.dump(data, open(jpath, 'w'))
    print(f"json   -> {jpath}")

    # ---- figure (publication-clean) ----
    plt.rcParams.update({'font.size': 12, 'axes.linewidth': 1.0,
                         'figure.dpi': 120, 'savefig.dpi': 200})
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(10.5, 4.3))

    labels = ['1 splitter', '2 splitters\n(coherent)', 'which-path\n(classical)']
    p0 = [one_bs[0], two_bs[0], classic_mc[0]]
    p1 = [one_bs[1], two_bs[1], classic_mc[1]]
    x = np.arange(3); w = 0.38
    axL.bar(x-w/2, p0, w, label='P(0)', color='#0D1736')
    axL.bar(x+w/2, p1, w, label='P(1)', color='#C8912B')
    axL.set_xticks(x); axL.set_xticklabels(labels)
    axL.set_ylabel('measured probability'); axL.set_ylim(0, 1.05)
    axL.set_title('(a)  one indivisible photon, three set-ups', fontsize=12, loc='left')
    axL.legend(frameon=True, edgecolor='0.6'); axL.grid(axis='y', alpha=0.3)

    axR.plot(phis, theory, '-', color='#0f8d86', lw=2, label=r'theory $\cos^2(\varphi/2)$')
    axR.plot(phis, mc, 'o', color='#0D1736', ms=5, label='Monte-Carlo')
    axR.set_xlabel(r'phase in one arm  $\varphi$'); axR.set_ylabel('P(0)')
    axR.set_xticks([0, np.pi, 2*np.pi]); axR.set_xticklabels(['0', r'$\pi$', r'$2\pi$'])
    axR.set_ylim(-0.03, 1.05); axR.set_title('(b)  interference fringe', fontsize=12, loc='left')
    axR.legend(frameon=True, edgecolor='0.6'); axR.grid(alpha=0.3)

    for ax in (axL, axR):
        ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    fig.tight_layout()
    out = __file__.rsplit('/', 1)[0] + '/fig_mach_zehnder.png'
    fig.savefig(out, bbox_inches='tight')
    print(f"figure -> {out}")

if __name__ == '__main__':
    main()
