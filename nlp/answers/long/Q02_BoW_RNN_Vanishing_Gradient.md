# Question 2 — Bag of Words vs RNN, and the Vanishing Gradient

## Question

Consider the two sentences: **"The rider called the customer."** and **"The customer called the rider."** Both sentences contain the same words, but their meanings are different.

---

## a) Explain why the Bag of Words representation cannot adequately distinguish the meanings of these two sentences. Describe how an RNN processes a sequence of words using its hidden state.

**Answer:**

### Why Bag of Words cannot tell them apart
BoW represents a sentence only by **word counts** and **ignores word order**.

| Vocabulary | the | rider | called | customer |
|---|---|---|---|---|
| S1 | 2 | 1 | 1 | 1 |
| S2 | 2 | 1 | 1 | 1 |

Both sentences get the **same vector** `[2, 1, 1, 1]`, but the meanings are opposite:
- S1: rider = **agent** (the one calling), customer = **object**
- S2: customer = **agent**, rider = **object**

Meaning depends on **order and syntax** (who did what to whom), and BoW throws that information away.

### How an RNN processes the sequence
An RNN reads words **one at a time, left to right** and keeps a **hidden state** $h_t$. The hidden state is a memory of everything read so far:

$$h_t = \tanh(W_{xh} x_t + W_{hh} h_{t-1} + b_h), \qquad y = \text{softmax}(W_{hy} h_T + b_y)$$

![RNN unrolled vs BoW](../images/q2_rnn_vs_bow.png)

1. Start with $h_0 = \mathbf{0}$.
2. At each step $t$, combine the current word embedding $x_t$ with the previous memory $h_{t-1}$ to get $h_t$.
3. The **same weights** ($W_{xh}, W_{hh}$) are shared across all time steps.
4. The final hidden state $h_T$ summarises the whole sentence and is passed to the classifier.

Because $h_t$ depends on the **order** in which words arrive, "rider … customer" and "customer … rider" produce **different hidden states**. The RNN can therefore distinguish the two meanings.

---

## b) Explain the Vanishing Gradient Problem in RNNs. Why does it make learning long-term dependencies difficult, and how can this limitation affect text classification?

**Answer:**

**What it is:** during training (Backpropagation Through Time), the gradient that reaches an early time step is a **product of many derivatives**, one for each step:

$$\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T}\prod_{t=2}^{T}\frac{\partial h_t}{\partial h_{t-1}}, \qquad \frac{\partial h_t}{\partial h_{t-1}} = W_{hh}^{\top} \text{diag}\big(\tanh'(\cdot)\big)$$

Since $\tanh'(\cdot) \le 1$ and the weights are often $< 1$, each factor is $< 1$. The product **shrinks exponentially**. For example, $0.5^{20} \approx 10^{-6}$.

![Vanishing gradient](../images/q2_vanishing_gradient.png)

**Why long-term dependencies become hard to learn:**
- Words far from the output get an almost **zero gradient**, so their weights barely update.
- The network effectively remembers only the **last few words** (short-term memory).
- It cannot learn links between distant words, for example a subject at the start and a verb at the end.

**Effect on text classification:**
- In a long review such as *"The film was **not** something I would recommend to anyone, even though the visuals, music and costumes were great…"*, the important negation appears early. The RNN mostly "sees" the positive words at the end and **misclassifies** the review as Positive.
- Accuracy falls as reviews get longer, and the model is biased toward the **end** of the text.

**Fixes:** LSTM / GRU (gated memory with an additive cell-state path), gradient clipping (this fixes *exploding* gradients), ReLU, good initialisation, attention and Transformers.
