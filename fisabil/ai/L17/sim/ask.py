"""ask.py DIR VECTORS.npz OUT.json : questions to the vectors: neighbours, sums and differences, capitals, words of opposite meaning, one word with two meanings"""
import json, sys
import numpy as np
D = json.load(open(sys.argv[1] + '/vocab.json')); w = D['words']; ix = {k: i for i, k in enumerate(w)}; Z = np.load(sys.argv[2]); W = Z['W']; U = W / np.linalg.norm(W, axis=1, keepdims=True); R = {}
near = lambda v, n=6, no=(): [(w[i], round(float(s), 2)) for i, s in ((i, U[i] @ v / np.linalg.norm(v)) for i in np.argsort(-(U @ v))[:n + len(no)]) if w[i] not in no][:n]
CAP = 'القاهرة مصر;باريس فرنسا;لندن بريطانيا;برلين ألمانيا;روما إيطاليا;مدريد إسبانيا;طوكيو اليابان;موسكو روسيا;بكين الصين;بغداد العراق;دمشق سوريا;بيروت لبنان;عمان الأردن;الرياض السعودية;صنعاء اليمن;الخرطوم السودان;طرابلس ليبيا;الرباط المغرب;أنقرة تركيا;طهران إيران;أثينا اليونان;فيينا النمسا;وارسو بولندا;لشبونة البرتغال;ستوكهولم السويد;أوسلو النرويج;بروكسل بلجيكا;كابل أفغانستان;نيودلهي الهند;الدوحة قطر;مسقط عمان;أوتاوا كندا;هافانا كوبا;بودابست المجر;براغ التشيك;كييف أوكرانيا;هلسنكي فنلندا;كوبنهاغن الدنمارك;دبلن أيرلندا;جاكرتا إندونيسيا'.split(';')
CAP = [c.split() for c in CAP]; CAP = [c for c in CAP if all(x in ix for x in c) and c[0] != 'عمان' and c[1] != 'عمان']
def test(U, pairs):
    """a is to b as a2 is to ?  :  vector b - a + a2, nearest word. Counted twice: the three words of the question not allowed, and allowed"""
    r = [0, 0, 0]; n = 0
    for a, b in pairs:
        for c, d in pairs:
            if a == c: continue
            v = U[ix[a]] - U[ix[b]] + U[ix[d]]; s = U @ v; free = int(np.argmax(s)); s[[ix[a], ix[b], ix[d]]] = -9; o = np.argsort(-s)[:5]; r[0] += o[0] == ix[c]; r[1] += free == ix[c]; r[2] += ix[c] in o; n += 1
    return dict(n=n, right=r[0] / n, free=r[1] / n, five=r[2] / n)
if __name__ == '__main__':
    R['capitals'] = test(U, CAP); R['pairs'] = CAP; R['near'] = {k: near(U[ix[k]], 7, (k,)) for k in 'القهوة الشاي القمر البحر الملك ملك الطبيب سيارة الذهب الفيزياء الشمال حار بارد عين العين الأسد الحزن الثلاثاء خمسة أزرق القلب كتب جميل'.split() if k in ix}
    A = lambda a, b, c: near(U[ix[a]] - U[ix[b]] + U[ix[c]], 5, ()) if all(x in ix for x in (a, b, c)) else None
    R['sums'] = {f'{a} - {b} + {c}': A(a, b, c) for a, b, c in [x.split() for x in 'ملك رجل امرأة;الملك الرجل المرأة;الملك رجل امرأة;باريس فرنسا مصر;القاهرة مصر العراق;أب رجل امرأة;والده والد والدة;أخيه أخ أخت;ممثل رجل امرأة;ملك ذكر أنثى;الأب الرجل المرأة;ابن رجل امرأة;كبير أكبر أصغر;لاعب كرة فيلم;الأمير الرجل المرأة;زوج رجل امرأة;طوكيو اليابان إيطاليا'.split(';')]}
    print(R['capitals'], len(CAP)); [print(k, ' '.join(a for a, _ in v)) for k, v in R['near'].items()]; [print(k, v) for k, v in R['sums'].items()]; json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False)
