# Question 6 — Seq2Seq Encoder–Decoder for Bengali → English Translation

## Question

A software company wants to develop a translation system that converts Bengali sentences into English. The input and output sentences may contain different numbers of words.

Consider the following translation:

- Input: **"ami bhat khai"**
- Expected Output: **"i eat rice"**

---

## a) Explain the Encoder–Decoder architecture of a Sequence-to-Sequence (Seq2Seq) model. Describe the roles of Encoder, Context Vector and Decoder.

**Answer:**

A **Seq2Seq** model maps an input sequence to an output sequence of a **possibly different length**. It has two RNNs (usually LSTM or GRU) joined by a context vector.

![Seq2Seq encoder-decoder](../images/q6_seq2seq.png)

| Component | Role |
|---|---|
| **Encoder** | Reads the source sentence word by word ("ami", "bhat", "khai") and updates its hidden state at each step. It **compresses the whole input meaning** into its final state. |
| **Context vector** | The encoder's **final hidden state (and cell state)**. It is a fixed-size summary of the source sentence and the **only bridge** between encoder and decoder. |
| **Decoder** | A separate RNN, initialised with the context vector. It **generates the target sentence one word at a time** ("i" → "eat" → "rice" → `<eos>`). At each step it feeds its previous output in as the next input and predicts the next word with Softmax over the target vocabulary. |

Because the encoder and decoder run separately, the input length (3 Bengali words) and the output length (3 English words, or any other number) need not be equal.

---

## b) For an LSTM-based Seq2Seq model, explain how the Encoder transfers its final Hidden State and Cell State to the Decoder. Why are special tokens such as `<sos>` (Start of Sequence) and `<eos>` (End of Sequence) used during text generation?

**Answer:**

**State transfer:**
1. The encoder LSTM processes "ami", "bhat", "khai" and produces the final **hidden state $h_3$** and **cell state $c_3$**.
2. The encoder's per-step outputs are discarded. Only $(h_3, c_3)$ is kept as the context.
3. The decoder LSTM is **initialised** with them: $h_0^{dec} = h_3^{enc},\ c_0^{dec} = c_3^{enc}$.
4. The decoder therefore begins generation already "knowing" the meaning of the source sentence: $h_3$ carries the short-term summary and $c_3$ carries the long-term memory.

**Special tokens:**

| Token | Why it is needed |
|---|---|
| **`<sos>`** (start of sequence) | The decoder needs a **first input** before any word has been generated. `<sos>` signals "start translating now". |
| **`<eos>`** (end of sequence) | Tells the decoder **when to stop**. Generation ends as soon as `<eos>` is predicted, which allows **variable-length output**. Without it the model would never know the sentence is finished. |

Training example: decoder input = `<sos> i eat rice`, target = `i eat rice <eos>`. This is **teacher forcing**: the decoder is fed the true previous word during training.

---

## c) Explain the Information Bottleneck Problem in a Seq2Seq model. Why can translation quality decrease when a long input sentence is compressed into a fixed-size Context Vector? Explain how Attention can address this limitation.

**Answer:**

**The problem:** the entire source sentence, whether 3 words or 50, must be squeezed into **one fixed-size context vector** (e.g., 256 numbers).

**Why quality drops for long sentences:**
- A fixed capacity cannot hold all the details of a long sentence, so information is **lost or blurred**.
- Words at the **start** of the input are processed earliest and are most likely to be "forgotten" (a vanishing-gradient effect).
- The decoder sees the same single vector at every step, even though each output word relates to **different** input words.
- Result: translation BLEU **drops sharply** as sentence length grows. Long translations lose words or have the wrong order.

**How attention solves it:**
Instead of using only the final state, the decoder **looks at all encoder hidden states** $h_1, \dots, h_n$ at every step and builds a **new, step-specific context vector**:

$$e_{t,j} = \text{score}(s_{t-1}, h_j), \qquad \alpha_{t,j} = \text{softmax}_j(e_{t,j}), \qquad c_t = \sum_{j} \alpha_{t,j} h_j$$

- $\alpha_{t,j}$ = how much output step $t$ should **focus on** input word $j$.
- When generating "rice", the model attends mostly to "bhat"; when generating "eat", it attends mostly to "khai" (this handles reordering between SOV and SVO word order).

![Attention weights](../images/q6_attention.png)

**Benefits:** no single bottleneck vector, much better performance on long sentences, learned soft **alignment** between source and target words, and interpretable attention maps. This idea led directly to the **Transformer** (Q8).
