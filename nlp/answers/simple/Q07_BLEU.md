# Q7: BLEU Score

> **Draw in the exam?** **Skip.** Show your calculation steps clearly instead.

**Scenario:** A company develops an automatic translation system. Management wants to evaluate the quality of generated sentences by comparing them with human-written reference translations.

- **Reference:** "The delivery rider reached the shop late."
- **Candidate:** "The rider reached the shop."

Given: reference length $r = 7$, candidate length $c = 5$, unigram precision $p_1 = 1.0$, bigram precision $p_2 = 0.75$.

Use: $BP = e^{(1 - r/c)}$ and $\text{BLEU-2} = BP \times \sqrt{p_1 \times p_2}$

---

## a) Explain BLEU (Bilingual Evaluation Understudy) and why Accuracy alone is not suitable for evaluating generated sentences.

### Ans

**BLEU** is a metric for checking the quality of machine-generated text, mainly translation. It compares the generated sentence (**candidate**) with a human-written sentence (**reference**) and counts how many **n-grams** (word groups) match. It also gives a penalty if the candidate is too short. The score is from **0 to 1**, and higher is better.

**Why accuracy alone is not suitable:**
1. **Many correct answers:** "I eat rice" and "I am eating rice" can both be correct, but accuracy accepts only an exact match.
2. **No partial credit:** one wrong word can make the whole sentence count as wrong.
3. **Different lengths:** the candidate and reference may have different numbers of words, so word-by-word comparison is difficult.
4. **Word order:** simple word matching does not check whether the words are in a sensible order. BLEU checks this with bigrams and longer n-grams.

### Explanation / exam prep

- **Unigram** = 1 word ("rider"). **Bigram** = 2 words together ("rider reached").
- **Memory trick:** BLEU = **matching words** × **length penalty**.
- No diagram is needed for this part.

---

## b) Calculate the Brevity Penalty (BP) and BLEU-2 score using the given information.

### Ans

**Brevity Penalty** (the candidate is shorter than the reference, 5 < 7, so the penalty applies):

$$BP = e^{(1 - r/c)} = e^{(1 - 7/5)} = e^{-0.4} = \mathbf{0.670}$$

**BLEU-2:**

$$\text{BLEU-2} = BP \times \sqrt{p_1 \times p_2}$$
$$= 0.670 \times \sqrt{1.0 \times 0.75}$$
$$= 0.670 \times 0.866 = \mathbf{0.58}$$

### Explanation / exam prep

**Where the given precisions come from:**

| Type | Candidate n-grams | Matches |
|---|---|---|
| Unigram | The, rider, reached, the, shop | 5 of 5 = **1.0** |
| Bigram | the rider ✗, rider reached ✓, reached the ✓, the shop ✓ | 3 of 4 = **0.75** |

"the rider" does not match because the reference says "the **delivery** rider".

- **Common mistake:** using $c/r$ instead of $r/c$. It is **reference ÷ candidate** = 7/5 = 1.4.
- If the candidate is longer than the reference, BP = 1 (no penalty).

![BLEU n-gram matching](../images/q7_bleu.png)

---

## c) Interpret the calculated BLEU-2 score. Explain how Modified N-gram Precision and Clipping help prevent artificially high evaluation scores.

### Ans

**Interpretation of BLEU-2 = 0.58:** The translation is **moderately good**.
- All of its words are correct ($p_1 = 1.0$).
- Its word order is mostly correct ($p_2 = 0.75$).
- But it is too short. It missed "**delivery**" and "**late**", so the brevity penalty reduced the score from 0.87 to 0.58.

**Modified n-gram precision and clipping:** Normal precision can be cheated by repeating a common word.

**Example:**
- Reference: "the cat is on the mat"
- Candidate: "the the the the the the"
- Normal precision = 6/6 = **1.0**, which is wrongly perfect.

**Clipping** means a word is counted **only as many times as it appears in the reference**. "the" appears 2 times in the reference, so:

$$\text{Modified precision} = \frac{2}{6} = \mathbf{0.33}$$

So repeated words cannot give a falsely high score. Bigrams also check the word order, and the brevity penalty stops very short sentences from getting a high score.

### Explanation / exam prep

- **Three cheats and what stops them:**

| Cheat | Stopped by |
|---|---|
| Repeating the same word | Clipping |
| Right words in the wrong order | Bigrams and longer n-grams |
| Very short output | Brevity penalty |

- The "the the the" example is the standard textbook example. Memorise it.

![Brevity penalty curve](../images/q7_brevity_penalty.png)
