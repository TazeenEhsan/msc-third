# Q12: Naive Bayes

> **Draw in the exam?** **Skip.** Show your calculation steps clearly instead.

**Scenario:** A telecommunications company receives thousands of customer complaints daily. The company wants to develop an NLP-based system to automatically classify incoming complaints as either Urgent or General so that critical customer issues can be handled quickly.

Complaint: **"My account is blocked today."**

| Probability | Urgent | General |
|---|---|---|
| Prior Probability | 0.40 | 0.60 |
| P(account \| Class) | 0.70 | 0.50 |
| P(blocked \| Class) | 0.80 | 0.10 |
| P(today \| Class) | 0.60 | 0.20 |

Assume that the words are conditionally independent given the class.

---

## a) Explain the Naive Bayes classification algorithm and describe how Bayes' Theorem is applied in NLP-based text classification.

### Ans

**Naive Bayes** is a supervised classification algorithm based on **probability**. It calculates a score for each class and selects the class with the **highest probability**. It is called "naive" because it assumes that all words are independent of each other.

**Bayes' Theorem:**

$$P(C \mid d) = \frac{P(d \mid C) \times P(C)}{P(d)}$$

- $P(C \mid d)$ = **posterior**: probability of the class, given the text
- $P(d \mid C)$ = **likelihood**: probability of the text in that class
- $P(C)$ = **prior**: how common the class is
- $P(d)$ = **evidence**: the same for all classes, so it can be ignored

**In text classification:**
1. Divide the text into words.
2. Take the prior probability of each class.
3. Multiply it by the probability of each word in that class:

$$\text{Score}(C) = P(C) \times P(w_1 \mid C) \times P(w_2 \mid C) \times \dots$$

4. Choose the class with the highest score.

### Explanation / exam prep

- **Easy way to think about it:** prior = your first guess before reading the message. Each word then pushes the guess toward one class.
- The probabilities come from **counting** words in the training data.
- **Extra point:** if a word never appeared in training, its probability is 0 and the whole score becomes 0. **Laplace smoothing** (adding 1 to every count) fixes this.
- No diagram is needed.

---

## b) Calculate the unnormalized posterior probability scores for both Urgent and General classes using the given probabilities. Determine the predicted class for the customer's complaint. Show your calculation steps.

### Ans

The words with given probabilities are **account**, **blocked** and **today**.

**Urgent:**

$$= P(U) \times P(\text{account}|U) \times P(\text{blocked}|U) \times P(\text{today}|U)$$
$$= 0.40 \times 0.70 \times 0.80 \times 0.60 = \mathbf{0.1344}$$

**General:**

$$= P(G) \times P(\text{account}|G) \times P(\text{blocked}|G) \times P(\text{today}|G)$$
$$= 0.60 \times 0.50 \times 0.10 \times 0.20 = \mathbf{0.0060}$$

**Decision:** 0.1344 > 0.0060, so the predicted class is **URGENT**.

### Explanation / exam prep

- **Step by step:** 0.40 × 0.70 = 0.28 → × 0.80 = 0.224 → × 0.60 = **0.1344**
- **Step by step:** 0.60 × 0.50 = 0.30 → × 0.10 = 0.03 → × 0.20 = **0.006**
- **Common mistake:** forgetting to multiply by the prior (0.40 and 0.60).
- "**Unnormalized**" means you do not divide by $P(d)$, so the two scores do not add up to 1. This is what the question asks for.
- **Extra (optional):** the real probability of Urgent is $\dfrac{0.1344}{0.1344 + 0.0060} = 0.957$, about 95.7%.
- "blocked" is the deciding word: 0.80 for Urgent but only 0.10 for General.

![Naive Bayes scores](../images/q12_naive_bayes.png)

---

## c) Explain the conditional independence assumption of Naive Bayes. Mention two advantages and one limitation of using Naive Bayes for large-scale text classification.

### Ans

**Conditional independence assumption:** Naive Bayes assumes that, **if the class is known, each word appears independently of the other words**. So the word probabilities can simply be multiplied:

$$P(w_1, w_2, \dots, w_n \mid C) = P(w_1 \mid C) \times P(w_2 \mid C) \times \dots \times P(w_n \mid C)$$

In real language this is not fully true. For example, "account" and "blocked" often appear together. But the assumption makes the calculation very simple.

**Two advantages:**
1. **Fast:** it only counts and multiplies, so it can handle thousands of complaints every day.
2. **Needs less training data:** it works well even with a small dataset and a large vocabulary.

**One limitation:**
- It **ignores word order and context**. For example, "My account is **not** blocked" may still be classified as Urgent because it contains "blocked".

### Explanation / exam prep

- **Naive** = it innocently believes that words have no relationship with each other.
- The question asks for exactly **two** advantages and **one** limitation, so do not write a long list.
- Use the "not blocked" example. It comes from the scenario and explains the limitation clearly.
