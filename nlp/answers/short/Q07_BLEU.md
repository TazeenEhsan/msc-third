# Q7 — BLEU (Short)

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

BLEU measures **n-gram overlap** between the candidate and the reference, multiplied by a **brevity penalty**:
$$\text{BLEU} = BP \cdot \exp\Big(\sum w_n \log p_n\Big)$$
**Accuracy fails** because there are many valid translations, it gives no partial credit, it ignores word order, and the lengths differ.

## b) Calculate the Brevity Penalty (BP) and BLEU-2 score using the given information.

**Answer:**

$$BP = e^{1 - 7/5} = e^{-0.4} = \boxed{0.670}$$
$$\text{BLEU-2} = 0.670 \times \sqrt{1.0 \times 0.75} = 0.670 \times 0.866 = \boxed{0.58}$$

![BLEU](../images/q7_bleu.png)

## c) Interpret the calculated BLEU-2 score. Explain how Modified N-gram Precision and Clipping help prevent artificially high evaluation scores.

**Answer:**

- **0.58 means moderate quality.** The words are all correct ($p_1 = 1$) and the order is good ($p_2 = 0.75$), but the candidate is **too short**: it misses "delivery" and "late", so BP lowers the score.
- **Clipping:** a candidate n-gram is counted at most as often as it appears in the reference. "the the the the" against a reference with 2 "the" scores 2/4, not 4/4.
- Higher-order n-grams punish wrong word order, and BP punishes very short outputs, so the score cannot be inflated.
