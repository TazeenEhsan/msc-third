# Q3 — LSTM (Short)

## Question

An e-commerce company receives lengthy customer reviews. Some important information appears at the beginning of a review but is needed to understand its final meaning. A simple RNN may struggle to preserve this information.

An LSTM model produces the following values for one time step:

- Previous Cell State $c_{t-1} = 0.5$
- Forget Gate $f_t = 0.8$
- Input Gate $i_t = 0.6$
- Candidate Value $g_t = 0.4$
- Output Gate $o_t = 0.7$

Use: $\quad c_t = f_t\,c_{t-1} + i_t\,g_t \qquad h_t = o_t \tanh(c_t)$

---

## a) Explain the architecture of LSTM and describe the functions of Forget Gate, Input Gate and Output Gate.

**Answer:**

- **Cell state $c_t$:** long-term memory, updated by **addition**. **Hidden state $h_t$:** the output.
- **Forget gate $f_t$:** how much old memory to keep.
- **Input gate $i_t$:** how much new candidate $g_t$ to write.
- **Output gate $o_t$:** how much memory to output.

$$c_t = f_tc_{t-1} + i_tg_t, \qquad h_t = o_t\tanh(c_t)$$

## b) Calculate the new Cell State $c_t$ and Hidden State $h_t$ using the given values. Briefly explain how the Forget Gate, Input Gate and Output Gate control the memory and output of an LSTM.

**Answer:**

$$c_t = 0.8(0.5) + 0.6(0.4) = 0.40 + 0.24 = \boxed{0.64}$$
$$h_t = 0.7 \times \tanh(0.64) = 0.7 \times 0.565 = \boxed{0.395}$$

![LSTM](../images/q3_lstm_cell.png)

Forget = 0.8 keeps 80% of the old memory, input = 0.6 adds 60% of the new information, and output = 0.7 exposes 70% of the memory.

## c) Differentiate between Simple RNN, LSTM and GRU. Recommend a suitable architecture for classifying lengthy customer reviews and justify your answer.

**Answer:**

| | RNN | LSTM | GRU |
|---|---|---|---|
| Gates | 0 | 3 | 2 (update, reset) |
| Long-term memory | Poor | Best | Good |
| Speed / parameters | Fastest / fewest | Slowest / most | In between |

**Recommendation: LSTM (or Bi-LSTM).** Its gated cell state keeps early-review information until the end and avoids vanishing gradients.
