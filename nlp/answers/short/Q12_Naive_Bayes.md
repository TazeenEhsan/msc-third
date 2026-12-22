# Q12 — Naive Bayes (Short)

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

$$P(C \mid d) = \frac{P(d \mid C)P(C)}{P(d)} \quad\Rightarrow\quad \hat{C} = \arg\max_C P(C)\prod_i P(w_i \mid C)$$
Multiply the class prior by each word's likelihood and pick the highest. $P(d)$ is the same for every class, so it is ignored.

## b) Calculate the unnormalized posterior probability scores for both Urgent and General classes using the given probabilities. Determine the predicted class for the customer's complaint. Show your calculation steps.

**Answer:**

$$\text{Urgent} = 0.40 \times 0.70 \times 0.80 \times 0.60 = \boxed{0.1344}$$
$$\text{General} = 0.60 \times 0.50 \times 0.10 \times 0.20 = \boxed{0.0060}$$
$0.1344 > 0.0060$, so the prediction is **URGENT** (normalised: 95.7%). The key word is "blocked" (0.8 vs 0.1).

![NB](../images/q12_naive_bayes.png)

## c) Explain the conditional independence assumption of Naive Bayes. Mention two advantages and one limitation of using Naive Bayes for large-scale text classification.

**Answer:**

- **Assumption:** words are independent given the class: $P(w_1 \dots w_n \mid C) = \prod P(w_i \mid C)$.
- **Advantages:** (1) very fast and scalable, since training is just counting; (2) works well with high-dimensional sparse text and small data, and is interpretable.
- **Limitation:** it ignores word order and context. "Not blocked" is still read as "blocked". Unseen words give P = 0 unless smoothing is used.
