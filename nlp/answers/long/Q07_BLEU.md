# Question 7 — BLEU Score Evaluation

## Question

A company develops an automatic translation system. Management wants to evaluate the quality of generated sentences by comparing them with human-written reference translations.

- **Reference:** "The delivery rider reached the shop late."
- **Candidate:** "The rider reached the shop."

Given: reference length $r = 7$, candidate length $c = 5$, unigram precision $p_1 = 1.0$, bigram precision $p_2 = 0.75$.

Use the following formulas:
$$BP = e^{(1 - r/c)} \qquad \text{BLEU-2} = BP \times \sqrt{p_1 \times p_2}$$

---

## a) Explain BLEU (Bilingual Evaluation Understudy) and why Accuracy alone is not suitable for evaluating generated sentences.

**Answer:**

**BLEU (Bilingual Evaluation Understudy)** is an automatic metric for generated text (machine translation, summarisation). It measures **how many n-grams of the candidate also appear in human reference translation(s)**, then penalises outputs that are too short:

$$\text{BLEU} = BP \times \exp\Big(\sum_{n=1}^{N} w_n \log p_n\Big) \quad (\text{geometric mean of } p_1 \dots p_N,\ w_n = 1/N)$$

- $p_n$ = **modified (clipped) n-gram precision**
- $BP$ = **brevity penalty**
- The score ranges from 0 to 1; higher means closer to the human reference.

**Why accuracy alone is not suitable:**
1. **Many correct answers:** a sentence can be translated correctly in many ways ("I eat rice" / "I am eating rice"). Exact-match accuracy would mark valid paraphrases as 0.
2. **No partial credit:** accuracy is all-or-nothing. A translation with one wrong word scores the same as complete nonsense.
3. **Word order and fluency:** word-by-word accuracy ignores whether the words appear in a sensible order. BLEU's bigrams, trigrams and so on capture local order.
4. **Length mismatch:** the candidate and reference can differ in length, so position-by-position comparison is undefined.

BLEU gives **graded, order-aware partial credit** that correlates reasonably well with human judgement.

---

## b) Calculate the Brevity Penalty (BP) and BLEU-2 score using the given information.

**Answer:**

![BLEU n-gram matching](../images/q7_bleu.png)

**Checking the given precisions:**
- Unigrams in the candidate: The, rider, reached, the, shop → all appear in the reference → $p_1 = 5/5 = 1.0$
- Bigrams: *the rider* ✗, *rider reached* ✓, *reached the* ✓, *the shop* ✓ → $p_2 = 3/4 = 0.75$

**Brevity penalty** ($c = 5 < r = 7$, so the penalty applies):

$$BP = e^{(1 - r/c)} = e^{(1 - 7/5)} = e^{-0.4} = \boxed{0.6703}$$

**BLEU-2:**

$$\text{BLEU-2} = BP \times \sqrt{p_1 \times p_2} = 0.6703 \times \sqrt{1.0 \times 0.75} = 0.6703 \times 0.8660 = \boxed{0.5805 \approx 0.58}$$

![Brevity penalty curve](../images/q7_brevity_penalty.png)

---

## c) Interpret the calculated BLEU-2 score. Explain how Modified N-gram Precision and Clipping help prevent artificially high evaluation scores.

**Answer:**

**Interpreting BLEU-2 = 0.58 (58%):**
- The candidate has **perfect word choice** ($p_1 = 1.0$): every word it uses is correct.
- It has **good local word order** ($p_2 = 0.75$).
- The score is pulled down mainly by the **brevity penalty (0.67)**. The candidate **left out** "delivery" and "late", so it is **incomplete**: the key information that the rider was *late* is missing.
- Without BP the score would be 0.866. The roughly 33% drop shows that BLEU correctly punishes a translation that is precise but drops content.
- Overall this is a **moderately good** translation: fluent and accurate, but missing information.

**Modified n-gram precision and clipping:**
Plain precision can be cheated. Example: reference = "the cat is on the mat", candidate = "the the the the the the".
- Plain unigram precision = 6/6 = **1.0** ✗ (artificially perfect)

**Clipping:** each candidate n-gram is counted **at most as many times as it appears in the reference**:

$$p_n = \frac{\sum \min\big(\text{Count}_{cand}(\text{ngram}),\ \text{MaxCount}_{ref}(\text{ngram})\big)}{\sum \text{Count}_{cand}(\text{ngram})}$$

- "the" appears 2 times in the reference, so the clipped count is 2. Modified $p_1 = 2/6 = 0.33$ ✓

**Why it prevents inflated scores:**
- **Clipping** stops repeated words from earning credit more than once, so word-repetition spam is penalised.
- **Higher-order n-grams** ($p_2, p_3, p_4$) penalise a bag of correct words in the wrong order.
- **The brevity penalty** stops a very short candidate (e.g. just "The") from getting high precision. Precision alone rewards saying very little, and BP corrects for that.

Together these force a high BLEU to require the **right words, in the right amount, in the right order, at the right length**.
