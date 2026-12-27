# Lecture 23: the complete GPT-style architecture
Message: whoever wants to predict the future must cover it first. After the cover everything is there: one table at both doors, floors that look back and think, and four numbers that make the small machine and the giant.
Order: puzzle (two networks, one is perfect in the exam and cannot write) - cover before the exponential, cause before effect, a page is T lessons - the way in (pieces of words, place) - the way out (who resembles this arrow, the machine in four lines, every floor can be asked) - learning and writing (first check, letter after letter, the kept past) - where the weights are (GPT-2 counted exactly, GPT-3) - what is left: weights by lot.
Debt paid: how to cover the future (L22). Open: who teaches the machine (L24).

## Sources, with the exact part
- Vaswani et al. 2017 (1706.03762), section 3.2.3, third item: masking out (setting to minus infinity) all values in the input of the softmax; section 3.4: one matrix for embedding and output.
- Radford et al. 2019 (GPT-2), section 2.2 and 2.3: byte pair encoding on bytes, 50,257 pieces, context 1024, layer normalization moved to the input of each part. Text: web pages with other languages filtered.
- Gage 1994; Sennrich, Haddow, Birch 2016 (1508.07909): gluing the most frequent pair.
- Press, Wolf 2017 (1608.05859): the same table at both doors.
- Brown et al. 2020 (2005.14165), table 2.1: 96 layers, 12288, 96 heads, 175 billion; context 2048.
- nostalgebraist 2020 (logit lens); Belrose et al. 2023 (2303.08112).
- Devlin et al. 2018 (1810.04805): reads both sides, hides a word in the middle.
- Su et al. 2021 (2104.09864): turning clocks inside the look.
- OpenAI, 30 Nov 2022: ChatGPT is fine-tuned from a model in the GPT-3.5 series. Its size is not published.

## Do not claim
- a network without the cover learns nothing: at the last place, where the answer is not on the page, it learns a little.
- covering after the softmax can never work: with a second division it is the same on paper, but not in the numbers of a computer.
- the pieces are prefixes and roots: "والم" is a piece. The trick counts, it does not understand.
- Arabic always costs four times as much: 34 against 9 is one sentence and the table of GPT-2. Newer tables are fairer.
- the kept past makes writing free: the new arrow still asks all the past.
- today's models are GPT-2 made larger: places, levelling and the thinking part have changed; the skeleton has not.
- how many weights ChatGPT has.
