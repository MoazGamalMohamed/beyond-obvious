"""cards.py: the papers that Lecture 31 shows. OUT.json = argument. PDFs lie in $PDFS.
Free papers (CC BY 4.0), of which figures are shown: Lu et al. (arXiv:2309.17436, Nature 2024) and Lu et al. (arXiv:2408.10203, Nature 2025). The others: title and reference set in type."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine')); from cards import *

quote('parT', 12, 'Nature 622, 74', '2023', '', 'Heonjoon Park, Jiaqi Cai, Eric Anderson and others', 'Observation of fractionally quantized anomalous Hall effect', ['fractionally quantized'])
quote('redT', 12, 'Physical Review B 108, 085117', '2023', '', 'Aidan P. Reddy, Faisal Alsallom, Yang Zhang, Trithep Devakul, Liang Fu', r'Fractional quantum anomalous Hall states in twisted bilayer MoTe\textsubscript{2} and WSe\textsubscript{2}', ['twisted bilayer'])
quote('luT', 12, 'Nature 626, 759', '2024', '', 'Zhengguang Lu, Tonghang Han, Yuxuan Yao and others', 'Fractional quantum anomalous Hall effect in multilayer graphene', ['multilayer graphene'])
quote('kanT', 12, 'Nature 628, 522', '2024', '', 'Kaifei Kang, Bowen Shen, Yichen Qiu and others', r'Evidence of the fractional quantum spin Hall effect in moir\'e MoTe\textsubscript{2}', ['fractional quantum spin Hall effect'])
quote('extT', 12, 'Nature 637, 1090', '2025', '', 'Zhengguang Lu, Tonghang Han, Yuxuan Yao and others', r'Extended quantum anomalous Hall states in graphene/hBN moir\'e superlattices', ['Extended quantum anomalous Hall states'])
quote('xuT', 12, 'Science', '2026', '', 'Fan Xu, Zheng Sun, Jiayi Li and others', 'Signatures of superconductivity near reentrant and fractional quantum anomalous Hall insulators', ['Signatures of superconductivity'])
cut('luF', '2309.17436.pdf', 7, (.600, .298, .885, .462), [], 500, [(0, 0, .09, .09), (0, .1, .026, 1), (.72, .925, 1, 1), (.94, .85, 1, 1)])                       # Fig. 3c: the plateaus of the Hall resistance at zero field
cut('exF', '2408.10203.pdf', 6, (.385, .265, .640, .390), [], 500, [(0, 0, 1, .15), (0, .1, .1, .19), (.978, 0, 1, 1)])                       # Fig. 2d: the Hall resistance when the sample is cooled
finish()
