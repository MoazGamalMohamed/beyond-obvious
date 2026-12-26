"""cards.py OUT.json : the cuttings shown on the board of Lecture 1 (card.js).
Yang et al. 2026 (arXiv, CC BY 4.0): the exact part of a PDF page. All other papers are not free to copy: a few words set in type with the full reference.
Klitzing's Nobel lecture (1985), figure 10: his measured points, read off the printed figure (data/plateau_points.json) and drawn again by us. The marked words are the ones the lecture talks about.
The pictures are not kept in the repository; put the PDF of Yang et al. in $PDFS and run this again."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine')); from cards import *

quote('kl80', 11.2, 'Physical Review Letters 45, 494', '11 August 1980', 'New Method for High-Accuracy Determination of the Fine-Structure Constant Based on Quantized Hall Resistance', 'K. v.\\,Klitzing, G. Dorda, and M. Pepper',
      '\\ldots\\ has fixed values \\ldots\\ and is insensitive to the geometry of the device.', ['fixed values', 'insensitive to the geometry of the device']); fit('kl80', 1536 / 803)
quote('graph', 13, 'Nature Nanotechnology 10, 965', '2015', 'Quantum Hall resistance standard in graphene devices under relaxed experimental conditions', 'R. Ribeiro-Palau \\emph{et al.}',
      '\\ldots\\ graphene and GaAs/AlGaAs with an ultimate relative uncertainty of $8.2\\times10^{-11}$.', ['graphene and GaAs/AlGaAs', 'ultimate relative uncertainty of'], wide=.17); fit('graph', 1536 / 654)
quote('deaver', 12.4, 'Physical Review Letters 7, 43', 'July 1961', 'Experimental Evidence for Quantized Flux in Superconducting Cylinders', 'Bascom S. Deaver, Jr., and William M. Fairbank, Stanford University',
      'The quantized unit we find experimentally is not $hc/e$, but $hc/2e$ within experimental error.', ['but hc/2e'])
quote('doll', 12.4, 'Physical Review Letters 7, 51', 'July 1961', 'Experimental Proof of Magnetic Flux Quantization in a Superconducting Ring', 'R. Doll and M. N\\"abauer, Bayerische Akademie der Wissenschaften',
      '\\ldots\\ the trapped magnetic flux is quantized, in units of about 40\\% of $hc/e$.', ['about 40% of hc/e']); fit('doll', 1465 / 575)
quote('file', 13.6, 'Physical Review Letters 10, 93', '1963', 'Observation of Persistent Current in a Superconducting Solenoid', 'J. File and R. G. Mills, Plasma Physics Laboratory, Princeton University',
      '{\\normalsize Table I, one row, and the length of each run}\\\\[1mm]\\large\\begin{tabular}{@{}lcc@{}}\\hline & Run one & Run two\\\\ Length of the run & 21 days & 37 days\\\\ Time constant (yr) & 144,500 $\\pm$ 16,300 & 119,450 $\\pm$ 8,700\\\\ \\hline\\end{tabular}', ['37 days', '144,500', '119,450'])
short('nobel', 17, r"``Up to 1980 nobody expected \dots\ an effect \dots\\ \dots\ not affected by irregularities \dots''", ['nobody expected', 'not affected by irregularities']); fit('nobel', 2470 / 386)


def plateau():                                                              # the Hall resistance of two samples round the plateau h/4e^2; the axes lie where the lecture draws its rings
    from scipy.interpolate import PchipInterpolator as curve; import numpy as np
    plt = plots(); P = data('plateau_points'); W, H = 1490, 1626; f = plt.figure(figsize=(W / 100, H / 100)); ax = f.add_axes([225 / W, 1 - 1253 / H, 1220 / W, 1236 / H]); blue, orange, grey = '#0b5fa5', '#c4470f', '#3c454d'
    ax.plot([.9747, 1.0184], [6453.2, 6453.2], color=grey, lw=9, solid_capstyle='butt', zorder=1); ax.text(1.0201, 6453.2, r'$\frac{h}{4e^2}$', fontsize=58, va='center', color=grey)
    G = dict(wide=[(.9763, 6450.39), (.9803, 6451.41), (.9842, 6452.25), (.9882, 6452.73), (.9921, 6453.04), (.9961, 6453.16), (1.0001, 6453.2), (1.0079, 6453.2), (1.0118, 6453.12), (1.0158, 6452.69), (1.0198, 6451.26), (1.0216, 6450.1)],
             long=[(.9813, 6454.5), (.9816, 6454.01), (.9842, 6453.48), (.987, 6453.29), (.99, 6453.215), (.994, 6453.2), (1.0106, 6453.2), (1.0135, 6453.14), (1.0159, 6453.06), (1.0184, 6452.87), (1.021, 6452.33), (1.0236, 6450.97), (1.0255, 6449.6)])       # smooth lines that guide the eye
    for k, c, m, ls, mf in (('wide', blue, 'o', (0, (4, 3)), 'white'), ('long', orange, 'D', '-', orange)):
        x, y = np.array(G[k]).T; g = np.linspace(x[0], x[-1], 600); ax.plot(g, curve(x, y)(g), color=c, ls=ls, lw=3.6, zorder=2); ax.plot([v[0] for v in P[k]], [v[1] for v in P[k]], m, color=c, mfc=mf, mec=c, mew=3.4, ms=15 if m == 'o' else 11, zorder=3)
    ax.text(1.0, 6451.57, r'$B = 13.9\ \mathrm{T},\quad T = 1.8\ \mathrm{K}$', fontsize=38, ha='center', va='center')
    for y, k, c, m, ls, mf in ((6450.98, r'$L = 260,\ w = 400\ \mu\mathrm{m}$', blue, 'o', (0, (4, 3)), 'white'), (6450.48, r'$L = 1000,\ w = 40\ \mu\mathrm{m}$', orange, 'D', '-', orange)):
        ax.plot([.9862, .9942], [y, y], color=c, ls=ls, lw=3.6); ax.plot([.9902], [y], m, color=c, mfc=mf, mec=c, mew=3.4, ms=15 if m == 'o' else 11); ax.text(.9955, y, k, fontsize=37, va='center', color=c)
    ax.set(xlim=(.98 - 140 / 22175, .98 + 1080 / 22175), ylim=(6450, 6450 + 1236 / 290.75), xticks=[.98, .99, 1.0, 1.01, 1.02], yticks=[6450, 6451, 6452, 6453, 6454]); ax.tick_params(labelsize=38, pad=12, length=14, width=2.4)
    for v in ax.spines.values(): v.set_linewidth(2.6)
    ax.set_xlabel(r'gate voltage $V_g$ (V)', fontsize=42, labelpad=14); ax.set_ylabel(r'Hall resistance $R_{xy}$ ($\Omega$)', fontsize=42, labelpad=8); f.text(.985, .012, 'measured points read off the printed figure and drawn again', fontsize=25, ha='right', color='#5b6470'); drawn('fig10', f)


plateau()
cut('yang', 'yang2026.pdf', 5, (.06, .30, .512, .722), [[.585, .455, .965, .545]])
finish()
