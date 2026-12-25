# Q6: Seq2Seq and Attention

> **Draw in the exam?** **Strongly recommended** for (a): encoder-decoder. Skip for (b) and (c).

**Scenario:** A software company wants to develop a translation system that converts Bengali sentences into English. The input and output sentences may contain different numbers of words.

Input: **"ami bhat khai"** → Expected Output: **"i eat rice"**

---

## a) Explain the Encoder–Decoder architecture of a Sequence-to-Sequence (Seq2Seq) model. Describe the roles of Encoder, Context Vector and Decoder.

### Ans

A **Seq2Seq model** converts one sequence into another sequence, such as a Bengali sentence into English. The input and output can have **different lengths**. It usually uses two RNNs or LSTMs: an encoder and a decoder.

1. **Encoder:** reads the input words one by one ("ami", "bhat", "khai") and stores their meaning in its hidden state.
2. **Context vector:** the final state of the encoder. It is a **fixed-size summary** of the whole input sentence and connects the encoder to the decoder.
3. **Decoder:** starts from the context vector and generates the output **one word at a time**: "i" → "eat" → "rice" → `<eos>`. Each generated word is used as the next input.

**Diagram:**

```
     ENCODER                 CONTEXT                DECODER
                              VECTOR         i      eat    rice   <eos>
                                             ▲       ▲       ▲      ▲
[LSTM]─▶[LSTM]─▶[LSTM] ───▶ [ h, c ] ───▶ [LSTM]─▶[LSTM]─▶[LSTM]─▶[LSTM]
  ▲        ▲       ▲                         ▲       ▲       ▲      ▲
 ami     bhat     khai                     <sos>     i      eat    rice
```

### Explanation / exam prep

![Seq2Seq encoder-decoder](../images/q6_seq2seq.png)

- **Easy way to think about it:** a translator listens to the full Bengali sentence (encoder), keeps the meaning in mind (context vector), then says it in English (decoder).
- Word order changes in translation: Bengali puts the verb last ("khai"), English puts it in the middle ("eat"). Seq2Seq can handle this.

---

## b) For an LSTM-based Seq2Seq model, explain how the Encoder transfers its final Hidden State and Cell State to the Decoder. Why are special tokens such as `<sos>` (Start of Sequence) and `<eos>` (End of Sequence) used during text generation?

### Ans

**State transfer:**
1. The encoder LSTM reads "ami bhat khai".
2. After the last word, it has a final hidden state $h_3$ and a final cell state $c_3$.
3. These two states are copied as the **starting states of the decoder**:

$$h_0^{decoder} = h_3^{encoder}, \qquad c_0^{decoder} = c_3^{encoder}$$

4. So the decoder already knows the meaning of the input before generating the first word.

**Special tokens:**
- **`<sos>`** tells the decoder to **start**. It is the first input, because no word has been generated yet.
- **`<eos>`** tells the decoder to **stop**. Without it, the model would not know when the sentence is complete. It also allows outputs of different lengths.

**Example:** Decoder input: `<sos> i eat rice` → Decoder output: `i eat rice <eos>`

### Explanation / exam prep

- $h$ = short-term memory, $c$ = long-term memory. An LSTM passes **both**. A simple RNN or GRU passes only $h$.
- `<sos>` is like the **green light** and `<eos>` is like the **full stop**.
- **Extra point:** in training, the decoder is given the *correct* previous word, not its own prediction. This is called **teacher forcing**.
- If you drew the diagram in part (a), just refer to it here. You do not need another one.

---

## c) Explain the Information Bottleneck Problem in a Seq2Seq model. Why can translation quality decrease when a long input sentence is compressed into a fixed-size Context Vector? Explain how Attention can address this limitation.

### Ans

**Information bottleneck problem:** The encoder must compress the whole input sentence into **one fixed-size context vector**. The size is the same for a 3-word sentence and a 50-word sentence.

**Why quality decreases for long sentences:**
- A small fixed vector cannot hold all the details, so some information is lost.
- The earliest words are the most likely to be forgotten.
- The decoder uses the same vector for every output word, although each output word needs different information.

**How attention solves it:** With attention, the decoder can look at **all encoder hidden states**, not only the last one. At each step:
1. It gives a score to every input word.
2. Softmax changes the scores into attention weights.
3. The weighted sum gives a **new context vector for that step**:

$$c_t = \sum_j \alpha_{t,j}\, h_j$$

**Example:** When generating "rice", the decoder focuses on "bhat". When generating "eat", it focuses on "khai".

So no single vector has to store everything, and long sentences are translated better.

### Explanation / exam prep

- **Easy way to think about it:** without attention = translating a long paragraph from memory. With attention = translating with the page open, looking back at the word you need.
- $\alpha_{t,j}$ = how much output word $t$ looks at input word $j$. The weights for one output word add up to 1.
- Always give the **rice ↔ bhat** and **eat ↔ khai** example, because it uses the scenario.

![Attention weights](../images/q6_attention.png)
