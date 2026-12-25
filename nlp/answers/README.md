# NLP (CSE432) Question Bank: Answers

Source: [Question Bank PDF](../Question_Bank–_Natural_Language_Processing_CSE432,_Fall_2026.pdf)

> **Full answers:** the table below (files in `long/`) | **Short versions:** [short/](short/README.md) | **Simple versions:** [simple/](simple/README.md)
>
> Open any file in **VS Code Markdown Preview** (`Ctrl+Shift+V`) to see the formulas and images rendered.

| # | Topic | File |
|---|---|---|
| 1 | ANN, ReLU, activation functions | [Q01_ANN_Text_Classification.md](long/Q01_ANN_Text_Classification.md) |
| 2 | BoW vs RNN, vanishing gradient | [Q02_BoW_RNN_Vanishing_Gradient.md](long/Q02_BoW_RNN_Vanishing_Gradient.md) |
| 3 | LSTM gates, RNN vs LSTM vs GRU | [Q03_LSTM.md](long/Q03_LSTM.md) |
| 4 | Forward propagation, Softmax | [Q04_Forward_Propagation.md](long/Q04_Forward_Propagation.md) |
| 5 | Backpropagation, gradient descent | [Q05_Backpropagation.md](long/Q05_Backpropagation.md) |
| 6 | Seq2Seq, `<sos>`/`<eos>`, bottleneck, attention | [Q06_Seq2Seq_Attention.md](long/Q06_Seq2Seq_Attention.md) |
| 7 | BLEU, brevity penalty, clipping | [Q07_BLEU.md](long/Q07_BLEU.md) |
| 8 | Transformer, self-attention (Q, K, V) | [Q08_Transformer_Self_Attention.md](long/Q08_Transformer_Self_Attention.md) |
| 9 | LLMs, autoregressive decoding, prompting | [Q09_LLM_Prompting.md](long/Q09_LLM_Prompting.md) |
| 10 | RAG pipeline, chunk count | [Q10_RAG.md](long/Q10_RAG.md) |
| 11 | NER, BIO tagging, NER vs POS | [Q11_NER.md](long/Q11_NER.md) |
| 12 | Naive Bayes classification | [Q12_Naive_Bayes.md](long/Q12_Naive_Bayes.md) |

---

## Quick revision: all numerical answers

| Q | Calculation | Answer |
|---|---|---|
| 1b | $z = 0.5(1) + (-1)(2) + 0.5$ | $z = -1$, ReLU $= 0$ |
| 3b | $c_t = 0.8(0.5) + 0.6(0.4)$; $h_t = 0.7\tanh(0.64)$ | $c_t = 0.64$, $h_t \approx 0.395$ |
| 4b | $z_1 = W_1x + b_1$ | $z_1 = [-1.5, 2.5]$, $a_1 = [0, 2.5]$ |
| 4c | $z_2 = W_2a_1 + b_2$ | $z_2 = [-1.0, 0.75]$, $P = [0.148, 0.852]$, **Class 2** |
| 5b | $a = 1$, $L = (1-3)^2$; $\partial L/\partial w = 2(a-y)\cdot x$ | $L = 4$, gradient $= -8$ |
| 5c | $w = 0.5 - 0.1(-8)$ | $w = 1.3$, $a = 2.6$, new $L = 0.16$ |
| 7b | $BP = e^{1-7/5}$; $\text{BLEU-2} = BP\sqrt{1.0 \times 0.75}$ | $BP = 0.670$, BLEU-2 $\approx 0.58$ |
| 10c | $\lceil (2000-50)/(500-50) \rceil$ | **5 chunks** |
| 12b | $0.4 \cdot 0.7 \cdot 0.8 \cdot 0.6$ vs $0.6 \cdot 0.5 \cdot 0.1 \cdot 0.2$ | $0.1344$ vs $0.0060$, **Urgent** |

## Formula cheat sheet

| Concept | Formula |
|---|---|
| Neuron | $a = f(\sum w_ix_i + b)$ |
| ReLU / Sigmoid | $\max(0, z)$ / $\dfrac{1}{1+e^{-z}}$ |
| Softmax | $\dfrac{e^{z_i}}{\sum_j e^{z_j}}$ |
| RNN | $h_t = \tanh(W_{xh}x_t + W_{hh}h_{t-1} + b)$ |
| LSTM | $c_t = f_t c_{t-1} + i_t g_t$, $h_t = o_t\tanh(c_t)$ |
| Gradient descent | $w \leftarrow w - lr\cdot\dfrac{\partial L}{\partial w}$ |
| MSE gradient | $\dfrac{\partial}{\partial w}(wx - y)^2 = 2(wx - y) x$ |
| Self-attention | $\text{softmax}\left(\dfrac{QK^\top}{\sqrt{d_k}}\right)V$ |
| BLEU | $BP\cdot\exp(\sum w_n\log p_n)$, $BP = e^{1 - r/c}$ if $c \le r$, else $1$ |
| Naive Bayes | $\hat C = \arg\max_C P(C)\prod_i P(w_i \mid C)$ |
| Chunk count | $\left\lceil \dfrac{L - O}{S - O} \right\rceil$ |
| Cosine similarity | $\dfrac{q\cdot d}{\lVert q\rVert \times \lVert d\rVert}$ |
