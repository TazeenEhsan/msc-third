# Question 9 — LLMs, Autoregressive Decoding and Prompting

## Question

A university wants to develop an AI assistant that can answer students' academic questions. The system uses an LLM to understand questions and generate human-like responses.

A student asks the AI assistant: **"Explain Artificial Intelligence."**

The system receives another prompt: **"You are an experienced Computer Science teacher. Explain Artificial Intelligence in simple Bengali with three real-life examples."**

---

## a) Explain Large Language Models (LLMs). Describe how an LLM learns language patterns from large amounts of text and generates human-like responses.

**Answer:**

A **Large Language Model (LLM)** is a very large neural network, usually a **decoder-only Transformer** (e.g. GPT, LLaMA, Gemini, Claude), with **billions of parameters**. It is trained on **huge text corpora** (books, the web, code) to understand and generate natural language.

**How it learns language patterns:**
1. **Tokenisation:** text is split into tokens (sub-words), and each token is mapped to an embedding vector.
2. **Pre-training (self-supervised):** the objective is **next-token prediction**. Given "The capital of Bangladesh is", predict "Dhaka". No manual labels are needed, because the text itself supplies the answer.

$$\mathcal{L} = -\sum_t \log P(w_t \mid w_1, \dots, w_{t-1})$$

3. To minimise this loss over trillions of tokens, the model has to absorb **grammar, word meaning, facts, reasoning patterns and style**. Self-attention captures context and long-range relations.
4. **Fine-tuning / instruction tuning:** the model is trained further on question → answer examples.
5. **Alignment (RLHF):** human preference feedback makes responses helpful, safe and human-like.

**How it generates human-like responses:** given a prompt, it predicts a **probability distribution over the next token**, picks one (greedy or sampling with temperature / top-p), appends it, and repeats. This is **autoregressive decoding** (part b). Because it learned from human-written text, the output is fluent and natural.

---

## b) Explain Autoregressive Decoding. Using the sentence \"The capital of Bangladesh is Dhaka\", describe how an LLM generates text by predicting one Token at a time.

**Answer:**

**Autoregressive** means each new token is generated **conditioned on all previously generated tokens**. The output is fed back as input, one token at a time:

$$P(w_1, \dots, w_n) = \prod_{t=1}^{n} P(w_t \mid w_1, \dots, w_{t-1})$$

**Example: generating "The capital of Bangladesh is Dhaka"**

| Step | Input context | Model predicts (most likely) |
|---|---|---|
| 1 | `<s>` | The |
| 2 | The | capital |
| 3 | The capital | of |
| 4 | The capital of | Bangladesh |
| 5 | The capital of Bangladesh | is |
| 6 | The capital of Bangladesh is | **Dhaka** (P ≈ 0.92) |
| 7 | The capital of Bangladesh is Dhaka | `.` |
| 8 | The capital of Bangladesh is Dhaka . | `<eos>`, so **stop** |

![Autoregressive decoding](../images/q9_autoregressive.png)

**Key points:**
- Generation is **left to right and one token at a time**. The model cannot "go back" to change earlier tokens.
- **Masked (causal) self-attention** ensures each position sees only earlier tokens.
- Decoding strategies: **greedy** (always take the highest probability), **beam search**, **top-k / top-p sampling** with **temperature** (more diverse output).
- Generation stops at the `<eos>` token or when a maximum length is reached.

---

## c) Differentiate between Zero-shot, One-shot, Few-shot, Role-based and Step-by-step Prompting. Identify which prompting technique is demonstrated in the second prompt and justify your answer.

**Answer:**

| Technique | Definition | Example |
|---|---|---|
| **Zero-shot** | A task instruction with **no examples** | "Classify the sentiment: *The food was cold.*" |
| **One-shot** | Instruction plus **one** solved example | "*Great movie!* → Positive. Now: *Boring plot.* → ?" |
| **Few-shot** | Instruction plus **several (2–5) examples** so the model infers the pattern or format | 3 labelled reviews, then a new review |
| **Role-based** | Assigns the model a **persona or role** that shapes tone, expertise and style | "You are an experienced doctor. Explain…" |
| **Step-by-step (Chain-of-Thought)** | Asks the model to **reason in intermediate steps** before answering, which improves maths and logic | "Solve this. Let's think step by step." |

**Which technique is shown in Prompt 2?** **Role-based prompting.**

**Justification:**
- "**You are an experienced Computer Science teacher**" explicitly gives the model a **role or persona**. That is the defining feature of role-based prompting.
- The role controls the **expertise level, teaching style and tone**: clear, simple, explanatory, like a teacher.
- Extra **constraints** (language = simple Bengali; format = three real-life examples) further specify the output.
- It is **not few-shot**. "Three real-life examples" asks the model to **produce** examples; it does not **supply** solved demonstrations. Since no demonstration is given, it is also **zero-shot**, so the full answer is **role-based (zero-shot) prompting**.
- Prompt 1 ("Explain Artificial Intelligence.") is plain **zero-shot** prompting: no role, no examples, no constraints, so the answer is generic.
