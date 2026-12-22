# Q8 — Transformer and Self-Attention (Short)

## Question

A bank wants to classify customer messages according to their meaning. The messages may contain words whose meanings depend on the surrounding words.

Consider the following sentence: **"The boy is eating an apple because he is hungry."**

The system must identify what the word "he" refers to.

---

## a) Explain the Transformer architecture and differentiate between Transformer and RNN based on sequential processing, parallel processing and long-term dependency handling.

**Answer:**

**Blocks:** Embedding + Positional Encoding → [Multi-Head Self-Attention → Add & Norm → Feed-Forward → Add & Norm] × N → Linear + Softmax.

| | RNN | Transformer |
|---|---|---|
| Sequential | Yes, word by word | No; all words at once (positional encoding gives order) |
| Parallel | No, so training is slow | Yes, so training is fast on GPU |
| Long-term dependency | Weak; path length $O(n)$, vanishing gradient | Strong; any word reaches any word directly, $O(1)$ |

## b) Explain Self-Attention and how it helps the model capture contextual relationships between the words \"he\" and \"boy\". Describe the roles of Query (Q), Key (K) and Value (V).

**Answer:**

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$$
- **Q (Query):** what this word is looking for.
- **K (Key):** what each word offers for matching.
- **V (Value):** the information passed on.

For "he": $Q_{he}$ is compared with every $K$. The match with $K_{boy}$ is highest (male, singular, animate), so softmax puts the largest weight on "boy". The new vector for "he" then contains boy's information, which means **he = boy**.

![Attention](../images/q8_self_attention.png)
