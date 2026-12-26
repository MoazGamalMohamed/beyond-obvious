"""cards.py OUT.json : the cuttings shown on the board of Lecture 2 (card.js).
Sunami et al. 2023 (accepted manuscript, Oxford repository, CC BY): the exact parts of a PDF page. The other papers are not free to copy: a few words or a formula, set in type with the full reference.
Kosterlitz's Nobel lecture (2016, printed pages 89, 92, 93, 94): short quotations; the measured points of its figure 3 are read off (data/jump_points.json) and drawn again by us. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the PDF of Sunami et al. in $PDFS and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

SU = 'l2/sunami_ora.pdf'
short('strange', 13, r"``\dots\ seemed very strange \dots\\ \dots\ increase continuously from zero \dots''", ['seemed very strange', 'increase continuously from zero']); fit('strange', 1359 / 224)
short('berez', 16.5, r"``\dots\ similar ideas had been proposed a bit earlier\\by Berezinskii \dots''", ['similar ideas had been proposed a bit earlier', 'Berezinskii']); fit('berez', 1359 / 165)
short('before', 13, r"``\dots\ obtained and plotted before the authors\\were aware of our theoretical prediction.''", ['obtained and plotted before the authors', 'were aware of our theoretical prediction']); fit('before', 1359 / 224)
short('either', 10.4, r"``\dots\ either the experiment is wrong\\or the whole theory is wrong.''", ['either the experiment is wrong', 'or the whole theory is wrong']); fit('either', 1359 / 379)
short('free', 15.2, r"$\Delta F=\Delta E-T\Delta S=k_BT\,(\pi K_0(T)-2)\,\ln(L/a)$\\[4mm]$\Delta S=k_B\ln(L^2/a^2)$"); out['free']['mark'] += [[.045, .10, .826, .47], [.045, .55, .375, .92]]; fit('free', 1359 / 341)


def jump():                                                                 # the superfluid density of helium films just below the transition, against the transition temperature
    plt = plots(); P = data('jump_points'); f = plt.figure(figsize=(11.74, 9.18)); ax = f.add_axes([.118, .125, .862, .855]); blue, orange, grey = '#0b5fa5', '#c4470f', '#3c454d'; J = 2 * (6.6465e-27) ** 2 * 1.380649e-23 / (3.14159265 * 1.054572e-34 ** 2) * 1e8     # 2 m^2 k_B / (pi hbar^2) in 1e-9 g cm^-2 K^-1
    ax.plot([0, 2.2], [0, 2.2 * J], color=grey, lw=3, zorder=1); ax.text(2.13, 2.25, 'Kosterlitz and Thouless:\nno adjustable number', fontsize=28, color=grey, linespacing=1.35, ha='right'); ax.annotate('', (1.94, 6.68), (1.94, 3.55), arrowprops=dict(arrowstyle='-|>', color=grey, lw=2.2, mutation_scale=24), zorder=1)
    o = P['osc_c'] + P['osc_t']; t = P['rudnick'] + P['hallock'] + P['mochel']; ax.plot([v[0] for v in t], [v[1] for v in t], 'o', color=blue, mfc='white', mew=2.6, ms=11, zorder=2); ax.plot([v[0] for v in o], [v[1] for v in o], 'o', color=orange, mec='white', mew=.8, ms=12, zorder=3)
    ax.plot([.10], [7.35], 'o', color=orange, ms=12); ax.text(.16, 7.35, 'oscillating film (Bishop, Reppy)', fontsize=28, va='center', color=orange); ax.plot([.10], [6.7], 'o', color=blue, mfc='white', mew=2.6, ms=11); ax.text(.16, 6.7, 'third sound (three groups)', fontsize=28, va='center', color=blue)
    ax.set(xlim=(0, 2.2), ylim=(0, 8), xticks=[0, .5, 1, 1.5, 2], yticks=[0, 2, 4, 6, 8]); ax.tick_params(labelsize=28, pad=9, length=11, width=1.8); ax.set_xlabel(r'transition temperature $T_c$ (K)', fontsize=30, labelpad=6); ax.set_ylabel(r'superfluid density at $T_c$ ($10^{-9}\ \mathrm{g\,cm^{-2}}$)', fontsize=29, labelpad=10)
    ax.text(2.17, .22, 'points read off the printed figure and drawn again', fontsize=20, ha='right', color='#5b6470'); drawn('fig3', f)


jump()
quote('mw', 12, 'Physical Review Letters 17, 1133', '1966', 'Absence of Ferromagnetism or Antiferromagnetism in One- or Two-Dimensional Isotropic Heisenberg Models', 'N. D. Mermin and H. Wagner',
      '\\ldots\\ at any nonzero temperature \\ldots\\ can be neither ferromagnetic nor antiferromagnetic.', ['any nonzero temperature', 'can be neither ferromagnetic nor antiferromagnetic']); fit('mw', 1536 / 735)
quote('kt', 13, 'J. Phys. C: Solid State Physics 6, 1181', '1973', 'Ordering, metastability and phase transitions in two-dimensional systems', 'J. M. Kosterlitz and D. J. Thouless',
      '\\ldots\\ called topological order \\ldots\\ no long-range order of the conventional type exists.', ['topological order', 'no long-range order of the conventional type exists']); fit('kt', 1536 / 654)
quote('ktnot', 13, 'J. Phys. C: Solid State Physics 6, 1181', '1973', 'Ordering, metastability and phase transitions in two-dimensional systems', 'J. M. Kosterlitz and D. J. Thouless',
      'This type of phase transition cannot occur in a superconductor nor in a Heisenberg ferromagnet.', ['cannot occur in a superconductor', 'nor in a Heisenberg ferromagnet'])
quote('br', 13, 'Physical Review Letters 40, 1727', '26 June 1978', 'Study of the Superfluid Transition in Two-Dimensional $^4$He Films', 'D. J. Bishop and J. D. Reppy, Cornell University',
      '\\ldots\\ the jump in the superfluid density \\ldots\\\\ $\\rho_s(T_c^-)=8\\pi k_B(m/h)^2T_c$, is in good agreement with estimates from experiment.', ['jump in the superfluid density', 'in good agreement with']); fit('br', 1536 / 735)
cut('split', SU, 14, (.176, .196, .50, .2295), [], 600)
cut('apart', SU, 14, (.563, .362, .79, .522), [], 600)
cut('fringe', SU, 14, (.57, .196, .80, .298), [[.695, .145, .985, .995]], 600)
finish()
