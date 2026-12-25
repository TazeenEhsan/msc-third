# Question 3 — LSTM for Long Customer Reviews

## Question

An e-commerce company receives lengthy customer reviews. Some important information appears at the beginning of a review but is needed to understand its final meaning. A simple RNN may struggle to preserve this information.

An LSTM model produces the following values for one time step:

- Previous Cell State $c_{t-1} = 0.5$
- Forget Gate $f_t = 0.8$
- Input Gate $i_t = 0.6$
- Candidate Value $g_t = 0.4$
- Output Gate $o_t = 0.7$

Use: $\quad c_t = f_t c_{t-1} + i_t g_t \qquad h_t = o_t \tanh(c_t)$

---

## a) Explain the architecture of LSTM and describe the functions of Forget Gate, Input Gate and Output Gate.

**Answer:**

An **LSTM (Long Short-Term Memory)** is an RNN cell designed to solve the vanishing gradient problem. It has two states:
- **Cell state $c_t$**: long-term memory, a "conveyor belt" that carries information across many steps and is changed only by **additive** updates.
- **Hidden state $h_t$**: short-term memory and the output at step $t$.

Three **gates** (each a sigmoid, so values lie in 0–1) control the information flow. Each gate takes $[h_{t-1}, x_t]$ as input:

$$
\begin{aligned}
f_t &= \sigma(W_f[h_{t-1}, x_t] + b_f) && \text{forget gate} \cr
i_t &= \sigma(W_i[h_{t-1}, x_t] + b_i) && \text{input gate} \cr
g_t &= \tanh(W_g[h_{t-1}, x_t] + b_g) && \text{candidate memory} \cr
o_t &= \sigma(W_o[h_{t-1}, x_t] + b_o) && \text{output gate} \cr
c_t &= f_t \odot c_{t-1} + i_t \odot g_t \cr
h_t &= o_t \odot \tanh(c_t)
\end{aligned}
$$

| Gate | Function |
|---|---|
| **Forget gate $f_t$** | Decides **how much old memory to keep**. 1 means keep everything, 0 means erase. |
| **Input gate $i_t$** | Decides **how much new information** (candidate $g_t$) to write into memory. |
| **Output gate $o_t$** | Decides **how much of the memory to expose** as the hidden state / output $h_t$. |

![LSTM cell with values](../images/q3_lstm_cell.png)

---

## b) Calculate the new Cell State $c_t$ and Hidden State $h_t$ using the given values. Briefly explain how the Forget Gate, Input Gate and Output Gate control the memory and output of an LSTM.

**Answer:**

**New cell state:**

$$c_t = f_t \times c_{t-1} + i_t \times g_t = (0.8)(0.5) + (0.6)(0.4) = 0.40 + 0.24 = \boxed{0.64}$$

**New hidden state:**

$$\tanh(0.64) = \frac{e^{1.28} - 1}{e^{1.28} + 1} = \frac{3.5966 - 1}{3.5966 + 1} = 0.5649$$

$$h_t = o_t \tanh(c_t) = 0.7 \times 0.5649 = \boxed{0.3954 \approx 0.40}$$

**How the gates control memory and output (in this step):**
- **Forget gate (0.8):** keeps 80% of the old memory ($0.5 \to 0.40$). Information from the start of the review is largely preserved.
- **Input gate (0.6):** writes 60% of the new candidate ($0.4 \to 0.24$) into memory.
- **Cell state** grows from 0.5 to 0.64, so the old memory and the new information are **added**, not overwritten.
- **Output gate (0.7):** exposes 70% of $\tanh(c_t)$, so the output is $h_t \approx 0.395$. Part of the memory stays hidden internally for later steps.

Because $c_t$ is updated by **addition** (not by repeated multiplication as in a simple RNN), gradients flow back through time without vanishing as long as $f_t \approx 1$.

---

## c) Differentiate between Simple RNN, LSTM and GRU. Recommend a suitable architecture for classifying lengthy customer reviews and justify your answer.

**Answer:**

| Feature | Simple RNN | LSTM | GRU |
|---|---|---|---|
| Memory | Hidden state $h_t$ only | Cell state $c_t$ + hidden state $h_t$ | Hidden state $h_t$ only |
| Gates | None | 3 (forget, input, output) | 2 (update, reset) |
| Parameters | Fewest | Most (~4× RNN) | Fewer than LSTM (~3× RNN) |
| Long-term dependencies | Poor (vanishing gradient) | **Best** | Good |
| Training speed | Fastest | Slowest | Faster than LSTM |
| Best for | Short sequences | Long, complex sequences | Medium sequences, limited data or compute |

**Recommendation: LSTM** (ideally a **Bidirectional LSTM**) for classifying lengthy customer reviews.

**Justification:**
1. Key information appears at the **beginning** of the review and is needed at the **end**. The LSTM cell state, controlled by the forget gate, can carry it across hundreds of words.
2. Separate forget and input gates give **fine control** over what to keep (e.g., an early "not satisfied") and what to ignore (filler text).
3. A Bidirectional LSTM also reads right-to-left, so every word sees both its past and future context.
4. A GRU is an acceptable lighter alternative if training speed or memory is a constraint. A simple RNN is **not** suitable because of vanishing gradients.

*(For very long documents, a Transformer such as BERT would be stronger still, but among the three options asked about, LSTM is the answer.)*
