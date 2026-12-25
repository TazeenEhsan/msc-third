# Question 8 — Transformer and Self-Attention

## Question

A bank wants to classify customer messages according to their meaning. The messages may contain words whose meanings depend on the surrounding words.

Consider the following sentence: **"The boy is eating an apple because he is hungry."**

The system must identify what the word "he" refers to.

---

## a) Explain the Transformer architecture and differentiate between Transformer and RNN based on sequential processing, parallel processing and long-term dependency handling.

**Answer:**

The **Transformer** ("Attention Is All You Need", 2017) removes recurrence completely and relies **only on attention**.

![Transformer encoder block](../images/q8_transformer.png)

**Main components:**
1. **Input embedding:** each token becomes a dense vector.
2. **Positional encoding:** there is no recurrence, so word-order information is **added** to the embeddings (with sine/cosine or learned positions).
3. **Multi-head self-attention:** every word attends to every other word. Several heads learn different relations (syntax, coreference, and so on).
4. **Add & LayerNorm:** residual connections plus normalisation, for stable and deep training.
5. **Position-wise feed-forward network:** two linear layers with ReLU/GELU, applied to each token.
6. **Stacked N times.** The **encoder** (e.g. BERT, used for classification) and the **decoder** (e.g. GPT, which adds masked self-attention and cross-attention to the encoder) are built from these blocks.
7. **Output:** Linear + Softmax gives class probabilities or the next token.

| Aspect | RNN / LSTM | Transformer |
|---|---|---|
| **Sequential processing** | Processes tokens **one by one**; $h_t$ depends on $h_{t-1}$ | **No sequential dependency**; all tokens are processed together, and order comes from positional encoding |
| **Parallel processing** | **Not parallelisable** over time steps, so training is slow | **Fully parallel** across tokens (matrix multiplication on GPU), so training is fast and scales to huge data |
| **Long-term dependency** | Information must pass through many steps, so it **vanishes or is forgotten**; path length $O(n)$ | Any word **connects directly** to any other in one step; path length $O(1)$ |
| Computation cost | $O(n)$ steps, low memory | $O(n^2)$ attention, more memory for long texts |
| Examples | Seq2Seq LSTM | BERT, GPT, T5 |

---

## b) Explain Self-Attention and how it helps the model capture contextual relationships between the words \"he\" and \"boy\". Describe the roles of Query (Q), Key (K) and Value (V).

**Answer:**

**Self-attention** lets every word build its representation as a **weighted mix of all words in the same sentence**. The weights depend on how relevant each word is.

Each word embedding $x$ is projected into three vectors:

$$Q = XW_Q, \quad K = XW_K, \quad V = XW_V$$

| Vector | Role | Analogy |
|---|---|---|
| **Query (Q)** | What this word is **looking for** | A search query |
| **Key (K)** | What each word **offers** for matching | The title or index of a document |
| **Value (V)** | The actual **information** passed on once a match is found | The document content |

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^{\top}}{\sqrt{d_k}}\right)V$$

**Step by step for the word "he":**
1. **Score:** take the dot product of $Q_{he}$ with the key of every word: $Q_{he}\cdot K_{The}, Q_{he}\cdot K_{boy}, \dots, Q_{he}\cdot K_{hungry}$.
2. **Scale** by $\sqrt{d_k}$ to keep the gradients stable.
3. **Softmax** turns the scores into attention weights that sum to 1.
4. **Weighted sum** of the value vectors gives the new contextual representation of "he".

![Self-attention for "he"](../images/q8_self_attention.png)

**Why "he" connects to "boy":**
- During training the model learns $W_Q$ and $W_K$ so that the **query of a pronoun** ("I need a singular, male, animate noun") matches the **key of "boy"** (singular, male, animate) strongly. "Apple" is inanimate and does not match, and "hungry" is an adjective.
- So $\alpha_{he \to boy}$ is the **largest weight** (≈ 0.62 in the illustration).
- The new vector for "he" therefore contains much of **"boy"'s information**. The model "knows" that *he = the boy*, and that the boy, not the apple, is hungry.
- This happens in **one step**, regardless of the distance between the words, and **multiple heads** can capture coreference, syntax and semantics at the same time.

For the bank use case, this context-awareness lets ambiguous words ("bank", "charge", "it") get the **correct meaning from the surrounding words**, which improves message classification.
