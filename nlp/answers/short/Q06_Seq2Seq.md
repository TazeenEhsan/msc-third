# Q6 — Seq2Seq (Short)

## Question

A software company wants to develop a translation system that converts Bengali sentences into English. The input and output sentences may contain different numbers of words.

Consider the following translation:

- Input: **"ami bhat khai"**
- Expected Output: **"i eat rice"**

---

## a) Explain the Encoder–Decoder architecture of a Sequence-to-Sequence (Seq2Seq) model. Describe the roles of Encoder, Context Vector and Decoder.

**Answer:**

- **Encoder:** reads "ami bhat khai" and compresses it into its final state.
- **Context vector:** the final $(h, c)$, a fixed-size summary of the input and the only link to the decoder.
- **Decoder:** starts from the context and generates "i eat rice" one word at a time, feeding each output back in. Input and output lengths can differ.

![Seq2Seq](../images/q6_seq2seq.png)

## b) For an LSTM-based Seq2Seq model, explain how the Encoder transfers its final Hidden State and Cell State to the Decoder. Why are special tokens such as `<sos>` (Start of Sequence) and `<eos>` (End of Sequence) used during text generation?

**Answer:**

- The decoder is initialised with the encoder's final states: $h_0^{dec} = h_3^{enc},\; c_0^{dec} = c_3^{enc}$.
- **`<sos>`:** the first decoder input, meaning "start generating".
- **`<eos>`:** the decoder stops when it predicts this, which allows variable-length output.

## c) Explain the Information Bottleneck Problem in a Seq2Seq model. Why can translation quality decrease when a long input sentence is compressed into a fixed-size Context Vector? Explain how Attention can address this limitation.

**Answer:**

- The whole sentence is squeezed into **one fixed-size vector**, so long sentences lose information (especially early words) and BLEU drops.
- **Attention:** at each step the decoder takes a weighted sum over **all** encoder states:
$$\alpha_{t,j} = \text{softmax}(\text{score}(s_{t-1}, h_j)), \qquad c_t = \sum_j \alpha_{t,j}h_j$$
  This gives a new context per output word that focuses on the relevant source words, so there is no single bottleneck.
