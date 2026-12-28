# Lecture 26: how the model answers a question: fine-tuning (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about an hour on four cores
    python run_all.py out stored     no training: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card. The training needs the model of Lecture 24
(`MODEL=.../big.pt`, made by `../L24/run_all.py`) and its letters (`WIKI=folder` with `letters.npy`); without them the stored
`results/t26big.json` is used. For the PDF also XeLaTeX.

## What each file does, and what to change

| file | what it does | what you can change |
|---|---|---|
| sim/tune.py | finds the nouns in the text (the word, the word with ال, and its dual by the rule all present), keeps 200 for the test and 100 for validation (the learning rate), invents 12 words; then trains the Lecture 24 model on questions with answers in several ways from the same weights: prompt only (k = 0, 1, 3 solved examples), full (loss on the answer letters only), all letters, replay (half of each batch is Wikipedia text), LoRA r = 1, 4, 16, full with n = 30 and n = 300 training nouns; counts exact answers (greedy decoding) and computes the loss on the Wikipedia test text | STEPS (run_all), the grid of learning rates GRID, the ranks, the invented words MADE, the tasks TASK |
| sim/gpt.py | the model of Lectures 23 and 24 (the same file) | nothing |
| sim/spring.py | the harmonic approximation in two weights: old loss 1/2 D^T H D, new loss 1/2 (D - D_n)^T K (D - D_n); gradient descent on the new loss only, on both (replay), and with a constant gradient g; compares with the closed forms of the notes (theorem 3) | h_soft, h_stiff, the angle, D_n, g, the step |
| sim/pack.py | what the boards and notes need, and two checks: the LoRA count 18 d L r against the number of trained weights, and the lower bound log2(2n)/l of the loss on every letter | nothing |
| notes/figs.py | the three figures: ways (correct answers and forgetting), curves (training, with the lower bound), spring | colours, sizes |
| notes/notes.tex | the written notes with the theorems and their proofs, problems and solutions | |

## What the numbers say (stored run)

* Prompt only, k = 0, 1, 3: 0 correct of 400. The model continues the Wikipedia text.
* Full fine-tuning with the loss mask: 0.99 on the test nouns, 22 of 24 invented; loss on the test text 2.00 -> 10.53 bits per letter (uniform distribution: log2 38 = 5.25).
* Loss on every letter: 0.925, 19 of 24; its loss stops at 0.52, the lower bound log2(2n)/l = 0.51.
* Replay: 0.94, 18 of 24, loss on the test text 2.21.
* LoRA r = 1: 27 648 weights (18 d L r), 0.995, 24 of 24, loss on the test text 5.39. r = 4 and 16: more weights, not better.
* n = 30 training nouns: 0.785 on real nouns but 4 of 24 invented: the duals of the real nouns occur in the pretraining text, the rule was not learned.

The tasks and the noun rule are ours; the methods are those of Hu et al. 2022 (LoRA), Ouyang et al. 2022 (instruction tuning, replay of pretraining),
McCloskey and Cohen 1989 (catastrophic forgetting). Text: Arabic Wikipedia, dump of 1 November 2023, CC BY-SA.
