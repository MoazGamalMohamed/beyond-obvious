"""bill.py: the cost of factoring a 2048-bit number, put together from its parts. Every input is a number printed in the paper named beside it; the rest is counted here.
Inputs: C. Gidney, arXiv:2505.15917 (2025), section 3; C. Gidney and M. Ekera, Quantum 5, 433 (2021); P. Webster et al., arXiv:2602.11457 (2026), table VI and section on factoring; M. Cain et al., arXiv:2603.28627 (2026); D. Pappalardo et al., arXiv:2610.37839 (2026)."""
import json
IN = dict(toffoli=6.5e9, tries=9.2, cold=1280, hot=131, work=7 * 18, cold_size=430, d=25, cycle=1e-6, hours_per_try=12.07, eps=1e-15, p_grow=1e-7, factories=6, rounds_per_state=150, states_per_toffoli=8)
#         year, qubits, hours, cycle (s), what it assumes
PAPERS = {'2019': (2.0e7, 8, 1e-6, 'surface code'), '2025': (9.0e5, 119, 1e-6, 'surface code'), '2026a': (9.4e4, 730, 1e-6, 'other codes, longer links'), '2026b': (3.81e5, 24, 1e-6, 'other codes, longer links'), '2026c': (1.02e5, 97 * 24, 1e-3, 'atoms, slow rounds'), '2026d': (2.2593e4, 3.14 * 24, 1e-6, 'cat qubits, no bit flips')}


def bill(**new):
    I = {**IN, **new}; size = 2 * (I['d'] + 1) ** 2; o = {'size': size, 'cold': I['cold'] * I['cold_size'], 'hot': I['hot'] * size, 'work': I['work'] * size}; o['qubits'] = o['cold'] + o['hot'] + o['work']; o['logical'] = I['cold'] + I['hot'] + I['work']
    o['same_size'] = o['logical'] * size                                       # if the resting qubits were kept in ordinary boards
    o['period'] = I['rounds_per_state'] / I['factories'] * I['cycle']; o['states_days'] = I['toffoli'] * o['period'] / 86400                # one Toffoli state every 25 microseconds
    o['eps_toffoli'] = 28 * I['p_grow'] ** 2; o['bad_states'] = o['eps_toffoli'] * I['toffoli']; o['T_states'] = I['states_per_toffoli'] * I['toffoli']
    o['qubit_rounds'] = o['logical'] * I['hours_per_try'] * 3600 / I['cycle']; o['good'] = (1 - I['eps']) ** o['qubit_rounds']; o['days'] = I['tries'] * I['hours_per_try'] / 24 / o['good']; return o


def papers(): return {k: [q, h, c, w, q * h, q * h * 3600 / c] for k, (q, h, c, w) in PAPERS.items()}


if __name__ == '__main__':                                                     # bill.py [OUT.json]
    import sys; R = {'bill': bill(), 'papers': papers(), 'inputs': IN}; print(json.dumps(R['bill'], indent=1)); [print(k, '%.3g qubits  %.4g h  %.3g qubit-hours  %.3g qubit-rounds' % (v[0], v[1], v[4], v[5]), v[3]) for k, v in R['papers'].items()]
    if len(sys.argv) > 1: json.dump(R, open(sys.argv[1], 'w'))
