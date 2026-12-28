# L24 plan: sources and limits
Sources: AdamW (Loshchilov-Hutter 2019), warmup (Goyal et al. 2017; RAdam, Liu et al. 2020), cosine (SGDR, eq. 5), clipping (Pascanu et al. 2013, alg. 1), C = 6ND and 6LTd (Kaplan et al. 2020, table 1), induction heads (Olsson et al. 2022), GPT-3 compute (Brown et al. 2020, table D.1).

## Do not claim
- that the model uses exactly k letters when its loss gets below the counting model with k letters (only losses are compared; the script says so, line 217);
- that the test loss is lower than the training loss because of anything but the test text (end of the collection) being easier, "it seems";
- that the model copies (0.085 against 1/36 by chance is the beginning of copying);
- that more weights always help in general (three sizes, one amount of text; the law is Lecture 27);
- that the agreement test proves grammar (256 questions, one construction, only two endings compared).
