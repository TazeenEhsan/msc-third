# Question 12 — Naive Bayes Complaint Classification

## Question

A telecommunications company receives thousands of customer complaints daily. The company wants to develop an NLP-based system to automatically classify incoming complaints as either Urgent or General so that critical customer issues can be handled quickly.

A customer submits the following complaint: **"My account is blocked today."**

The company has developed a Naive Bayes classification model using the following probabilities:

| Probability | Urgent | General |
|---|---|---|
| Prior Probability | 0.40 | 0.60 |
| P(account \| Class) | 0.70 | 0.50 |
| P(blocked \| Class) | 0.80 | 0.10 |
| P(today \| Class) | 0.60 | 0.20 |

Assume that the words are conditionally independent given the class.

---

## a) Explain the Naive Bayes classification algorithm and describe how Bayes' Theorem is applied in NLP-based text classification.

**Answer:**

**Naive Bayes** is a **probabilistic, supervised** classifier. It assigns a document to the class with the **highest posterior probability**, using **Bayes' theorem** with the "naive" assumption that words are **conditionally independent** given the class.

**Bayes' theorem:**

$$P(C \mid d) = \frac{P(d \mid C) \times P(C)}{P(d)}$$

- $P(C)$: **prior**, how common the class is (fraction of training documents in class C)
- $P(d \mid C)$: **likelihood**, how likely this text is in class C
- $P(d)$: **evidence**, the same for every class, so it can be **ignored** when comparing classes
- $P(C \mid d)$: **posterior**, the probability of the class given the text

**Applied to text:** represent document $d$ by its words $w_1, \dots, w_n$. With the independence assumption:

$$\hat{C} = \arg\max_{C}\ P(C)\prod_{i=1}^{n} P(w_i \mid C)$$

**Training (counting):**

$$P(C) = \frac{N_C}{N_{docs}}, \qquad P(w \mid C) = \frac{\text{count}(w, C) + 1}{\sum_{w'} \text{count}(w', C) + |V|} \quad \text{(Laplace smoothing)}$$

**Prediction:** for each class, multiply the prior by the likelihood of every word in the message, then choose the class with the largest score. In practice, add **log-probabilities** to avoid numerical underflow.

---

## b) Calculate the unnormalized posterior probability scores for both Urgent and General classes using the given probabilities. Determine the predicted class for the customer's complaint. Show your calculation steps.

**Answer:**

Only the words that have probabilities in the model are used: **account, blocked, today**. Stop words "My" and "is" are ignored.

**Urgent:**

$$\text{Score}(U) = P(U)\cdot P(\text{account}|U)\cdot P(\text{blocked}|U)\cdot P(\text{today}|U)$$
$$= 0.40 \times 0.70 \times 0.80 \times 0.60$$
$$= 0.28 \times 0.80 \times 0.60 = 0.224 \times 0.60 = \boxed{0.1344}$$

**General:**

$$\text{Score}(G) = P(G)\cdot P(\text{account}|G)\cdot P(\text{blocked}|G)\cdot P(\text{today}|G)$$
$$= 0.60 \times 0.50 \times 0.10 \times 0.20$$
$$= 0.30 \times 0.10 \times 0.20 = 0.03 \times 0.20 = \boxed{0.0060}$$

**Comparison:** $0.1344 > 0.0060$, so the **predicted class is URGENT**.

**Normalised posteriors (optional):**

$$P(U \mid d) = \frac{0.1344}{0.1344 + 0.0060} = \frac{0.1344}{0.1404} = 0.957, \qquad P(G \mid d) = \frac{0.0060}{0.1404} = 0.043$$

![Naive Bayes scores](../images/q12_naive_bayes.png)

The model is about **95.7% confident** the complaint is Urgent. The decisive word is "**blocked**": P = 0.80 for Urgent vs 0.10 for General, an 8× ratio. This outweighs General's higher prior (0.60).

---

## c) Explain the conditional independence assumption of Naive Bayes. Mention two advantages and one limitation of using Naive Bayes for large-scale text classification.

**Answer:**

**Conditional independence assumption:** given the class, the occurrence of each word is assumed **independent of every other word**:

$$P(w_1, w_2, \dots, w_n \mid C) = P(w_1 \mid C) \cdot P(w_2 \mid C)\cdots P(w_n \mid C)$$

This is "naive" because, in real language, words are clearly dependent. "Account" and "blocked" often occur together, and "not good" means the opposite of "good". The assumption is nevertheless what makes the model simple: instead of estimating the probability of every possible word *combination* (impossible), it only needs one probability per word per class.

**Two advantages for large-scale text classification:**
1. **Fast and scalable:** training is a single pass of counting ($O(N)$) and prediction is a simple product or sum. It handles **thousands of complaints per day** and very large vocabularies cheaply.
2. **Works well with little training data and high-dimensional sparse text:** it needs few parameters, is robust to irrelevant features, and is a strong baseline for spam filtering, sentiment and complaint routing. It is also **interpretable**: you can see which words (e.g. "blocked") drove the decision.

**One limitation:**
- **The independence assumption ignores word order and context.** It cannot capture phrases or negation. For example, "My account is **not** blocked" would still score high for Urgent, because "blocked" is counted on its own. Probability estimates are therefore often poorly calibrated. *(A related issue is the **zero-frequency problem**: an unseen word gives P = 0 and wipes out the whole product. Laplace smoothing fixes this.)*
