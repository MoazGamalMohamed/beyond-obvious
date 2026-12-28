"""pack.py RESULTS OUT.json : what the boards and the notes of Lecture 26 need, read from t26big.json (sim/tune.py) and spring.json (sim/spring.py).
For every way: test = correct answers on the 200 test nouns, mean of the two kinds of questions (dual, definite article);
made = correct answers on the 12 invented words, two questions each, out of 24; bits = loss on the Wikipedia test text (bits per letter); learn = number of trained weights.
Checks printed and stored: the LoRA count 18 d L r against the number of trained weights; the lower bound of the loss on every letter (entropy of the random choices)."""
import json, math, sys
T = json.load(open(f'{sys.argv[1]}/t26big.json')); S = json.load(open(f'{sys.argv[1]}/spring.json')); W = T['ways']
d, L, V, n_train = 256, 6, 38, T['nouns'] - 300                       # width and layers of the Lecture 24 model; 38 signs; training nouns = nouns minus 200 test and 100 dev
r3 = lambda v: round(float(v), 4)


def way(k):
    w = W[k]; made = round(12 * (w['مثنى made'] + w['معرفة made']))
    return dict(test=r3((w['مثنى test'] + w['معرفة test']) / 2), dual=r3(w['مثنى test']), art=r3(w['معرفة test']), made=made, bits=r3(w['bits']), learn=w['learn'],
                lr=w.get('lr'), curve=[float('%.4g' % c) for c in w.get('curve', [])], dual_text=w.get('مثنى made text', [])[:6], art_text=w.get('معرفة made text', [])[:6])


O = dict(nouns=T['nouns'], lessons=n_train, test_n=200, dev_n=100, made_words=['زرمبوق', 'قلنفيس', 'شمطور', 'برغلة', 'دنكوش', 'طفرسة', 'نمزيك', 'خربوط', 'سلطفة', 'كمحور', 'جلنبوس', 'فرطوم'],
         weights=T['weights'], steps=T['steps'], base_bits=r3(T['base_bits']), blind=r3(math.log2(V)), d=d, L=L,
         ways={k: way(k) for k in W}, spring={k: S[k] for k in ('lesson', 'replay', 'hooke')} | dict(H=S['H'], Dn=S['Dn'], g=S['g'], h_soft=S['h_soft'], h_stiff=S['h_stiff'], angle_deg=S['angle_deg']))
# check 1: trained weights in LoRA = 18 d L r (q, k, v, o: 2 d r each; the two feed-forward matrices d x 4d and 4d x d: 5 d r each)
O['lora_check'] = {r: dict(formula=18 * d * L * int(r), measured=W[f'lora {r}']['learn']) for r in ('1', '4', '16')}
# check 2: with the loss on every letter, the noun (one of n_train) and the kind of question (one of 2) are random: no model can go below log2(2 n_train) bits per pair.
# letters per pair: «مثنى » or «معرفة » (5 or 6), the noun (mean length of the 12 test words shown), « هو » (4), the answer (noun + 2 letters on average), «. » (2)
m = sum(map(len, T['test_words'])) / len(T['test_words']); per_pair = 5.5 + m + 4 + (m + 2) + 2
O['floor'] = dict(bits_per_pair=r3(math.log2(2 * n_train)), letters_per_pair=r3(per_pair), floor=r3(math.log2(2 * n_train) / per_pair), seen=r3(sum(W['all']['curve'][-8:]) / 8), mean_noun=r3(m))
json.dump(O, open(sys.argv[2], 'w'), ensure_ascii=False)
for k, v in O['ways'].items(): print(f"{k:8s} test {v['test']:.3f}  made {v['made']:2d}/24  bits {v['bits']:.2f}  learn {v['learn']}")
print('LoRA count 18 d L r:', O['lora_check']); print('lower bound of the loss on every letter:', O['floor'])
assert all(v['formula'] == v['measured'] for v in O['lora_check'].values())
