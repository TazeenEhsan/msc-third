# Q8: Transformer and Self-Attention

> **Draw in the exam?** **Strongly recommended** for (a): Transformer block. Nice if you have time for (b).

**Scenario:** A bank wants to classify customer messages according to their meaning. The messages may contain words whose meanings depend on the surrounding words.

Sentence: **"The boy is eating an apple because he is hungry."** The system must identify what the word "he" refers to.

---

## a) Explain the Transformer architecture and differentiate between Transformer and RNN based on sequential processing, parallel processing and long-term dependency handling.

### Ans

The **Transformer** is a neural network that uses **attention** instead of recurrence. It processes all the words of a sentence at the same time.

**Main parts:**
1. **Input embedding:** changes each word into a vector.
2. **Positional encoding:** adds word-order information, because all words enter together.
3. **Multi-head self-attention:** lets every word look at every other word.
4. **Feed-forward network:** processes each word's vector further.
5. **Add & Norm:** a residual connection and normalisation after each part, which make training stable.
6. **Output layer:** Linear + Softmax gives the final class or the next word.

Parts 3 to 5 form one block, which is repeated N times. The original Transformer has an encoder and a decoder. BERT uses the encoder and GPT uses the decoder.

| Point | RNN | Transformer |
|---|---|---|
| **Sequential processing** | Reads words one by one | Reads all words together; order comes from positional encoding |
| **Parallel processing** | Not possible across time steps, so training is slow | Possible, so training is fast on GPUs |
| **Long-term dependency** | Weak; early words can be forgotten | Strong; any word connects directly to any other word |

**Diagram (one encoder block):**

```
      Output (class probabilities)
                 ▲
          Linear + Softmax
                 ▲
   ┌──────────────────────────┐
   │  Add & Norm              │
   │  Feed-Forward Network    │
   │  Add & Norm              │  × N
   │  Multi-Head Attention    │
   └──────────────────────────┘
                 ▲
  Input Embedding + Positional Encoding
                 ▲
            Input words
```

### Explanation / exam prep

![Transformer encoder block](../images/q8_transformer.png)

- **Easy way to think about it:** an RNN reads through a small hole, one word at a time. A Transformer sees the whole page at once.
- **Common question:** why is positional encoding needed? Without it, "rider called customer" and "customer called rider" would look the same.

---

## b) Explain Self-Attention and how it helps the model capture contextual relationships between the words "he" and "boy". Describe the roles of Query (Q), Key (K) and Value (V).

### Ans

**Self-attention** lets each word look at **all words in the same sentence** and decide which ones are important for its meaning.

Each word creates three vectors:

| Vector | Role |
|---|---|
| **Query (Q)** | What this word is **looking for** |
| **Key (K)** | What each word **offers** for matching |
| **Value (V)** | The actual **information** that is passed on |

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

**How "he" is connected to "boy":**
1. The Query of "he" is compared with the Key of every word.
2. "boy" gets the **highest score**, because "he" needs a male person. "apple" gets a low score because it is a thing.
3. Softmax changes the scores into weights that add up to 1.
4. The Values are combined using these weights, so the new vector of "he" contains mostly the information of "boy".

So the model understands that **"he" = "the boy"**, and that the boy is hungry, not the apple. In the same way, the bank system can understand words from their surrounding context.

### Explanation / exam prep

**Quick sketch, if you have time:** write the sentence and draw arrows from "he". Thick arrow = high attention.

```
The   boy   is   eating   an   apple   because   he   is   hungry
       ▲                         ▲                │
       └═════════ high ══════════│════════════════┤
                                 └───── low ──────┘
```

![Self-attention for "he"](../images/q8_self_attention.png)

- **Library example:** Query = what you type in the search box, Key = the book titles, Value = the content of the book.
- **Why divide by $\sqrt{d_k}$?** To stop the scores from becoming too large, which keeps training stable.
- The weights in the picture are only an illustration. In the exam, just say "boy gets the highest weight".
- **Multi-head** means doing self-attention several times in parallel, so each head can learn a different relationship.
