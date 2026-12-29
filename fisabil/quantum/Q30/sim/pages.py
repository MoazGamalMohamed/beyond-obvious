"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the program's results and the measured numbers of the papers.
measured.json: google19 = Arute et al., Nature 574, 505 (2019) with its supplement arXiv:1910.11333 (score 2.24(21) x 10^-3, 1113 gates on one qubit, 430 on two; the estimate of 10,000 years);
replies = [year, seconds for the same job on ordinary machines]: the estimate of 2019; Pan, Chen, Zhang, PRL 129, 090502 (2022), arXiv:2111.03011 of November 2021 (15 hours, 512 GPUs); Zhao et al., arXiv:2406.18889 (86.4 s, 1432 GPUs);
google24 = Morvan et al., Nature 634, 328 (2024), arXiv:2304.11119, Table I; echo = Nature 646, 825 (2025) and the reply of Bermejo and Cerezo, arXiv:2612.17283 (28 qubits in the core, less than ten minutes on four threads, correlation about 0.88 for the core of 30);
ibm = Martiel et al., arXiv:2607.25941 (first version: 70 qubits, 468 T gates; present version: 64 qubits in a ring, F2 >= 0.349) and the reply of Manabe, Gu, Pan, arXiv:2608.13110 (256 GPUs, 37.3 minutes);
peaked = Gharibyan et al., arXiv:2510.25838 and the reply of Kremer and Dupuis, arXiv:2604.21908 (4059 s, one GPU); random = Liu et al., Nature 640, 343 (2025), arXiv:2503.20498."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    A = json.load(open(f'{sys.argv[1]}/advantage.json')); S = A['speckle']
    R = {'speckle': S, 'depth': A['depth'], 'noise': A['noise'], 'shots30': A['shots'], 'cut': A['cut'], 'wall': A['wall'], 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R.update(scan=[[0, 0], [1, 0]], stray={'angle': 0, 'E0': 0}, qaoa={'edges': [[0, 1]]})     # small examples that the drawings of earlier lectures need
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448}, show={'ways': [[], []]}, perfect={}, circuit={}, ising={}, steps={}, echo={}, hubbard={}, memory=[], ions={})
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
