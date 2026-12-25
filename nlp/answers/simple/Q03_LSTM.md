# Q3: LSTM

> **Draw in the exam?** **Strongly recommended** for (a): LSTM cell. Skip for (b) and (c).

**Scenario:** An e-commerce company receives lengthy customer reviews. Some important information appears at the beginning of a review but is needed to understand its final meaning. A simple RNN may struggle to preserve this information.

An LSTM model produces these values for one time step: Previous Cell State $c_{t-1} = 0.5$, Forget Gate $f_t = 0.8$, Input Gate $i_t = 0.6$, Candidate Value $g_t = 0.4$, Output Gate $o_t = 0.7$.

Use: $c_t = f_t c_{t-1} + i_t g_t$ and $h_t = o_t \tanh(c_t)$

---

## a) Explain the architecture of LSTM and describe the functions of Forget Gate, Input Gate and Output Gate.

### Ans

**LSTM (Long Short-Term Memory)** is a special type of RNN that can remember information for a long time. It was designed to reduce the vanishing gradient problem.

It has two states:
- **Cell state ($c_t$):** the long-term memory.
- **Hidden state ($h_t$):** the short-term memory and the output of the current step.

It has three gates. Each gate gives a value from **0 (block everything)** to **1 (pass everything)**:

| Gate | Function |
|---|---|
| **Forget gate ($f_t$)** | Decides how much **old memory to keep** |
| **Input gate ($i_t$)** | Decides how much **new information to add** |
| **Output gate ($o_t$)** | Decides how much **memory to show as output** |

The memory and output are updated by:

$$c_t = f_t \times c_{t-1} + i_t \times g_t \qquad\qquad h_t = o_t\tanh(c_t)$$

**Diagram:**

```
 c(t-1) ───▶ (×) ─────────▶ (+) ─────────────────▶ c(t)   long-term memory
              ▲              ▲              │
              │              │            tanh
           forget f     input i × g         │
              │              │              ▼
              │              │   output o ▶(×) ────▶ h(t)   output
              └──────┬───────┴───────┘
              h(t-1) and x(t) go into every gate
```

### Explanation / exam prep

![LSTM cell with values](../images/q3_lstm_cell.png)

- **Easy way to think about it:** the cell state is a notebook. Forget gate = erase, input gate = write, output gate = read aloud.
- $g_t$ is the **candidate**: the new information that *could* be written.
- Gates use **sigmoid** because it gives 0 to 1. The candidate uses **tanh**.
- For extra marks, you can write the gate formula: $f_t = \sigma(W_f[h_{t-1}, x_t] + b_f)$. The input and output gates have the same form.

---

## b) Calculate the new Cell State $c_t$ and Hidden State $h_t$ using the given values. Briefly explain how the Forget Gate, Input Gate and Output Gate control the memory and output of an LSTM.

### Ans

**New cell state:**

$$c_t = f_t \times c_{t-1} + i_t \times g_t$$
$$c_t = (0.8)(0.5) + (0.6)(0.4) = 0.40 + 0.24 = \mathbf{0.64}$$

**New hidden state:**

$$h_t = o_t\tanh(c_t) = 0.7 \times \tanh(0.64)$$
$$h_t = 0.7 \times 0.565 = \mathbf{0.395}$$

**How the gates control memory and output:**
- **Forget gate = 0.8:** keeps 80% of the old memory (0.5 becomes 0.40).
- **Input gate = 0.6:** adds 60% of the new information (0.4 becomes 0.24).
- **Output gate = 0.7:** shows 70% of the memory as output (0.395).

### Explanation / exam prep

- No diagram is needed. Show every step of the calculation.
- **Calculator:** use the `tanh` (hyp) button. Do not press `tan`. Without that button: $\tanh(x) = \dfrac{e^{2x}-1}{e^{2x}+1}$, so $\tanh(0.64) = \dfrac{3.597-1}{3.597+1} = 0.565$.
- **Why LSTM remembers:** old and new memory are **added**, not multiplied again and again, so the gradient does not shrink quickly.

---

## c) Differentiate between Simple RNN, LSTM and GRU. Recommend a suitable architecture for classifying lengthy customer reviews and justify your answer.

### Ans

| Point | Simple RNN | LSTM | GRU |
|---|---|---|---|
| Memory | Hidden state only | Cell state + hidden state | Hidden state only |
| Gates | None | 3 (forget, input, output) | 2 (update, reset) |
| Parameters | Fewest | Most | Medium |
| Long-term memory | Poor | Very good | Good |
| Training speed | Fastest | Slowest | Medium |
| Best for | Short text | Long, complex text | Medium text, less data |

**Recommendation: LSTM**

**Reasons:**
1. The reviews are long and important information comes at the beginning. The LSTM cell state can carry it to the end.
2. The forget and input gates keep useful words such as "not satisfied" and ignore unimportant words.
3. It suffers much less from vanishing gradients than a simple RNN.

GRU is a good alternative if faster training is needed.

### Explanation / exam prep

- **Memory trick:** RNN = **0** gates, GRU = **2** gates, LSTM = **3** gates. More gates means more control but slower training.
- Always link the recommendation to the scenario: *"important information appears at the beginning"*.
- For a stronger answer, mention **Bidirectional LSTM**, which reads the review from both directions.
