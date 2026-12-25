# Q2: Bag of Words, RNN and Vanishing Gradient

> **Draw in the exam?** **Nice if you have time** for (a): RNN steps. The BoW table matters more.

**Scenario:** Consider the two sentences: **"The rider called the customer."** and **"The customer called the rider."** Both sentences contain the same words, but their meanings are different.

---

## a) Explain why the Bag of Words representation cannot adequately distinguish the meanings of these two sentences. Describe how an RNN processes a sequence of words using its hidden state.

### Ans

**Why Bag of Words fails:** Bag of Words (BoW) only counts words. It **ignores word order**.

| | the | rider | called | customer |
|---|---|---|---|---|
| Sentence 1 | 2 | 1 | 1 | 1 |
| Sentence 2 | 2 | 1 | 1 | 1 |

Both sentences give the same vector **[2, 1, 1, 1]**. But in sentence 1 the rider is calling, and in sentence 2 the customer is calling. BoW cannot see this difference.

**How an RNN works:** An RNN reads the words **one by one** and keeps a **hidden state** $h_t$, which is its memory of the previous words:

$$h_t = \tanh(W_{xh}x_t + W_{hh}h_{t-1} + b)$$

1. Start with an empty memory, $h_0 = 0$.
2. At each step, combine the current word $x_t$ with the old memory $h_{t-1}$ to make the new memory $h_t$.
3. The same weights are used at every step.
4. The last hidden state represents the whole sentence and is used for classification.

Since the words arrive in a different order, the two sentences produce **different hidden states**. So an RNN can tell them apart.

### Explanation / exam prep

**Quick sketch, if you have time:**

```
h0 ──▶ [RNN] ──h1──▶ [RNN] ──h2──▶ [RNN] ──h3──▶ [RNN] ─ ... ─▶ class
         ▲             ▲             ▲             ▲
        The          rider         called         the
```

![RNN unrolled vs BoW](../images/q2_rnn_vs_bow.png)

- **BoW** is like putting all the words in a bag and shaking it: the order is lost.
- **RNN** is like reading a sentence: you remember earlier words while reading the next one.
- The BoW table with the same vector is your strongest proof. Always include it.

---

## b) Explain the Vanishing Gradient Problem in RNNs. Why does it make learning long-term dependencies difficult, and how can this limitation affect text classification?

### Ans

**Vanishing gradient problem:** During training, the error signal (gradient) travels backward through every time step and is multiplied at each step. If these values are less than 1, the gradient becomes **smaller and smaller until it is almost zero**. For example, $0.5^{20} \approx 0.000001$.

**Why long-term dependencies are hard to learn:**
- Early words receive almost no gradient, so the network cannot learn from them.
- The RNN mostly remembers only the recent words.
- It cannot connect words that are far apart.

**Effect on text classification:** Consider the review "I would **not** recommend this film to anyone, although the music and visuals were great." The word "not" comes early, so the RNN may forget it and focus on "great". It then **wrongly predicts Positive**. Accuracy falls as reviews get longer.

**Solution:** Use LSTM, GRU or a Transformer.

### Explanation / exam prep

- **Easy way to think about it:** it is like passing a message through 20 people. Each one says it more quietly, so the last person hears nothing.
- The mathematical form, if you want extra detail:

$$\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T}\prod_{t=2}^{T}\frac{\partial h_t}{\partial h_{t-1}}$$

- **Do not confuse:** vanishing gradient = becomes too small (fix: LSTM/GRU). Exploding gradient = becomes too large (fix: gradient clipping).

![Vanishing gradient](../images/q2_vanishing_gradient.png)
