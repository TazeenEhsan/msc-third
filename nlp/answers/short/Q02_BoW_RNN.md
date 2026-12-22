# Q2 — BoW vs RNN, Vanishing Gradient (Short)

## Question

Consider the two sentences: **"The rider called the customer."** and **"The customer called the rider."** Both sentences contain the same words, but their meanings are different.

---

## a) Explain why the Bag of Words representation cannot adequately distinguish the meanings of these two sentences. Describe how an RNN processes a sequence of words using its hidden state.

**Answer:**

- BoW counts words and **ignores order**. Both sentences give the same vector `[the:2, rider:1, called:1, customer:1]`, but who called whom is reversed.
- An **RNN** reads words one at a time and keeps a hidden state (memory):
$$h_t = \tanh(W_{xh}x_t + W_{hh}h_{t-1} + b)$$
  The same weights are used at every step, and $h_T$ goes to the classifier. Different word order gives a different $h_T$, so the two meanings can be told apart.

![RNN vs BoW](../images/q2_rnn_vs_bow.png)

## b) Explain the Vanishing Gradient Problem in RNNs. Why does it make learning long-term dependencies difficult, and how can this limitation affect text classification?

**Answer:**

- In backpropagation through time, the gradient for an early word is a **product of many factors < 1**, so it shrinks exponentially (e.g. $0.5^{20} \approx 10^{-6}$).
- Early words get **almost no learning signal**, so the RNN remembers only recent words and **cannot learn long-term dependencies**.
- **Effect on classification:** an important word at the start of a long review (e.g. "not") is forgotten, which causes misclassification. Fix: LSTM / GRU / attention.
