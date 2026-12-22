# Q9 — LLMs and Prompting (Short)

## Question

A university wants to develop an AI assistant that can answer students' academic questions. The system uses an LLM to understand questions and generate human-like responses.

A student asks the AI assistant: **"Explain Artificial Intelligence."**

The system receives another prompt: **"You are an experienced Computer Science teacher. Explain Artificial Intelligence in simple Bengali with three real-life examples."**

---

## a) Explain Large Language Models (LLMs). Describe how an LLM learns language patterns from large amounts of text and generates human-like responses.

**Answer:**

A huge **Transformer** (billions of parameters) trained on massive text with **next-token prediction**:
$$\mathcal{L} = -\sum \log P(w_t \mid w_{<t})$$
To predict well it must learn grammar, meaning and facts. Instruction tuning and RLHF then make it helpful and human-like. It **generates** text by predicting the next token over and over.

## b) Explain Autoregressive Decoding. Using the sentence \"The capital of Bangladesh is Dhaka\", describe how an LLM generates text by predicting one Token at a time.

**Answer:**

Each token is predicted from all previous tokens, then appended and fed back:
$$P(w_1 \dots w_n) = \prod_t P(w_t \mid w_1 \dots w_{t-1})$$
The → capital → of → Bangladesh → is → **Dhaka** (P = 0.92) → `.` → `<eos>` (stop)

![AR](../images/q9_autoregressive.png)

## c) Differentiate between Zero-shot, One-shot, Few-shot, Role-based and Step-by-step Prompting. Identify which prompting technique is demonstrated in the second prompt and justify your answer.

**Answer:**

| Type | Meaning |
|---|---|
| Zero-shot | Instruction only, no examples |
| One-shot | One solved example |
| Few-shot | Several solved examples |
| Role-based | Gives the model a persona ("You are a…") |
| Step-by-step | "Think step by step" (chain of thought) |

**Prompt 2 is role-based prompting**, because "You are an experienced CS teacher" sets a persona that controls tone and expertise. It is not few-shot: "three examples" is something the model is asked to **produce**, not examples it is **given**.
