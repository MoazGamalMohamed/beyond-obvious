# -*- coding: utf-8 -*-
"""CALIMA-EGY (CAMeL BERT-egy) proposals for a word in context — used when a script has a word not yet in eg_lexicon."""
_B = {}
def propose(word, sentence):
    from camel_tools.disambig.bert import BERTUnfactoredDisambiguator
    from camel_tools.tokenizers.word import simple_word_tokenize
    if "b" not in _B:
        _B["b"] = BERTUnfactoredDisambiguator.pretrained("egy", use_gpu=False)
    for d in _B["b"].disambiguate(simple_word_tokenize(sentence)):
        if d.word == word:
            return [(a.analysis.get("diac"), a.analysis.get("gloss")) for a in d.analyses[:4]]
    return []
